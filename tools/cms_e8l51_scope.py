# -*- coding: utf-8 -*-
"""Lecture 51 scope -- Transfusion Therapy (Ward), CMS I Exam 8 (Hematology Block Exam, Monday 2026-11-30 10 AM,
Lectures 46-51; Lecture 47 is not tested).

Read by cms_e8_partition.py (guards) and imported by every Lecture 51 pool.
Not a question bank: check_pool_cites does not glob it.

LECTURER: Dr. Matt Ward, DMSc, MBA, PA-C, guest lecturer (title slide); calendar-data.js lists Lecture 51 Thursday
2026-11-19, 10 AM-12 PM (2 hours). Same lecturer as Lecture 46 ("on my tests you only get tested on things on the
slide").

TWO DECKS, compared slide by slide (both rendered at 1920 px and every slide viewed):
  - "Transfusion_Therapy.pptx" (51 slides, arrived 11-18);
  - "Transfusion_Therapy_110_Minutes_With_Speaker_Notes.pptx" (52 slides, ~3 GB: a narration video on every slide
    except 2, 3, 6 and 19). This is the lecture as delivered and the deck CITED here.
  Slides 1-49 are the same slides in both decks, same numbers. Differences:
    s12  plain "antibodies from WBCs assoc. with previous transfusions"; narrated "antibodies against donor
         leukocytes" (same fact, keyed with the narrated words);
    s43  plain "If non-hemolytic and symptoms resolve: Restart transfusion"; narrated "Restart only after evaluation, as
         permitted by transfusion-service protocol". Keyed ONLY as the narrated slide reads; "restart" is never keyed
         as a bare instruction (Lecture 51 s46 still allows restarting a mild allergic reaction that resolves);
    s44  narrated adds "Re-exposure triggers an anamnestic (memory) antibody response that destroys transfused RBCs";
    s45  plain lists "Stop transfusion / Fever"; narrated adds "Exclude hemolysis and bacterial contamination before
         diagnosing a febrile nonhemolytic reaction" and "Prestorage leukoreduction reduces the risk";
    s48  same table; the narrated footer splits the two sentences;
    s50  "Septic Transfusion Reaction" exists ONLY in the narrated deck (plain s50 = narrated s51 risk/prognosis table,
         plain s51 = narrated s52 "Questions?").
RECORDING: the narration audio extracted in slide order, recordings/cms-l51-transfusion-therapy-ward-narrated.wav
(109.4 min), with its slide index (slide -> start -> length). It is EMPHASIS evidence only; narration that reads the
speaker notes adds no content. Minutes per topic below come from the slide index. Flags file:
recordings/cms-l51-transfusion-therapy-ward-narrated.flags.md.

SLIDE CONFLICTS AND LOOSE SLIDES (slides win; no stem turns on a difference):
  s22 vs L48  platelet "Norm: 150,000 to 400,000 per microliter"; Lecture 48 s13 "150,000 - 450,000": the upper limit
              of normal is never keyed.
  s26 vs L48  FFP: "Not many, really" (massive transfusion protocol now; warfarin reversal, multiple factor
              deficiencies and factor-deficiency bleeding listed as PRIOR indications); Lecture 48 s83 "FFP is treatment
              of choice for severe hemorrhage" in vitamin K deficiency. Keyed here as s26 reads; no stem asks whether
              warfarin reversal is a current FFP indication.
  s40 vs s45  s40 lists "Fever or urticarial reaction without lab findings" under ALLERGIC; s45 puts fever and chills
              without hemolysis under FEBRILE NONHEMOLYTIC. Fever is never keyed as the allergic reaction's sign; allergic
              = urticaria/pruritus (s46).
  s41         "Shock (most common)" among acute intravascular hemolytic signs: keyed only as the slide's first sign in a
              list; no stem asks "most common sign".
  s10         "Transplant recipients??" / "Decreases rejection of cadaveric kidney transplants??": the lecturer's own
              question marks; NOT keyed.
  s35         massive transfusion "replacement by transfusion of >=10 units of whole blood or RBCs in 24 hrs": written
              "ten or more units" in questions (the partition's dose guard reads "10 units" as a dose; this is a
              definition, not a dose).
  s25/s20/s31 product doses ("4 Unit or 15ml/kg", "1 Unit or 5ml/kg", "10 Units or 1 unit/5kg") and contents in units
              or mg: never keyed (class no-dosing rule). Shelf lives, volumes and the effect of a unit ARE keyed.
  s25         "raises most coagulation factor levels approx. 20%": the presenter thumbnail covers the end of the line
              in the render; keyed only as "raises most coagulation factor levels" without the number.
  s30         Indonesian-labeled component picture ("Komponen darah dan kegunaan"): not keyed (s29 says the same in
              English).
  s38         PROPPR (2015) trial: keyed only as the slide states (1:1:1 improved hemostasis and reduced exsanguination,
              not overall 24- or 30-day mortality versus 1:1:2).

Deliberately NOT keyed: any product dose, the s16 population percentages as exact figures, s30, s10 transplant lines,
source lines (AABB Circular, CDC NHSN, UpToDate).
"""

DECK = "Transfusion_Therapy_110_Minutes_With_Speaker_Notes.pptx"
C = lambda n: "%s, Slide %d" % (DECK, n)
CS = lambda *ns: "%s, Slides %s" % (DECK, ", ".join(str(n) for n in ns))

# Syllabus objectives (CMS syllabus p. 23, "Transfusion Therapy"), verbatim as printed.
IO_A = ("Compare and contrast the indications, contraindications, use, and complications of blood and blood "
        "products.")
IO_B = ("Compare and contrast the etiologies, epidemiology, risk factors, clinical manifestations, differential "
        "diagnosis, diagnostic testing, management, patient education, prevention, and prognosis of blood "
        "transfusion reactions.")
