"""Recover tagged PDF text and retain visual regions in a page-linked Markdown transcript."""
import argparse
from collections import Counter
from dataclasses import dataclass, field
import json
from pathlib import Path
import re
from urllib.parse import quote, urlsplit
from xml.etree import ElementTree

import pymupdf as pdf

from register_sources import ROOT, digest, load_catalog
from vector_math import VectorMath

ROLES = {"P", "LBody", "LI", "Code", "Pre", "Caption", "BlockQuote", "TD", "TH", "Form"}
ROLES.update(f"H{n}" for n in range(1, 7))
INVISIBLE = str.maketrans("", "", "\u200b\u200c\u200d\ufeff\u00ad")
TEXT_FLAGS = (pdf.TEXTFLAGS_DICT & ~pdf.TEXT_PRESERVE_IMAGES) | pdf.TEXT_COLLECT_STRUCTURE
FENCE = chr(96) * 5


@dataclass
class Glyph:
    text: str
    x: float
    y: float
    size: float
    center: tuple[float, float]
    paragraph: int
    role: str
    flow: int = 0


@dataclass
class Row:
    y: float
    chars: list[Glyph] = field(default_factory=list)
    media: list[dict] = field(default_factory=list)
    flow: int = 0


def tagged_layout(page):
    tree = ElementTree.fromstring(page.get_textpage(flags=TEXT_FLAGS).extractXML())
    chars, tables = [], []
    sequence = 0

    def scan(node, paragraph=0, role=""):
        nonlocal sequence
        tag = node.get("raw", "")
        if tag in ROLES:
            sequence += 1
            paragraph, role = sequence, tag
        if tag == "Table" and node.get("bbox"):
            tables.append(pdf.Rect([float(v) for v in node.get("bbox").split()]))
        if node.tag == "font":
            size = float(node.get("size"))
            for char in node.findall("char"):
                text = char.get("c").translate(INVISIBLE)
                if text:
                    quad = [float(point) for point in char.get("quad").split()]
                    center = (sum(quad[::2]) / 4, sum(quad[1::2]) / 4)
                    x, y = float(char.get("x")), float(char.get("y"))
                    if chars and max(quad[::2]) - min(quad[::2]) < 0.05 and not text.isspace():
                        previous = chars[-1]
                        right = 2 * previous.center[0] - previous.x
                        # ActualText expands ligatures to a glyph followed by zero-width characters.
                        if abs(y - previous.y) < 0.1 and abs(x - right) < 0.3:
                            previous.text += text
                            continue
                    chars.append(Glyph(text, x, y, size, center, paragraph, role))
            return
        for child in node:
            scan(child, paragraph, role)

    scan(tree)
    return group_rows(chars), tables, Counter(c for glyph in chars for c in glyph.text)


def group_rows(chars):
    rows = []
    for glyph in sorted(chars, key=lambda c: (c.flow, c.y, c.x)):
        if (not rows or rows[-1].flow != glyph.flow
                or abs(rows[-1].y - glyph.y) > min(2.8, glyph.size * 0.28)):
            rows.append(Row(glyph.y, flow=glyph.flow))
        rows[-1].chars.append(glyph)
    return rows


def column_flow(x, y, columns):
    if not columns:
        return 0
    divider, start, end = columns
    if y < start:
        return 0
    if y >= end:
        return 3
    return 1 if x < divider else 2


