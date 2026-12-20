#!/usr/bin/env python3
"""Stdlib checks for prompt generation, review dates, matrix, and smoke fixtures."""
from pathlib import Path
import datetime as dt
import re
import subprocess
import sys
import tempfile
ROOT = Path(__file__).resolve().parents[1]
HEADINGS = ("## ROLE", "## INPUTS", "## STEPS", "## OUTPUT FORMAT", "## REFUSE IF")
HEADINGS = ("## ROLE","## INPUTS","## STEPS","## OUTPUT FORMAT","## REFUSE IF")
LABELS = ("Schema version:", "Date:", "AI:", "Subject focus:", "Current chapter:", "Calibration:", "Due review IDs:", "Next IDs:", "Top 3 weaknesses:", "Overconfidence flags last 7 days:", "Open teacher questions:", "Next action:")
count = 0
def ok(value, label):
    global count
    if not value: raise SystemExit("FAIL " + label)
    count += 1
def plus(day, n):
    return dt.date.fromisoformat(day) + dt.timedelta(days=n)
def result(row):
    d, s, l, r = row["today"], int(row["streak_before"]), int(row["lapses_before"]), row["result"]
    if r == "new": return "active", 0, 0, plus(d,1)
    if r == "correct":
        ns=s+1
        return ("MASTERED",ns,l,None) if ns>=4 else ("active",ns,l,plus(d,{1:3,2:7,3:14}[ns]))
    if r in ("wrong","partial"):
        nl=l+1
        return ("LEECH",0,nl,None) if nl>=3 else ("active",0,nl,plus(d,1))
    if r=="teacher_blocked": return "active",0,l,plus(d,1)
    if r=="teacher_leech": return "active",0,0,plus(d,1)
    raise ValueError(r)
def check_oracle():
    pat=re.compile(r"\b(\d{4}-\d{2}-\d{2})\s*\+\s*(\d+)(?:\s+days?)?\s*=\s*(\d{4}-\d{2}-\d{2})\b")
    for p in list(ROOT.rglob("*.md"))+list(ROOT.rglob("*.tsv")):
        for no,line in enumerate(p.read_text(encoding="utf-8").splitlines(),1):
            for m in pat.finditer(line):
                value=plus(m[1],int(m[2])).isoformat()
                ok(value==m[3],f"date {p.relative_to(ROOT)}:{no} {m[0]}")
                print(f"PASS date {p.relative_to(ROOT)}:{no} {m[0]}")
def check_dates():
    p=ROOT/"tests/fixtures/dates.tsv"; lines=p.read_text(encoding="utf-8").splitlines()
    header=lines[0].split("\t")
    expected=["scenario","today","streak_before","lapses_before","result","status_before","next_before","expected_status","expected_streak","expected_lapses","expected_next"]
    ok(header==expected,"date fixture columns"); ok(len(lines)-1>=20,"date fixture count")
    rule=(ROOT/"src/blocks/mistakes.md").read_text(encoding="utf-8")
    ok("A review is always described by Streak BEFORE review" in rule and "Intervals by NEW streak" in rule,"fixture rules source")
    for line in lines[1:]:
        row=dict(zip(header,line.split("\t"))); a=result(row)
        b=(row["expected_status"],int(row["expected_streak"]),int(row["expected_lapses"]),None if row["expected_next"]=="-" else dt.date.fromisoformat(row["expected_next"]))
        ok(a==b,"fixture "+row["scenario"])
        if a[3] is not None:
            ok(a[3].isoformat()==row["expected_next"],"expected date "+row["scenario"])
            if row["result"]=="correct":
                new_streak=int(row["streak_before"])+1
                gap=3 if new_streak==1 else 7 if new_streak==2 else 14
            else: gap=1
            independent=dt.date.fromisoformat(row["today"])+dt.timedelta(days=gap)
            ok(independent.isoformat()==row["expected_next"],"independent interval "+row["scenario"])
def check_generated():
    with tempfile.TemporaryDirectory() as tmp:
        subprocess.run([sys.executable,str(ROOT/"tools/build.py"),"--out",tmp],check=True)
        for p in (ROOT/"prompts").glob("*.md"):
            q=Path(tmp)/"prompts"/p.name; ok(q.exists() and q.read_text(encoding="utf-8")==p.read_text(encoding="utf-8"),"prompt "+p.name)
        q=Path(tmp)/"docs/schemas.md"; ok(q.read_text(encoding="utf-8")== (ROOT/"docs/schemas.md").read_text(encoding="utf-8"),"schemas regeneration")
def check_matrix():
    rows={}
    for line in (ROOT/"docs/embedding-matrix.md").read_text(encoding="utf-8").splitlines():
        if line.startswith("|") and not line.startswith("| Prompt") and not line.startswith("|---"):
            c=[x.strip() for x in line.strip("|").split("|")]
            if len(c)==7: rows[c[0]]=(c[1].split(",") if c[1]!="none" else [],c[2:6])
    prompts={p.name for p in (ROOT/"prompts").glob("*.md")}
    ok(set(rows)==prompts,"matrix prompt set")
    for name,(blocks,flags) in rows.items():
        dates,study,mistakes,state=[x=="y" for x in flags]
        if dates or study: ok(bool({"KERNEL","KERNEL-LITE"}&set(blocks)),"date/study block "+name)
        if study: ok("STUDY" in blocks,"study block "+name)
        if mistakes: ok("MISTAKES" in blocks,"mistake block "+name)
        if state: ok("KERNEL" in blocks,"state block "+name)
        text=(ROOT/"prompts"/name).read_text(encoding="utf-8")
        cap=4100 if name=="session-starter.md" else 7500
        ok(len(text)<=cap and all(h in text for h in HEADINGS),"headings/cap "+name)
        for block in blocks:
            src=(ROOT/"src/blocks"/(block.lower()+".md")).read_text(encoding="utf-8").strip()
            ok(src in text,"embedded "+name+" "+block)
def check_chat():
    folder=ROOT/"tests/fixtures/chat"; paste=[p for p in folder.glob("??-*.txt") if not p.name.endswith(".expect.txt")]; exp=list(folder.glob("??-*.expect.txt"))
    ok(len(paste)==33 and len(exp)==33,"33 fixture pairs")
    for p in paste+exp:
        text=p.read_text(encoding="utf-8")
        if p.name.endswith(".expect.txt"):
            parts=text.split("MUST CONTAIN:\n",1)[1].split("MUST NOT CONTAIN:\n",1)
            required=[x for x in parts[0].splitlines() if x.strip()]
            forbidden=[x for x in parts[1].splitlines() if x.strip()]
            ok(2<=len(required)<=6 and len(forbidden)<=3,"expectation key count "+p.name)
        if not p.name.endswith(".expect.txt"):
            ok("[" not in text,"placeholder "+p.name)
            lines=text.splitlines()
            blocks=[i for i,x in enumerate(lines) if x=="STATE BLOCK"]
            ok(bool(blocks),"state exists "+p.name)
            if blocks:
                ok("Q-003 |" in text and "M-004 |" in text,"complete common rows "+p.name)
                block=lines[blocks[0]+1:blocks[0]+13]
                ok(len(block)==12 and all(x.startswith(y) for x,y in zip(block,LABELS)),"state order "+p.name)
def main():
    check_oracle(); check_dates(); check_generated(); check_matrix(); check_chat()
    print(f"CHECKS: {count} passed, 0 failed")
if __name__=="__main__": main()
