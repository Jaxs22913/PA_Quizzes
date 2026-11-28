#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Render the five CMS I Exam 8 (Hematology Block Exam) Master Exams -- 60 questions each, cumulative over
Lectures 46, 48, 49, 50 and 51 (Lecture 47 is not tested), weighted by scheduled lecture hours (see
tools/cms_e8_masters_partition.py).

Reads Clinical Medicine and Surgery I Exam 8/master-exams.json, written by tools/cms_e8_masters_partition.py
(which puts the keys on a 15/15/15/15 A-D cycle per form -- never render straight from a pool). Same template,
naming and heading as the Exam 7 masters.
"""
import sys, os, json
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "quiz-template"))
from render import render

D = "Clinical Medicine and Surgery I Exam 8"
OUT = os.path.join(os.path.dirname(HERE), D)
S = json.load(open(os.path.join(OUT, "master-exams.json"), encoding="utf-8"))
# The Exam 8 palette, taken from render_cms_e8.py ([[site_design_tokens]]: never a new accent hex).
PAL = dict(navy="#46491c", indigo="#717533", gold="#c9962a", ice="#f8f8ee")
CHIPS = ["Cytopenias and hemochromatosis", "Hemostasis and thrombosis", "Hematologic malignancies I",
         "Hematologic malignancies II", "Transfusion therapy"]
INTRO = (
  "Sixty questions drawn from the five tested lectures of the hematology block (the smoking-cessation session is "
  "not tested), <b>weighted by scheduled lecture hours</b>: about eighteen to nineteen from hemostasis and "
  "thrombosis (four hours), thirteen to fourteen from cytopenias and hemochromatosis (three hours), and nine to "
  "ten each from the two hematologic malignancy lectures and transfusion therapy (two hours each). <b>Forty-eight "
  "are patient vignettes</b> and twelve are direct recall, with the lead-in spread across scores and "
  "classification, testing, treatment, next step, patient education and what to avoid.<br><br>"
  "The questions come from the reviewed topic quizzes, mixed across all five lectures the way the real exam mixes "
  "them. <b>Four options, A&ndash;D</b>, and every wrong choice gets its own explanation saying why it is "
  "wrong.<br><br>"
  "<b>No question appears in more than one form</b>, so working through all five gives you 300 distinct "
  "questions. Every question cites the slide it came from.")

for name in ("A", "B", "C", "D", "E"):
    fn = "cms-exam-8-master-exam-form-%s.html" % name.lower()
    assert len(S[name]) == 60, "Form %s has %d questions" % (name, len(S[name]))
    qs = [dict(q, opts=[o[:2] for o in q["opts"]]) for q in S[name]]     # misconception tags stay in the JSON
    html = render(title="CMS I Exam 8 Master Exam &mdash; Form %s" % name,
                  h1="Clinical Medicine and Surgery I &mdash; Comprehensive Master Exam",
                  sub="Exam 8 &middot; Hematology block, Lectures 46&ndash;51 &middot; "
                      "Form %s" % name,
                  pill="60 questions", chips=CHIPS, intro=INTRO,
                  questions=qs, already_converted=True,
                  progress_sig_strict=True, **PAL)
    open(os.path.join(OUT, fn), "w", encoding="utf-8").write(html)
    print("wrote", fn, "(%d questions)" % len(S[name]))
