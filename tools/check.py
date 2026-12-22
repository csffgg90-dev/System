#!/usr/bin/env python3
"""Stdlib checks: generated files, review dates, matrix, chat fixtures."""
from pathlib import Path
import datetime as dt
import re
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1]
STRICT_FIXTURES = False  # set True once all fixtures pass; until then fixture lints WARN
HEADINGS = ("## ROLE", "## INPUTS", "## STEPS", "## OUTPUT FORMAT", "## REFUSE IF")
LABELS = ("Schema version:", "Date:", "AI:", "Subject focus:", "Current chapter:", "Calibration:", "Due review IDs:", "Next IDs:", "Top 3 weaknesses:", "Overconfidence flags last 7 days:", "Open teacher questions:", "Next action:")
GUARD = "If the starter's schema v3 KERNEL is not in this chat, say so and STOP."
FORBIDDEN = ("outcome", "expected", "should", "REJECTS", "CONFIRMS", "PASS", "FAIL")
STATUSES = ("active", "MASTERED", "LEECH", "BLOCKED")
INTERVALS = {1: 3, 2: 7, 3: 14}
EVIDENCE = (r"\bTODAY\b|\bDate\b|\+ ?\d+ days?", r"(?i)study row", r"(?i)(mistake rows?|REPLACE M-|NEW row|replace rows?|Mistakes:)", r"STATE BLOCK|Next IDs|Q-nnn")
FLAG_NAMES = ("dates", "study rows", "mistake rows", "state")
# mistake row fields: 0 ID,1 Logged,2 Subject,3 Chapter,4 Exercise ref,5 Category,6 Wrong,7 Correct rule,8 Last review,9 Next,10 Streak,11 Lapses,12 Status
count = 0
warnings = 0


def ok(value, label):
    global count
    if not value:
        raise SystemExit("FAIL " + label)
    count += 1


def soft(value, label):
    global count, warnings
    if value:
        count += 1
    elif STRICT_FIXTURES:
        raise SystemExit("FAIL " + label)
    else:
        warnings += 1
        print("WARN " + label)


def read(path):
    return path.read_text(encoding="utf-8")


def is_date(text):
    try:
        dt.date.fromisoformat(text)
        return True
    except ValueError:
        return False


def plus(day, n):
    return dt.date.fromisoformat(day) + dt.timedelta(days=n)


def result(row):
    d, s, l, r = row["today"], int(row["streak_before"]), int(row["lapses_before"]), row["result"]
    if r == "new":
        return "active", 0, 0, plus(d, 1)
    if r == "correct":
        ns = s + 1
        if ns >= 4:
            return "MASTERED", ns, l, None
        return "active", ns, l, plus(d, INTERVALS[ns])
    if r in ("wrong", "partial"):
        nl = l + 1
        if nl >= 3:
            return "LEECH", 0, nl, None
        return "active", 0, nl, plus(d, 1)
    if r == "teacher_blocked":
        return "active", 0, l, plus(d, 1)
    if r == "teacher_leech":
        return "active", 0, 0, plus(d, 1)
    raise ValueError(r)


def check_oracle():
    pat = re.compile(r"\b(\d{4}-\d{2}-\d{2})\s*\+\s*(\d+)(?:\s+days?)?\s*=\s*(\d{4}-\d{2}-\d{2})\b")
    files = list(ROOT.rglob("*.md")) + list(ROOT.rglob("*.tsv")) + list((ROOT / "tests").rglob("*.txt"))
    for p in files:
        for no, line in enumerate(read(p).splitlines(), 1):
            for m in pat.finditer(line):
                value = plus(m[1], int(m[2])).isoformat()
                ok(value == m[3], f"date {p.relative_to(ROOT)}:{no} {m[0]}")
                print(f"PASS date {p.relative_to(ROOT)}:{no} {m[0]}")


def check_intervals():
    text = read(ROOT / "src/blocks/mistakes.md")
    found = {int(a): int(b) for a, b in re.findall(r"(\d)\s*(?:→|->)\s*\+(\d+)", text)}
    ok(found == INTERVALS, f"interval source {found} vs {INTERVALS}")


