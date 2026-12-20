#!/usr/bin/env python3
"""Build prompt files from Markdown bodies and canonical blocks (stdlib only)."""
from pathlib import Path
import argparse

ROOT = Path(__file__).resolve().parents[1]
BLOCKS = ROOT / "src" / "blocks"
MATRIX = ROOT / "docs" / "embedding-matrix.md"
MARKERS = {
    "KERNEL": ("<!-- BEGIN SCHEMA v3 KERNEL -->", "<!-- END SCHEMA v3 KERNEL -->"),
    "KERNEL-LITE": ("<!-- BEGIN SCHEMA v3 KERNEL-LITE -->", "<!-- END SCHEMA v3 KERNEL-LITE -->"),
    "MISTAKES": ("<!-- BEGIN SCHEMA v3 MISTAKES -->", "<!-- END SCHEMA v3 MISTAKES -->"),
    "STUDY": ("<!-- BEGIN SCHEMA v3 STUDY -->", "<!-- END SCHEMA v3 STUDY -->"),
}

def matrix_rows():
    rows = {}
    for line in MATRIX.read_text(encoding="utf-8").splitlines():
        if not line.startswith("|") or line.startswith("| Prompt") or line.startswith("|---"):
            continue
        cells = [x.strip() for x in line.strip("|").split("|")]
        if len(cells) >= 2:
            rows[cells[0].removesuffix(".md")] = [] if cells[1] == "none" else cells[1].split(",")
    return rows

def build(out):
    blocks = {name: (BLOCKS / (name.lower() + ".md")).read_text(encoding="utf-8").strip()
              for name in MARKERS}
    out.mkdir(parents=True, exist_ok=True)
    for name, uses in matrix_rows().items():
        body = (ROOT / "src" / "prompts" / (name + ".body.md")).read_text(encoding="utf-8").rstrip()
        text = body + "".join("\\n\\n" + blocks[x] for x in uses)
        target = out / "prompts" / (name + ".md")
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(text + "\\n", encoding="utf-8")
    schema = (ROOT / "docs" / "schemas.md").read_text(encoding="utf-8")
    for name, (begin, end) in MARKERS.items():
        block = blocks[name]
        start = schema.index(begin)
        finish = schema.index(end, start) + len(end)
        schema = schema[:start] + block + schema[finish:]
    (out / "docs").mkdir(parents=True, exist_ok=True)
    (out / "docs" / "schemas.md").write_text(schema, encoding="utf-8")

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", type=Path, default=ROOT)
    build(parser.parse_args().out)