def paper_layout(page, columns):
    """Read untagged papers without merging the two columns at each baseline."""
    chars = []
    blocks = page.get_text("rawdict", flags=pdf.TEXTFLAGS_DICT & ~pdf.TEXT_PRESERVE_IMAGES)["blocks"]
    for index, block in enumerate(blocks, 1):
        for line in block["lines"]:
            spans = line["spans"]
            text = "".join(char["c"] for span in spans for char in span["chars"]).strip()
            role = ""
            if re.match(r"^(?:[IVX]+\.|\d+(?:\.\d+)*\.)\s+[A-Za-z]", text):
                if len(text) < 88 and (text.isupper() or "Bold" in spans[0]["font"]
                                       or spans[0]["font"].startswith(("CMBX", "CMTI"))):
                    role = "H3" if re.match(r"^\d+\.\d+", text) else "H2"
            for span in spans:
                for char in span["chars"]:
                    value = char["c"].translate(INVISIBLE)
                    if not value or (value.isspace() and value != " "):
                        continue
                    x, y = char["origin"]
                    x0, y0, x1, y1 = char["bbox"]
                    center = ((x0 + x1) / 2, (y0 + y1) / 2)
                    chars.append(Glyph(value, x, y, span["size"], center, index, role,
                                       column_flow(*center, columns)))
    return group_rows(chars), Counter(c for glyph in chars for c in glyph.text)


def paper_regions(page, layout):
    page_box = page.rect
    result = [("原页图", page_box, [])]
    for image in page.get_image_info():
        bounds = pdf.Rect(image["bbox"]) & page_box
        if 2 < min(bounds.width, bounds.height) and bounds.get_area() < 0.9 * page_box.get_area():
            result.append(("图像", bounds, []))
    result.extend((kind, pdf.Rect(bounds) & page_box, []) for kind, bounds in layout.get("regions", ()))
    return sorted(result, key=lambda item: (item[1].y0, item[1].x0))


def nearby(a, b, x, y):
    return (
        a.x0 <= b.x1 + x and b.x0 <= a.x1 + x
        and a.y0 <= b.y1 + y and b.y0 <= a.y1 + y
    )


def regions(boxes, x_margin, y_margin):
    merged = []
    for box in sorted(boxes, key=lambda r: (r.y0, r.x0)):
        separate = []
        for prior in merged:
            if nearby(box, prior, x_margin, y_margin):
                box |= prior
            else:
                separate.append(prior)
        separate.append(box)
        merged = separate
    return sorted(merged, key=lambda r: (r.y0, r.x0))


def visual_regions(page, tables):
    images = [pdf.Rect(item["bbox"]) & page.rect for item in page.get_image_info()]
    figures = [("图像", r) for r in images if r.width > 2 and r.height > 2]
    figures += [("表格原图", r & page.rect) for r in tables if not (r & page.rect).is_empty]
    clips, cropped_math, fallback, art = {}, {}, [], []
    for sequence, item in enumerate(page.get_drawings(extended=True)):
        level = item["level"]
        clips = {depth: clip for depth, clip in clips.items() if depth < level}
        if item["type"] == "clip":
            clips[level] = (sequence, item["scissor"] & page.rect)
            continue
        if item["type"] == "group":
            continue
        box = item["rect"] & page.rect
        color = item.get("fill") or item.get("color")
        if box.is_empty or not color or min(color) > 0.8:
            continue
        if any(box in raster for _, raster in figures):
            continue
        # Chrome's SVG math is enclosed in its own rectangular clip.
        ink = (0.098, 0.106, 0.122)
        same_ink = len(color) == 3 and all(abs(a - b) < 0.012 for a, b in zip(color, ink))
        if same_ink and (item["type"] == "fs" or box.height < 1.5):
            local_clip = next(
                ((key, rect) for key, rect in reversed(list(clips.values()))
                 if 2 < rect.height <= 130 and not (rect & box).is_empty),
                None,
            )
            if local_clip:
                key, rect = local_clip
                cropped_math.setdefault(key, (rect, []))[1].append(item)
            else:
                fallback.append(box)
        elif (box.width > 7 and box.height > 7) or item["type"] == "fs":
            art.append(box)
    math_regions = [("公式原图", rect, drawings) for rect, drawings in cropped_math.values()
                    if any(item["type"] == "fs" for item in drawings)]
    math_regions += [("公式原图", r, []) for r in regions(fallback, x_margin=7, y_margin=5)]
    other = figures + [("矢量图形", r) for r in regions(art, x_margin=2, y_margin=2)]
    return sorted([(kind, rect, []) for kind, rect in other] + math_regions,
                  key=lambda item: (item[1].y0, item[1].x0))


