#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Render the Pharmacology I Exam 3 rapid drills (Lecture 9, Diuretics and Heart Failure Drugs; Lecture 10, Antiarrhythmics;
Lecture 11, Pulmonary Infections, Asthma and Chronic Obstructive Pulmonary Disease).

Same format as the Exam 1 and Exam 2 drills (pharmacology_exam_spec, RAPID DRILLS): one fact, four DRUG NAMES underneath,
no vignette, no doses, one drug per choice (a class name is offered only when the stem itself asks for a class, and then
every choice is a class). Banks: tools/pharm_drill_hf.py, tools/pharm_drill_aa.py and tools/pharm_drill_pulm.py (ITEMS). Answer positions rotate
through A-D, never chosen while authoring. A master drill is added once Lectures 12-13 are in.

  python3 tools/render_pharm_e3_drills.py        # Lecture 9 drill
  python3 tools/render_pharm_e3_drills.py aa     # Lecture 10 drill only
  python3 tools/render_pharm_e3_drills.py pu     # Lecture 11 drill only
  python3 tools/render_pharm_e3_drills.py hm     # Lecture 12 drill only (bank tools/pharm_drill_heme.py)
  python3 tools/render_pharm_e3_drills.py on     # Lecture 13 drill only (bank tools/pharm_drill_onc.py)
"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, "quiz-template"))
from render import render
import pharm_drill_hf as hf
import pharm_drill_aa as aa
import pharm_drill_pulm as pu
import importlib

OUT = os.path.join(ROOT, "Pharmacology I Exam 3")
DECK = {"HF": "Diuretics and Heart Failure Drugs.pptx", "MI": "Myocardial Ischemia Drugs.pptx", "HTN": "Antihypertensives.pptx",
        "OPH": "Ophthalmology-2.pptx", "AA": "Antiarrhythmics.pptx",
        "PU": "Pulmonology-2.pptx", "HM": "Hematologic Medications.pptx", "ON": "Oncology Jax Pharmacology.pptx"}
IO = "Topic — Diuretics and heart failure drugs"
CHIPS = ["Loop diuretics", "Thiazides", "Potassium-sparing", "Aldosterone antagonists", "Carbonic anhydrase inhibitors",
         "Heart failure drugs", "Digoxin"]
IO_AA = "Topic — Antiarrhythmic drugs"
CHIPS_AA = ["Class IA", "Class IB", "Class IC", "Class II beta blockers", "Class III potassium channel blockers",
            "Class IV calcium channel blockers", "Adenosine, digoxin, magnesium"]
IO_PU = "Topic — Pulmonary infections, asthma and chronic obstructive pulmonary disease"
CHIPS_PU = ["Pneumonia antibiotics", "Tuberculosis drugs", "Anaphylaxis", "Beta-2 agonists", "Anticholinergics and theophylline",
            "Inhaled corticosteroids and combinations", "Leukotriene, mast cell and biologic agents", "Smoking cessation"]
IO_HM = "Topic — Hematologic drugs"
CHIPS_HM = ["Aspirin and NSAIDs", "Adenosine diphosphate receptor blockers", "Glycoprotein IIb/IIIa blockers", "Heparins",
            "Direct thrombin inhibitors", "Warfarin", "Oral anticoagulants", "Reversal agents", "Anemia drugs"]
IO_ON = "Topic — Oncology drugs"
CHIPS_ON = ["Antimetabolites", "Microtubule drugs", "Topoisomerase inhibitors", "Alkylating agents", "Hormonal therapy",
            "Targeted and biologic agents", "Antidotes"]
INTRO = ("One fact, four drug names. No patient, no story &mdash; just the thing that drug or class is known for, and "
         "<b>no doses</b>. Every wrong choice is another drug from the same family, so it is a real discrimination "
         "rather than a category guess.")


def build(items, io=IO):
    out = []
    for n, it in enumerate(items):
        opts = [[it["ans"], "Correct. " + it["why"]]] + [[w, r] for w, r in it["wrong"]]
        slot = n % 4
        opts.insert(slot, opts.pop(0))
        lect, *slides = it["src"]      # ("PU", 27) or, when the deciding fact spans slides, ("PU", 27, 14)
        cite = ("%s, Slide %d" % (DECK[lect], slides[0]) if len(slides) == 1 else
                "%s, Slides %s" % (DECK[lect], ", ".join(str(s) for s in slides)))
        out.append({"topic": it["ans"], "io": io, "q": it["q"], "opts": opts, "c": slot, "cite": cite})
    return out


def main_aa():
    qs = build(aa.ITEMS, IO_AA)
    html = render(title="Antiarrhythmic Drugs Drill | Pharmacology I Exam 3",
                  h1="Antiarrhythmic Drugs Drill", sub="Pharmacology I &middot; Exam 3 &middot; rapid drill",
                  pill="%d questions" % len(qs), chips=CHIPS_AA, intro=INTRO, questions=qs, already_converted=True,
                  navy="#6b3524", indigo="#9c5230", gold="#c9a227", ice="#fbf1e6")
    open(os.path.join(OUT, "pharm-e3-drill-antiarrhythmics.html"), "w", encoding="utf-8").write(html)
    print("wrote pharm-e3-drill-antiarrhythmics.html  %d questions" % len(qs))


