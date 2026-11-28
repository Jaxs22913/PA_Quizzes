#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Render the Microbiology Exam 3 Master Exams: five cumulative forms of 60 (Lectures 14-19).

The questions come from tools/micro_e3_masters_partition.py (Microbiology Exam 3/master-exams.json); this
only renders them with the class palette (Lectures 14-19 share it). `mis` is pipeline metadata and is stripped. Pattern: tools/render_micro_masters.py.
"""
import io, json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "quiz-template"))
from render import render

D = "Microbiology Exam 3"
OUT = os.path.join(os.path.dirname(HERE), D)
S = json.load(io.open(os.path.join(OUT, "master-exams.json"), encoding="utf-8"))
PAL = dict(navy="#1f4d2b", indigo="#3f8a55", gold="#c2903a", ice="#e8f4ea")
CHIPS = ["Gram-negative bacilli", "Fungi", "Food safety", "Parasites", "DNA viruses", "RNA viruses"]
INTRO = ("Sixty questions drawn from all six lectures of the Exam 3 block, in proportion to class time rather "
         "than at random. <b>Lectures 14, 17 and 18 had three hours on the timetable and give twelve questions to "
         "every form; Lectures 15, 16 and 19 had two hours and give eight.</b> <b>Every form also carries at least "
         "one question on each item Dr. Webster put at &ldquo;know cold&rdquo; in her Exam 3 review</b>: for the "
         "Gram-negative bacilli <i>Pseudomonas</i>, <i>Francisella</i>, pertussis, <i>Legionella</i>, toxigenic "
         "versus invasive diarrhea, lactose and the coliforms, the four <i>Escherichia coli</i> types, O157:H7, "
         "<i>Proteus</i>, typhoid and the carrier, plague, <i>Haemophilus</i> and endotoxin; for the parasites "
         "<i>Entamoeba</i>, <i>Naegleria</i> and <i>Acanthamoeba</i>, <i>Giardia</i>, <i>Trichomonas</i>, "
         "<i>Trypanosoma cruzi</i>, malaria, <i>Toxoplasma</i>, <i>Cryptosporidium</i> and <i>Cyclospora</i>, "
         "what damage worms do, pinworm, <i>Trichinella</i> and why there are so few antiparasitic drugs; for the "
         "DNA viruses animal virus versus phage replication, where the envelope comes from, acute versus persistent "
         "infections, oncogenic and teratogenic viruses, the eight herpesviruses, poxviruses in the cytoplasm, when "
         "varicella zoster is contagious, Kaposi sarcoma and her chart. Dr. Fair&rsquo;s three lectures are weighted "
         "by time alone. <b>No question appears in more than one form</b>, so the five forms give you 300 distinct "
         "questions, none of them from the two Webster Review master exams. Most are the topic quizzes&rsquo; "
         "questions word for word; some come from the same question pools and appear only here. Every question "
         "cites its slide and passed an independent blind review.")

for name in ("A", "B", "C", "D", "E"):
    fn = "micro-exam-3-master-exam-form-%s.html" % name.lower()
    S[name] = [{k: v for k, v in q.items() if k not in ("mis", "ordered")} for q in S[name]]
    for q in S[name]:
        if q.get("img"):
            assert os.path.exists(os.path.join(OUT, q["img"])), q["img"]
    html = render(title="Microbiology Exam 3 Master Exam &mdash; Form %s" % name,
                  h1="Microbiology &mdash; Comprehensive Master Exam",
                  sub="Exam 3 &middot; Lectures 14&ndash;19 &middot; Form %s" % name,
                  pill="60 questions", chips=CHIPS, intro=INTRO,
                  questions=S[name], already_converted=True, **PAL)
    io.open(os.path.join(OUT, fn), "w", encoding="utf-8").write(html)
    print("wrote %-46s %d questions, %d pictures" % (fn, len(S[name]), sum(1 for q in S[name] if q.get("img"))))
