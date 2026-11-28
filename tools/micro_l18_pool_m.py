# -*- coding: utf-8 -*-
# Microbiology Exam 3, Lecture 18 — DNA Viruses of Medical Importance (Dr. Webster, 13 November 2026), pool M:
# questions written for the Exam 3 MASTER EXAMS only. No topic quiz ships them.
#
# Why: in her Exam 3 review Dr. Webster put these items at "Know cold" (tools/build_micro_e3_webster_review.py), and
# every master form carries at least one question on each. Pools A-D did not hold five distinct questions for them,
# so this pool fills the gaps. Every item asks a different fact, or the same fact from a different direction, than
# the lecture pools and the Webster Review pool (tools/micro_e3_webster_pool_l18.py).
#
#   3.7  Poxviruses multiply in the cytoplasm (5): site -> group; which feature is unusual; herpesvirus against
#        poxvirus; which other viruses share the cytoplasm; pustule virus with the largest genome -> site.
#        Slides 22, 23 (papovavirus diagram: viral DNA replicated in the nucleus), 24, 32, 55.
#   3.5  Teratogenic viruses (4): the teratogenic pair against oncogenic pairs; route to the fetus; the rubella
#        outcome that defines teratogenic; the lasting problems of cytomegalovirus survivors. Slides 24, 25, 26, 28,
#        64, 72, 93, 101. Per pool A's CONFLICTS: herpes simplex and parvovirus are never options on these items.
#   3.11 Human herpesvirus 8 (4): transmission (chart slide 6, viewed), no vaccine (chart slide 6), what the lesions
#        look like (slide 83), listed among the oncogenic viruses (slide 28). Distractor facts: chart slides 4, 5, 7
#        (viewed), slides 32, 69.
#   3.2  Viral structure, envelope by budding (3): which feature only some animal viruses have; where spike proteins
#        are inserted before release (slide 22 picture, viewed); how an enveloped virus leaves, against a phage.
#        Slides 9, 10 (picture, viewed), 14, 16, 22.
#   3.10 Varicella zoster (2): most infectious period contrasted with smallpox's stage of greatest contagion; why
#        shingles exposure gives chickenpox (primary infection against reactivation). Slides 40, 41, 68, 69, 70.
#
# FROM THE VISIBLE SLIDES ONLY (speaker notes and the recording add nothing). No picture items. No item keys a
# date, number, percentage or drug.
from micro_l18_common import *

