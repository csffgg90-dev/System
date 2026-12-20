#!/usr/bin/env python3
"""Build generated prompts and schema block sections from Markdown sources."""
from pathlib import Path
import argparse

ROOT = Path(__file__).resolve().parents[1]
BLOCK_DIR = ROOT / "src" / "blocks"
MATRIX = ROOT / "docs" / "embedding-matrix.md"
MARKERS = {
    "KERNEL": ("<!-- BEGIN SCHEMA v3 KERNEL -->", "<!-- END SCHEMA v3 KERNEL -->"),
    "KERNEL-LITE": ("<!-- BEGIN SCHEMA v3 KERNEL-LITE -->", "<!-- END SCHEMA v3 KERNEL-LITE -->"),
    "MISTAKES": ("<!-- BEGIN SCHEMA v3 MISTAKES -->", "<!-- END SCHEMA v3 MISTAKES -->"),
    "STUDY": ("<!-- BEGIN SCHEMA v3 STUDY -->", "<!-- END SCHEMA v3 STUDY -->"),
}

def rows():
    result = {}
    for line in MATRIX.read_text(encoding="utf-8").splitlines():
        if not line.startswith("|") or line.startswith("| Prompt") or line.startswith("|---"):
            continue
        cells = [part.strip() for part in line.strip("|").split("|")]
        if len(cells) >= 2:
            result[cells[0].removesuffix(".md")] = [] if cells[1] == "none" else cells[1].split(",")
    return result

def build(out):
    blocks = {name: (BLOCK_DIR / (name.lower() + ".md")).read_text(encoding="utf-8").strip()
              for name in MARKERS}
    for name, uses in rows().items():
        body = (ROOT / "src" / "prompts" / (name + ".body.md")).read_text(encoding="utf-8").rstrip()
        prompt = body + "".join("\n\n" + blocks[item] for item in uses) + "\n"
        dest = out / "prompts" / (name + ".md")
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(prompt, encoding="utf-8")
    schema = (ROOT / "docs" / "schemas.md").read_text(encoding="utf-8")
    for name, (begin, end) in MARKERS.items():
        block = blocks[name]
        i = schema.index(begin)
        j = schema.index(end, i) + len(end)
        schema = schema[:i] + block + schema[j:]
    dest = out / "docs" / "schemas.md"
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(schema, encoding="utf-8")

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", type=Path, default=ROOT)
    build(parser.parse_args().out)
