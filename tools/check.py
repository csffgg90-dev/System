#!/usr/bin/env python3
"""Static prompt, Markdown, path and date-fixture checks; Python standard library only."""
from pathlib import Path
import datetime as dt
import re
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1]
HEADINGS = ("## ROLE", "## INPUTS", "## STEPS", "## OUTPUT FORMAT", "## REFUSE IF")

def fixture_result(date, streak, result):
    day = dt.date.fromisoformat(date)
    if result == "new":
        return "active", day + dt.timedelta(days=1)
    if result == "leech":
        return "LEECH", None
    if result == "wrong":
        return "active", day + dt.timedelta(days=1)
    new_streak = int(streak) + 1
    if new_streak >= 4:
        return "MASTERED", None
    gap = {1: 3, 2: 7, 3: 14}[new_streak]
    return "active", day + dt.timedelta(days=gap)

def main():
    with tempfile.TemporaryDirectory() as temp:
        subprocess.run([sys.executable, str(ROOT / "tools" / "build.py"), "--out", temp], check=True)
        actual = {p.name for p in (ROOT / "prompts").glob("*.md")}
        built_names = {p.name for p in (Path(temp) / "prompts").glob("*.md")}
        if actual != built_names:
            raise SystemExit("generated prompt set differs")
        for prompt in (ROOT / "prompts").glob("*.md"):
            built = Path(temp) / "prompts" / prompt.name
            if not built.exists() or built.read_text(encoding="utf-8") != prompt.read_text(encoding="utf-8"):
                raise SystemExit("generated prompt differs: " + str(prompt))
    for prompt in (ROOT / "prompts").glob("*.md"):
        text = prompt.read_text(encoding="utf-8")
        cap = 4100 if prompt.name == "session-starter.md" else 7500
        if len(text) > cap or any(h not in text for h in HEADINGS):
            raise SystemExit("prompt headings/cap: " + str(prompt))
        if "STATE DELTA" in text or re.search(r"Status\s*[=:|]\s*due\b", text):
            raise SystemExit("obsolete state/status term: " + str(prompt))
    for md in ROOT.rglob("*.md"):
        text = md.read_text(encoding="utf-8")
        for link in re.findall(r"`((?:docs|prompts|templates|progress|subjects|tests|src|tools|.github)/[^\s`]+)`", text):
            if not (ROOT / link.rstrip(".,;:")).exists():
                raise SystemExit("broken path " + str(md) + ": " + link)
        lines = text.splitlines()
        for i, line in enumerate(lines):
            if line.strip().startswith("|") and (i == 0 or not lines[i-1].strip().startswith("|")):
                if i + 1 >= len(lines) or not re.match(r"^\|[\s:|-]+\|?$", lines[i+1].strip()):
                    raise SystemExit("table separator missing: " + str(md))
    fixture = ROOT / "tests" / "fixtures" / "dates.tsv"
    for row in fixture.read_text(encoding="utf-8").splitlines()[1:]:
        scenario, date, streak, result, status, expected = row.split("\t")
        actual_status, actual_day = fixture_result(date, streak, result)
        actual = "-" if actual_day is None else actual_day.isoformat()
        ok = actual_status == status and actual == expected
        print(("PASS " if ok else "FAIL ") + scenario)
        if not ok:
            raise SystemExit(1)

if __name__ == "__main__":
    main()
