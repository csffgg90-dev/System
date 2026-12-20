#!/usr/bin/env python3
"""Boring static checks for generated Markdown and date fixtures."""
from pathlib import Path
import datetime as dt
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1]
HEADINGS = ["## ROLE", "## INPUTS", "## STEPS", "## OUTPUT FORMAT", "## REFUSE IF"]

def main():
    with tempfile.TemporaryDirectory() as td:
        subprocess.run([sys.executable, str(ROOT / "tools" / "build.py"), "--out", td], check=True)
        generated = Path(td) / "prompts"
        for p in (ROOT / "prompts").glob("*.md"):
            if not (generated / p.name).exists() or p.read_text(encoding="utf-8") != (generated / p.name).read_text(encoding="utf-8"):
                raise SystemExit(f"prompt diff: {p}")
    for p in (ROOT / "prompts").glob("*.md"):
        text = p.read_text(encoding="utf-8")
        cap = 5500 if p.name == "session-starter.md" else 7500
        if len(text) > cap or any(h not in text for h in HEADINGS):
            raise SystemExit(f"prompt cap/headings: {p}")
        if "STATE DELTA" in text or "Status = due" in text:
            raise SystemExit(f"obsolete schema text: {p}")
    for p in ROOT.rglob("*.md"):
        text = p.read_text(encoding="utf-8")
        for path in __import__("re").findall(r"`((?:docs|prompts|templates|progress|subjects|tests|src|tools)/[^\s`]+)`", text):
            if not (ROOT / path.rstrip(".,;:")).exists():
                raise SystemExit(f"broken path {p}: {path}")
        lines = text.splitlines()
        for i, line in enumerate(lines):
            if line.strip().startswith("|") and (i == 0 or not lines[i-1].strip().startswith("|")):
                if i + 1 >= len(lines) or not __import__("re").match(r"^\|[\s:|-]+\|?$", lines[i+1].strip()):
                    raise SystemExit(f"table separator missing: {p}:{i+1}")
    fixture = ROOT / "tests" / "fixtures" / "dates.tsv"
    for row in fixture.read_text(encoding="utf-8").splitlines()[1:]:
        scenario, date, streak, result, status, next_date = row.split("\t")
        d = dt.date.fromisoformat(date)
        if result == "wrong":
            want = d + dt.timedelta(days=1)
        elif result == "correct" and int(streak) < 4:
            gap = {0: 3, 1: 3, 2: 7, 3: 14}.get(int(streak), 1)
            want = d + dt.timedelta(days=gap)
        else:
            want = None
        actual = "-" if want is None else want.isoformat()
        print(("PASS" if (actual == next_date and (status != "MASTERED" or actual == "-")) else "FAIL") + " " + scenario)
if __name__ == "__main__":
    main()