POOL_M = [

# ---------------------------------------------------------------- 3.7 Poxviruses: cytoplasm, not nucleus (5)
Q("Poxviruses", IO1,
  "A double-stranded DNA (deoxyribonucleic acid) virus multiplies in factory areas in the host cell cytoplasm. "
  "Which group does it belong to?",
  ("Poxviruses",
   "Correct. Poxviruses are double-stranded DNA (deoxyribonucleic acid) viruses that multiply in the cytoplasm in "
   "factory areas. That makes them the unusual ones, because most DNA (deoxyribonucleic acid) viruses are budded off "
   "the nucleus; the cytoplasmic site is the clue that points here."),
  [("Herpesviruses",
    "Herpesviruses are also enveloped double-stranded DNA (deoxyribonucleic acid) viruses, but they replicate within "
    "the nucleus, not in cytoplasmic factory areas. The cytoplasmic site belongs to the poxviruses.",
    "other enveloped double-stranded DNA group"),
   ("Papovaviruses",
    "A papovavirus is the typical DNA (deoxyribonucleic acid)-containing animal virus: its DNA enters the nucleus and is replicated there "
    "before the virions mature. Multiplying in cytoplasmic factory areas is the poxvirus exception.",
    "the typical nuclear pattern"),
   ("Adenoviruses",
    "Adenoviruses are nonenveloped double-stranded DNA (deoxyribonucleic acid) viruses, and they follow the usual "
    "pattern: most DNA viruses are budded off the nucleus. Only the poxviruses multiply in the cytoplasm.",
    "nonenveloped double-stranded DNA group")],
  c(23, 24, 30, 32, 55)),

Q("Poxviruses", IO1,
  "Which feature of poxvirus multiplication is unusual among DNA (deoxyribonucleic acid) viruses?",
  ("It occurs in the cytoplasm",
   "Correct. Poxviruses multiply in the cytoplasm in factory areas, while most DNA (deoxyribonucleic acid) viruses "
   "are budded off the nucleus. The other choices describe steps every animal virus, or most DNA viruses, share, so "
   "they cannot be what sets the poxviruses apart."),
  [("It requires uncoating",
    "Uncoating is not unusual: every animal virus is engulfed whole and requires uncoating to release its genetic "
    "material, the typical papovavirus included. What sets poxviruses apart is multiplying in the cytoplasm.",
    "shared animal-virus step"),
   ("It has a double-stranded genome",
    "A double-stranded genome is the rule, not the exception: most DNA (deoxyribonucleic acid) viruses are "
    "double-stranded, with a few single-stranded ones. The poxvirus oddity is multiplying in the cytoplasm.",
    "common genome type"),
   ("It ends with budding",
    "Release by budding is the ordinary animal-virus exit, the step that may give the envelope, and the typical "
    "papovavirus is released the same way. The poxvirus oddity is the cytoplasmic factory areas.",
    "shared release step")],
  c(8, 22, 23, 24, 32)),

Q("Poxviruses", IO1,
  "Herpesviruses and poxviruses are both enveloped double-stranded DNA (deoxyribonucleic acid) viruses. Where does "
  "each multiply in the host cell?",
  ("Herpes: nucleus; pox: cytoplasm",
   "Correct. Herpesviruses, large enveloped icosahedral double-stranded DNA (deoxyribonucleic acid) viruses, "
   "replicate within the nucleus, the usual DNA-virus site. Poxviruses are the exception and multiply in the "
   "cytoplasm in factory areas, so the two enveloped families split on this point."),
  [("Herpes: cytoplasm; pox: nucleus",
    "This reverses the pair. Herpesviruses replicate within the nucleus, where their DNA (deoxyribonucleic acid) can also sit as an episome "
    "during latency; it is the poxviruses that multiply out in the cytoplasm in factory areas.",
    "reversed pairing"),
   ("Both in the nucleus",
    "The nucleus is right for herpesviruses and for most DNA (deoxyribonucleic acid) viruses, but poxviruses are the "
    "exception: they multiply in the cytoplasm in factory areas.",
    "poxviruses assumed typical"),
   ("Both in the cytoplasm",
    "The cytoplasm is right only for poxviruses, in their factory areas, and for most RNA (ribonucleic acid) viruses. "
    "Herpesviruses replicate within the nucleus like most DNA (deoxyribonucleic acid) viruses.",
    "herpesviruses given the poxvirus site")],
  c(24, 31, 32, 55)),

Q("Poxviruses", IO1,
  "Poxviruses multiply in the host cell cytoplasm. Which other viruses mostly multiply there too?",
  ("Most RNA (ribonucleic acid) viruses",
   "Correct. Most RNA (ribonucleic acid) viruses multiply in and are released from the cytoplasm, the same "
   "compartment where poxviruses build their factory areas. Most DNA (deoxyribonucleic acid) viruses instead are "
   "budded off the nucleus, which is why the poxviruses stand out among DNA viruses."),
  [("Most DNA (deoxyribonucleic acid) viruses",
    "Most DNA (deoxyribonucleic acid) viruses are budded off the nucleus, which is exactly why the poxviruses, "
    "multiplying in the cytoplasm, are the unusual DNA viruses. The cytoplasmic pattern belongs to most RNA viruses.",
    "poxviruses taken as the DNA rule"),
   ("The typical papovaviruses",
    "The papovavirus is drawn as the typical DNA (deoxyribonucleic acid)-containing animal virus, and its DNA is replicated in the nucleus. "
    "Viruses that share the poxviruses' cytoplasmic site are most RNA (ribonucleic acid) viruses.",
    "typical DNA virus"),
   ("All the herpesviruses",
    "Herpesviruses are enveloped double-stranded DNA (deoxyribonucleic acid) viruses like poxviruses, but they "
    "replicate within the nucleus. The cytoplasmic site is shared with most RNA (ribonucleic acid) viruses.",
    "same envelope and genome, so same site")],
  c(23, 24, 32, 55)),

Q("Poxviruses", IO1,
  "A virus isolated from a patient's eruptive, scarring skin pustules has the largest genome of all viruses. Where "
  "in the host cell does it multiply?",
  ("In the cytoplasm",
   "Correct. Eruptive skin pustules (pocks) that leave scars and the largest genome of all viruses identify a "
   "poxvirus, the largest and most complex animal virus. Poxviruses multiply in the cytoplasm in factory areas, "
   "unlike most DNA (deoxyribonucleic acid) viruses, which are budded off the nucleus."),
  [("In the nucleus",
    "The nucleus is the usual site for DNA (deoxyribonucleic acid) viruses such as the herpesviruses, but scarring "
    "pustules and the largest viral genome point to a poxvirus, which multiplies in the cytoplasm.",
    "typical DNA-virus site"),
   ("As a nuclear episome",
    "An episome is how herpesvirus DNA (deoxyribonucleic acid) sits in the nucleus during latency, not how a virus multiplies. Scarring "
    "pustules and the largest genome point to a poxvirus, multiplying in cytoplasmic factory areas.",
    "herpesvirus latency"),
   ("In the host chromosome",
    "Integration into the host chromosome describes some persistent chronic infections, not where a poxvirus "
    "multiplies. Scarring pustules and the largest genome point to a poxvirus, which works in the cytoplasm.",
    "chronic-infection integration")],
  c(24, 26, 32, 55)),

# ---------------------------------------------------------------- 3.5 Teratogenic viruses (4)
Q("Oncogenic and teratogenic viruses", IO3,
  "Which pair of viruses is teratogenic?",
  ("Rubella and cytomegalovirus",
   "Correct. Rubella and cytomegalovirus can cross the placenta and cause developmental disturbances and permanent "
   "defects, which is what teratogenic means. The other pairs come from the oncogenic list or from viruses that "
   "cause tumors only in animals, so none of them is teratogenic."),
  [("Hepatitis B and papillomaviruses",
    "Hepatitis B virus and the papillomaviruses are on the oncogenic list, linked to hepatic carcinoma and to "
    "cervical and penile cancer. Teratogenic viruses cross the placenta: rubella and cytomegalovirus.",
    "oncogenic pair"),
   ("Epstein-Barr virus and herpesvirus 8",
    "Epstein-Barr virus and human herpesvirus 8 are oncogenic persistent viruses, tied to Burkitt lymphoma and "
    "Kaposi sarcoma. The teratogenic viruses, which cross the placenta, are rubella and cytomegalovirus.",
    "oncogenic pair"),
   ("Adenovirus and polyomavirus",
    "Adenoviruses are oncogenic in animals, not humans, and polyomaviruses induce tumors in experimental animals; "
    "neither is listed as crossing the placenta. The teratogenic pair is rubella and cytomegalovirus.",
    "tumors in animals")],
  c(28, 93, 101)),

Q("Oncogenic and teratogenic viruses", IO3,
  "Teratogenic viruses cause developmental disturbances and permanent defects. How do they reach the fetus?",
  ("By crossing the placenta",
   "Correct. A teratogenic virus is one that can cross the placenta, reaching the developing fetus and causing "
   "developmental disturbances and permanent defects; rubella and cytomegalovirus are the examples. The other routes "
   "reach the infant after birth, or reach no fetus at all."),
  [("Through breast milk",
    "Breast milk does carry cytomegalovirus, but it reaches the infant after birth, not the developing fetus. "
    "Teratogenic viruses reach the fetus by crossing the placenta.",
    "postnatal route"),
   ("By hand contact at birth",
    "Hand transmission from mother to infant is a route for herpes of the newborn, at or after delivery, not into "
    "the developing fetus. Teratogenic viruses reach the fetus by crossing the placenta.",
    "perinatal route"),
   ("Through insect vectors",
    "Vectors carry zoonoses such as West Nile fever and viral encephalitis between hosts; they do not deliver a "
    "virus to a fetus. Teratogenic viruses reach the fetus by crossing the placenta.",
    "zoonotic route")],
  c(24, 28, 64, 71)),

Q("Oncogenic and teratogenic viruses", IO3,
  "A pregnant woman is infected with rubella virus. Which outcome for the fetus makes rubella a teratogenic virus?",
  ("Permanent developmental defects",
   "Correct. Rubella can cross the placenta, and a virus that does so and causes developmental disturbances and "
   "permanent defects in the fetus is teratogenic. Cancer-causing transformation would make a virus oncogenic "
   "instead, which is the other half of this distinction."),
  [("Malignant transformation of cells",
    "Transforming cells to malignancy is what makes a virus oncogenic, as with Epstein-Barr virus or hepatitis B "
    "virus. Rubella is teratogenic: it crosses the placenta and causes permanent developmental defects.",
    "oncogenic confused with teratogenic"),
   ("Latent, recurrent infection",
    "Latency with recurrent infection is the herpesvirus pattern, the viral DNA (deoxyribonucleic acid) held as an episome. Rubella is "
    "teratogenic because it crosses the placenta and causes permanent developmental defects in the fetus.",
    "persistent latent infection"),
   ("Lifelong immunity",
    "Lifelong immunity is a frequent result of the body's defenses against viral infection, not a fetal harm. "
    "Rubella is teratogenic because it crosses the placenta and causes permanent developmental defects.",
    "protective outcome")],
  c(25, 26, 28)),

Q("Oncogenic and teratogenic viruses", IO3,
  "A newborn infected with cytomegalovirus across the placenta survives. Which lasting problems may follow?",
  ("Hearing and visual disturbances",
   "Correct. Cytomegalovirus is teratogenic, crossing the placenta; affected newborns may have an enlarged liver and "
   "spleen, jaundice, capillary bleeding, microcephaly and ocular inflammation. Babies who survive develop "
   "neurological sequelae with hearing and visual disturbances."),
  [("Kaposi sarcoma on the skin",
    "Kaposi sarcoma, small painless discolored lumps, is the tumor linked with human herpesvirus 8, common in "
    "patients with acquired immunodeficiency syndrome. Cytomegalovirus survivors face hearing and visual disturbances.",
    "other herpesvirus outcome"),
   ("Burkitt lymphoma in childhood",
    "Burkitt lymphoma is the cancer linked with Epstein-Barr virus, an oncogenic virus, not a sequel of fetal "
    "cytomegalovirus. Surviving babies instead develop neurological sequelae, hearing and visual disturbances.",
    "oncogenic outcome"),
   ("Shingles along a dermatome",
    "Shingles is reactivated varicella zoster virus, with vesicles along a dermatome, more common in older patients. "
    "Babies who survive fetal cytomegalovirus develop hearing and visual disturbances instead.",
    "other herpesvirus outcome")],
  c(28, 69, 72, 83)),

# ---------------------------------------------------------------- 3.11 Human herpesvirus 8 (4)
Q("Human herpesvirus 8", IO5,
  "Which is a route by which human herpesvirus 8 is transmitted?",
  ("Blood transfusion",
   "Correct. Human herpesvirus 8, the Kaposi sarcoma virus, is transmitted through saliva, sexual contact, blood "
   "transfusion and organ transplant. All of these carry the virus in body fluids or tissue from one person to "
   "another, which is why transfusion fits and the other routes do not."),
  [("Respiratory droplets",
    "Respiratory droplets spread varicella zoster virus, along with fluid from active skin lesions. Human "
    "herpesvirus 8 moves by saliva, sexual contact, blood transfusion and organ transplant.",
    "varicella zoster route"),
   ("Contaminated water",
    "Contaminated food or water is listed for the polyomaviruses, along with body fluids. Human herpesvirus 8 moves "
    "by saliva, sexual contact, blood transfusion and organ transplant.",
    "polyomavirus route"),
   ("Contact with animals",
    "Contact with infected animals spreads monkeypox and cowpox, which are poxviruses. Human herpesvirus 8 passes "
    "between people by saliva, sexual contact, blood transfusion and organ transplant.",
    "poxvirus route")],
  c(4, 6, 7)),

Q("Human herpesvirus 8", IO5,
  "Is a vaccine available against human herpesvirus 8?",
  ("None is available",
   "Correct. No vaccine is available against human herpesvirus 8, the virus linked with Kaposi sarcoma; like human "
   "herpesviruses 6 and 7, it is listed with none. The vaccines in the other choices belong to varicella zoster "
   "virus, adenovirus and cowpox."),
  [("A live attenuated one",
    "A live attenuated vaccine exists for chickenpox and shingles, both caused by varicella zoster virus. Human "
    "herpesvirus 8, the Kaposi sarcoma virus, has no vaccine.",
    "varicella zoster vaccine"),
   ("One for military trainees",
    "A vaccine given to military personnel in training is the adenovirus vaccine for two of its types. Human "
    "herpesvirus 8, the Kaposi sarcoma virus, has no vaccine.",
    "adenovirus vaccine"),
   ("A vaccine for animals",
    "A vaccine for animals only is the situation for cowpox, used in Europe. Human herpesvirus 8, the Kaposi sarcoma "
    "virus, has no vaccine at all, for people or animals.",
    "cowpox vaccine")],
  c(4, 6, 7, 69)),

Q("Human herpesvirus 8", IO4,
  "Human herpesvirus 8 is linked with Kaposi sarcoma. How does this tumor typically appear on the skin?",
  ("Small, painless discolored lumps",
   "Correct. Kaposi sarcoma, linked with human herpesvirus 8, appears as small, painless, discolored lumps on the "
   "skin, and it may disseminate to internal organs. Painless lumps separate it from painful dermatome vesicles, "
   "waxy genital macules and scarring pustules."),
  [("Painful vesicles on a dermatome",
    "Painful vesicles along a dermatome are shingles, reactivated varicella zoster virus with ganglion inflammation. "
    "Kaposi sarcoma lumps are small and painless, and they are discolored rather than fluid-filled.",
    "shingles"),
   ("Smooth, waxy genital macules",
    "Small, smooth, waxy macules on the genitals and thighs describe molluscum contagiosum, a poxvirus. Kaposi "
    "sarcoma appears as small, painless, discolored lumps that may spread to internal organs.",
    "molluscum contagiosum"),
   ("Pustules that leave scars",
    "Eruptive pustules (pocks) that leave scars are the mark of the poxviruses. Kaposi sarcoma, from human "
    "herpesvirus 8, appears as small, painless, discolored lumps on the skin.",
    "poxvirus lesions")],
  c(4, 32, 69, 83)),

Q("Human herpesvirus 8", IO3,
  "Human herpesvirus 8 is listed with Epstein-Barr virus, hepatitis B virus and the papillomaviruses as which kind "
  "of virus?",
  ("Oncogenic viruses",
   "Correct. Some persistent viruses are oncogenic: Epstein-Barr virus with Burkitt lymphoma, human herpesvirus 8 "
   "with Kaposi sarcoma, hepatitis B virus with hepatic carcinoma and the papillomaviruses with cervical and penile "
   "cancer. Each of the four is tied to a cancer."),
  [("Teratogenic viruses",
    "Teratogenic viruses cross the placenta and cause permanent developmental defects; the examples are rubella and "
    "cytomegalovirus. Human herpesvirus 8 and its three companions are each tied to a cancer, so they are oncogenic.",
    "teratogenic list"),
   ("Acute lytic viruses",
    "Acute infections run a rapid lytic course, as in colds and flu. These four are persistent viruses linked to "
    "cancers, such as Kaposi sarcoma for human herpesvirus 8, so they are oncogenic.",
    "acute infection"),
   ("Nonenveloped viruses",
    "The four do not share a capsid type: herpesviruses and hepatitis B (a hepadnavirus) are enveloped, while "
    "papillomaviruses are nonenveloped. What they share is a link to cancer, which makes them oncogenic.",
    "structural grouping")],
  c(26, 28, 30)),

# ---------------------------------------------------------------- 3.2 Viral structure; envelope by budding (3)
Q("Viral structure", IO4,
  "Which structure is found in some animal viruses but is not shared by all viruses?",
  ("An envelope",
   "Correct. Animal viruses may have an envelope or spikes, and the envelope is obtained during budding of the virus "
   "through the cell membrane. A naked nucleocapsid virus has none, while every virus has a protein capsid and a "
   "DNA (deoxyribonucleic acid) or RNA (ribonucleic acid) genome."),
  [("A protein capsid",
    "Every virus has a capsid, a protein coat that encloses and protects its nucleic acid, so it is not limited to "
    "some animal viruses. The structure only some animal viruses carry is the envelope.",
    "universal structure"),
   ("A nucleic acid genome",
    "Every virus contains genetic material, either DNA (deoxyribonucleic acid) or RNA (ribonucleic acid). The "
    "structure that only some animal viruses carry is the envelope, gained during budding.",
    "universal structure"),
   ("A tail with fibers",
    "A tail with sheath and tail fibers belongs to the complex capsid of bacteriophages, viruses of bacteria, not "
    "animal viruses. The structure only some animal viruses carry is the envelope.",
    "phage structure")],
  c(9, 10, 11)),

Q("Viral structure", IO1,
  "Before an enveloped animal virus is released, where are its newly made spike proteins inserted?",
  ("The host cell membrane",
   "Correct. During assembly the viral spike proteins are inserted into the host cell membrane for the viral "
   "envelope. The virus then buds off that membrane, carrying away an envelope with the spikes, which is how an "
   "envelope is obtained during budding."),
  [("The viral capsid",
    "The capsid is the protein coat around the nucleic acid, built from capsomers; it lies inside the envelope. "
    "Spike proteins go into the host cell membrane, which becomes the envelope as the virus buds.",
    "capsid confused with envelope"),
   ("The matrix layer",
    "The matrix lies inside the virus, deep to the envelope, not on its surface. Spike proteins are inserted into "
    "the host cell membrane, which the virus carries away as its envelope when it buds.",
    "inner layer"),
   ("The bacterial cell wall",
    "A cell wall belongs to bacteria, the hosts of phages, which breach and burst it with viral lysozyme. An animal "
    "virus inserts its spike proteins into the host cell membrane before budding.",
    "phage host structure")],
  ci(22, 9, 10)),

Q("Viral structure", IO1,
  "A bacteriophage leaves its host by bursting the cell. How does an enveloped animal virus leave its host cell?",
  ("By budding off the membrane",
   "Correct. Animal viruses are released by budding, which may assist in acquiring the envelope: the enveloped "
   "virus buds off the cell membrane and carries away an envelope with its spikes. Bursting the cell is the phage "
   "lytic release instead."),
  [("By bursting the cell wall",
    "Bursting the cell wall with viral lysozyme is the last step of the phage lytic cycle, the contrast in the "
    "question. An enveloped animal virus leaves by budding off the cell membrane.",
    "phage lytic release"),
   ("By endocytosis in a vesicle",
    "Endocytosis into a vesicle is how an animal virus gets in at penetration, engulfed whole. Leaving is the "
    "reverse direction: the enveloped virus buds off the cell membrane.",
    "entry step"),
   ("By extrusion without lysis",
    "Extrusion without lysis is the chronic cycle of filamentous phages, which only slows the bacterium's growth. "
    "An enveloped animal virus leaves by budding off the cell membrane, gaining its envelope.",
    "chronic phage cycle")],
  ci(22, 9, 14, 16)),

# ---------------------------------------------------------------- 3.10 Varicella zoster: contagion; shingles -> chickenpox (2)
Q("Varicella zoster virus", IO5,
  "Smallpox is most contagious during its early rash. When is a person with chickenpox most infectious?",
  ("Before lesions develop",
   "Correct. Varicella zoster virus is most infectious in the day or two before lesions develop, ahead of the "
   "characteristic chickenpox vesicles. Smallpox differs: its early rash in the mouth is the stage of greatest "
   "contagion, and it stays contagious until all scabs have fallen off."),
  [("During the early rash",
    "The early rash is smallpox's stage of greatest contagion. Chickenpox peaks earlier: varicella zoster virus is "
    "most infectious before the lesions develop, although fluid from active lesions also spreads it.",
    "smallpox pattern carried over"),
   ("Once vesicles crust over",
    "Crusting comes late in the lesions, not at peak infectiousness. Varicella zoster virus is most infectious "
    "before the lesions develop, ahead of the characteristic vesicles of chickenpox.",
    "late-lesion timing"),
   ("When scabs start to fall",
    "Scabs falling off marks the end of smallpox contagion, which lasts until all scabs are gone. Chickenpox is "
    "most infectious much earlier, before the lesions develop.",
    "smallpox scab rule")],
  c(40, 41, 68)),

Q("Varicella zoster virus", IO2,
  "An unvaccinated child catches varicella zoster virus from fluid in a coworker's shingles lesions. Why does the "
  "child get chickenpox rather than shingles?",
  ("It is a primary infection",
   "Correct. Chickenpox is the primary infection with varicella zoster virus; shingles comes later, when virus that "
   "has stayed latent in neurons reactivates. An unvaccinated child meeting the virus for the first time can only "
   "get the primary disease, chickenpox."),
  [("It is a different virus",
    "Chickenpox and shingles are caused by the same virus, varicella zoster virus. The child gets chickenpox because "
    "this is a primary infection; shingles needs earlier latent virus to reactivate.",
    "two diseases, two viruses"),
   ("The virus is attenuated",
    "Attenuated virus is what the live vaccine for chickenpox and shingles contains, not virus from active lesions. "
    "The child gets chickenpox because this is a primary infection, not a reactivation.",
    "vaccine confusion"),
   ("Only adults get shingles",
    "Shingles is more common in older patients, but it is a reactivation, not an age rule. The child gets chickenpox "
    "because this is a first, primary infection, with no latent virus to reactivate.",
    "age as the cause")],
  ci(70, 68, 69)),
]