def main_pu():
    qs = build(pu.ITEMS, IO_PU)
    html = render(title="Pulmonary Drugs Drill | Pharmacology I Exam 3",
                  h1="Pulmonary Drugs Drill", sub="Pharmacology I &middot; Exam 3 &middot; rapid drill",
                  pill="%d questions" % len(qs), chips=CHIPS_PU, intro=INTRO, questions=qs, already_converted=True,
                  navy="#6b3524", indigo="#9c5230", gold="#c9a227", ice="#fbf1e6")
    open(os.path.join(OUT, "pharm-e3-drill-pulmonary.html"), "w", encoding="utf-8").write(html)
    print("wrote pharm-e3-drill-pulmonary.html  %d questions" % len(qs))


def _drill(mod, io, chips, title, h1, fn):
    qs = build(importlib.import_module(mod).ITEMS, io)
    html = render(title=title + " | Pharmacology I Exam 3", h1=h1, sub="Pharmacology I &middot; Exam 3 &middot; rapid drill",
                  pill="%d questions" % len(qs), chips=chips, intro=INTRO, questions=qs, already_converted=True,
                  navy="#6b3524", indigo="#9c5230", gold="#c9a227", ice="#fbf1e6")
    open(os.path.join(OUT, fn), "w", encoding="utf-8").write(html)
    print("wrote %s  %d questions" % (fn, len(qs)))


def main_hm():
    _drill("pharm_drill_heme", IO_HM, CHIPS_HM, "Hematologic Drugs Drill", "Hematologic Drugs Drill", "pharm-e3-drill-hematologic.html")


def main_on():
    _drill("pharm_drill_onc", IO_ON, CHIPS_ON, "Oncology Drugs Drill", "Oncology Drugs Drill", "pharm-e3-drill-oncology.html")


def main_master():
    """Every Exam 3 drill question in one paper, interleaved across the five lecture banks (Exam 2 precedent)."""
    banks = [(hf.ITEMS, IO), (aa.ITEMS, IO_AA), (pu.ITEMS, IO_PU),
             (importlib.import_module("pharm_drill_heme").ITEMS, IO_HM), (importlib.import_module("pharm_drill_onc").ITEMS, IO_ON)]
    rows = []
    for i in range(max(len(b) for b, _ in banks)):
        for b, io in banks:
            if i < len(b):
                rows.append((b[i], io))
    qs = []
    for n, (it, io) in enumerate(rows):
        q = build([it], io)[0]
        o = q["opts"]; key = o.pop(q["c"]); slot = n % 4; o.insert(slot, key); q["c"] = slot
        qs.append(q)
    html = render(title="Master Drill | Pharmacology I Exam 3", h1="Master Drill &mdash; every Exam 3 drill question",
                  sub="Pharmacology I &middot; Exam 3 &middot; rapid drill", pill="%d questions" % len(qs),
                  chips=["Lecture 9 Diuretics &amp; heart failure", "Lecture 10 Antiarrhythmics", "Lecture 11 Pulmonary",
                         "Lecture 12 Hematologic", "Lecture 13 Oncology"],
                  intro=("All %d rapid-drill questions in one sitting, interleaved across the five lecture drills. Same "
                         "format throughout &mdash; one fact, four names, no doses. Set a shorter length on this screen if "
                         "you want a sample rather than the whole thing." % len(qs)),
                  questions=qs, already_converted=True, navy="#6b3524", indigo="#9c5230", gold="#c9a227", ice="#fbf1e6")
    open(os.path.join(OUT, "pharm-e3-master-drill.html"), "w", encoding="utf-8").write(html)
    print("wrote pharm-e3-master-drill.html  %d questions" % len(qs))


def main():
    qs = build(hf.ITEMS)
    html = render(title="Diuretics & Heart Failure Drugs Drill | Pharmacology I Exam 3",
                  h1="Diuretics &amp; Heart Failure Drugs Drill", sub="Pharmacology I &middot; Exam 3 &middot; rapid drill",
                  pill="%d questions" % len(qs), chips=CHIPS, intro=INTRO, questions=qs, already_converted=True,
                  navy="#6b3524", indigo="#9c5230", gold="#c9a227", ice="#fbf1e6")
    open(os.path.join(OUT, "pharm-e3-drill-diuretics-heart-failure.html"), "w", encoding="utf-8").write(html)
    print("wrote pharm-e3-drill-diuretics-heart-failure.html  %d questions" % len(qs))


if __name__ == "__main__":
    {"aa": main_aa, "pu": main_pu, "hm": main_hm, "on": main_on, "master": main_master}.get((sys.argv[1:] or [""])[0], main)()
