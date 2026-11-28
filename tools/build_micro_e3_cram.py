#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Build the Microbiology Exam 3 cram sheet (Lectures 14-19, the full Exam 3 block).

Condensed ONLY from the Exam 3 study guide (tools/micro_e3/_micro_e3_guide_lN.py), which is itself built from the
decks, in the shape of tools/build_micro_e2_cram.py. Each lecture is a JSON fragment, tools/micro_e3/lN_cram.json
({id, label, color, rows}). Rows marked with a star carry emphasis: for Lecture 14 the slide's own
asterisks plus what the recording stressed (audio pass, 27 October: the "What the Lecturer Flagged" topic).
Add a fragment per later Exam 3 lecture as it lands.

2026-10-30 (Lectures 15 and 16, Dr. Fair, slides phase): CRITERIA fragments (tools/micro_e3/lN_criteria.json) go
FIRST, one table per classification, comparison or cut-off set on the slides, each with a labeled memory aid that
maps one-to-one onto the table's rows (Jaxon's standing rule, memory cram_criteria_tables). They share one TOC chip
(the first carries "toc_label"). Every cell and every memory-aid key was checked against the slides by an
independent reader. Lecture 14's sheet predates the rule and has no criteria tables yet.

2026-11-06 (Lecture 17, Parasites of Medical Importance, Dr. Webster): l17_criteria.json (14 comparison tables) and
l17_cram.json; stars are the slides' own (14, 48, 79, 94) plus what the recording stressed.

2026-11-19 (Lecture 18, DNA Viruses of Medical Importance, Dr. Webster): l18_criteria.json (10 comparison tables:
phage cycles, animal virus versus phage, acute/chronic/latent, oncogenic/teratogenic, the DNA virus groups, the eight
herpesviruses (slide 57, starred), herpesvirus transmission and vaccines and the other viruses from her chart
(slides 4-7), vaccine availability) and l18_cram.json. Chart-versus-slide conflicts sit in note rows, unresolved.
Stars are what the recording stressed (slide 57's "put a star on this little slide" and the rest of the guide's
recording box). Drugs appear only as the slides list them, unstarred.

2026-11-27 (Lecture 19, RNA Viruses of Medical Importance, Dr. Fair, slides phase): l19_criteria.json (21 tables:
the RNA virus families of Table 25.1, influenza A/B/C, drift versus shift, hemagglutinin versus neuraminidase,
bunya- versus arenaviruses, the paramyxoviruses, measles versus rubella, the four rabies phases, HIV two-level
testing, the AIDS case criteria and Table 25.A, the picornavirus genera, IPV versus OPV, arboviral diseases by
region, yellow fever cycles, prion properties (Table 25.5) and the human prion diseases, transmission route,
vaccines, laboratory tests, treatments) and l19_cram.json. Every cell and memory-aid key checked against the slides
by an independent reader. Slide-versus-slide conflicts (California encephalitis: arenavirus on Table 25.1, bunyavirus
on slide 14; slide 52's "RNA-dependent RNA polymerase" for HIV) sit in note rows, unresolved. Stars are what the
recording came back to (inbox flags file micro-l19-rna-viruses-2026-11-20.flags.md; she gave no hard test signpost):
syncytia, the measles, mumps and rubella vaccine, rabies from mammals only, influenza A drift and shift, the T helper
cell target, the CD4 count of 200, the Western blot, polio as a naked fecal-oral virus, hepatitis A, Norwalk
(no immunity), the double-stranded reoviruses and prions as protein only.

    python3 tools/build_micro_e3_cram.py
"""
import io, json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(HERE, "cram-sheet-template"))
from render import render

OUT = os.path.join(ROOT, "Microbiology Exam 3", "micro-exam-3-cram-sheet.html")
CRITERIA = ["l15_criteria.json", "l16_criteria.json", "l17_criteria.json", "l18_criteria.json", "l19_criteria.json"]
FRAGMENTS = ["l14_cram.json", "l15_cram.json", "l16_cram.json", "l17_cram.json", "l18_cram.json", "l19_cram.json"]

topics = []
for frag in CRITERIA + FRAGMENTS:
    topics += json.load(io.open(os.path.join(HERE, "micro_e3", frag), encoding="utf-8"))
ids = [t["id"] for t in topics]
assert len(ids) == len(set(ids)), "duplicate topic id"

html = render(
    title="Cram Sheet — Microbiology Exam 3",
    kicker="Microbiology · Exam 3 · Class of 2028",
    h1="Microbiology Exam 3 Cram Sheet",
    primary="#1f4d2b",   # the sheet's colour before the criteria tables went on top
    sub="Lectures 14–19, the full Exam 3 block — Gram-Negative Bacilli, Fungi of Medical Importance, Food Safety, Parasites of Medical Importance, DNA Viruses of Medical Importance, RNA Viruses of Medical Importance. <b>Tables and memory aids come first</b>: one per classification, comparison or cut-off set on the Lecture 15, 16, 17, 18 and 19 slides. ★ = emphasized in the lecture recording or flagged on a slide. Exam 3 is Wednesday 2 December 2026.",
    topics=topics,
    guide_href="micro-exam-3-study-guide.html",
    footer_note="Condensed from the Microbiology Exam 3 Study Guide (Class of 2028). For the full explanation and figures behind any of these, see the full guide.",
)
io.open(OUT, "w", encoding="utf-8").write(html)
print("wrote %s (%d KB, %d topics, %d rows)" % (os.path.relpath(OUT, ROOT), len(html) // 1024,
      len(topics), sum(len(t["rows"]) for t in topics)))