# Items that answer each other, or an item in pools A-D: at most one per form.
CLUSTERS_M = [
    (1, ["A double-stranded DNA (deoxyribonucleic acid) virus multiplies in factory areas",
         "Which feature of poxvirus multiplication is unusual",
         "Herpesviruses and poxviruses are both enveloped",
         "Poxviruses multiply in the host cell cytoplasm.",
         "A virus isolated from a patient's eruptive, scarring skin pustules",
         "Most DNA (deoxyribonucleic acid) viruses are budded off which part of the host cell?"]),
    (1, ["Which pair of viruses is teratogenic?",
         "Teratogenic viruses cause developmental disturbances",
         "A pregnant woman is infected with rubella virus.",
         "Besides rubella, which virus is teratogenic",
         "What does an oncogenic virus do to its host cell, unlike a teratogenic virus?"]),
    (1, ["A newborn infected with cytomegalovirus across the placenta survives.",
         "A newborn infected before birth has microcephaly"]),
    (1, ["Human herpesvirus 8 is listed with Epstein-Barr virus",
         "Human herpesvirus 8 is linked with Kaposi sarcoma. How does this tumor",
         "Which pair of viruses is teratogenic?"]),
    (1, ["Which structure is found in some animal viruses",
         "Before an enveloped animal virus is released",
         "A bacteriophage leaves its host by bursting the cell.",
         "Some animal viruses carry an envelope outside the capsid."]),
    (1, ["Smallpox is most contagious during its early rash.",
         "An unvaccinated child catches varicella zoster virus"]),
]