def crop(page, kind, bounds, number, asset_dir):
    bounds = (bounds + (-0.6, -0.6, 0.6, 0.6)) & page.rect
    scale = min(6.0 if kind == "公式原图" else 2.5, 1500 / max(bounds.width, bounds.height))
    key = f"p{page.number + 1:03d}-{number:02d}"
    path = asset_dir / f"{key}.png"
    page.get_pixmap(clip=bounds, matrix=pdf.Matrix(scale, scale), alpha=False).save(path)
    return {"id": key, "kind": kind, "page": page.number + 1,
            "bbox_pt": list(bounds), "scale": scale, "file": path.name}


def move_native_text(rows, bounds):
    """A MathJax clip may contain regular-font text as well as vector glyphs."""
    text, surrounding_rows = [], []
    for row in rows:
        contained = [glyph for glyph in row.chars if glyph.center in bounds]
        if not any(glyph.text.strip() for glyph in contained):
            continue
        text.extend(glyph.text for glyph in sorted(contained, key=lambda g: g.x))
        row.chars = [glyph for glyph in row.chars if glyph.center not in bounds]
        surrounding_rows.append(row)
    inline_row = surrounding_rows[0] if len(surrounding_rows) == 1 and surrounding_rows[0].chars else None
    return "".join(text), inline_row


def place_media(rows, record, baseline=None, flow=0):
    x0, y0, x1, y1 = record["bbox_pt"]
    if record["kind"] == "公式原图":
        candidates = []
        for row in rows:
            if row.flow != flow:
                continue
            glyphs = [glyph for glyph in row.chars if glyph.text.strip()]
            if not glyphs or any(x0 + 0.7 < glyph.center[0] < x1 - 0.7 for glyph in glyphs):
                continue
            font_size = max(glyph.size for glyph in glyphs)
            adjacent = min(min(abs(glyph.center[0] - x0), abs(glyph.center[0] - x1)) for glyph in glyphs)
            expected = baseline if baseline is not None else (y0 + y1) / 2 + font_size / 4
            tolerance = 3.25 if baseline is not None else min(8, max(3.3, (y1 - y0) / 5))
            if adjacent <= 2.25 * font_size and abs(row.y - expected) <= tolerance:
                candidates.append((abs(row.y - expected), adjacent, row))
        if candidates:
            min(candidates, key=lambda item: item[:2])[2].media.append(record)
            return
    rows.append(Row(y0, media=[record], flow=flow))


def escaped(text):
    return re.sub(r"([\\<>\[\]_*|~\x60$])", r"\\\1", text)


def media_markup(record, asset_prefix, formulas):
    key = record["id"]
    uri = f"{asset_prefix}/{record['file']}"
    label = record["kind"]
    if label == "公式原图" and key in formulas:
        return "$" + formulas[key] + f"$ [原式 {key}]({uri})"
    return f"![{label} {key}]({uri})"


