"""Verify extracted pages and their pixel-level links to the registered source PDFs."""
import argparse
from collections import Counter
import json
from pathlib import Path
import re
from urllib.parse import quote

import pymupdf as pdf

from extract_sources import INVISIBLE
from register_sources import ROOT, digest, load_catalog


def check(entry, output=ROOT / "extracted"):
    source_id = entry["id"]
    source = ROOT / entry["file"]
    transcript = output / f"{source_id}.md"
    assets = output / "assets" / source_id
    assert digest(source) == entry["sha256"], f"{source_id}: source hash changed"
    pages = json.loads((assets / "index.json").read_text(encoding="utf-8"))
    markdown = transcript.read_text(encoding="utf-8")
    expected_pages = list(range(1, entry["page_count"] + 1))
    assert [p["page"] for p in pages] == expected_pages, source_id
    headings = re.split(r"(?m)^## PDF 第 (\d+) 页\n", markdown)
    assert list(map(int, headings[1::2])) == expected_pages, source_id
    source_uri = quote("../" + entry["file"], safe="/")
    counts = Counter(pages=len(pages))
    with pdf.open(source) as original:
        assert len(original) == len(pages), source_id
        for index, (page_data, section, page) in enumerate(zip(pages, headings[2::2], original), 1):
            where = f"{source_id} PDF page {index}"
            assert f"({source_uri}#page={index})" in section, where
            # Native and structured extraction are counted independently of the Markdown writer.
            native = Counter(c for c in page.get_text().translate(INVISIBLE) if not c.isspace())
            assert page_data["text_characters"] + page_data["native_only_characters"] >= native.total(), where
            body = section.split("\n**原页链接**\n", 1)[0]
            body = re.sub(r"(?m)^\[查看原页\]\(.*\)$|^(?:PDF 页标签|印刷页码):.*$|^> (?:待核对原页|解析备注)。.*$", "", body)
            body = re.sub(r"\$[^$\n]+\$ \[原式 p\d{3}-\d+\]\([^\n)]+\)", "", body)
            body = re.sub(r"!\[[^]\n]+\]\(assets/[^\n)]+\)", "", body)
            body = re.sub(r"(?m)^#{3,6} |^" + chr(96) + "{5}$", "", body)
            body = re.sub(r"\\([\\<>\[\]_*|~\x60$])", r"\1", body)
            rendered_text = Counter(c for c in body if not c.isspace())
            rendered_text.update(c for r in page_data["regions"] for c in r.get("native_text", "") if not c.isspace())
            lost = (native - rendered_text).total()
            assert lost <= page_data["native_only_characters"], (where, "source text missing from Markdown", lost)
            coverage = []
            for crop in page_data["regions"]:
                uri = f"(assets/{source_id}/{crop['file']})"
                assert section.count(uri) == 1, (where, uri)
                rect = pdf.Rect(crop["bbox_pt"])
                assert not rect.is_empty and rect in page.rect, (where, uri, rect)
                coverage.append(rect)
                original_crop = page.get_pixmap(clip=rect, matrix=pdf.Matrix(crop["scale"], crop["scale"]), alpha=False)
                saved = pdf.Pixmap(assets / crop["file"])
                assert (saved.width, saved.height, saved.samples) == (
                    original_crop.width, original_crop.height, original_crop.samples,
                ), (where, uri)
                if crop["kind"] == "公式原图":
                    counts[crop.get("latex_origin") or "image_formula"] += 1
                    if crop.get("latex"):
                        assert "$" + crop["latex"] + "$" in section, (where, uri)
                else:
                    counts["figures"] += 1
            for image in page.get_image_info():
                rect = pdf.Rect(image["bbox"]) & page.rect
                if rect.width > 2 and rect.height > 2:
                    assert any(rect in crop for crop in coverage), (where, rect)
            if page_data["native_only_characters"] or page_data["replacement_characters"] or not page_data["text_characters"]:
                assert "待核对原页" in section, where
                counts["text_review_pages"] += 1
            assert page_data["text_characters"] or page_data["regions"], where
    return counts


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("sources", nargs="*")
    options = parser.parse_args()
    rows = {entry["id"]: entry for entry in load_catalog()}
    total = Counter()
    for source_id in options.sources or rows:
        counts = check(rows[source_id])
        total.update(counts)
        print(source_id, dict(counts), flush=True)
    print("Total:", dict(total))


if __name__ == "__main__":
    main()
