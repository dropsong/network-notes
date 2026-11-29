"""Extract, check, and checkpoint batches of registered local sources."""
import argparse
from collections import Counter
import json
from pathlib import Path

from check_extraction import check
from extract_sources import extract
from register_sources import ROOT, load_catalog, write_catalog
from vector_math import VectorMath

PROGRESS = ROOT / "PROGRESS.md"
BATCH_HEADING = "## Phase 1 批次记录"
BATCH_TABLE = (
    "| 来源 | 验收份数 | 页数 | 公式 LaTeX | 仅公式裁图 | 图表及其他附图 | 文本待核页 |\n"
    "| --- | --- | --- | --- | --- | --- | --- |\n"
)


def batches(entries):
    batch, pages = [], 0
    for entry in entries:
        if batch and (len(batch) >= 4 or pages + entry["page_count"] > 20):
            yield batch
            batch, pages = [], 0
        batch.append(entry)
        pages += entry["page_count"]
    if batch:
        yield batch


def progress(batch, accepted, counts):
    report = PROGRESS.read_text(encoding="utf-8")
    if BATCH_HEADING not in report:
        report = report.replace(
            "## 下次任务入口\n",
            BATCH_HEADING + "\n\n" + BATCH_TABLE + "\n## 下次任务入口\n",
        )
    identifiers = "、".join(entry["id"] for entry in batch)
    row = (
        f"| {identifiers} | {accepted}/{len(batch)} | {counts['pages']} | "
        f"{counts['vector'] + counts['visual']} | {counts['image_formula']} | "
        f"{counts['figures']} | {counts['text_review_pages']} |\n"
    )
    report = report.replace("\n## 下次任务入口\n", row + "\n## 下次任务入口\n", 1)
    temp = PROGRESS.with_suffix(".md.tmp")
    temp.write_text(report, encoding="utf-8")
    temp.replace(PROGRESS)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("sources", nargs="*", help="default: all entries with pending or in-progress extraction")
    parser.add_argument("--mathjax-fonts", required=True, type=Path)
    parser.add_argument("--verified-formulas", type=Path, default=ROOT / "extracted/formulas.json")
    args = parser.parse_args()
    catalog = load_catalog()
    rows = {entry["id"]: entry for entry in catalog}
    if set(args.sources) - rows.keys():
        parser.error("Unknown Source ID")
    pending = [rows[key] for key in args.sources] if args.sources else [
        entry for entry in catalog if entry["extraction_status"] in {"pending", "in_progress"}
    ]
    verified = json.loads(args.verified_formulas.read_text(encoding="utf-8")) if args.verified_formulas.is_file() else {}
    math = VectorMath(args.mathjax_fonts)
    for group in batches(pending):
        for entry in group:
            entry["extraction_status"] = "in_progress"
        write_catalog(catalog)
        counts = Counter()
        accepted = 0
        failures = []
        for entry in group:
            key = entry["id"]
            try:
                extract(entry, ROOT / "extracted", verified.get(key, {}), math)
                counts.update(check(entry))
            except (AssertionError, OSError, RuntimeError, ValueError) as error:
                entry["extraction_status"] = "failed"
                entry["extraction_error"] = f"{type(error).__name__}: {error}"
                failures.append(type(error))
                print(key, entry["extraction_error"], flush=True)
            else:
                entry["extraction_status"] = "completed"
                entry["extraction_file"] = f"extracted/{key}.md"
                entry.pop("extraction_error", None)
                accepted += 1
            if any(failures.count(kind) >= 2 for kind in failures):
                write_catalog(catalog)
                progress(group, accepted, counts)
                raise SystemExit("Recurring extraction errors. Inspect the recorded errors before continuing.")
        write_catalog(catalog)
        progress(group, accepted, counts)
        print(f"Batch checkpoint: {accepted}/{len(group)}, {dict(counts)}", flush=True)


if __name__ == "__main__":
    main()