def render_rows(rows, asset_prefix, formulas):
    output = []
    group, prev_y = None, None
    code = False
    flow = None
    for row in sorted(rows, key=lambda r: (r.flow, r.y, min((c.x for c in r.chars), default=0))):
        if row.flow != flow:
            group, prev_y, flow = None, None, row.flow
            output.append("")
        if not any(c.text.strip() for c in row.chars):
            if row.media:
                if code:
                    output.extend([FENCE, ""])
                    code = False
                output.extend(["", " ".join(media_markup(v, asset_prefix, formulas) for v in row.media), ""])
                group = None
            continue
        glyphs = sorted(row.chars, key=lambda c: c.x)
        paragraph, role = Counter((c.paragraph, c.role) for c in glyphs if c.text.strip()).most_common(1)[0][0]
        if not paragraph and prev_y is not None and row.y - prev_y > 1.75 * max(c.size for c in glyphs):
            group = None
        if role in {"Code", "Pre"} and not row.media:
            if not code:
                output.extend(["", FENCE])
                code = True
                code_left = min(c.x for c in glyphs)
            elif group != paragraph:
                output.extend([FENCE, "", FENCE])
                code_left = min(c.x for c in glyphs)
            indent = max(0, round((glyphs[0].x - code_left) / (glyphs[0].size * 0.6)))
            output.append(" " * indent + "".join(g.text for g in glyphs).rstrip())
        else:
            if code:
                output.extend([FENCE, ""])
                code = False
            tokens = [(g.x, escaped(g.text)) for g in glyphs]
            tokens.extend((v["bbox_pt"][0], f" {media_markup(v, asset_prefix, formulas)} ") for v in row.media)
            text = "".join(t for _, t in sorted(tokens, key=lambda token: token[0])).strip()
            if group != paragraph:
                output.append("")
                if re.fullmatch(r"H[1-6]", role):
                    text = "#" * min(6, int(role[1]) + 2) + " " + text
                elif len(text) < 66 and re.match(r"^[一二三四五六七八九十]+[、．]", text):
                    text = "#### " + text
                elif role == "BlockQuote":
                    text = "> " + text
            output.append(text)
        group, prev_y = paragraph, row.y
    if code:
        output.append(FENCE)
    return "\n".join(output).strip()


def external_links(page):
    links = {}
    for link in page.get_links():
        uri = link.get("uri", "")
        if urlsplit(uri).scheme not in {"http", "https"} or not urlsplit(uri).netloc:
            continue
        box = link["from"] + (-0.6, -1.0, 0.6, 1.0)
        label = " ".join(page.get_textbox(box).translate(INVISIBLE).split())
        links.setdefault(uri, [])
        if label and label not in links[uri]:
            links[uri].append(label)
    return [
        f"- {escaped(' / '.join(labels)) or '原页链接'} <{quote(url, safe=':/?&=#%+;,@!~')}>" for url, labels in links.items()
    ]


