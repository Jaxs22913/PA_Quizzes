#!/usr/bin/env python3
"""Render the CMS I Exam 8 (Hematology Block Exam, Lectures 46-51; Lecture 47 is not tested) quizzes.

Palette continues the exam sequence by the same hue rotation the earlier exams used -- Exam 1 teal (182), Exam 2
indigo (226), Exam 3 violet (259), Exam 4 plum (292), Exam 5 rose (325), Exam 6 crimson (358), Exam 7 bronze (31) --
so Exam 8 is olive (64): Exam 7's bronze rotated +33 degrees in hue and re-solved to the same contrast against white
(navy 9.42:1, indigo 4.89:1); the gold slot stays an amber (the flagged-question chip puts dark text on it).
Four-option sets, per the exam standard.

    python3 render_cms_e8.py l46io | l46vig

A later lecture (48-51) adds its two SPEC entries here (see tools/cms_e8_README.md).
"""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(HERE, "quiz-template"))
import render as R

OUT = os.path.join(ROOT, "Clinical Medicine and Surgery I Exam 8")
PAL = dict(navy="#46491c", indigo="#717533", gold="#c9962a", ice="#f8f8ee")

SUB = "Clinical Medicine and Surgery I &middot; Exam 8 &middot; Lecture %d"
SPEC = {
 "l46io": dict(sets="cms_e8l46_sets.json",
   files=["cytopenias-hemochromatosis-quiz.html", "cytopenias-hemochromatosis-quiz-version-2.html"],
   title="Cytopenias and Hemochromatosis Quiz %d — CMS I Exam 8",
   h1="Cytopenias &amp; Hemochromatosis &mdash; Quiz %d",
   sub=SUB % 46,
   chips=["Red cell indices", "Iron deficiency", "Chronic disease", "Sideroblastic and lead", "Macrocytic and B12",
          "Kidney disease", "Aplastic anemia", "Leukopenia", "Hemolysis", "Autoimmune hemolysis", "G6PD deficiency",
          "Thalassemia", "Sickle cell", "Hemochromatosis"]),
 "l46vig": dict(sets="cms_e8l46_vig_sets.json",
   files=["cytopenias-hemochromatosis-vignettes.html", "cytopenias-hemochromatosis-vignettes-version-2.html"],
   title="Cytopenias and Hemochromatosis Vignettes %d — CMS I Exam 8",
   h1="Cytopenias &amp; Hemochromatosis &mdash; Vignettes %d",
   sub=SUB % 46,
   chips=["Read the iron panel", "Small or large cells", "Count the neutrophils", "Drugs to avoid",
          "Hemolysis labs", "Comorbidities", "Across the lifespan"],
   intro="Size the cells first (the mean corpuscular volume), then read the iron panel or the hemolysis labs, then "
         "check the medication list for anything that caused it or must be avoided. Every laboratory value comes "
         "with its normal range; work the absolute neutrophil count from the white count and differential yourself."),
 "l49io": dict(sets="cms_e8l49_sets.json",
   files=["hematologic-malignancies-i-quiz.html", "hematologic-malignancies-i-quiz-version-2.html"],
   title="Hematologic Malignancies I Quiz %d — CMS I Exam 8",
   h1="Hematologic Malignancies I &mdash; Quiz %d",
   sub=SUB % 49,
   chips=["Malignancy families", "Performance status", "Acute lymphoblastic leukemia", "Acute myeloid leukemia",
          "Acute promyelocytic leukemia", "Myelodysplastic syndrome", "Myeloproliferative neoplasms",
          "Chronic myelogenous leukemia"]),
 "l49vig": dict(sets="cms_e8l49_vig_sets.json",
   files=["hematologic-malignancies-i-vignettes.html", "hematologic-malignancies-i-vignettes-version-2.html"],
   title="Hematologic Malignancies I Vignettes %d — CMS I Exam 8",
   h1="Hematologic Malignancies I &mdash; Vignettes %d",
   sub=SUB % 49,
   chips=["Count the blasts", "Grade the fitness", "Stage the CML", "Read the milestone", "Pick the treatment",
          "Comorbidities", "Across the lifespan"],
   intro="Count the blasts first (marrow blast percentage decides acute leukemia against myelodysplasia, and the "
         "phase of chronic myelogenous leukemia), then the cell line and the hallmark finding, then the patient's "
         "fitness and comorbidities before choosing a treatment. Every laboratory value comes with its normal range."),
 "l50io": dict(sets="cms_e8l50_sets.json",
   files=["hematologic-malignancies-ii-quiz.html", "hematologic-malignancies-ii-quiz-version-2.html"],
   title="Hematologic Malignancies II Quiz %d — CMS I Exam 8",
   h1="Hematologic Malignancies II &mdash; Quiz %d",
   sub=SUB % 50,
   chips=["Chronic lymphocytic leukemia", "Rai staging", "Indolent lymphomas", "Aggressive lymphomas",
          "Burkitt lymphoma", "Tumor lysis syndrome", "Hodgkin lymphoma", "Multiple myeloma", "Monoclonal gammopathy and smoldering"]),
 "l50vig": dict(sets="cms_e8l50_vig_sets.json",
   files=["hematologic-malignancies-ii-vignettes.html", "hematologic-malignancies-ii-vignettes-version-2.html"],
   title="Hematologic Malignancies II Vignettes %d — CMS I Exam 8",
   h1="Hematologic Malignancies II &mdash; Vignettes %d",
   sub=SUB % 50,
   chips=["Stage it (Rai, Lugano, R-ISS)", "Count the plasma cells", "Lymph node biopsy", "Prevent tumor lysis",
          "Pick the regimen", "Comorbidities", "Across the lifespan"],
   intro="Find the cell first (mature B lymphocytes in the blood, a lymph node mass, or plasma cells in the marrow), "
         "then stage it from what the stem gives you, then decide between watching and treating. Every laboratory "
         "value comes with its normal range."),
 "l48io": dict(sets="cms_e8l48_sets.json",
   files=["hemostasis-thrombosis-quiz.html", "hemostasis-thrombosis-quiz-version-2.html"],
   title="Disorders of Hemostasis and Thrombosis Quiz %d — CMS I Exam 8",
   h1="Hemostasis &amp; Thrombosis &mdash; Quiz %d",
   sub=SUB % 48,
   chips=["Cascade and clotting tests", "Thrombocytopenia", "Immune thrombocytopenia", "Thrombotic microangiopathy",
          "Heparin-induced thrombocytopenia", "Disseminated intravascular coagulation", "von Willebrand disease", "Platelet function", "Hemophilia",
          "Vitamin K and cirrhosis", "Inherited thrombophilias", "Antiphospholipid syndrome"]),
 "l48vig": dict(sets="cms_e8l48_vig_sets.json",
   files=["hemostasis-thrombosis-vignettes.html", "hemostasis-thrombosis-vignettes-version-2.html"],
   title="Disorders of Hemostasis and Thrombosis Vignettes %d — CMS I Exam 8",
   h1="Hemostasis &amp; Thrombosis &mdash; Vignettes %d",
   sub=SUB % 48,
   chips=["Read PT, PTT and platelets", "Score the 4T's", "Bleeding or clotting", "Drugs to avoid",
          "Comorbidities", "Across the lifespan"],
   intro="Start with the platelet count, the prothrombin time and the partial thromboplastin time: which are abnormal "
         "tells you platelet problem, factor problem or both. Then look at the smear (fragmented red cells or not), "
         "the drug list (heparin, aspirin, warfarin) and whether the patient is bleeding or clotting. Every laboratory "
         "value comes with its normal range."),
 "l51io": dict(sets="cms_e8l51_sets.json",
   files=["transfusion-therapy-quiz.html", "transfusion-therapy-quiz-version-2.html"],
   title="Transfusion Therapy Quiz %d — CMS I Exam 8",
   h1="Transfusion Therapy &mdash; Quiz %d",
   sub=SUB % 51,
   chips=["Blood components", "Packed red cells", "Modified red cells", "Ordering and testing", "Blood types",
          "Platelets", "Fresh frozen plasma", "Cryoprecipitate", "Massive transfusion", "Transfusion reactions"]),
 "l51vig": dict(sets="cms_e8l51_vig_sets.json",
   files=["transfusion-therapy-vignettes.html", "transfusion-therapy-vignettes-version-2.html"],
   title="Transfusion Therapy Vignettes %d — CMS I Exam 8",
   h1="Transfusion Therapy &mdash; Vignettes %d",
   sub=SUB % 51,
   chips=["Transfuse or not", "Pick the product", "Pick the modification", "Name the reaction", "First step",
          "Comorbidities", "Across the lifespan"],
   intro="Decide first whether the numbers call for a transfusion at all, then which product fixes the problem "
         "(oxygen delivery, platelets, factors or fibrinogen), then whether this patient needs a modified unit. For "
         "a reaction, the timing and the clues decide which one it is, and the first step is always the same: stop "
         "the transfusion. Every laboratory value comes with its normal range."),
}[sys.argv[1] if len(sys.argv) > 1 else "l46io"]

S = json.load(open(os.path.join(HERE, SPEC["sets"]), encoding="utf-8"))
os.makedirs(OUT, exist_ok=True)
for n, (key, fname) in enumerate(zip(("set1", "set2"), SPEC["files"]), start=1):
    # the sets keep each distractor's misconception tag as a third option element
    # (WRITER.md; tools/blind_review.py reads it there); the pages carry text + explanation only
    qs = [dict({k: v for k, v in q.items() if k not in ("mis", "ordered", "asc")},
               opts=[o[:2] for o in q["opts"]]) for q in S[key]]
    html = R.render(title=SPEC["title"] % n, h1=SPEC["h1"] % n, sub=SPEC["sub"],
                    pill="%d questions" % len(qs), chips=SPEC["chips"], intro=SPEC.get("intro", ""),
                    questions=qs, already_converted=True, **PAL)
    open(os.path.join(OUT, fname), "w", encoding="utf-8").write(html)
    print("wrote %-52s %d questions" % (fname, len(qs)))