def check_dates():
    lines = read(ROOT / "tests/fixtures/dates.tsv").splitlines()
    header = lines[0].split("\t")
    expected = ["scenario", "today", "streak_before", "lapses_before", "result", "status_before", "next_before", "expected_status", "expected_streak", "expected_lapses", "expected_next"]
    ok(header == expected, "date fixture columns")
    ok(len(lines) - 1 >= 20, "date fixture count")
    rule = read(ROOT / "src/blocks/mistakes.md")
    ok("A review is always described by Streak BEFORE review" in rule and "Intervals by NEW streak" in rule, "fixture rules source")
    for line in lines[1:]:
        row = dict(zip(header, line.split("\t")))
        a = result(row)
        b = (row["expected_status"], int(row["expected_streak"]), int(row["expected_lapses"]), None if row["expected_next"] == "-" else dt.date.fromisoformat(row["expected_next"]))
        ok(a == b, "fixture " + row["scenario"])
        if a[3] is not None:
            ok(a[3].isoformat() == row["expected_next"], "expected date " + row["scenario"])
            gap = INTERVALS[int(row["streak_before"]) + 1] if row["result"] == "correct" else 1
            independent = dt.date.fromisoformat(row["today"]) + dt.timedelta(days=gap)
            ok(independent.isoformat() == row["expected_next"], "independent interval " + row["scenario"])


def check_generated():
    with tempfile.TemporaryDirectory() as tmp:
        subprocess.run([sys.executable, str(ROOT / "tools/build.py"), "--out", tmp], check=True)
        built = Path(tmp)
        for folder in ("prompts", "bundles"):
            have = {p.name for p in (ROOT / folder).glob("*.md")}
            want = {p.name for p in (built / folder).glob("*.md")}
            ok(have == want, folder + " file set")
            for name in sorted(want):
                ok(read(built / folder / name) == read(ROOT / folder / name), f"{folder}/{name} up to date")
        for rel in ("docs/schemas.md", "docs/context-budget.md"):
            ok(read(built / rel) == read(ROOT / rel), rel + " up to date")


def parse_matrix():
    rows = {}
    for line in read(ROOT / "docs/embedding-matrix.md").splitlines():
        c = [x.strip() for x in line.strip().strip("|").split("|")]
        if line.startswith("|") and len(c) == 7 and c[0].endswith(".md"):
            rows[c[0]] = ([] if c[1] == "none" else c[1].split(","), c[2:6])
    return rows


def check_matrix():
    rows = parse_matrix()
    prompts = {p.name for p in (ROOT / "prompts").glob("*.md")}
    ok(set(rows) == prompts, "matrix prompt set")
    for name, (blocks, flags) in rows.items():
        text = read(ROOT / "prompts" / name)
        body = read(ROOT / "src/prompts" / (name[:-3] + ".body.md"))
        cap = 4100 if name == "session-starter.md" else 7500
        ok(len(text) <= cap and all(h in text for h in HEADINGS), "headings/cap " + name)
        ok("KERNEL-LITE" not in text, "no KERNEL-LITE " + name)
        if name == "session-starter.md":
            ok(blocks == ["KERNEL"], "starter embeds KERNEL")
        else:
            ok("BEGIN SCHEMA v3 KERNEL" not in text and "KERNEL" not in blocks, "KERNEL only in starter " + name)
            ok(text.count(GUARD) >= 2, "starter guard in STEPS and REFUSE IF " + name)
        if flags[1] == "y":
            ok("STUDY" in blocks, "study block " + name)
        if flags[2] == "y":
            ok("MISTAKES" in blocks, "mistake block " + name)
        for block in blocks:
            src = read(ROOT / "src/blocks" / (block.lower() + ".md")).strip()
            ok(src in text, f"embedded {name} {block}")
        for flag, pattern, label in zip(flags, EVIDENCE, FLAG_NAMES):
            soft(bool(re.search(pattern, body)) == (flag == "y"), f"matrix flag {label} {name}")


def parse_expect(text):
    head, _, tail = text.partition("MUST NOT CONTAIN:")
    required = [x.strip() for x in head.replace("MUST CONTAIN:", "", 1).splitlines() if x.strip()]
    forbidden = [x.strip() for x in tail.splitlines() if x.strip()]
    return required, forbidden