def extract(entry, output_root, verified, vector_math):
    path = ROOT / entry["file"]
    if digest(path) != entry["sha256"]:
        raise ValueError(f"Original PDF checksum differs: {path}")
    source_id = entry["id"]
    assets = output_root / "assets" / source_id
    assets.mkdir(parents=True, exist_ok=True)
    uri = quote("../" + entry["file"], safe="/")
    sections = [
        f"# {escaped(entry['title'])}\n",
        f"- Source ID: {source_id}",
        f"- 原始文件: [PDF]({uri})",
        f"- 作者署名: {escaped(entry.get('author') or 'PDF 中未确认')}",
        f"- PDF 页数: {entry['page_count']}",
        "\n页标题按 PDF 从 1 开始的页序编号。图像和公式标记链接到原页裁图。LaTeX 来自矢量字形匹配或原页转写，均附原式链接。仅有裁图的公式待转写。",
        "裁图索引记录页内坐标，单位为 PDF 点。[裁图索引](assets/" + source_id + "/index.json)",
    ]
    page_checks = []
    note_file = ROOT / "extracted/page-notes.json"
    notes = json.loads(note_file.read_text(encoding="utf-8")).get(source_id, {}) if note_file.exists() else {}
    layout_file = ROOT / "extracted/paper-layout.json"
    layouts = json.loads(layout_file.read_text(encoding="utf-8")).get(source_id, {}) if layout_file.exists() else {}
    if layouts.get("transcript_note"):
        sections.append(f"\n> 解析备注。{layouts['transcript_note']}\n")
    with pdf.open(path) as doc:
        if len(doc) != entry["page_count"]:
            raise ValueError(f"PDF page count differs: {path}")
        for page in doc:
            page_number = page.number + 1
            layout = layouts.get(str(page_number))
            label = page.get_label()
            sections.append(f"\n## PDF 第 {page_number} 页\n")
            if layout and layout.get("printed_page"):
                sections.append(f"印刷页码: {layout['printed_page']}\n")
            if label and label != str(page_number):
                sections.append(f"PDF 页标签: {escaped(label)}\n")
            sections.append(f"[查看原页]({uri}#page={page_number})\n")
            sections.extend(f"> 解析备注。{note}\n" for note in notes.get(str(page_number), ()))
            if layout is None:
                rows, tables, chars = tagged_layout(page)
                visual = visual_regions(page, tables)
            else:
                rows, chars = paper_layout(page, layout.get("columns"))
                visual = paper_regions(page, layout)
            native = Counter(page.get_text().translate(INVISIBLE))
            missing = sum(count for ch, count in (native - chars).items() if not ch.isspace())
            records, formulas = [], {}
            for index, (kind, bounds, drawings) in enumerate(visual, 1):
                record = crop(page, kind, bounds, index, assets)
                inline_row, baseline = None, None
                if kind == "公式原图":
                    native_text, inline_row = move_native_text(rows, bounds)
                    if native_text:
                        record["native_text"] = native_text
                    override = (verified.get(record["id"]) or {})
                    if override and digest(assets / record["file"]) != override["sha256"]:
                        raise ValueError(f"Formula crop differs: {source_id} {record['id']}")
                    matched = vector_math.transcribe(drawings) if vector_math and not native_text else None
                    baseline = matched.baseline if matched else None
                    latex = override.get("latex") or (matched.latex if matched else None)
                    record["latex_origin"] = "visual" if override else "vector" if latex else None
                    if latex:
                        formulas[record["id"]] = latex
                        record["latex"] = latex
                if inline_row is not None:
                    inline_row.media.append(record)
                else:
                    flow = column_flow(bounds.x0, (bounds.y0 + bounds.y1) / 2,
                                       layout.get("columns")) if layout and kind != "原页图" else 0
                    place_media(rows, record, baseline, flow)
                records.append(record)
            rendered = render_rows(rows, f"assets/{source_id}", formulas)
            if not rendered or not any(not ch.isspace() for ch in chars) or missing or "\ufffd" in chars:
                sections.append("> 待核对原页。文本层为空、存在字符映射缺口，或结构提取有差异。\n")
            if rendered:
                sections.append(rendered)
            links = external_links(page)
            if links:
                sections.extend(["\n**原页链接**\n", *links])
            page_checks.append({
                "page": page_number,
                "text_characters": sum(count for ch, count in chars.items() if not ch.isspace()),
                "native_only_characters": missing,
                "replacement_characters": chars.get("\ufffd", 0),
                "regions": records,
            })
    (assets / "index.json").write_text(json.dumps(page_checks, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    output = output_root / f"{source_id}.md"
    temp = output.with_suffix(".md.tmp")
    temp.write_text("\n".join(sections).rstrip() + "\n", encoding="utf-8")
    temp.replace(output)
    print(f"{source_id}: {len(page_checks)} pages, {sum(len(p['regions']) for p in page_checks)} crops", flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("sources", nargs="+", metavar="SOURCE_ID")
    parser.add_argument("--output", type=Path, default=ROOT / "extracted")
    parser.add_argument("--verified-formulas", type=Path, default=ROOT / "extracted/formulas.json")
    parser.add_argument("--mathjax-fonts", type=Path, help="MathJax 3.2.2 npm distribution archive for vector outline matching")
    args = parser.parse_args()
    entries = {entry["id"]: entry for entry in load_catalog()}
    unknown = set(args.sources) - entries.keys()
    if unknown:
        parser.error(f"Unknown Source IDs: {', '.join(sorted(unknown))}")
    verified = json.loads(args.verified_formulas.read_text(encoding="utf-8")) if args.verified_formulas.is_file() else {}
    vector_math = VectorMath(args.mathjax_fonts) if args.mathjax_fonts else None
    for source_id in args.sources:
        extract(entries[source_id], args.output, verified.get(source_id, {}), vector_math)


if __name__ == "__main__":
    main()
