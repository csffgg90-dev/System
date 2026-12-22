#!/usr/bin/env python3
"""Build generated prompts, schemas, bundles, and context sizes (stdlib only)."""
from pathlib import Path
import argparse
import math

ROOT = Path(__file__).resolve().parents[1]
MARKERS = {
    "KERNEL": ("<!-- BEGIN SCHEMA v3 KERNEL -->", "<!-- END SCHEMA v3 KERNEL -->"),
    "MISTAKES": ("<!-- BEGIN SCHEMA v3 MISTAKES -->", "<!-- END SCHEMA v3 MISTAKES -->"),
    "STUDY": ("<!-- BEGIN SCHEMA v3 STUDY -->", "<!-- END SCHEMA v3 STUDY -->"),
}
MODES = {"learn": "learn-lesson", "practice": "practice", "correct": "correct-attempt",
         "review": "spaced-review", "exam": "exam-mode", "calibration": "calibration-test"}
SUBJECTS = ("math", "economics", "management_accounting")

def prompt_rows():
    result = {}
    text = (ROOT / "docs" / "embedding-matrix.md").read_text(encoding="utf-8")
    for line in text.splitlines():
        if not line.startswith("|") or line.startswith("| Prompt") or line.startswith("|---") or line.startswith("| Mode"):
            continue
        cells = [x.strip() for x in line.strip("|").split("|")]
        if len(cells) == 7:
            result[cells[0].removesuffix(".md")] = [] if cells[1] == "none" else cells[1].split(",")
    return result

def footer_rows():
    result = {}
    for line in (ROOT / "docs" / "embedding-matrix.md").read_text(encoding="utf-8").splitlines():
        if not line.startswith("|") or line.startswith("| Mode") or line.startswith("|---"):
            continue
        c = [x.strip() for x in line.strip("|").split("|")]
        if len(c) == 2 and c[0] in MODES:
            result[c[0]] = c[1]
    return result

def replace_marked(text, begin, end, value):
    i = text.index(begin)
    j = text.index(end, i) + len(end)
    return text[:i] + value + text[j:]

def bundle_sizes(bundles):
    lines = ["| Bundle | Characters | Approx tokens (chars/3.5, rounded up) | Note |",
             "|---|---:|---:|---|"]
    for name, content in bundles:
        chars = len(content)
        tokens = math.ceil(chars / 3.5)
        note = "WARN: over 14,000 characters." if chars > 14000 else "KIT DEFAULT estimate."
        lines.append(f"| `{name}` | {chars} | {tokens} | {note} |")
    return "\n".join(lines)

def build(out):
    blocks = {name: (ROOT / "src" / "blocks" / (name.lower() + ".md")).read_text(encoding="utf-8").strip()
              for name in MARKERS}
    matrix = prompt_rows()
    generated = {}
    for name, uses in matrix.items():
        body = (ROOT / "src" / "prompts" / (name + ".body.md")).read_text(encoding="utf-8").rstrip()
        generated[name] = body + "".join("\n\n" + blocks[item] for item in uses) + "\n"
        dest = out / "prompts" / (name + ".md")
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(generated[name], encoding="utf-8")

    schema = (ROOT / "docs" / "schemas.md").read_text(encoding="utf-8")
    for name, (begin, end) in MARKERS.items():
        schema = replace_marked(schema, begin, end, blocks[name])
    dest = out / "docs" / "schemas.md"
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(schema, encoding="utf-8")

    footers = footer_rows()
    bundles = []
    for subject in SUBJECTS:
        core = (ROOT / "subjects" / subject / "core.md").read_text(encoding="utf-8").rstrip()
        for mode, prompt_name in MODES.items():
            name = f"{subject}-{mode}.md"
            content = generated["session-starter"].rstrip() + "\n\n----- MODE PROMPT -----\n\n"
            content += generated[prompt_name].rstrip() + "\n\n----- SUBJECT CORE -----\n\n"
            content += core + f"\n\nThen paste: {footers[mode]}\n"
            bundles.append((name, content))
            dest = out / "bundles" / name
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_text(content, encoding="utf-8")
    budget = (ROOT / "docs" / "context-budget.md").read_text(encoding="utf-8")
    begin = "<!-- BEGIN GENERATED BUNDLE SIZES -->"
    end = "<!-- END GENERATED BUNDLE SIZES -->"
    table = begin + "\n" + bundle_sizes(bundles) + "\n" + end
    budget = replace_marked(budget, begin, end, table)
    dest = out / "docs" / "context-budget.md"
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(budget, encoding="utf-8")

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", type=Path, default=ROOT)
    build(parser.parse_args().out)
