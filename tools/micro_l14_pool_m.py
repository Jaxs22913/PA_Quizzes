# -*- coding: utf-8 -*-
# Microbiology Exam 3, Lecture 14 — Gram-Negative Bacilli of Medical Importance (Dr. Webster), pool M: questions
# written for the Exam 3 Master Exams only. No topic quiz ships them.
#
# Why: in her Exam 3 review Dr. Webster put these items at "Know cold" (tools/build_micro_e3_webster_review.py),
# and every master form carries at least one question on each. Pools A and B plus the Webster Review pool do not
# hold five distinct questions for them, so this pool fills the gap with DIFFERENT facts:
#   1.3  Francisella tularensis and rabbit fever (3 items): the vaccine type, the forms with a notable death rate,
#        and its place in the Gram-negative scheme (aerobe, no carbohydrate fermentation). Slides 12 (Table 20.1,
#        picture viewed), 29; distractor facts slides 28, 31, 47-48, 98.
#   1.10 Proteus swarming (2 items): the flagella behind the swarm (slide 71 picture viewed: peritrichous flagella
#        on the Proteus cell, and the wavelike swarming plate), and the Crohn's disease association (slide 70).
#        Distractor facts slides 14, 28, 59, 98.
#   1.15 Haemophilus (2 items): oxidase positive on the scheme (slide 12) and its normal-colonist sites (slide 97).
#        Distractor facts slides 13, 39, 70.
#   1.5  Legionella, the water reservoir (2 items): the reservoir itself (slide 39) and its staining and culture
#        features (slides 39, 41). Distractor facts slides 12, 29, 30, 60, 71, 97.
# Not asked (her standing rules): drug names, numbers, infective doses, and the "bioterrorism" lines.
from micro_l14_pool_a import SRC, c, ci, IO1, IO2, Q

FRAN = "Francisella"
PROT = "Proteus & relatives"
HAEM = "Haemophilus"
LEG = "Legionella"

