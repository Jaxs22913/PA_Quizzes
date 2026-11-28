#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Render the five Pharmacology I Exam 3 Master Exams (Forms A-E) from Pharmacology I Exam 3/master-exams.json, which
tools/pharm_e3_masters_partition.py writes (it also puts the keys on an exact 15/15/15/15 A-D split per form -- never
render straight from a pool). Run tools/add_stable_qids.py afterwards. Same brown palette as the Exam 2 masters."""
import sys, os, json
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "quiz-template"))
from render import render

D = "Pharmacology I Exam 3"
OUT = os.path.join(os.path.dirname(HERE), D)
S = json.load(open(os.path.join(OUT, "master-exams.json"), encoding="utf-8"))

PAL = dict(navy="#6b3524", indigo="#9c5230", gold="#c9a227", ice="#fbf1e6")
CHIPS = ["Diuretics &amp; heart failure", "Antiarrhythmics", "Pulmonary infections, asthma &amp; COPD",
         "Hematologic drugs", "Oncology drugs"]
INTRO = ("Sixty questions drawn from every lecture in the Exam 3 block (Lectures 9 to 13), so each form is a genuine "
         "cumulative rehearsal. <b>Weighted by the timetable</b>: Lectures 11, 12 and 13 were two hours each and Lectures 9 "
         "and 10 one hour each, so every form carries <b>15 pulmonary, 15 hematologic and 15 oncology</b> questions, and "
         "the two one-hour lectures share the other 15 (8 and 7, alternating between forms). "
         "Questions are reused verbatim from the topic quizzes and clinical vignettes, every one has passed an "
         "independent blind review and audit, and <b>no question appears in more than one form</b>: all five give you "
         "300 distinct questions. <b>Weighted the way the course asked for</b>: indications, drug choice, side effects, "
         "contraindications, monitoring and patient education carry the count, not mechanism. <b>No question turns on a "
         "drug dose</b>. Answer positions are balanced inside every form (fifteen of each letter), and every wrong answer "
         "says what it actually belongs to.")

for name in "ABCDE":
    assert len(S[name]) == 60, "Form %s has %d questions" % (name, len(S[name]))
    fn = "pharm-exam-3-master-exam-form-%s.html" % name.lower()
    html = render(title="Pharmacology I Exam 3 Master Exam &mdash; Form %s" % name,
                  h1="Pharmacology I &mdash; Comprehensive Master Exam",
                  sub="Exam 3 &middot; Lectures 9&ndash;13 &middot; Form %s" % name,
                  pill="60 questions", chips=CHIPS, intro=INTRO,
                  questions=S[name], already_converted=True, **PAL)
    open(os.path.join(OUT, fn), "w", encoding="utf-8").write(html)
    print("wrote %-44s %d questions" % (fn, len(S[name])))