IO_C = ("Compare and contrast the indications, contraindications, and complications of the following types of "
        "blood products: 1. Whole blood 2. Packed red blood cells 3. Platelets 4. Fresh frozen plasma "
        "5. Cryoprecipitate")
IOS = [IO_A, IO_B, IO_C]

# Topic names the pools use (quiz chips) and their slide ranges.
T_WB = "Whole blood and component therapy"
T_PRBC = "Packed red blood cells: use and thresholds"
T_MOD = "Leukoreduced, irradiated, washed and frozen red cells"
T_TESTS = "Type, screen, crossmatch and donor testing"
T_ABO = "Blood types and compatibility"
T_PLT = "Platelets"
T_FFP = "Fresh frozen plasma"
T_CRYO = "Cryoprecipitate"
T_CHOOSE = "Choosing a product: indications and cautions"
T_MTX = "Massive transfusion"
T_RXN = "Transfusion reactions: overview and clinical clues"
T_AHTR = "Acute hemolytic transfusion reaction"
T_DHTR = "Delayed hemolytic transfusion reaction"
T_FNHTR = "Febrile nonhemolytic transfusion reaction"
T_ALLERGY = "Allergic transfusion reaction and anaphylaxis"
T_TRALI = "Transfusion-related acute lung injury"
T_SEPTIC = "Septic transfusion reaction"

TOPIC_SLIDES = {
    T_WB: (4, 6),
    T_PRBC: (8, 11),
    T_MOD: (12, 13),
    T_TESTS: (14, 18),   # s14 tests to order, s17-18 donor testing
    T_ABO: (15, 16),
    T_PLT: (20, 23),
    T_FFP: (25, 27),
    T_CRYO: (29, 32),
    T_CHOOSE: (33, 33),
    T_MTX: (35, 38),
    T_RXN: (40, 51),     # s40 list, s48 clinical-clues table, s51 risk/prognosis table
    T_AHTR: (41, 43),
    T_DHTR: (44, 44),
    T_FNHTR: (45, 45),
    T_ALLERGY: (46, 46),
    T_TRALI: (47, 49),   # s47 TRALI, s49 chest radiographs
    T_SEPTIC: (50, 50),
}

# Title, objective and divider slides, the Indonesian component picture, the closing slide.
EXCLUDED_SLIDES = {1, 2, 3, 7, 19, 24, 28, 30, 34, 39, 52}

SCOPE_BANNED = [
    r"\b400,000\b|\b450,000\b",                         # upper limit of normal differs across lectures
    r"cadaveric|kidney transplant",                     # s10 question-marked lines
    r"most common (?:sign|symptom|presentation)",       # s41 "Shock (most common)" never keyed as such
    r"AABB|NHSN|UpToDate|Komponen|Darah",
    r"\b20 ?%",                                          # s25 FFP effect number half hidden
]

# Named findings in vignette stems carry their description in parentheses, taken from the deck.
NAMED = {
    "hemoglobinuria": "urine",       # s41/s48: dark urine
    "urticaria": "hives",            # s46/s48: hives
}
NAMED = {k: v for k, v in NAMED.items() if v}

# Minutes narrated per pool topic, from recordings/cms-l51-transfusion-therapy-ward-narrated.slide-index.txt
# (slides 2, 3, 6 and 19 carry no narration; divider slides' few seconds go to the topic they open).
TOPIC_MINUTES = {
    T_WB: 3.7,       # s4 1.9 + s5 1.8
    T_PRBC: 11.0,    # s7 0.2 + s8 3.5 + s9 2.7 + s10 1.8 + s11 2.8
    T_MOD: 6.5,      # s12 3.5 + s13 3.0
    T_TESTS: 6.0,    # s14 1.4 + s17 2.7 + s18 1.9
    T_ABO: 4.0,      # s15 0.4 + s16 3.6
    T_PLT: 11.1,     # s20 3.1 + s21 2.4 + s22 3.2 + s23 2.4
    T_FFP: 8.1,      # s24 0.2 + s25 2.7 + s26 2.7 + s27 2.5
    T_CRYO: 8.2,     # s28 0.2 + s29 2.4 + s31 2.8 + s32 2.8 (s30 picture 0.8 excluded)
    T_CHOOSE: 3.4,   # s33
    T_MTX: 8.5,      # s34 0.2 + s35 2.0 + s36 3.2 + s37 3.0 (s38 3.1 below)
    T_RXN: 7.4,      # s39 0.1 + s40 2.4 + s48 2.6 + s51 2.3
    T_AHTR: 9.0,     # s41 3.6 + s42 2.9 + s43 2.5
    T_DHTR: 3.4,
    T_FNHTR: 2.9,
    T_ALLERGY: 2.9,
    T_TRALI: 4.4,    # s47 3.0 + s49 1.4
    T_SEPTIC: 3.2,
}
TOPIC_MINUTES[T_MTX] += 3.1   # s38 massive transfusion protocol

REQUIRED_IO = []
REQUIRED_VIG = [
    # s9 / s22 / s32 / s35: a threshold or definition applied to the numbers in the vignette
    ("threshold or definition from the numbers", r"hemoglobin|platelet count|fibrinogen|units? of",
     r"transfus|massive|platelet|red (?:blood )?cell|cryoprecipitate|no ", 1),
]

# Review holds (stem prefixes): flagged again by the audit after their one repair. The partition skips them.
HELD = [
    "A 47-year-old man with leukemia develops a temperature of 39.8",  # 12fe62102d71448a: audit revise after repair
    "A 70-year-old man with cirrhosis, atrial fibrillation and diabetes has a mildly prolonged",  # c08175ed3f92442c: audit revise after repair
]