POOL_M = [

# ============================================================== FRANCISELLA (slides 12, 29)
Q(FRAN, IO1,
  "Which kind of vaccine is available against tularemia?",
  ("An attenuated vaccine",
   "Correct: tularemia, the rabbit fever caused by Francisella tularensis, is prevented by an attenuated (weakened "
   "live) vaccine. Brucellosis, the other zoonosis of this group, has only an animal vaccine."),
  [("A subunit vaccine",
    "A subunit vaccine is the vaccine against Haemophilus influenzae type b. Tularemia is prevented with an "
    "attenuated vaccine, made from the weakened organism rather than one part of it.",
    "Haemophilus influenzae vaccine borrowed"),
   ("An acellular toxoid vaccine",
    "The acellular vaccine containing toxoid and other antigens is the diphtheria, tetanus and acellular pertussis vaccine, against Bordetella pertussis. Francisella "
    "tularensis has no toxoid vaccine; the vaccine against tularemia is attenuated.",
    "pertussis vaccine borrowed"),
   ("An animal vaccine only",
    "An animal-only vaccine is the situation for brucellosis, the other zoonosis of this group. For tularemia an "
    "attenuated vaccine is available, so this does not fit Francisella tularensis.",
    "Brucella confused with Francisella")],
  c(28, 29, 31, 98)),

Q(FRAN, IO1,
  "Which forms of tularemia carry a notable death rate?",
  ("Systemic and pulmonic",
   "Correct: the death rate of tularemia is given for its systemic and pulmonic forms, when the infection spreads "
   "through the body or involves the lungs, beyond the skin ulcer and swollen lymph nodes."),
  [("Ulcer with swollen nodes",
    "Ulcerative skin lesions with swollen lymph nodes are tularemia's typical local findings after contact through "
    "the skin; the death rate is stated for the systemic and pulmonic forms instead.",
    "the common local form taken for the deadly one"),
   ("Intestinal involvement",
    "Intestinal involvement is one of tularemia's manifestations, listed with sore throat and respiratory "
    "infection, but the death rate is stated for the systemic and pulmonic forms.",
    "a listed manifestation taken for the deadly form"),
   ("Sore throat",
    "A sore throat is one of the listed symptoms of tularemia, not a form singled out for its death rate; that is "
    "given for the systemic and pulmonic forms.",
    "a mild symptom taken for the deadly form")],
  c(29)),

Q(FRAN, IO1,
  "Where does Francisella fall in the scheme that sorts Gram-negative rods?",
  ("Aerobe; no sugar fermentation",
   "Correct: Francisella sits with Pseudomonas, Burkholderia, Bordetella, Brucella and Alcaligenes among the "
   "aerobes that do not ferment carbohydrates, so the lactose and oxidase branches never apply to it."),
  [("Facultative; ferments lactose",
    "Facultative anaerobes that ferment lactose are the coliforms: Escherichia, Klebsiella, Citrobacter and "
    "Enterobacter. Francisella is an aerobe that does not ferment carbohydrates at all.",
    "coliform branch"),
   ("Facultative; oxidase positive",
    "The facultative, non-lactose-fermenting, oxidase-positive branch holds Haemophilus and Pasteurella. "
    "Francisella is on the aerobic branch that does not ferment carbohydrates.",
    "Haemophilus and Pasteurella branch"),
   ("Obligate anaerobe",
    "The obligate anaerobe in the scheme is Bacteroides. Francisella is an aerobe, grouped with Pseudomonas and "
    "Brucella among the rods that do not ferment carbohydrates.",
    "Bacteroides branch")],
  ci(12, 13, 29)),

# ============================================================== PROTEUS (slides 69-71)
Q(PROT, IO1,
  "Proteus vulgaris spreads across agar in wavelike rings. Which flagella does it have?",
  ("Peritrichous flagella",
   "Correct: Proteus is highly motile, with peritrichous flagella all around the cell, and that motility gives "
   "Proteus vulgaris its diagnostic wavelike, swarming growth across the plate."),
  [("A single polar flagellum",
    "A single polar flagellum belongs to the pseudomonads. Proteus has peritrichous flagella around the whole "
    "cell, which drive its swarming across the agar.",
    "Pseudomonas flagellum borrowed"),
   ("A tuft at one pole",
    "Flagella bunched at one pole do not fit Proteus vulgaris, whose flagella are "
    "peritrichous, arranged all around the cell, and power its swarming.",
    "polar arrangement assumed"),
   ("None; it is nonmotile",
    "A nonmotile organism could not swarm. Proteus is highly motile, with peritrichous flagella, and the wavelike "
    "spread across the plate is that motility.",
    "reversed motility")],
  ci(71, 14, 70)),

Q(PROT, IO1,
  "Besides bladder and kidney stones, which condition has an association with Proteus?",
  ("Crohn's disease",
   "Correct: Proteus, a highly motile non-coliform opportunist of urinary tract and wound infections, is related "
   "to bladder and kidney stones and also has an association with Crohn's disease."),
  [("Hemolytic uremic syndrome",
    "Hemolytic uremic syndrome follows enterohemorrhagic Escherichia coli, whose Shiga toxin damages endothelial "
    "cells; the condition linked to Proteus besides stones is Crohn's disease.",
    "enterohemorrhagic Escherichia coli complication"),
   ("Epiglottitis",
    "Epiglottitis is one of the diseases of Haemophilus influenzae, with meningitis and otitis media; Proteus is "
    "associated with stones and Crohn's disease instead.",
    "Haemophilus influenzae disease"),
   ("Undulant fever",
    "Undulant fever, the fluctuating fever of brucellosis, belongs to Brucella, a zoonotic aerobe; Proteus is "
    "associated with bladder and kidney stones and with Crohn's disease.",
    "Brucella disease")],
  c(28, 59, 70, 98)),

# ============================================================== HAEMOPHILUS (slides 12, 97)
Q(HAEM, IO1,
  "In the scheme for Gram-negative rods, which result sets Haemophilus apart from Proteus?",
  ("A positive oxidase test",
   "Correct: both are facultative anaerobes that do not ferment lactose, but Haemophilus is on the "
   "oxidase-positive branch with Pasteurella, while Proteus is oxidase negative with Salmonella and Shigella."),
  [("Lactose fermentation",
    "Neither organism ferments lactose; both sit on the non-lactose-fermenting branch. The test that then splits "
    "them is oxidase, positive for Haemophilus and negative for Proteus.",
    "shared trait taken as the divider"),
   ("Strictly aerobic growth",
    "Strict aerobes that do not ferment carbohydrates are Pseudomonas, Bordetella and Francisella. Haemophilus is a "
    "facultative anaerobe set apart from Proteus by a positive oxidase test.",
    "aerobic branch"),
   ("Obligate anaerobic growth",
    "The obligate anaerobe in the scheme is Bacteroides. Haemophilus is a facultative anaerobe, separated from "
    "Proteus by being oxidase positive.",
    "anaerobic branch")],
  ci(12, 69, 97)),

Q(HAEM, IO1,
  "Where do some Haemophilus species live as normal colonists?",
  ("Upper airway or vagina",
   "Correct: some Haemophilus species are normal colonists of the upper respiratory tract or the vagina, while "
   "others, such as Haemophilus influenzae and Haemophilus ducreyi, are virulent species."),
  [("The large intestine",
    "The large intestine is the habitat of the enteric bacilli, such as Escherichia and Proteus. Haemophilus "
    "species colonize the upper respiratory tract or the vagina.",
    "enteric habitat borrowed"),
   ("Soil, manure and sewage",
    "Soil, manure, sewage and polluted water are where Proteus and its relatives live as saprobes. Haemophilus "
    "is fastidious, sensitive to drying, and colonizes the upper airway or vagina.",
    "Proteus habitat borrowed"),
   ("Water, among amebas",
    "Living in water in close association with amebas describes Legionella pneumophila. Haemophilus species "
    "colonize the upper respiratory tract or the vagina instead.",
    "Legionella habitat borrowed")],
  c(13, 39, 70, 97)),

# ============================================================== LEGIONELLA (slides 39-41)
Q(LEG, IO2,
  "What is the reservoir of Legionella pneumophila?",
  ("Water sources",
   "Correct: Legionella pneumophila is widely distributed in water, such as tap water, cooling towers, spas, "
   "ponds and air conditioning systems, where it lives with amebas and reaches people as aerosols."),
  [("Wild rabbits",
    "Wild rabbits are the classic reservoir of tularemia, the rabbit fever of Francisella tularensis. Legionella "
    "lives in water and is transmitted by aerosols.",
    "Francisella reservoir"),
   ("Healthy human carriers",
    "Apparently healthy carriers are the reservoir of Bordetella pertussis. Legionella pneumophila lives in water "
    "systems such as cooling towers and spas, not in carriers.",
    "Bordetella reservoir"),
   ("Cattle intestines",
    "The intestines of cattle are the reservoir of enterohemorrhagic Escherichia coli. Legionella pneumophila is "
    "widely distributed in water and spreads by aerosols.",
    "enterohemorrhagic Escherichia coli reservoir")],
  c(29, 30, 39, 40, 60)),

Q(LEG, IO1,
  "Which statement about Legionella pneumophila in the laboratory is accurate?",
  ("It is weakly Gram-negative",
   "Correct: Legionella pneumophila is weakly Gram-negative, a motile, pleomorphic rod that cannot be easily "
   "cultured; it is grown on charcoal yeast extract agar."),
  [("It swarms across the agar",
    "Swarming across the agar in waves is the diagnostic growth of Proteus vulgaris. Legionella is hard to culture "
    "and grows on charcoal yeast extract agar.",
    "Proteus growth pattern"),
   ("It needs chocolate agar",
    "Chocolate agar (cooked blood) is the medium for Haemophilus. Legionella pneumophila is grown on charcoal yeast "
    "extract agar, and even then is not easily cultured.",
    "Haemophilus medium"),
   ("It ferments lactose",
    "Lactose fermentation marks the coliforms, such as Escherichia and Klebsiella. Legionella is a weakly "
    "Gram-negative rod known for being hard to culture.",
    "coliform trait")],
  ci(41, 12, 39, 71, 97)),
]

# Items that answer each other or an existing pool item: at most one of each group per set.
CLUSTERS_M = [
    (1, ["Where does Francisella fall in the scheme", "Which Gram-negative rods belong to the aerobic group"]),
    (1, ["Besides bladder and kidney stones", "Which condition is related to Proteus"]),
    (1, ["Proteus vulgaris spreads across agar", "Which finding on agar is diagnostic for Proteus"]),
    (1, ["In the scheme for Gram-negative rods, which result", "Which Gram-negative rods belong to the aerobic group"]),
    (1, ["Which statement about Legionella pneumophila in", "On which medium is Legionella pneumophila"]),
    (1, ["What is the reservoir of Legionella", "With which organisms does Legionella pneumophila"]),
]
