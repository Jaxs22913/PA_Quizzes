#!/usr/bin/env python3
"""Render the PDM I Exam 4 Master Exams -- five cumulative 60-question forms over Lectures 17-21.

Reads Principles of Diagnostic Medicine I Exam 4/master-exams.json, written by tools/pdm_e4_masters_partition.py
(which also puts the keys on an exact 15/15/15/15 A-D split per form -- never render straight from a pool).
Run tools/add_stable_qids.py afterwards.

LECTURES ONLY: Jaxon, 2026-11-27, "PDM labs not tested".
"""
import sys, os, json
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "quiz-template"))
from render import render

D = "Principles of Diagnostic Medicine I Exam 4"
OUT = os.path.join(os.path.dirname(HERE), D)
S = json.load(open(os.path.join(OUT, "master-exams.json"), encoding="utf-8"))
_P = json.load(open(os.path.join(HERE, "pdm_e4", "palette.json"), encoding="utf-8"))   # one palette for Exam 4
PAL = {k: _P[k] for k in ("navy", "indigo", "gold", "ice")}
CHIPS = ["Pulmonary imaging", "Pulmonary function testing &amp; oxygenation", "Acid-base &amp; blood gas interpretation",
         "Point-of-care ultrasound", "Transfusion medicine &amp; blood banking"]
INTRO = ("Sixty questions drawn from all five lectures of the Exam 4 block, in exam proportions rather than at random: "
         "<b>each form weights a lecture by its scheduled hours</b> &mdash; 13 questions each from Pulmonary Imaging, "
         "Pulmonary Function Testing and Point-of-Care Ultrasound, 14 from Acid-Base and Blood Gas, and 7 from the "
         "one-hour Transfusion Medicine lecture. Every form reaches every lecture's objectives as evenly as five forms "
         "allow, and about one question in five shows you a film, a scan, a flow-volume loop or an ultrasound image. "
         "<b>No question appears in more than one form</b>, so working through all five gives you 300 distinct "
         "questions. The labs are not tested, so they are not included. "
         "<b>You are not expected to recall reference ranges</b> &mdash; where a value matters, its normal range is "
         "given in the question. Four options, A&ndash;D, and every wrong choice gets its own explanation. "
         "Every question cites its slide. <b>Tap any picture to enlarge it.</b>")

for name in ("A", "B", "C", "D", "E"):
    fn = "pdm-exam-4-master-exam-form-%s.html" % name.lower()
    assert len(S[name]) == 60, "Form %s has %d questions" % (name, len(S[name]))
    html = render(title=f"PDM I Exam 4 Master Exam &mdash; Form {name}",
                  h1="Principles of Diagnostic Medicine I &mdash; Comprehensive Master Exam",
                  sub=f"Exam 4 &middot; Lectures 17&ndash;21 &middot; Form {name}",
                  pill="60 questions", chips=CHIPS, intro=INTRO,
                  questions=S[name], already_converted=True, **PAL)
    open(os.path.join(OUT, fn), "w", encoding="utf-8").write(html)
    print("wrote", fn, "(%d questions, %d with a picture)" % (len(S[name]), sum(1 for q in S[name] if q.get("img"))))
