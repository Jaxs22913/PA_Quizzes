# -*- coding: utf-8 -*-
# Microbiology Exam 3, Lecture 19 — RNA Viruses of Medical Importance (Dr. Fair, 20 November 2026), pool B:
# slides 18-42: Table 25.1 (18, 29, 37: enveloped single-stranded nonsegmented groups), paramyxoviruses and syncytia
# (19-20), parainfluenza (21), mumps (22-23), measles with Koplik spots, exanthem, subacute sclerosing
# panencephalitis and the MMR vaccine (24-27), respiratory syncytial virus (28), rabies and the rhabdoviruses
# (30-36: bullet shape, reservoirs, not from snakes/sharks/insects, path to the brain, the four clinical phases,
# Negri bodies, post-exposure immune globulin + human diploid cell vaccine, control, oral bait vaccine),
# coronaviruses and SARS-CoV-1 (38-40, ACE-2 on slide 40), rubella / togaviruses (41-42).
#
# FROM THE VISIBLE SLIDES ONLY (text and pictures; speaker notes not used). Picture-only content used: slide 18/29/37
# table (rhabdoviruses, togaviruses, coronaviruses and paramyxoviruses as enveloped single-stranded groups; the
# picornavirus icosahedron); slide 20 (a) giant cell with many nuclei and (b) the paramyxovirus "point of cell
# fusion" drawing; slide 23 child with swollen cheeks; slide 26 (a) Koplik spots, (b) the rash; slide 32 the
# bullet-shaped virion and its labels (glycoprotein spikes, matrix protein, nucleocapsid); slide 33 the reservoir map
# and its text box (raccoons and feral cats in northeast Florida); slide 36 bait-packet photo; slide 40 the coronavirus
# drawing (spike S1 & S2, nucleocapsid, membrane, envelope, ssRNA (+)) and "*Binds ACE-2 receptors in humans".
# Distractor facts from other slides of the same deck are cited where used: 6-7 and 13 (influenza spikes, budding,
# immunofluorescence, antivirals), 43 (hepatitis C blood contact), 44 (arthropod vectors), 52 and 59 (HIV CD-4,
# syncytia), 54 (HIV birth transmission), 68-69 (polio fecal-oral, mucosal receptors).
#
# Picture items: l19-fig-03 (giant cell), 04 (mumps child), 05 (Koplik spots), 06 (rash), 07 (rabies micrograph),
# 08 (rabies drawing), 09 (coronavirus drawing, two items).
#
# KEYS ARE WRITTEN SHORT ON PURPOSE — detail lives in the explanation. Four options; key authored at index 0 with
# the only "Correct." opener (ordered QO items keep ascending order); `mis` names each distractor's misconception.
#
# HELD, and why:
#   - case counts, years, percentages (4800 measles cases, 300 mumps cases, 40% subclinical, 20-30% of adult males,
#     one SSPE case per million, 7-9% SARS fatality, 33 countries, 2002/2004): numbers and dates, not keyed.
#   - slide 25 measles map and slide 33 state-by-state reservoir map: not keyed beyond the slide's own text box.
#   - slide 19 "oncolytic virus" aside: speculative, not asked.
#   - slide 28 "Arexvy", adults over 60, GSK: brand trivia, not keyed. RSV older-adult comorbidity list (CHF, COPD):
#     not keyed.
#   - slide 36 "Preventive therapy is initiated if signs of rabies appear": ambiguous wording next to the
#     post-exposure line; no item keys the timing of rabies treatment. "6 doses with 2 boosters": a count, not keyed.
#   - slide 36 Negri/Golgi names and the made-up "AISN" lab: trivia.
#   - slide 38 "at least 20 strains" of coronavirus: a count.
#   - measles reservoir: see CONFLICTS; only mumps keys "humans only".
# CONFLICTS:
#   - slide 19 says morbillivirus is "somewhat more common in dogs or whales"; slide 24 says humans are the only
#     reservoir of measles. No measles-reservoir item; "dogs" never offered against measles.
#   - slide 38 says SARS-CoV-1 had "airborne transmission"; slide 39 says "droplet or direct contact with infectious
#     droplets". The SARS item keys infectious droplets and offers no airborne-versus-droplet choice.
#   - slide 28 says RSV vaccines "are available for older children and adults"; current guidance differs for
#     children. Not keyed; only the newborn monoclonal-antibody fact is keyed.
#   - slide 40 is drawn and titled as SARS-CoV-2 (title removed in l19-fig-09) on the SARS-CoV-1 slides; the picture
#     items ask the family and the ACE-2 receptor only, never which SARS virus it is.
#   - slide 28 says RSV infects the "upper respiratory tract" while slide 19 calls it pneumovirus: no item turns on
#     upper versus lower tract.
# SPELLING: "Racoons" -> raccoons; "preventative" kept only as a quote (we write "preventive"); US spelling throughout.
from micro_l19_common import *

