"""Register local PDFs without moving or modifying the originals."""
from collections import defaultdict
from hashlib import file_digest
from pathlib import Path
import re
from tempfile import NamedTemporaryFile
from urllib.parse import urlsplit
from unicodedata import normalize

import pymupdf
import yaml

ROOT = Path(__file__).resolve().parents[1]
CATALOG = ROOT / "sources/catalog.yml"
TYPES = {
    "zhihu": ("ZH", "zhihu_article"), "wechat": ("WX", "wechat_article"),
    "papers": ("PAPER", "paper"), "rfc": ("RFC", "rfc"),
}
BYLINES = {
    "思科发布芯片，硬刚博通英伟达": ("编辑部", "半导体行业观察"),
    "聊聊字节跳动自研的RDMA传输协议veRoCE": ("SDNLAB 酱", "SDNLAB"),
}


def load_catalog():
    return yaml.safe_load(CATALOG.read_text(encoding="utf-8")) or []


def write_catalog(entries):
    header = "\n".join(line for line in CATALOG.read_text(encoding="utf-8").splitlines() if line.startswith("#"))
    with NamedTemporaryFile(mode="w", encoding="utf-8", dir=CATALOG.parent, delete=False) as output:
        output.write(header + "\n" + yaml.safe_dump(entries, allow_unicode=True, sort_keys=False, width=120))
    Path(output.name).replace(CATALOG)


def digest(path):
    with path.open("rb") as stream:
        return file_digest(stream, "sha256").hexdigest()


def compact(text):
    return re.sub(r"[\s\u200b]+", "", normalize("NFKC", text))


def byline(first, title):
    top = first.get_text(clip=pymupdf.Rect(0, 0, first.rect.width, min(first.rect.height, 250)))
    if title in BYLINES:
        author, publisher = BYLINES[title]
        if compact(author) in compact(top) and compact(publisher) in compact(top):
            return {"author": author, "publisher": publisher}
    title_boxes = first.search_for(title)
    author_limit = title_boxes[0].y1 + 130 if title_boxes else 260
    for link in first.get_links():
        uri = link.get("uri", "")
        box = link["from"]
        if box.y0 < author_limit and urlsplit(uri).path.startswith("/people/"):
            name = first.get_textbox(box + (-1, -2, 1, 2)).strip()
            if name and "\n" not in name and len(name) < 32:
                return {"author": name, "author_url": uri}
    if re.search(r"(?m)^anonymous\s*$", top):
        return {"author": "anonymous"}
    return {"author": first.parent.metadata.get("author") or None}


def article_url(uri):
    url = urlsplit(uri)
    if url.scheme == "https" and (
        (url.netloc == "zhuanlan.zhihu.com" and re.fullmatch(r"/p/\d+", url.path))
        or (url.netloc == "mp.weixin.qq.com" and url.path.startswith("/s/"))
    ):
        return url._replace(query="", fragment="").geturl()
    return None


def register():
    entries = load_catalog()
    by_path = {entry["file"]: entry for entry in entries}
    by_digest = defaultdict(list)
    last_number = defaultdict(int)
    for entry in entries:
        by_digest[entry.get("sha256")].append(entry)
        prefix, number = re.fullmatch(r"([A-Z]+)(\d+)", entry["id"]).groups()
        last_number[prefix] = max(last_number[prefix], int(number))

    pdfs = sorted(path for path in (ROOT / "sources").rglob("*") if path.is_file() and path.suffix.lower() == ".pdf")
    current_paths = {path.relative_to(ROOT).as_posix() for path in pdfs}
    for path in pdfs:
        relative = path.relative_to(ROOT).as_posix()
        sha256 = digest(path)
        existing = by_path.get(relative)
        if existing:
            if existing.get("sha256") and existing["sha256"] != sha256:
                raise ValueError(f"PDF changed since registration: {relative}")
            existing.setdefault("sha256", sha256)
            if not existing.get("author"):
                with pymupdf.open(path) as doc:
                    existing.update(byline(doc[0], existing["title"]))
            continue
        moved = [entry for entry in by_digest[sha256] if entry["file"] not in current_paths]
        if len(moved) == 1:
            moved[0]["file"] = relative
            continue
        prefix, category = TYPES.get(Path(relative).parts[1], ("PDF", "pdf"))
        last_number[prefix] += 1
        with pymupdf.open(path) as doc:
            title = next((line.strip() for line in doc[0].get_text().splitlines() if compact(line)), path.stem)
            entry = {
                "id": f"{prefix}{last_number[prefix]:03d}", "title": title,
                **byline(doc[0], title), "type": category, "url": None,
                "file": relative, "page_count": len(doc), "sha256": sha256, "topics": [],
                "extraction_status": "pending", "review_status": "pending",
            }
        entries.append(entry)
        by_digest[sha256].append(entry)

    # Cross-references qualify only when their annotation text identifies the article.
    titles = defaultdict(list)
    for entry in entries:
        if entry["file"] in current_paths:
            titles[compact(entry["title"])].append(entry)
    references = defaultdict(dict)
    for entry in entries:
        if entry["file"] not in current_paths:
            continue
        with pymupdf.open(ROOT / entry["file"]) as doc:
            for page in doc:
                for link in page.get_links():
                    uri = article_url(link.get("uri", ""))
                    if not uri:
                        continue
                    label = compact(page.get_textbox(link["from"] + (-0.5, -1, 0.5, 1)))
                    for target in titles.get(label, []):
                        references[target["id"]][uri] = f'{entry["id"]} PDF 第 {page.number+1} 页的同名链接'
    for entry in entries:
        possible = references[entry["id"]]
        if not entry.get("url") and len(possible) == 1:
            entry["url"], entry["url_evidence"] = next(iter(possible.items()))
    write_catalog(entries)
    print(f"{len(pdfs)} PDFs, {sum(e['page_count'] for e in entries if e['file'] in current_paths)} pages")
    print(f"{sum(bool(e.get('author')) for e in entries)} bylines, {sum(bool(e.get('url')) for e in entries)} article URLs")


if __name__ == "__main__":
    register()
