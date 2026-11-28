# -*- coding: utf-8 -*-
"""Lecture 48 scope -- Disorders of Hemostasis and Thrombosis, CMS I Exam 8 (Hematology Block Exam, Monday
2026-11-30 10 AM, Lectures 46-51; Lecture 47, the AHEC smoking-cessation session, is not tested).

Read by cms_e8_partition.py (guards) and imported by every Lecture 48 pool.
Not a question bank: check_pool_cites does not glob it.

LECTURER, settled honestly from what each source shows:
  - calendar-data.js: "CMS I - LECTURE #48 - Disorders of Hemostasis and Thrombosis - Mr. Feliciano GUEST LECTURER",
    Monday 2026-11-16, 1-5 PM (4 scheduled hours);
  - the deck's title slide (s1): "Lecture reviewed by, Luis Feliciano, MS, MPAS, PA-C, Retired, CMS I, Fall 2024";
  - the deck FILE name: "CMS I - Disorders of Hemostasis & Thrombosis - Shah Fall 2024sv (1).pptx".
  So the slides were built for the course (the file carries Shah's name), reviewed by Luis Feliciano, and Feliciano
  taught the session (calendar). The guide names all three facts and attributes nothing said aloud to anyone.

RECORDING: NONE. Jaxon, 2026-11-27: "L48 no recording". Everything is keyed from the visible slides alone; there are
no "stressed aloud" blocks, no TOPIC_MINUTES (the partition's flat lump cap spreads the 17 topics instead), and no
REQUIRED item beyond the score-from-the-vignette rule of the class spec (the 4T's table, s41).

Deck: 110 slides; every slide viewed at 1920 px (Keynote PDF render). s41 (4T's table) is a picture, read from the
render. The syllabus (p. 21-22) objective list matches deck s2-s3 except that the syllabus also names
"Thrombocytosis", which no slide teaches: nothing keyed.

SLIDE CONFLICTS AND LOOSE SLIDES (slides win; where two slides disagree, no stem turns on the difference):
  s40 vs s41  HIT onset: s40 "Typically begins during days 5-14"; s41 (4T's, 2 points) "Clear onset between days 5 and
              10". 4T's items use the table; no stem places onset on day 11-14 and asks "typical".
  s40 vs s41  prior exposure: s40 "Occurs before day 5 in patients exposed to heparin in the last 100 days"; s41 scores
              "<1 day if prev heparin exposure in last 30 days" 2 points and "in last 30-100 days" 1 point. Keyed as
              each slide reads (fall before day 5 with recent exposure = s40; the points = s41).
  s41         the 1-point timing cell reads "Consistent with immunisation but not clear (e.g. missing counts)", a typo
              for "consistent with days 5-10 fall". No stem uses that cell; 1-point timing items use "onset after day 10".
  s45         Medcomic cartoon ("onset 5-10 days"): EXCLUDED (copyrighted cartoon, nothing it adds).
  s13 vs L51  normal platelets "150,000 - 450,000" here; Lecture 51 s22 "150,000 to 400,000": the upper limit of
              normal is never keyed.
  s59         "binds to glycoprotein Ib on the platelet membrane as well as Factor IX" while the same slide says vWF
              "is also required to maintain normal Factor VIII levels": the Factor IX binding phrase is never keyed.
  s63         "release stored vWD" means von Willebrand factor (typo); keyed as factor.
  s70         Hemophilia C "autosomal dominant or autosomal recessive": keyed only as "autosomal, affects both sexes";
              no stem asks dominant versus recessive for C.
  s11 vs s98  antithrombin targets: s11 "excess active factor X and to a lesser degree factors VII, IX, XI and XII";
              s98 "thrombin and Factors Xa, IXa, and XIa". Keyed: antithrombin inhibits thrombin and factor Xa; the
              minor-factor lists are not keyed.
  s83 vs L51  vitamin K deficiency: "FFP is treatment of choice for severe hemorrhage" (s83). Lecture 51 s26 lists
              warfarin reversal under FFP's "prior indications". Keyed as s83 for vitamin K deficiency only.
  s85         cirrhosis "Platelets end up being < 50,000": keyed only as "thrombocytopenia is the most common
              hematologic abnormality, mainly from portal hypertension with congestive splenomegaly".
  s23         the ITP algorithm picture carries doses: names of agents only (prednisone or dexamethasone, IVIG, anti-D,
              rituximab, thrombopoietin receptor agonists, fostamatinib, splenectomy), never a dose or schedule.
  s26 / s34   "ADAMST13" (s34) is ADAMTS13; s11 "Thombomodulin", s29 "Mircoangiopathic", s65 "Bernard-soulier",
              s60 "woman" (women), s44 "HITT": slide typos, questions use correct spelling.
  s43         "Do not transfuse platelets (why?)": keyed as do not transfuse platelets in HIT (platelet transfusion may
              worsen thrombosis -- Lecture 51 s23 gives that reason for HIT and TTP; questions cite s43 for the rule).

Deliberately NOT keyed: any dose (s23 algorithm), the s6 clot-formation seconds, TTP relapse percentages beyond
"relapse is common", the s70 birth incidences as exact figures, the s102 prevalence range, thrombocytosis.
"""

DECK = "CMS I - Disorders of Hemostasis & Thrombosis - Shah Fall 2024sv (1).pptx"
C = lambda n: "%s, Slide %d" % (DECK, n)
CS = lambda *ns: "%s, Slides %s" % (DECK, ", ".join(str(n) for n in ns))