POOL_B = [

# ================================================== PARAMYXOVIRUSES AND SYNCYTIA (slides 18-20)
Q("Paramyxoviruses and syncytia", IO3,
  "A paramyxovirus makes an infected cell fuse with its neighbors. Which envelope structure starts this fusion?",
  ("F spikes",
   "Correct. The paramyxovirus envelope carries glycoprotein and F spikes, and the F spikes initiate cell-to-cell "
   "fusion. Fusion with neighboring cells forms multinucleate giant cells called syncytia, which may let the virus "
   "spread through the host more rapidly."),
  [("Neuraminidase spikes",
    "Neuraminidase is an influenza spike: it hydrolyzes mucus and assists viral budding and release from the host "
    "cell. Paramyxovirus cell-to-cell fusion is started by the F spikes. Tell: neuraminidase helps virions leave a "
    "cell, not merge two cells.",
    "influenza spike borrowed"),
   ("Hemagglutinin spikes",
    "Hemagglutinin is the influenza spike that lets the virus bind to host cells, its most important virulence "
    "factor. Binding is not fusing cells together; in paramyxoviruses the F spikes initiate cell-to-cell fusion and "
    "syncytia.",
    "binding confused with fusion"),
   ("Matrix protein",
    "Matrix protein is a labeled layer inside the envelope of the bullet-shaped rabies virion, between the "
    "glycoprotein spikes and the nucleocapsid. The structure that starts paramyxovirus cell fusion is the F spike "
    "on the envelope surface.",
    "rabies virion layer")],
  c(19, 7, 32)),

Q("Paramyxoviruses and syncytia", IO3,
  "Which feature do respiratory syncytial virus (RSV) and human immunodeficiency virus (HIV) share?",
  ("Both form giant cells",
   "Correct. Fusion of infected cells with neighboring cells produces multinucleate giant cells, called syncytia "
   "(\"together cells\"), and both respiratory syncytial virus (RSV) and human immunodeficiency virus (HIV) "
   "demonstrate this. In HIV the giant T cells let the virus spread directly from cell to cell."),
  [("Both are bullet-shaped",
    "Bullet shape belongs to the rhabdoviruses: the rabies virus is enveloped and distinctly bullet-shaped. "
    "Neither respiratory syncytial virus (RSV) nor human immunodeficiency virus (HIV) is described that way; what "
    "they share is syncytium formation.",
    "rabies shape"),
   ("Both have crown spikes",
    "A crown of distinctively spaced envelope spikes is what names the coronaviruses, which bind ACE-2 "
    "(angiotensin-converting enzyme 2) receptors in humans. Respiratory syncytial virus and human immunodeficiency "
    "virus share syncytium formation instead.",
    "coronavirus feature"),
   ("Both cause Koplik spots",
    "Koplik spots are oral lesions of measles, caused by morbillivirus, seen with fever, dry cough and "
    "conjunctivitis before the red rash. Respiratory syncytial virus (RSV) and human immunodeficiency virus (HIV) "
    "are linked by syncytia instead.",
    "measles sign")],
  c(19, 28, 59, 30, 38, 40, 24)),

Q("Paramyxoviruses and syncytia", IO3,
  "The micrograph shows one large cell holding many nuclei among ordinary cells, in tissue infected with a "
  "paramyxovirus. How did this cell form?",
  ("Fusion with neighboring cells",
   "Correct. This is a multinucleate giant cell, a syncytium. The paramyxovirus F spikes initiate cell-to-cell "
   "fusion, the infected cell merges with its neighbors at points of cell fusion, and their nuclei end up sharing "
   "one large cell, which may let the virus spread in the host more rapidly."),
  [("Budding of new virions",
    "Budding is how finished viruses leave a host cell, taking an envelope from host membrane, as influenza does. "
    "It releases separate virions rather than merging cells. A cell full of nuclei comes from fusion of neighboring "
    "cells by the F spikes.",
    "release step confused with fusion"),
   ("Viral inclusion bodies",
    "Inclusion bodies, such as the strongly eosinophilic Negri bodies of rabies, are intracellular inclusions "
    "inside nerve cells, not extra nuclei. Many nuclei sharing one large cell is a syncytium formed by fusion "
    "with neighboring cells.",
    "Negri bodies confused with syncytia"),
   ("Antigenic shift",
    "Antigenic shift is an influenza genetic event: one RNA (ribonucleic acid) strand is swapped for one from an "
    "influenza virus of another animal host. It changes the virus, not the host cell's shape. Giant multinucleate "
    "cells come from fusion.",
    "genetic change confused with cell effect")],
  ci(20, 19, 6, 36, 9),
  img=IMG + "/l19-fig-03.jpg",
  alt="Black-and-white micrograph of a sheet of cells with a bracket marking one large cell in the center that "
      "contains many oval nuclei, surrounded by ordinary single-nucleus cells.",
  slide="Slide 20"),

# ================================================== PARAINFLUENZA (slide 21)
Q("Parainfluenza", IO3,
  "Which virus is as widespread as influenza but a more benign illness, seen mostly in children?",
  ("Parainfluenza virus",
   "Correct. Parainfluenza, a paramyxovirus, is as widespread as influenza but considered a more benign illness. It "
   "spreads by the respiratory route, is seen mostly in children, and causes a minor cold, bronchitis, "
   "bronchopneumonia or croup, with only supportive therapy."),
  [("Measles virus",
    "Measles, from morbillivirus, is very contagious and its most serious complication, subacute sclerosing "
    "panencephalitis, can end in coma and death, so it is not the benign one. The mild influenza-like illness of "
    "children is parainfluenza.",
    "contagious confused with benign"),
   ("Rubella virus",
    "Rubella is mild after birth, but most reported cases are adolescents and young adults, and congenital infection "
    "can cause miscarriage or serious defects. The benign illness seen mostly in children and as widespread as "
    "influenza is parainfluenza.",
    "mild but wrong age group"),
   ("Mumps virus",
    "Mumps is epidemic parotitis, a self-limited illness with painful parotid swelling and possible orchitis in "
    "adult males. It is not described as being as widespread as influenza. That description belongs to "
    "parainfluenza, mostly in children.",
    "other paramyxovirus")],
  c(21, 24, 27, 41, 42, 22)),

Q("Parainfluenza", IO3,
  "A child has croup and a minor cold from parainfluenza virus. What treatment is available?",
  ("Supportive therapy only",
   "Correct. Parainfluenza is a more benign illness than influenza, causing a minor cold, bronchitis, "
   "bronchopneumonia or croup, mostly in children. No specific treatment is available, so care is supportive "
   "therapy."),
  [("An oseltamivir course",
    "Oseltamivir, with zanamivir, amantadine and rimantadine, is an antiviral used for influenza, along with relief "
    "of symptoms. No specific treatment exists for parainfluenza, which is managed with supportive therapy.",
    "influenza antiviral borrowed"),
   ("Immune globulin plus vaccine",
    "Immune globulin infused into the wound plus an inactivated vaccine is rabies post-exposure treatment, passive "
    "and active immunization after a bite. Parainfluenza has no specific treatment; therapy is supportive.",
    "rabies post-exposure treatment"),
   ("Monoclonal antibodies",
    "Monoclonal antibodies are given to newborns as passive immunization against respiratory syncytial virus, a "
    "preventive, not a treatment for parainfluenza. Parainfluenza croup and colds get supportive therapy only.",
    "respiratory syncytial virus prevention")],
  c(21, 13, 36, 28)),

# ================================================== MUMPS (slides 22-23)
Q("Mumps", IO3,
  "Which disease is also called epidemic parotitis?",
  ("Mumps",
   "Correct. Mumps is epidemic parotitis: a self-limited infection with painful swelling of the parotid salivary "
   "glands, seen as the classic swelling of one or both cheeks after fever, muscle pain and malaise. Humans are the "
   "only reservoir, and the attenuated MMR (measles, mumps and rubella) vaccine prevents it."),
  [("Rubeola",
    "Rubeola is red measles, caused by morbillivirus, with Koplik spots and an erupting red rash rather than parotid "
    "swelling. Epidemic parotitis, painful swelling of the parotid salivary glands, is mumps.",
    "other paramyxovirus disease"),
   ("Hydrophobia",
    "Hydrophobia, \"fear of water,\" is another name for rabies, and it is a sign of the furious phase. It has "
    "nothing to do with the salivary glands swelling. Epidemic parotitis is mumps, with painful parotid swelling.",
    "rabies name"),
   ("German measles",
    "German measles is rubella, caused by rubivirus, a togavirus: a mild rash illness with lymphadenopathy lasting "
    "about 3 days. Epidemic parotitis, with painful swelling of the parotid glands, is mumps.",
    "rubella name")],
  c(22, 24, 30, 34, 41, 42)),

Q("Mumps", IO3,
  "The photograph shows a crying child with swelling of both cheeks and the angles of the jaw, after a few days of "
  "fever and malaise. Which virus is the most likely cause?",
  ("Mumps virus",
   "Correct. Mumps begins after an incubation of 2 to 3 weeks with fever, muscle pain and malaise, then the classic "
   "swelling of one or both cheeks from painful parotid salivary gland swelling. It is self-limited, and the "
   "attenuated MMR (measles, mumps and rubella) vaccine prevents it."),
  [("Measles virus",
    "Measles brings sore throat, dry cough, conjunctivitis, Koplik spots in the mouth and an erupting red rash, not "
    "cheek swelling. Swelling of both cheeks from the parotid glands after fever and malaise points to mumps.",
    "other childhood paramyxovirus"),
   ("Rubella virus",
    "Postnatal rubella gives malaise, fever, sore throat, lymphadenopathy and a mild rash for about 3 days. It does "
    "not swell the cheeks. Parotid swelling of one or both cheeks is the classic sign of mumps.",
    "lymph nodes confused with parotids"),
   ("Parainfluenza virus",
    "Parainfluenza causes a minor cold, bronchitis, bronchopneumonia or croup in children, all respiratory "
    "illnesses. It does not swell the parotid glands. Swollen cheeks after fever and malaise are mumps.",
    "respiratory paramyxovirus")],
  ci(23, 22, 24, 42, 21),
  img=IMG + "/l19-fig-04.jpg",
  alt="Photograph of a young child crying, with full, swollen cheeks and swelling at the angles of the jaw below "
      "the ears.",
  slide="Slide 23"),

Q("Mumps", IO3,
  "Which complication of mumps is seen in some infected adult males?",
  ("Orchitis",
   "Correct. Mumps usually invades other organs without complication, but in some infected adult males the "
   "epididymis (epididymitis) and testes (orchitis) become infected and inflamed. Sterility is rare, though "
   "diminished fertility may occur."),
  [("Panencephalitis",
    "Subacute sclerosing panencephalitis is the most serious complication of measles: a defective virus spreads "
    "through the brain by cell fusion. It is primarily male, but it is not a mumps complication. Mumps in adult "
    "males can cause orchitis.",
    "measles complication"),
   ("Hydrophobia",
    "Hydrophobia, fear of water, appears in the furious phase of rabies with agitation, seizures and twitching. "
    "It is not part of mumps. The mumps complication in adult males is inflammation of the testes, orchitis.",
    "rabies sign"),
   ("Congenital deafness",
    "Deafness is one of the defects of congenital rubella after first-trimester infection, with cardiac and ocular "
    "lesions. It is not a mumps complication. Mumps in adult males may cause orchitis and epididymitis.",
    "rubella defect")],
  c(22, 27, 34, 42)),

Q("Mumps", IO4,
  "What is the reservoir of mumps virus?",
  ("Humans only",
   "Correct. Humans are the only reservoir of mumps virus, as they are for measles. Mumps is self-limited and "
   "long-term immunity is likely after infection, and the attenuated MMR (measles, mumps and rubella) vaccine is "
   "the preventive."),
  [("Wild mammals",
    "Wild mammals are the primary reservoirs of rabies, which spreads from wild and domestic mammals by bites, "
    "scratches and inhaled saliva droplets. Mumps has no animal reservoir: humans are its only reservoir.",
    "rabies reservoir"),
   ("Domesticated mammals",
    "Coronaviruses are commonly found in domesticated mammals and may be found in wild animals without causing "
    "illness. Mumps is different: humans are the only reservoir. Tell: coronaviruses have animal hosts; mumps has none.",
    "coronavirus hosts"),
   ("Dogs and whales",
    "Morbillivirus, the measles-type virus, is described as somewhat more common in dogs or whales. Mumps virus is "
    "a different paramyxovirus, and humans are its only reservoir. Tell: dogs or whales go with morbillivirus, not mumps.",
    "morbillivirus hosts")],
  c(22, 24, 30, 38, 19)),

QO("Mumps", IO3,
   "What is the incubation period of mumps?",
   [("About 3 days",
     "About 3 days is how long postnatal rubella usually lasts, a mild illness with rash and lymphadenopathy. "
     "Mumps takes much longer to appear: incubation is 2 to 3 weeks before fever, muscle pain and malaise.",
     "rubella duration"),
    ("About 1 week",
     "About a week is how long rabies virus grows and multiplies at the bite site before entering nerve endings. "
     "Mumps incubates for 2 to 3 weeks before fever, muscle pain, malaise and cheek swelling.",
     "rabies wound-site interval"),
    ("2 to 3 weeks",
     "Correct. Mumps has an incubation of 2 to 3 weeks, then fever, muscle pain and malaise, and the classic "
     "swelling of one or both cheeks from the parotid salivary glands. Many infections are subclinical, and "
     "long-term immunity is likely.",
     None),
    ("Months or years",
     "Months or years is the span over which subacute sclerosing panencephalitis, the measles complication, can "
     "lead to coma and death. Mumps incubates for 2 to 3 weeks before its symptoms begin.",
     "measles complication timescale")],
   2, c(22, 42, 34, 27)),

# ================================================== MEASLES (slides 24-27)
Q("Measles", IO3,
  "Which virus causes red measles?",
  ("Morbillivirus",
   "Correct. Measles, also called red measles and rubeola, is caused by morbillivirus, a paramyxovirus. It is "
   "different from German measles. The virus invades the respiratory tract, causing fever, dry cough, "
   "conjunctivitis, Koplik spots and an erupting red rash."),
  [("Rubivirus",
    "Rubivirus, a togavirus, causes rubella, also called German measles, which is a different disease from red "
    "measles. Red measles (rubeola) is caused by morbillivirus. Tell: rubi- goes with rubella, German measles.",
    "German and red measles confused"),
   ("Lyssavirus",
    "Lyssavirus is the rhabdovirus genus of rabies, from lyssa, \"madness,\" an enveloped bullet-shaped virus. It "
    "has nothing to do with measles. Red measles (rubeola) is caused by morbillivirus.",
    "rabies genus"),
   ("Pneumovirus",
    "Pneumovirus is another name for respiratory syncytial virus, a paramyxovirus causing respiratory infection in "
    "young infants. Red measles is caused by a different paramyxovirus, morbillivirus.",
    "respiratory syncytial virus genus")],
  c(24, 19, 41, 30, 28)),

Q("Measles", IO3,
  "Which name refers to the same disease as red measles?",
  ("Rubeola",
   "Correct. Measles is also known as red measles and rubeola, caused by morbillivirus, and it is different from "
   "German measles. The look-alike names are the trap: rubeola is red measles, while rubella is German measles, a "
   "togavirus infection."),
  [("Rubella",
    "Rubella is German measles, caused by rubivirus, a togavirus, and it is different from red measles. Red measles "
    "is rubeola, from morbillivirus. Tell: rubella pairs with German measles and congenital defects.",
    "rubella and rubeola confused"),
   ("German measles",
    "German measles is rubella, a togavirus infection, which differs from the measles caused by morbillivirus. Red "
    "measles is the other name for rubeola, with Koplik spots and an erupting red rash.",
    "the two measles confused"),
   ("Epidemic parotitis",
    "Epidemic parotitis is mumps, a paramyxovirus infection with painful swelling of the parotid salivary glands. "
    "Red measles is rubeola, with Koplik spots and an erupting red rash. Tell: parotitis is cheek swelling, not a rash.",
    "mumps name")],
  c(24, 41, 22)),

Q("Measles", IO3,
  "A child has fever, dry cough, conjunctivitis and small lesions inside the mouth, followed by an erupting red rash. "
  "Which virus is the most likely cause?",
  ("Measles virus",
   "Correct. Measles invades the respiratory tract and causes sore throat, dry cough, headache, conjunctivitis, "
   "lymphadenitis and fever, with Koplik spots (oral lesions) and an exanthem, an erupting red rash. The oral "
   "lesions plus the rash are the measles pair."),
  [("Rubella virus",
    "Postnatal rubella brings malaise, fever, sore throat, lymphadenopathy and a mild rash lasting about 3 days, but "
    "no oral lesions are listed for it. Koplik spots inside the mouth followed by a red rash point to measles.",
    "German and red measles confused"),
   ("Mumps virus",
    "Mumps causes fever, muscle pain and malaise, then painful swelling of the parotid glands in one or both "
    "cheeks, not oral spots and a rash. Mouth lesions followed by an erupting red rash fit measles.",
    "other paramyxovirus"),
   ("Parainfluenza virus",
    "Parainfluenza gives a minor cold, bronchitis, bronchopneumonia or croup in children, with no rash. "
    "Conjunctivitis, oral lesions and an erupting red rash together point to measles. Tell: no rash here.",
    "respiratory illness without rash")],
  c(24, 42, 22, 21)),

Q("Measles", IO3,
  "The photograph shows the inside of a child's cheek with small spots on the mucosa, in a child with fever, dry "
  "cough and conjunctivitis. What are these lesions called?",
  ("Koplik spots",
   "Correct. Koplik spots are the oral lesions of measles, seen on the inside of the cheek along with sore throat, "
   "dry cough, conjunctivitis and fever. They come before the exanthem, the erupting red rash, and are the "
   "measles sign that sits inside the mouth."),
  [("Negri bodies",
    "Negri bodies are strongly eosinophilic intracellular inclusions in nervous tissue, especially the brain, found "
    "at necropsy of a rabid animal. They are microscopic, not spots in the mouth. Oral lesions of measles are "
    "Koplik spots.",
    "rabies inclusions"),
   ("Exanthem",
    "Exanthem is the erupting red rash of measles on the skin, which follows the oral lesions. The spots inside "
    "the cheek have their own name, Koplik spots. Tell: exanthem is on the skin, Koplik spots are on the mucosa.",
    "rash confused with oral lesions"),
   ("Syncytia",
    "Syncytia are multinucleate giant cells formed when infected cells fuse, seen under the microscope with "
    "paramyxoviruses such as respiratory syncytial virus. Visible spots on the cheek mucosa in measles are Koplik "
    "spots.",
    "microscopic change confused with a sign")],
  ci(26, 24, 36, 19),
  img=IMG + "/l19-fig-05.jpg",
  alt="Close-up photograph inside an open mouth showing the lower teeth and the inner lining of the cheek, with "
      "tiny pale spots on the reddened mucosa and an unlabeled pointer line.",
  slide="Slide 26"),

Q("Measles", IO3,
  "The photograph shows a red rash over a child's back that followed fever, dry cough, conjunctivitis and small oral "
  "lesions. What is the most serious complication of this disease?",
  ("Sclerosing panencephalitis",
   "Correct. This is the measles exanthem after Koplik spots. The most serious complication of measles is subacute "
   "sclerosing panencephalitis (SSPE), a progressive degeneration of the cerebral cortex, white matter and brain "
   "stem that can lead to coma and death in months or years."),
  [("Orchitis and epididymitis",
    "Inflamed testes and epididymis are the complication of mumps in some infected adult males, with rare "
    "sterility. A rash after Koplik spots is measles, whose most serious complication is subacute sclerosing "
    "panencephalitis.",
    "mumps complication"),
   ("Croup and bronchopneumonia",
    "Croup and bronchopneumonia are illnesses caused by parainfluenza in children, and croup also by respiratory "
    "syncytial virus. The rash illness shown is measles, whose most serious complication involves the brain.",
    "respiratory complication of other paramyxoviruses"),
   ("Congenital heart defects",
    "Cardiac abnormalities, ocular lesions and deafness follow congenital rubella after first-trimester infection. "
    "Measles, with Koplik spots then a red rash, has subacute sclerosing panencephalitis as its most serious "
    "complication.",
    "German and red measles confused")],
  ci(26, 24, 27, 22, 21, 28, 42),
  img=IMG + "/l19-fig-06.jpg",
  alt="Photograph of a young child's back and side seen from behind, covered with many small, blotchy red spots "
      "that run together in places.",
  slide="Slide 26"),

Q("Measles", IO3,
  "In subacute sclerosing panencephalitis (SSPE), how does the defective measles virus spread through the brain?",
  ("By cell fusion",
   "Correct. Subacute sclerosing panencephalitis (SSPE) involves a defective virus spreading through the brain by "
   "cell fusion and destroying cells, a progressive degeneration of the cerebral cortex, white matter and brain "
   "stem. Fusion of cells is the same paramyxovirus trait that makes syncytia."),
  [("Up nerves from a bite",
    "Travel from a bite wound into nerve endings, then toward the ganglia, spinal cord and brain, is how rabies "
    "virus reaches the brain. In subacute sclerosing panencephalitis the defective measles virus spreads by cell "
    "fusion.",
    "rabies route"),
   ("Via the bloodstream",
    "Leaking into the blood after multiplying in oropharyngeal and intestinal mucosa describes polioviruses. The "
    "defective measles virus in subacute sclerosing panencephalitis spreads through the brain by cell fusion.",
    "poliovirus spread"),
   ("From salivary glands",
    "The salivary glands are where rabies completes its infection cycle, the last stop, not a route through the "
    "brain. In subacute sclerosing panencephalitis the defective measles virus moves by cell fusion.",
    "rabies cycle endpoint")],
  c(27, 19, 34, 69)),

Q("Measles", IO3,
  "What is the usual course of subacute sclerosing panencephalitis (SSPE) after measles?",
  ("Coma and death in months or years",
   "Correct. Subacute sclerosing panencephalitis (SSPE) is a progressive neurological degeneration of the cerebral "
   "cortex, white matter and brain stem, from a defective virus spreading by cell fusion. It can lead to coma and "
   "death in months or years; it is rare and primarily male."),
  [("Mild illness lasting about 3 days",
    "A mild illness of about 3 days is postnatal rubella, with fever, sore throat, lymphadenopathy and rash. "
    "Subacute sclerosing panencephalitis is progressive and can lead to coma and death in months or years.",
    "rubella course"),
   ("Self-limited, with lasting immunity",
    "Self-limited with likely long-term immunity describes mumps. Subacute sclerosing panencephalitis is the "
    "opposite, a progressive brain degeneration that can end in coma and death over months or years.",
    "mumps course"),
   ("Reduced fertility, rarely sterility",
    "Diminished fertility with rare sterility is the outcome after mumps orchitis in adult males. Subacute "
    "sclerosing panencephalitis is a measles brain complication leading to coma and death in months or years.",
    "mumps complication outcome")],
  c(27, 42, 22)),

Q("Measles", IO4,
  "How is measles transmitted?",
  ("Respiratory aerosols",
   "Correct. Measles is very contagious and is transmitted by respiratory aerosols; humans are its reservoir. The "
   "virus invades the respiratory tract, then causes fever, dry cough, conjunctivitis, Koplik spots and an erupting "
   "red rash."),
  [("Fecal-oral route",
    "The fecal-oral route spreads polio and other enteric viruses, which shed in throat and feces. Measles is very "
    "contagious through respiratory aerosols and invades the respiratory tract first.",
    "enteric route"),
   ("Arthropod vectors",
    "Arthropod vectors such as mosquitoes, ticks, flies and gnats spread the arboviruses. Measles needs no vector: "
    "it is transmitted directly by respiratory aerosols. Tell: a vector bite is not how measles spreads.",
    "arbovirus route"),
   ("Blood contact",
    "Blood contact, through transfusions or needle sharing, transmits hepatitis C virus. Measles spreads far more "
    "easily, by respiratory aerosols, and is very contagious. Tell: measles needs no blood exposure; air is enough.",
    "bloodborne route")],
  c(24, 68, 69, 44, 43)),

Q("Measles", IO5,
  "What kind of vaccine is the MMR (measles, mumps and rubella) vaccine?",
  ("Attenuated viral",
   "Correct. The MMR (measles, mumps and rubella) vaccine is an attenuated viral vaccine. It is the recommended "
   "preventive for measles, and it is used preventively for mumps and for rubella, for which no specific "
   "treatment is available."),
  [("Inactivated viral",
    "An inactivated vaccine is the human diploid cell vaccine (HDCV) given to people after a rabies exposure. The "
    "MMR (measles, mumps and rubella) vaccine is attenuated, not inactivated.",
    "rabies vaccine type"),
   ("Recombinant oral bait",
    "A recombinant oral vaccine in fish meal-based bait packets is used to vaccinate wild animals against rabies. "
    "The MMR (measles, mumps and rubella) vaccine for people is an attenuated viral vaccine.",
    "wildlife rabies vaccine"),
   ("Monoclonal antibody",
    "Monoclonal antibodies are passive immunization given to newborns against respiratory syncytial virus, not a "
    "vaccine at all. The MMR (measles, mumps and rubella) vaccine is an attenuated viral vaccine.",
    "passive immunization confused with vaccine")],
  c(27, 22, 42, 36, 28)),

# ================================================== RESPIRATORY SYNCYTIAL VIRUS (slide 28)
Q("Respiratory syncytial virus", IO3,
  "Which virus is the most prevalent cause of respiratory infection in children 6 months or younger?",
  ("Respiratory syncytial virus",
   "Correct. Respiratory syncytial virus (RSV), also called pneumovirus, is the most prevalent cause of respiratory "
   "infection in children 6 months or younger, who are the most susceptible to serious disease. It produces giant "
   "multinucleate cells (syncytia) and replicates in the nasopharynx."),
  [("Common-cold coronavirus",
    "One group of human coronavirus strains causes the common cold, but it is not named as the leading cause in "
    "young infants. Respiratory infection in children 6 months or younger is most often respiratory syncytial "
    "virus.",
    "other cold virus"),
   ("Parainfluenza virus",
    "Parainfluenza is seen mostly in children and causes colds and croup, but it is the more benign illness. The "
    "most prevalent cause in children 6 months or younger, most at risk of serious disease, is respiratory "
    "syncytial virus.",
    "other paramyxovirus of children"),
   ("Measles morbillivirus",
    "Measles is very contagious and causes a febrile rash illness with Koplik spots, not the commonest infant "
    "respiratory infection. Children 6 months or younger most often get respiratory syncytial virus.",
    "rash illness")],
  c(28, 38, 21, 24)),

Q("Respiratory syncytial virus", IO3,
  "Which other name is used for respiratory syncytial virus (RSV)?",
  ("Pneumovirus",
   "Correct. Respiratory syncytial virus (RSV) is also called pneumovirus, a paramyxovirus spread by the respiratory "
   "route. It infects the respiratory tract and produces giant multinucleate cells (syncytia), which its name "
   "describes."),
  [("Morbillivirus",
    "Morbillivirus is the measles-type virus, the cause of red measles (rubeola). It is a paramyxovirus like "
    "respiratory syncytial virus, but the other name for respiratory syncytial virus is pneumovirus.",
    "measles genus"),
   ("Rubivirus",
    "Rubivirus is the togavirus that causes rubella, German measles, with a loose envelope. It is not a "
    "paramyxovirus. Respiratory syncytial virus is also called pneumovirus. Tell: rubi- pairs with rubella, German measles.",
    "rubella genus"),
   ("Lyssavirus",
    "Lyssavirus is the rhabdovirus genus of rabies, named from lyssa, \"madness.\" Respiratory syncytial virus is "
    "a paramyxovirus also called pneumovirus. Tell: lyssa, madness, points to rabies, not to a respiratory infection.",
    "rabies genus")],
  c(28, 19, 24, 41, 30)),

Q("Respiratory syncytial virus", IO5,
  "How can newborns be given protection against respiratory syncytial virus (RSV)?",
  ("Monoclonal antibodies",
   "Correct. Newborns can receive monoclonal antibodies against respiratory syncytial virus (RSV) as a form of "
   "passive immunization: ready-made antibodies rather than a vaccine. Children 6 months or younger are the most "
   "susceptible to serious disease."),
  [("Attenuated viral vaccine",
    "An attenuated viral vaccine is how measles, mumps and rubella are prevented, through the MMR (measles, mumps "
    "and rubella) vaccine. Newborn protection against respiratory syncytial virus is passive, with monoclonal "
    "antibodies.",
    "MMR vaccine borrowed"),
   ("Inactivated viral vaccine",
    "An inactivated vaccine is the human diploid cell vaccine (HDCV) used after rabies exposure. Newborns are "
    "protected against respiratory syncytial virus passively, by monoclonal antibodies.",
    "rabies vaccine borrowed"),
   ("Recombinant oral vaccine",
    "A recombinant oral vaccine in bait packets vaccinates wild animals against rabies. Newborns receive "
    "monoclonal antibodies against respiratory syncytial virus as passive immunization.",
    "wildlife bait vaccine")],
  c(28, 27, 36)),

Q("Respiratory syncytial virus", IO4,
  "What are the main portals of entry for respiratory syncytial virus (RSV)?",
  ("Nose and eye epithelia",
   "Correct. The epithelia of the nose and eye are the main portals of entry for respiratory syncytial virus (RSV), "
   "and the virus replicates in the nasopharynx. It then causes fever, rhinitis, pharyngitis, otitis and croup."),
  [("Bite or scratch wounds",
    "Bite or scratch wounds are the entry for rabies, which grows at the trauma site before entering nerve "
    "endings. Respiratory syncytial virus enters through the epithelia of the nose and eye.",
    "rabies entry"),
   ("Intestinal mucosa",
    "Mucosal cells of the oropharynx and intestine are where polioviruses adhere after fecal-oral spread. "
    "Respiratory syncytial virus enters through nose and eye epithelia and replicates in the nasopharynx.",
    "poliovirus entry"),
   ("Parotid salivary glands",
    "The parotid salivary glands are the site of painful swelling in mumps, not a portal of entry. Respiratory "
    "syncytial virus enters through the epithelia of the nose and eye. Tell: the parotids swell in mumps; they are not an entry point.",
    "mumps target site")],
  c(28, 34, 69, 22)),

Q("Respiratory syncytial virus", IO3,
  "What is the usual treatment of respiratory syncytial virus (RSV) infection?",
  ("Relieve fever, prevent dehydration",
   "Correct. Treatment of respiratory syncytial virus (RSV) infection is generally to alleviate the symptoms of "
   "fever and to prevent dehydration. Protection for newborns comes beforehand, as monoclonal antibodies, a "
   "passive immunization."),
  [("Oxygen, fluids and steroids",
    "Supplemental oxygen, intravenous fluids and oral and inhaled steroids were the supportive care for severe acute "
    "respiratory syndrome coronavirus 1 (SARS-CoV-1). Respiratory syncytial virus care aims at fever and "
    "dehydration.",
    "SARS supportive care"),
   ("Immune globulin at the wound",
    "Infusing human rabies immune globulin into the wound, with vaccination, is rabies post-exposure treatment. "
    "Respiratory syncytial virus infection is managed by relieving fever and preventing dehydration.",
    "rabies treatment"),
   ("Amantadine or rimantadine",
    "Amantadine and rimantadine are influenza antivirals, and influenza A has developed high resistance to both. "
    "Respiratory syncytial virus treatment is to alleviate fever and prevent dehydration.",
    "influenza antiviral")],
  c(28, 39, 36, 13)),

# ================================================== RABIES (slides 29-36)
Q("Rabies", IO3,
  "Which description fits the rabies virus?",
  ("Enveloped and bullet-shaped",
   "Correct. Rabies virus is a rhabdovirus, genus Lyssavirus, enveloped and distinctly bullet-shaped. Its drawing "
   "shows glycoprotein spikes on the envelope, a matrix protein layer and a coiled nucleocapsid inside."),
  [("Nonenveloped icosahedron",
    "A nonenveloped many-sided capsid is the picornavirus shape, as in poliovirus and hepatitis A virus. The rabies "
    "virus has an envelope and a distinct bullet shape. Tell: the picornavirus has no envelope at all.",
    "picornavirus shape"),
   ("Spherical with a crown",
    "A rounded virus with distinctively spaced envelope spikes forming a crown is a coronavirus. Rabies virus is "
    "enveloped and bullet-shaped, a rhabdovirus. Tell: crown means coronavirus; bullet means rhabdovirus, the rabies family.",
    "coronavirus shape"),
   ("Loose toga-like envelope",
    "A loose envelope, like a toga, is what names the togaviruses, such as rubivirus, the cause of rubella. Rabies "
    "virus is a rhabdovirus, enveloped and distinctly bullet-shaped. Tell: toga means togavirus.",
    "togavirus name")],
  c(30, 32, 18, 38, 41)),

Q("Rabies", IO3,
  "The false-color electron micrograph shows a single virion with one rounded end and one flat end, like a bullet. "
  "Which disease does a virus of this shape cause?",
  ("Rabies",
   "Correct. A distinctly bullet-shaped, enveloped virion is a rhabdovirus, the family of rabies virus, genus "
   "Lyssavirus. Rabies is a slow, progressive zoonotic disease spread by bites, scratches and inhaled saliva "
   "droplets of wild and domestic mammals."),
  [("Measles",
    "Measles is caused by morbillivirus, a paramyxovirus whose envelope carries F spikes that fuse cells. It is not "
    "described as bullet-shaped. The bullet-shaped virion is the rabies virus, a rhabdovirus.",
    "other enveloped virus"),
   ("Rubella",
    "Rubella is caused by rubivirus, a togavirus with a loose envelope like a toga, not a bullet shape. A bullet-"
    "shaped virion with one rounded and one flat end is the rhabdovirus of rabies.",
    "togavirus"),
   ("Mumps",
    "Mumps virus is a paramyxovirus, with glycoprotein and F spikes that fuse cells, and it causes epidemic "
    "parotitis. The bullet-shaped virion shown is the rhabdovirus that causes rabies.",
    "other paramyxovirus")],
  ci(32, 30, 19, 41, 22),
  img=IMG + "/l19-fig-07.jpg",
  alt="False-color electron micrograph of one yellow, oblong virion with one rounded end and one flatter end, "
      "surrounded by a pink halo on a blue background.",
  slide="Slide 32"),

Q("Rabies", IO3,
  "The drawing shows an enveloped virion, rounded at one end and flat at the other, with glycoprotein spikes, a "
  "matrix protein layer and a coiled nucleocapsid. Which virus family does it belong to?",
  ("Rhabdoviridae",
   "Correct. This is the structure of the rabies virus: a bullet-shaped, enveloped rhabdovirus with glycoprotein "
   "spikes, matrix protein and a nucleocapsid. Rabies is family Rhabdoviridae, genus Lyssavirus, from lyssa, "
   "\"madness.\""),
  [("Coronaviridae",
    "Coronaviruses are relatively large, rounded RNA (ribonucleic acid) viruses with distinctively spaced envelope "
    "spikes forming a crown. The bullet-shaped virion with a matrix layer is a rhabdovirus.",
    "coronavirus family"),
   ("Togaviridae",
    "Togaviruses, such as rubivirus, are single-stranded RNA (ribonucleic acid) viruses with a loose envelope, "
    "like a toga. A bullet-shaped virion with glycoprotein spikes is a rhabdovirus.",
    "togavirus family"),
   ("Paramyxoviridae",
    "Paramyxoviruses, such as mumps, measles and respiratory syncytial virus, carry F spikes that fuse cells into "
    "syncytia; they are not drawn as bullets. The bullet-shaped virion is the rabies rhabdovirus.",
    "paramyxovirus family")],
  ci(32, 30, 38, 41, 19, 18),
  img=IMG + "/l19-fig-08.jpg",
  alt="Drawing of a virion shaped like a bullet, rounded on top and flat at the bottom, with labels for "
      "glycoprotein spikes on its surface, a matrix protein layer and a coiled nucleocapsid inside.",
  slide="Slide 32"),

Q("Rabies", IO4,
  "A patient asks which kind of bite can transmit rabies. Which one can?",
  ("A raccoon bite",
   "Correct. Rabies is a zoonotic disease whose primary reservoirs are wild mammals, and both wild and domestic "
   "mammals spread it by bites, scratches and inhaled saliva droplets. Raccoons and feral cats are the main vectors "
   "here in northeast Florida."),
  [("A snake bite",
    "Rabies is not acquired from a snake bite: snake bites are a completely different problem. Rabies reservoirs "
    "are mammals, and a mammal such as a raccoon spreads it by a bite or scratch.",
    "any bite counts"),
   ("A shark bite",
    "Rabies is not acquired from a shark bite; that represents a different set of problems. Rabies spreads from "
    "wild and domestic mammals, such as raccoons and feral cats, by bites and scratches.",
    "any bite counts"),
   ("An insect bite",
    "Rabies is not acquired from an insect bite. Insects carry the arboviruses instead. Rabies comes from mammals, "
    "spread by their bites, scratches and inhaled saliva droplets. Tell: only mammal bites count.",
    "arbovirus route borrowed")],
  c(30, 33, 44)),

Q("Rabies", IO4,
  "Besides bites and scratches, how else can mammals transmit rabies?",
  ("Inhaled saliva droplets",
   "Correct. Rabies can be spread by both wild and domestic mammals through bites, scratches and inhalation of "
   "their saliva droplets. The virus is in saliva because the infection cycle is complete once it replicates in "
   "the host's salivary glands."),
  [("Fecal-oral spread",
    "Fecal-oral spread carries polio, which sheds in throat and feces, and other enteric viruses. Rabies spreads "
    "from mammal saliva, by bites, scratches and inhaled saliva droplets. Tell: rabies is carried in saliva.",
    "enteric route"),
   ("Arthropod vectors",
    "Mosquitoes, ticks, flies and gnats are the arthropod vectors of arboviruses, and rabies is not acquired from "
    "insect bites. Mammals spread rabies by bites, scratches and inhaled saliva droplets.",
    "arbovirus route"),
   ("Blood transfusion",
    "Blood transfusion and needle sharing transmit hepatitis C virus. Rabies spreads from mammal saliva, by "
    "bites, scratches and inhaled saliva droplets. Tell: hepatitis C is the blood-contact virus; rabies is the saliva virus.",
    "bloodborne route")],
  c(30, 34, 68, 44, 43)),

Q("Rabies", IO3,
  "When is the rabies infection cycle considered complete?",
  ("Replication in salivary glands",
   "Correct. Rabies virus grows at the bite or scratch site for about a week, enters nerve endings and advances "
   "toward the ganglia, spinal cord and brain. The infection cycle is considered complete when the virus "
   "replicates in the host's salivary glands, ready to pass on in saliva."),
  [("Arrival in the spinal cord",
    "The spinal cord is a waypoint: from the nerve endings the virus advances toward the ganglia, spinal cord and "
    "brain. The cycle is complete only when the virus replicates in the host's salivary glands.",
    "midpoint taken as end"),
   ("Negri bodies in the brain",
    "Negri bodies are eosinophilic inclusions in nervous tissue, used to diagnose rabies at necropsy. They are a "
    "diagnostic finding, not the end of the cycle, which is replication in the salivary glands.",
    "diagnostic finding taken as cycle end"),
   ("Growth at the wound site",
    "Growth at the trauma site for about a week is the first step, before the virus enters nerve endings. The "
    "cycle is complete when the virus replicates in the host's salivary glands. Tell: first step, not last.",
    "first step taken as end")],
  c(34, 36)),

QO("Rabies", IO3,
   "A patient with rabies has agitation, disorientation, seizures, twitching and fear of water. Which clinical phase "
   "is this?",
   [("Prodromal phase",
     "The prodromal phase comes first, with fever, nausea, vomiting, headache and fatigue, and sometimes pain, "
     "burning or tingling at the wound. Agitation, seizures and hydrophobia mark the next, furious phase.",
     "earlier phase"),
    ("Furious phase",
     "Correct. The furious phase of rabies brings agitation, disorientation, seizures, twitching and hydrophobia, "
     "fear of water, the sign that gave rabies its other name. It follows the prodromal phase and comes before the "
     "dumb phase and coma.",
     None),
    ("Dumb phase",
     "The dumb phase follows the furious phase: the patient is paralyzed and disoriented rather than agitated and "
     "seizing. Seizures, twitching and hydrophobia place this patient in the furious phase.",
     "later phase"),
    ("Coma phase",
     "The coma phase is the last, ending in death, after the dumb phase of paralysis. A patient still agitated and "
     "seizing, with hydrophobia, is in the furious phase. Tell: coma means no seizures.",
     "final phase")],
   1, c(34, 30)),

QO("Rabies", IO3,
   "A patient with rabies, after a period of agitation and seizures, is now paralyzed and disoriented but not yet "
   "comatose. Which clinical phase is this?",
   [("Prodromal phase",
     "The prodromal phase is the start: fever, nausea, vomiting, headache, fatigue, and sometimes tingling at the "
     "wound. Paralysis after the agitated period places this patient in the dumb phase.",
     "earliest phase"),
    ("Furious phase",
     "The furious phase is the agitated period itself: agitation, disorientation, seizures, twitching and "
     "hydrophobia. Paralysis with disorientation after it is the dumb phase. Tell: paralysis comes after the furious phase.",
     "previous phase"),
    ("Dumb phase",
     "Correct. In the dumb phase of rabies the patient is paralyzed and disoriented. It follows the furious phase "
     "of agitation, seizures and hydrophobia, and progresses to the coma phase, resulting in death.",
     None),
    ("Coma phase",
     "The coma phase is the final stage, resulting in death. A patient still disoriented but not comatose, and "
     "paralyzed after the furious period, is in the dumb phase. Tell: this patient is not yet comatose, so the coma phase has not begun.",
     "final phase")],
   2, c(34)),

Q("Rabies", IO6,
  "How is rabies often diagnosed in an animal that bit someone?",
  ("Negri bodies at necropsy",
   "Correct. Rabies is often diagnosed at necropsy of the animal by finding Negri bodies, strongly eosinophilic "
   "intracellular inclusions in nervous tissue, especially in the brain. A bite from a wild or stray animal demands "
   "assessment of the animal."),
  [("Serological testing",
    "Serological testing is the basis of rubella diagnosis, and serology may screen influenza antibody titer. For "
    "rabies, the diagnosis is often made at necropsy of the animal by finding Negri bodies in the brain.",
    "rubella test"),
   ("Exclusion of other agents",
    "Diagnosis by excluding other likely agents is how severe acute respiratory syndrome coronavirus 1 (SARS-CoV-1) "
    "was diagnosed. Rabies is often diagnosed at necropsy of the animal by Negri bodies.",
    "SARS diagnosis"),
   ("Rapid immunofluorescence",
    "Rapid immunofluorescence tests detect influenza A antigens in a pharyngeal specimen. Rabies in a biting animal "
    "is often diagnosed at necropsy, by Negri bodies in nervous tissue. Tell: that test needs a throat specimen.",
    "influenza test")],
  c(36, 42, 13, 39)),

Q("Rabies", IO6,
  "Where are the Negri bodies of rabies found?",
  ("Nervous tissue, mainly brain",
   "Correct. Negri bodies are intracellular inclusions in nervous tissue, especially in the brain, and they are "
   "strongly eosinophilic. Finding them at necropsy of the animal is often how rabies is diagnosed."),
  [("Mucosa inside the cheek",
    "Small lesions on the mucosa inside the cheek are Koplik spots, the oral lesions of measles. Negri bodies are "
    "microscopic inclusions in nervous tissue, especially the brain. Tell: Koplik spots are in the mouth.",
    "Koplik spots confused"),
   ("Nasopharyngeal epithelium",
    "The nasopharynx is where respiratory syncytial virus replicates after entering through nose and eye "
    "epithelia. Negri bodies of rabies are found in nervous tissue, especially in the brain.",
    "respiratory syncytial virus site"),
   ("Parotid salivary glands",
    "Painful swelling of the parotid salivary glands is mumps. In rabies the salivary glands are where the cycle "
    "ends, but Negri bodies are inclusions in nervous tissue, especially the brain.",
    "salivary site confused")],
  c(36, 24, 28, 22, 34)),

Q("Rabies", IO5,
  "A person is bitten by a stray animal suspected of rabies. Which treatment gives passive and active "
  "post-exposure immunization?",
  ("Immune globulin plus vaccine",
   "Correct. Rabies treatment is passive and active post-exposure immunization: the wound is infused with human "
   "rabies immune globulin (HRIG) and gamma globulin, the passive part, and the person is vaccinated with the "
   "inactivated human diploid cell vaccine (HDCV), the active part, along with meticulous wound care."),
  [("Monoclonal antibodies alone",
    "Monoclonal antibodies alone are passive immunization only, the protection given to newborns against "
    "respiratory syncytial virus. Rabies post-exposure treatment adds active vaccination to the immune globulin.",
    "passive part only"),
   ("Attenuated vaccine alone",
    "An attenuated vaccine alone is active immunization only, as with the MMR (measles, mumps and rubella) vaccine. "
    "Rabies treatment combines immune globulin in the wound with an inactivated vaccine.",
    "active part only"),
   ("Oral bait vaccine",
    "The recombinant oral vaccine in fish meal-based bait packets is for wild animals, as a control measure. A "
    "bitten person gets human rabies immune globulin plus the human diploid cell vaccine.",
    "wildlife vaccine")],
  c(36, 28, 27)),

Q("Rabies", IO5,
  "What type of vaccine is the human diploid cell vaccine (HDCV) given after a rabies exposure?",
  ("Inactivated",
   "Correct. The human diploid cell vaccine (HDCV) is an inactivated vaccine, given in a series of doses with "
   "boosters as the active part of rabies post-exposure immunization. The passive part is human rabies immune "
   "globulin infused into the wound."),
  [("Attenuated",
    "Attenuated viral vaccines are used against measles, mumps and rubella, as the MMR (measles, mumps and rubella) "
    "vaccine. The rabies human diploid cell vaccine is inactivated. Tell: attenuated is the MMR type.",
    "MMR vaccine type"),
   ("Recombinant oral",
    "A recombinant oral vaccine is the rabies vaccine put into bait for wild animals. The human diploid cell "
    "vaccine given to people after exposure is an inactivated vaccine. Tell: recombinant oral bait is for wild animals only.",
    "wildlife vaccine type"),
   ("Monoclonal antibody",
    "A monoclonal antibody is passive immunization, as given to newborns against respiratory syncytial virus. The "
    "human diploid cell vaccine is an inactivated vaccine, the active part of rabies treatment.",
    "passive immunization")],
  c(36, 27, 28)),

Q("Rabies", IO5,
  "Which method is used to vaccinate wild animals against rabies?",
  ("Recombinant vaccine in bait",
   "Correct. A recombinant oral vaccine is incorporated into bait for wild animals: fish meal-based packets called "
   "Raboral. It joins the other control measures of vaccinating domestic animals, eliminating strays and ferals, "
   "and strict quarantine."),
  [("Human diploid cell vaccine",
    "The human diploid cell vaccine (HDCV) is the inactivated vaccine given to people after a rabies exposure. "
    "Wild animals are vaccinated with a recombinant oral vaccine in bait. Tell: it is given to people.",
    "human vaccine borrowed"),
   ("Rabies immune globulin",
    "Human rabies immune globulin is infused into a bitten person's wound as passive immunization. Wild animals "
    "are reached with a recombinant oral vaccine hidden in fish meal-based bait.",
    "human passive treatment"),
   ("Monoclonal antibodies",
    "Monoclonal antibodies are passive immunization for newborns against respiratory syncytial virus. Wild animals "
    "are vaccinated against rabies with a recombinant oral vaccine in bait packets.",
    "wrong virus")],
  c(36, 28)),

# ================================================== CORONAVIRUSES (slides 37-40)
Q("Coronaviruses", IO3,
  "Which feature gives coronaviruses their name?",
  ("Crown of envelope spikes",
   "Correct. Coronaviruses are relatively large RNA (ribonucleic acid) viruses with distinctively spaced spikes on "
   "their envelopes, forming a crown. They are commonly found in domesticated mammals, and three main types infect "
   "humans."),
  [("Loose, toga-like envelope",
    "A loose envelope, like a toga, names the togaviruses, such as rubivirus, which causes rubella. Coronaviruses "
    "are named for the crown of distinctively spaced spikes on their envelopes.",
    "togavirus name"),
   ("Bullet-shaped envelope",
    "A distinctly bullet-shaped envelope marks the rhabdoviruses, such as rabies virus. Coronaviruses are named for "
    "the crown formed by spaced spikes on their envelopes. Tell: bullet means rabies, crown means corona.",
    "rhabdovirus shape"),
   ("Fusion of cells to syncytia",
    "Fusion of infected cells into multinucleate syncytia is what respiratory syncytial virus is named for. "
    "Coronaviruses take their name from the crown of spaced envelope spikes. Tell: syncytial is in the virus name.",
    "respiratory syncytial virus name")],
  c(38, 41, 30, 19, 28)),

Q("Coronaviruses", IO3,
  "Besides severe acute respiratory syndrome and an enteric group, what does the third main type of human "
  "coronavirus cause?",
  ("Common cold",
   "Correct. Three main types of human coronavirus have been characterized: one group of strains causes the "
   "common cold, there is an enteric group, and severe acute respiratory syndrome coronavirus 1 (SARS-CoV-1) is "
   "the third, with airborne or droplet spread."),
  [("Croup",
    "Croup is caused by parainfluenza and by respiratory syncytial virus, both paramyxoviruses. It is not listed "
    "for a human coronavirus group. The third main coronavirus type causes the common cold.",
    "paramyxovirus illness"),
   ("Parotitis",
    "Parotitis, painful swelling of the parotid salivary glands, is mumps, a paramyxovirus infection. One group of "
    "human coronavirus strains causes the common cold instead. Tell: parotitis is mumps, not a coronavirus illness.",
    "mumps illness"),
   ("Hydrophobia",
    "Hydrophobia is a sign of the furious phase of rabies, a rhabdovirus infection of the nervous system. The human "
    "coronavirus group besides the enteric group and severe acute respiratory syndrome causes the common cold.",
    "rabies sign")],
  c(38, 21, 28, 22, 34)),

Q("Coronaviruses", IO4,
  "How was severe acute respiratory syndrome coronavirus 1 (SARS-CoV-1) transmitted?",
  ("Infectious droplets",
   "Correct. Severe acute respiratory syndrome coronavirus 1 (SARS-CoV-1) was transmitted through droplets or "
   "direct contact with infectious droplets, and spread to 33 countries before it vanished. It caused fever, "
   "body aches and malaise, sometimes with breathing problems."),
  [("Fecal-oral route",
    "The fecal-oral route spreads polio, which sheds in throat and feces. Severe acute respiratory syndrome "
    "coronavirus 1 spread through droplets or direct contact with infectious droplets.",
    "enteric route"),
   ("Arthropod vectors",
    "Arthropod vectors such as mosquitoes and ticks spread the arboviruses. Severe acute respiratory syndrome "
    "coronavirus 1 needed no vector: it spread through infectious droplets. Tell: SARS spreads person to person.",
    "arbovirus route"),
   ("Animal bites",
    "Bites and scratches of wild and domestic mammals spread rabies. Severe acute respiratory syndrome coronavirus "
    "1 spread through droplets or direct contact with infectious droplets. Tell: bites mean rabies.",
    "rabies route")],
  c(39, 38, 69, 44, 30)),

Q("Coronaviruses", IO6,
  "How was severe acute respiratory syndrome coronavirus 1 (SARS-CoV-1) infection diagnosed?",
  ("Excluding other likely agents",
   "Correct. Diagnosis of severe acute respiratory syndrome coronavirus 1 (SARS-CoV-1) relied on exclusion of other "
   "likely agents, since its fever, body aches and malaise, with or without respiratory symptoms, overlap other "
   "infections. Treatment was supportive care."),
  [("Serological testing",
    "Serological testing is the basis of diagnosis for rubella. Severe acute respiratory syndrome coronavirus 1 "
    "was diagnosed by excluding other likely agents. Tell: serology has a positive result to find; SARS diagnosis was by ruling other agents out.",
    "rubella test"),
   ("Negri bodies at necropsy",
    "Negri bodies, eosinophilic inclusions in brain tissue found at necropsy of the animal, diagnose rabies. "
    "Severe acute respiratory syndrome coronavirus 1 was diagnosed by exclusion of other likely agents.",
    "rabies test"),
   ("Rapid immunofluorescence",
    "Rapid immunofluorescence tests detect influenza A antigens in a pharyngeal specimen. Severe acute respiratory "
    "syndrome coronavirus 1 diagnosis relied on excluding other likely agents.",
    "influenza test")],
  c(39, 42, 36, 13)),

Q("Coronaviruses", IO3,
  "What was the treatment for severe acute respiratory syndrome coronavirus 1 (SARS-CoV-1) infection?",
  ("Oxygen, fluids and steroids",
   "Correct. Treatment of severe acute respiratory syndrome coronavirus 1 (SARS-CoV-1) was supportive care: "
   "supplemental oxygen, intravenous fluids, and oral and inhaled steroids. Severe cases could progress to "
   "respiratory distress and death."),
  [("Immune globulin and vaccine",
    "Immune globulin in the wound plus an inactivated vaccine is rabies post-exposure treatment. Severe acute "
    "respiratory syndrome coronavirus 1 was treated with supportive care: oxygen, intravenous fluids and steroids.",
    "rabies treatment"),
   ("Amantadine or rimantadine",
    "Amantadine and rimantadine are influenza antivirals, to which influenza A is now highly resistant. Severe "
    "acute respiratory syndrome coronavirus 1 was managed with oxygen, intravenous fluids and steroids.",
    "influenza antiviral"),
   ("Monoclonal antibodies",
    "Monoclonal antibodies are passive immunization for newborns against respiratory syncytial virus. Severe acute "
    "respiratory syndrome coronavirus 1 treatment was supportive: oxygen, fluids and steroids.",
    "respiratory syncytial virus prevention")],
  c(39, 36, 13, 28)),

Q("Coronaviruses", IO3,
  "The drawing shows a rounded enveloped virus covered in evenly spaced spikes (S1 and S2), with nucleocapsid, "
  "membrane and envelope proteins around positive-sense single-stranded RNA (ribonucleic acid). Which human "
  "receptor does it bind?",
  ("ACE-2 (angiotensin-converting enzyme 2)",
   "Correct. The crown of spaced spikes marks a coronavirus, and this one binds ACE-2 (angiotensin-converting enzyme "
   "2) receptors in humans. Its labeled parts are the S1 and S2 spike, nucleocapsid, membrane and envelope "
   "proteins, and a positive-sense single-stranded RNA (ribonucleic acid) genome."),
  [("CD-4 (cluster of differentiation 4) marker",
    "Human immunodeficiency virus can only infect cells with the CD-4 (cluster of differentiation 4) marker plus a "
    "co-receptor, such as T-helper cells. The crowned coronavirus drawn here binds ACE-2 (angiotensin-converting "
    "enzyme 2) receptors.",
    "HIV receptor"),
   ("Oropharyngeal and gut mucosal receptors",
    "Polioviruses adhere to receptors of mucosal cells in the oropharynx and intestine after fecal-oral spread. "
    "This crowned virus is a coronavirus, which binds ACE-2 (angiotensin-converting enzyme 2) receptors in humans.",
    "poliovirus receptor"),
   ("Hemagglutinin-bound respiratory cells",
    "Hemagglutinin is the influenza spike that binds host respiratory cells, its key virulence factor. The virus "
    "drawn here, with S1 and S2 spikes, is a coronavirus that binds ACE-2 (angiotensin-converting enzyme 2).",
    "influenza binding")],
  ci(40, 38, 52, 69, 7),
  img=IMG + "/l19-fig-09.jpg",
  alt="Drawing of a round virus cut open, covered in evenly spaced club-shaped spikes, with labels for spike "
      "(S1 & S2), nucleocapsid (N), membrane (M), envelope (E) and ssRNA (+).",
  slide="Slide 40"),

Q("Coronaviruses", IO3,
  "The drawing shows a rounded enveloped virus with evenly spaced club-shaped spikes forming a crown, around "
  "positive-sense single-stranded RNA (ribonucleic acid). Which virus group is it?",
  ("Coronaviruses",
   "Correct. Coronaviruses are relatively large RNA (ribonucleic acid) viruses with distinctively spaced spikes on "
   "their envelopes, a crown. This drawing labels the spike (S1 and S2), nucleocapsid, membrane and envelope "
   "proteins and a positive-sense single-stranded genome; it binds ACE-2 (angiotensin-converting enzyme 2) in "
   "humans."),
  [("Rhabdoviruses",
    "Rhabdoviruses, such as rabies virus, are enveloped and distinctly bullet-shaped, rounded at one end and flat "
    "at the other. A round virus with a crown of spaced spikes is a coronavirus.",
    "rhabdovirus shape"),
   ("Togaviruses",
    "Togaviruses, such as rubivirus, are single-stranded RNA (ribonucleic acid) viruses named for a loose envelope "
    "like a toga, not a crown of spikes. The crowned virus is a coronavirus.",
    "togavirus"),
   ("Paramyxoviruses",
    "Paramyxoviruses, such as measles, mumps and respiratory syncytial virus, are named for F spikes that fuse "
    "cells into syncytia, not a crown. The evenly spaced spike crown marks a coronavirus.",
    "paramyxovirus")],
  ci(40, 38, 30, 41, 19),
  img=IMG + "/l19-fig-09.jpg",
  alt="Drawing of a round virus cut open, covered in evenly spaced club-shaped spikes, with labels for spike "
      "(S1 & S2), nucleocapsid (N), membrane (M), envelope (E) and ssRNA (+).",
  slide="Slide 40"),

# ================================================== RUBELLA (slides 41-42)
Q("Rubella", IO3,
  "Which disease is caused by rubivirus, a togavirus?",
  ("German measles",
   "Correct. Rubivirus, a togavirus (single-stranded RNA, ribonucleic acid, with a loose envelope, a \"toga\"), "
   "causes rubella, which is German measles. German measles is a different disease from the red measles (rubeola) "
   "caused by morbillivirus."),
  [("Red measles",
    "Red measles, also called rubeola, is caused by morbillivirus, a paramyxovirus, and differs from German "
    "measles. Rubivirus causes rubella, German measles. Tell: rubi- pairs with rubella.",
    "red and German measles confused"),
   ("Epidemic parotitis",
    "Epidemic parotitis is mumps, a paramyxovirus infection with painful parotid swelling. Rubivirus, a togavirus, "
    "causes rubella, also known as German measles. Tell: parotitis means swollen parotid glands, which is mumps, not a rash illness.",
    "mumps"),
   ("Hydrophobia",
    "Hydrophobia is another name for rabies, caused by a bullet-shaped rhabdovirus of genus Lyssavirus. Rubivirus, "
    "the togavirus, causes rubella, German measles. Tell: hydrophobia, fear of water, is the furious phase of rabies.",
    "rabies")],
  c(41, 24, 22, 30)),

QO("Rubella", IO3,
   "Rubella in pregnancy is most likely to cause miscarriage or multiple serious defects when infection occurs at "
   "which time?",
   [("First trimester",
     "Correct. Congenital rubella from infection during the first trimester is the most likely to induce "
     "miscarriage or multiple serious defects, such as cardiac abnormalities, ocular lesions, deafness, and mental "
     "and physical retardation.",
     None),
    ("Second trimester",
     "The second trimester is not the period singled out. Congenital rubella is most likely to cause miscarriage "
     "or multiple serious defects after infection in the first trimester. Tell: first trimester is the stated window.",
     "later trimester"),
    ("Third trimester",
     "Late pregnancy is not the highest-risk time. Infection during the first trimester is most likely to induce "
     "miscarriage or defects such as cardiac abnormalities, ocular lesions and deafness.",
     "latest trimester"),
    ("During birth",
     "Infection during birth is a route for human immunodeficiency virus, along with in utero infection and breast "
     "feeding. Congenital rubella defects are most likely after first-trimester infection.",
     "HIV perinatal route")],
   0, c(42, 54)),

Q("Rubella", IO3,
  "A newborn whose mother had a mild rash illness early in pregnancy has cardiac abnormalities and ocular lesions. "
  "Which other defect fits this infection?",
  ("Deafness",
   "Correct. This is congenital rubella: infection during the first trimester is most likely to induce miscarriage "
   "or multiple serious defects, including cardiac abnormalities, ocular lesions, deafness, and mental and physical "
   "retardation."),
  [("Parotitis",
    "Parotitis, painful swelling of the parotid glands, is mumps, an infection of children and adults, not a "
    "congenital defect. Heart and eye defects after maternal rash early in pregnancy fit congenital rubella, with "
    "deafness.",
    "mumps sign"),
   ("Croup",
    "Croup is a respiratory illness from parainfluenza or respiratory syncytial virus, not a birth defect. "
    "Congenital rubella adds deafness to cardiac abnormalities and ocular lesions. Tell: croup is an illness, not a defect.",
    "respiratory illness"),
   ("Panencephalitis",
    "Subacute sclerosing panencephalitis is the late measles complication of brain degeneration, not a congenital "
    "rubella defect. Congenital rubella gives cardiac and ocular lesions with deafness.",
    "measles complication")],
  c(42, 22, 21, 28, 27)),

Q("Rubella", IO3,
  "A young adult has malaise, fever, sore throat, swollen lymph nodes and a rash, all mild and gone in about 3 days. "
  "Which virus is the most likely cause?",
  ("Rubella virus",
   "Correct. Postnatal rubella brings malaise, fever, sore throat, lymphadenopathy and a rash, and it is generally "
   "mild, lasting about 3 days. Most reported cases are adolescents and young adults, matching this patient."),
  [("Measles virus",
    "Measles is very contagious and adds dry cough, conjunctivitis, Koplik spots in the mouth and an erupting red "
    "rash, with a risk of subacute sclerosing panencephalitis. A mild 3-day illness with lymphadenopathy fits "
    "rubella.",
    "German and red measles confused"),
   ("Mumps virus",
    "Mumps causes fever, muscle pain and malaise followed by swelling of the parotid glands in the cheeks, not a "
    "rash with lymphadenopathy. The mild 3-day rash illness of a young adult is postnatal rubella.",
    "other childhood vaccine disease"),
   ("Parainfluenza virus",
    "Parainfluenza is a benign illness seen mostly in children: a minor cold, bronchitis, bronchopneumonia or "
    "croup, without a rash. A young adult with rash and lymphadenopathy for about 3 days fits rubella.",
    "benign respiratory illness")],
  c(42, 41, 24, 22, 21)),

Q("Rubella", IO6,
  "How is rubella diagnosed?",
  ("Serological testing",
   "Correct. Rubella diagnosis is based on serological testing. No specific treatment is available, but the "
   "attenuated MMR (measles, mumps and rubella) vaccine is used preventively against this togavirus infection."),
  [("Excluding other agents",
    "Exclusion of other likely agents was how severe acute respiratory syndrome coronavirus 1 (SARS-CoV-1) was "
    "diagnosed. Rubella has a positive test: diagnosis is based on serological testing.",
    "SARS diagnosis"),
   ("Brain tissue at necropsy",
    "Examining brain tissue at necropsy for eosinophilic Negri bodies is how rabies is often diagnosed in the "
    "animal. Rubella is diagnosed by serological testing. Tell: necropsy and Negri bodies belong to rabies; rubella is diagnosed with serology.",
    "rabies diagnosis"),
   ("Antigen immunofluorescence",
    "Rapid immunofluorescence tests detect influenza A antigens in a pharyngeal specimen. Rubella diagnosis is based "
    "on serological testing. Tell: a pharyngeal antigen test is the influenza test, and serology is the rubella test, the one used here.",
    "influenza test")],
  c(42, 39, 36, 13)),

Q("Rubella", IO4,
  "How is rubella transmitted?",
  ("Contact with respiratory secretions",
   "Correct. Rubella, an endemic togavirus disease, is transmitted through contact with respiratory secretions. "
   "Most reported cases are adolescents and young adults, and infection during the first trimester can lead to "
   "congenital rubella."),
  [("Fecally contaminated food or water",
    "Food or water contaminated with feces spreads fecal-oral viruses such as polio and hepatitis A. Rubella is "
    "transmitted through contact with respiratory secretions. Tell: fecal-oral spread belongs to the enteric viruses, not to rubella.",
    "enteric route"),
   ("Bites of infected arthropod vectors",
    "Bites of mosquitoes, ticks, flies and gnats spread the arthropod-borne viruses. Rubella spreads through contact "
    "with respiratory secretions, with no vector. Tell: arthropod-borne viruses need a vector; rubella spreads person to person.",
    "arbovirus route"),
   ("Transfusion of contaminated blood",
    "Blood transfusions and needle sharing spread hepatitis C virus. Rubella is transmitted through contact with "
    "respiratory secretions. Tell: hepatitis C is the bloodborne virus here, while rubella spreads by respiratory secretions from person to person.",
    "bloodborne route")],
  c(41, 42, 68, 44, 43)),

Q("Rubella", IO3,
  "In which group are most reported rubella cases?",
  ("Adolescents and young adults",
   "Correct. Rubella is an endemic disease, and most reported cases are adolescents and young adults. Postnatal "
   "rubella is mild, with malaise, fever, sore throat, lymphadenopathy and a rash lasting about 3 days."),
  [("Infants 6 months or younger",
    "Children 6 months or younger are the group in which respiratory syncytial virus is the most prevalent cause "
    "of respiratory infection. Most reported rubella cases are adolescents and young adults.",
    "respiratory syncytial virus group"),
   ("Older adults with comorbidity",
    "Older adults with comorbidities such as emphysema or diabetes are at greatest risk from respiratory syncytial "
    "virus. Most reported rubella cases are adolescents and young adults. Tell: the risk group is for respiratory syncytial virus.",
    "respiratory syncytial virus risk group"),
   ("Young children",
    "Young children are where parainfluenza is seen mostly. Rubella differs: most reported cases are adolescents "
    "and young adults. Tell: parainfluenza is seen mostly in children, while rubella cases are mostly older: adolescents and young adults.",
    "parainfluenza group")],
  c(41, 42, 28, 21)),
]