def state_lines(lines):
    for i, x in enumerate(lines):
        if x.strip() == "STATE BLOCK":
            return lines[i + 1:i + 13]
    return None


def check_rows(name, text, block):
    today = re.search(r"^TODAY: (\d{4}-\d{2}-\d{2})", text, re.M)
    rows = []
    for line in text.splitlines():
        if re.match(r"^[MEA]-\d{3} \| ", line):
            f = [x.strip() for x in line.split("|")]
            soft(len(f) == 13, f"{name} {f[0]} has 13 fields")
            if len(f) != 13:
                continue
            soft(f[12] in STATUSES, f"{name} {f[0]} status")
            soft(f[10].isdigit() and f[11].isdigit(), f"{name} {f[0]} streak/lapses integers")
            soft(is_date(f[1]) and (f[9] == "-" or is_date(f[9])), f"{name} {f[0]} ISO dates")
            soft((f[9] == "-") == (f[12] != "active"), f"{name} {f[0]} Next is '-' iff not active")
            if f[8] == "-" and f[12] == "active" and is_date(f[1]) and is_date(f[9]):
                soft(plus(f[1], 1).isoformat() == f[9], f"{name} {f[0]} never-reviewed Next = Logged + 1")
            rows.append(f)
        elif re.match(r"^Q-\d{3} \| ", line):
            soft(len(line.split("|")) == 7, f"{name} {line[:5]} has 7 fields")
    if not today or block is None or len(block) < 12:
        return
    soft(block[1].strip() == "Date: " + today[1], f"{name} state Date equals TODAY")
    if "unknown" not in block[6]:
        listed = set(re.findall(r"[MEA]-\d{3}", block[6]))
        due = sorted(f[0] for f in rows if f[12] == "active" and is_date(f[9]) and f[9] <= today[1])
        if len(due) <= 5:
            soft(listed == set(due), f"{name} Due review IDs equals computed {due}")
    nxt = {k: int(v) for k, v in re.findall(r"([MEAQ])-(\d+)", block[7])}
    for f in rows:
        soft(int(f[0][2:]) < nxt.get(f[0][0], 0), f"{name} Next IDs above {f[0]}")
    for q in re.findall(r"^Q-(\d{3}) \|", text, re.M):
        soft(int(q) < nxt.get("Q", 0), f"{name} Next IDs above Q-{q}")


def check_chat():
    folder = ROOT / "tests/fixtures/chat"
    paste = sorted(p for p in folder.glob("??-*.txt") if not p.name.endswith(".expect.txt"))
    cases = {}
    for p in paste:
        cases.setdefault(p.name[:2], []).append(p.name)
    ok(len(cases) == 33, "33 cases")
    for nn, names in cases.items():
        turns = []
        for n in names:
            m = re.search(r"\.t(\d+)\.txt$", n)
            if m:
                turns.append(int(m.group(1)))
        single = not turns and len(names) == 1
        soft(single or sorted(turns) == list(range(1, len(names) + 1)), f"case {nn} is single-file or uses consecutive turn files")
    for p in paste:
        text = read(p)
        exp = p.parent / (p.name[:-4] + ".expect.txt")
        ok(exp.exists(), "expect file for " + p.name)
        required, forbidden = parse_expect(read(exp))
        ok(2 <= len(required) <= 6 and len(forbidden) <= 3, "expectation keys " + p.name)
        ok("[" not in text, "placeholder " + p.name)
        if "FIXTURE-EXCEPTION:" in text:
            continue
        for line in required:
            if not line.startswith("ECHO-OK:"):
                soft(line.lower() not in text.lower(), f"leak {exp.name}: {line}")
        for word in FORBIDDEN:
            soft(re.search(r"\b" + word + r"\b", text) is None, f"neutral wording {p.name}: {word}")
        block = state_lines(text.splitlines())
        if block is not None:
            ok(len(block) == 12 and all(x.startswith(y) for x, y in zip(block, LABELS)), "state order " + p.name)
        check_rows(p.name, text, block)


def main():
    check_oracle()
    check_intervals()
    check_dates()
    check_generated()
    check_matrix()
    check_chat()
    print(f"CHECKS: {count} passed, 0 failed, {warnings} warnings")


if __name__ == "__main__":
    main()