# Syllabus objectives (CMS syllabus p. 21-22, "Disorders of Hemostasis and Thrombosis"), verbatim as printed.
IO_A = ("Compare and contrast the etiologies, epidemiology, risk factors, clinical manifestations, differential "
        "diagnosis, diagnostic testing (including ordering and interpretation), management (acute and chronic, "
        "including applicable rehabilitative and palliative care), appropriate referrals, patient education, and "
        "prognosis of the following hemostasis and thrombosis: 1. Thrombocytopenia a. Decreased platelet production "
        "i. Bone marrow failure 2. Increased platelet destruction a. Immune thrombocytopenia (ITP) b. Thrombotic "
        "microangiopathy i. Thrombotic thrombocytopenic purpura (TTP) ii. Hemolytic uremic syndrome (HUS) "
        "3. Heparin-induced thrombocytopenia (HIT) 4. Disseminated intravascular coagulation (DIC) 5. Increased "
        "platelet sequestration a. Hypersplenism, such as cirrhosis, myeloproliferative disorders, lymphoma "
        "6. Thrombocytosis 7. Coagulation disorders a. Inherited i. Hemophilia A, B, and C ii. von Willebrand disease "
        "8. Acquired a. Vitamin K deficiency b. Coagulopathy of liver disease c. Medication-induced 9. Thrombophilia "
        "a. Hereditary i. Factor V Leiden ii. Prothrombin G20210A iii. Protein C deficiency iv. Protein S deficiency "
        "v. Antithrombin deficiency 10. Acquired a. Antiphospholipid syndrome b. Related to other medical "
        "considerations, including pregnancy, malignancy, HIV, COVID-19, trauma")
IO_POP = ("Identify medical care strategies for disorders of hemostasis and thrombosis in the lecture topic list for "
          "the following populations. 1. child 2. adolescent 3. adult 4. elderly")
IOS = [IO_A, IO_POP]

# Topic names the pools use (quiz chips) and their slide ranges.
T_PHYS = "Hemostasis, the cascade and the clotting tests"
T_TCP = "Thrombocytopenia: causes, bleeding thresholds and management"
T_ITP = "Immune thrombocytopenia"
T_TTP = "Thrombotic microangiopathy and thrombotic thrombocytopenic purpura"
T_HUS = "Hemolytic uremic syndrome"
T_HIT = "Heparin-induced thrombocytopenia"
T_DIC = "Disseminated intravascular coagulation"
T_VWD = "von Willebrand disease"
T_QPD = "Qualitative platelet disorders"
T_HEMO = "Hemophilia"
T_VITK = "Vitamin K deficiency and cirrhosis"
T_FVL = "Factor V Leiden"
T_PCS = "Protein C and protein S deficiency"
T_AT = "Antithrombin deficiency"
T_PTG = "Prothrombin G20210A"
T_APS = "Antiphospholipid syndrome"

TOPIC_SLIDES = {
    T_PHYS: (5, 12),
    T_TCP: (13, 19),
    T_ITP: (21, 23),
    T_TTP: (25, 35),     # s25 MAHA overview, s26-27 TTP, s30-33 labs and smears, s34-35 TTP care
    T_HUS: (28, 36),     # s28-29 HUS, s36 HUS management (s30 labs shared)
    T_HIT: (38, 44),
    T_DIC: (47, 57),
    T_VWD: (59, 63),
    T_QPD: (65, 68),
    T_HEMO: (70, 78),
    T_VITK: (80, 85),    # s80-83 vitamin K, s85 cirrhosis
    T_FVL: (87, 91),
    T_PCS: (93, 96),
    T_AT: (98, 99),
    T_PTG: (101, 104),
    T_APS: (106, 109),
}

# Title, objective and divider slides, the copyrighted HIT cartoon, the references.
EXCLUDED_SLIDES = {1, 2, 3, 4, 20, 24, 37, 45, 46, 58, 64, 69, 79, 84, 86, 92, 97, 100, 105, 110}

SCOPE_BANNED = [
    r"thrombocytosis",                                   # syllabus only; no slide
    r"\b450,000\b|\b400,000\b",                           # upper limit of normal differs across lectures
    r"glycoprotein Ib.{0,60}factor IX|factor IX.{0,60}glycoprotein Ib",   # s59 phrase
    r"autosomal (?:dominant|recessive).{0,40}hemophilia C|hemophilia C.{0,60}autosomal (?:dominant|recessive)",
    r"\bimmunis|\bimmuniz\w* but not clear",               # s41 typo cell
    r"Medcomic|Osmosis|Jorge Muniz",
]

# Named findings in vignette stems carry their description in parentheses, taken from the deck.
NAMED = {
    "schistocyte": "fragment",       # s30/s32: fragmented red blood cells (helmet cells, triangular RBCs)
    "hemarthros": "joint",           # s71/s73: bleeding into the joint
    "purpura fulminans": "",         # s93 described as a severe neonatal DIC with ecchymoses: free
    "petechia": "",
}
NAMED = {k: v for k, v in NAMED.items() if v}

# No recording: no TOPIC_MINUTES (see docstring).

# (label, stem regex, key regex, minimum per form). The pool must hold at least twice the minimum of each.
REQUIRED_IO = []
REQUIRED_VIG = [
    # s41: 4T's score or pre-test probability read from the vignette
    ("4T's score from the vignette", r"4T|four T", r"\b[0-8]\b|high|intermediate|low", 1),
]

# Review holds (stem prefixes): flagged again by the audit after their one repair. The partition skips them.
HELD = [
]