CLUSTERS_B = [
    # the two measles-name items answer each other (rubeola = red measles; rubivirus = German measles)
    (1, ["Which virus causes red measles", "Which name refers to the same disease", "Which disease is caused by rubivirus"]),
    # epidemic parotitis and the mumps photograph share the key disease and explanation facts
    (1, ["Which disease is also called epidemic parotitis", "The photograph shows a crying child"]),
    # the two subacute sclerosing panencephalitis course/spread items and the rash photograph name the complication
    (1, ["The photograph shows a red rash", "What is the usual course of subacute"]),
    # the two rabies pictures ask the same shape from two directions; the text shape item answers them
    (1, ["The false-color electron micrograph", "The drawing shows an enveloped virion", "Which description fits the rabies virus"]),
    # Negri body diagnosis and location answer each other
    (1, ["How is rabies often diagnosed", "Where are the Negri bodies"]),
    # rabies vaccine items: the HDCV type item and the post-exposure item answer each other
    (1, ["A person is bitten by a stray animal", "What type of vaccine is the human diploid"]),
    # the two coronavirus drawing items share one picture
    (1, ["The drawing shows a rounded enveloped virus covered", "The drawing shows a rounded enveloped virus with"]),
    # coronavirus name item answers the picture family item
    (1, ["Which feature gives coronaviruses their name", "The drawing shows a rounded enveloped virus with"]),
    # the two rabies transmission items
    (1, ["A patient asks which kind of bite", "Besides bites and scratches"]),
    # congenital rubella timing and defect items
    (1, ["Rubella in pregnancy is most likely", "A newborn whose mother had a mild rash"]),
]
