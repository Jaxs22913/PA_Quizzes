#!/usr/bin/env python3
"""Put the 2027 look's switch (look/look.js, look/study.css) in the head of every quiz, guide, cram sheet and chart from
Semester 2 on. Semester 1 is frozen and never touched. Safe to run again after adding pages; --check only reports."""
import re, subprocess, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
FROZEN = ("Anatomy", "Physiology", "CAM Nutrition", "Nutrition Class", "Intro to PA", "Pharmacodynamics", "Physical Diagnosis 1", "Remediation")
SKIP = FROZEN + ("tools", ".github", "cloudflare")
LINE = '<script src="../look/look.js" data-css="study"></script>\n'
def main():
    files = subprocess.run(["git", "ls-files", "-z", "-co", "--exclude-standard", "*.html"], cwd=ROOT, capture_output=True, text=True, check=True).stdout.split("\0")
    todo = have = other = 0
    for f in files:
        if "/" not in f or f.startswith(SKIP): continue
        p = ROOT / f; h = p.read_bytes().decode("utf-8")
        if "look/look.js" in h: have += 1; continue
        if "theme.css" not in h.split("</head>")[0] or not re.search(r'<body[^>]*data-dark-kind="(quiz|guide|cram|ref|chart)"|class="hero"', h): other += 1; print("not a study page:", f); continue
        todo += 1
        if "--check" in sys.argv: print("missing:", f); continue
        at = "<!--DARK-TOKENS:BEGIN" if "<!--DARK-TOKENS:BEGIN" in h else "</head>"   # tools/dark_tokens.py wants its block last
        p.write_bytes(h.replace(at, LINE + at, 1).encode("utf-8"))
    print(f"{have} already had it, {todo} {'missing' if '--check' in sys.argv else 'added'}, {other} other pages left alone")
    return 1 if todo and "--check" in sys.argv else 0
sys.exit(main())
