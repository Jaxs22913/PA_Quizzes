#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Render 'Pharmacology I Exam 3: Most Likely 40 (Version 3: Drug Names)' from tools/pharm_e3_most_likely_40_v3_sets.json, which
tools/build_pharm_e3_most_likely_40_v3.py writes (selection, evidence, review gate and positions live there; never hand-edit the page).
Same brown Exam 3 palette and quiz engine as the Exam 3 masters and the Exam 2 Most Likely pages."""
import sys, os, json
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "quiz-template"))
from render import render

OUT = os.path.join(os.path.dirname(HERE), "Pharmacology I Exam 3")
REP = json.load(open(os.path.join(HERE, "pharm_e3_most_likely_40_v3_report.json"), encoding="utf-8"))
assert REP["mode"].startswith("FINAL") or "--draft" in sys.argv, "refusing to render a DRAFT selection (unreviewed items)"
S = json.load(open(os.path.join(HERE, "pharm_e3_most_likely_40_v3_sets.json"), encoding="utf-8"))["set1"]
assert len(S) == 40, len(S)
# Re-check the review gate NOW (records change while repairs land): a pick whose blind + audit went stale since the
# build is refused, so re-run the builder (it swaps in the next ranked item) instead of shipping it.
sys.path.insert(0, HERE)
import blind_review as BR                    # noqa: E402
import build_pharm_e3_most_likely_40 as V1   # noqa: E402
_rec = BR.load_records()
_stale = [(V1.review_state(_rec, q)[0], q["q"][:70]) for q in S]
_stale = [x for x in _stale if x[0] != "clean"]
if _stale and "--draft" not in sys.argv:
    for st, stem in _stale:
        print("   not clean now (%s): %s" % (st, stem))
    sys.exit("refusing to render: %d pick(s) no longer clean; re-run the builder first" % len(_stale))
PAL = dict(navy="#6b3524", indigo="#9c5230", gold="#c9a227", ice="#fbf1e6")
CHIPS = ["Diuretics &amp; heart failure", "Antiarrhythmics", "Pulmonary infections, asthma &amp; COPD",
         "Hematologic drugs", "Oncology drugs"]
INTRO = ("Forty questions, <b>eight per lecture</b>, on the same most-stressed facts as Versions 1 and 2, but every answer "
         "choice is a <b>specific drug name</b>, so you drill the drugs inside the classes. Concepts from the first two "
         "versions repeat on purpose. It is an <b>evidence-ranked bet</b>; no one can know what will be asked. "
         "Questions are reused verbatim from the topic quizzes, vignettes and drills, every one has passed an independent blind review and audit, they follow the order of the lectures (9 to 13) and <b>none turns on a dose</b>.")

fn = "pharm-e3-most-likely-40-version-3.html"
html = render(title="Pharmacology I Exam 3: Most Likely 40 (Version 3: Drug Names)",
              h1="Pharmacology I Exam 3: Most Likely 40 (Version 3: Drug Names)",
              sub="Pharmacology I &middot; Exam 3 &middot; Lectures 9&ndash;13 &middot; eight per lecture",
              pill="%d questions" % len(S), chips=CHIPS, intro=INTRO,
              questions=[dict(q, opts=[list(o[:2]) for o in q["opts"]]) for q in S], already_converted=True, **PAL)
open(os.path.join(OUT, fn), "w", encoding="utf-8").write(html)
print("wrote %-44s %d questions" % (fn, len(S)))
