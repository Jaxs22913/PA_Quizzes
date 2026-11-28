# -*- coding: utf-8 -*-
# Microbiology Exam 3, Lecture 19 — RNA Viruses of Medical Importance (Dr. Fair, 20 November 2026), pool D: the
# NONENVELOPED RNA viruses and the prions, slides 65-84: Table 25.1 (65, 78: nonenveloped single-stranded
# picornaviruses and caliciviruses; nonenveloped double-stranded reoviruses), the picornavirus genera (66),
# poliovirus and poliomyelitis (67-70), nonpolio enteroviruses (71), hepatitis A (72-73), rhinovirus (74, 76),
# caliciviruses / Norwalk agent (77), reoviruses and rotavirus (79), prions and spongiform encephalopathies
# (80-84, Table 25.5 on 81).
#
# FROM THE VISIBLE SLIDES ONLY (text and pictures; speaker notes not used). Picture-only content used: slide 65/78
# Table 25.1 (picornaviruses and caliciviruses = nonenveloped, single-stranded; reoviruses = nonenveloped,
# double-stranded; no enveloped double-stranded RNA group; retroviruses = single-stranded genome encoding reverse
# transcriptase; orthomyxoviruses = segmented); slide 68 (a) picornavirus drawing: capsid around an RNA core, no
# envelope; slide 68 diagram (fecal-oral path, drink -> throat -> intestine -> spinal cord), used only to support
# the text on 69; slide 81 Table 25.5 (withstand autoclaving; no virus morphology in electron microscopy of infected
# brain; not integrated into host nucleic acid; proteinaceous; no inflammatory reaction or cytopathic effects; no
# antibody formation; vacuoles and abnormal fibers in the brain; transmitted only by close, direct contact with
# infected tissues and secretions); slide 84 (b) spongiform lesions (vacuoles) in brain tissue.
# Picture items: l19-fig-10 (slide 68 picornavirus capsid drawing + micrograph), l19-fig-11 (slide 84 (b)).
#
# Four options throughout. KEYS ARE WRITTEN SHORT ON PURPOSE — detail lives in the explanation. Every key authored
# at position 0 with the only "Correct." opener; `mis` names each distractor's misconception.
#
# HELD, and why:
#   - slide 67 dates, places and counts (at least 30 countries, 2000, Rockland County 2022, Pakistan/Afghanistan),
#     slide 70 "eradication anticipated in 2017", slide 74 "more than 110 serotypes", slide 77 "one-third of all
#     viral gastroenteritis", slide 83 "median age at death 28", "late 1990s", slide 80 Prusiner/Nobel 1997:
#     dates, counts, percentages and names are never keyed (may appear in explanations).
#   - slide 75 cartoon; slide 76 "favorite cold remedy" prompt; Kleenex brand: not keyed.
#   - slide 66 aphthovirus (foot-and-mouth disease of cloven-footed animals): animal disease, used only as a
#     distractor.
#   - nonpolio enterovirus paralysis/aseptic meningitis/encephalitis: slide says "rare cases"; never keyed as the
#     usual illness, only named as rare.
#   - prion "transmitted only by close, direct contact" (Table 25.5) — see CONFLICTS; no item keys "direct only".
#   - hepatitis A vaccine type: slide 73 says "inactivated or attenuated"; keyed as written, no item asks which one
#     is used.
# CONFLICTS:
#   - Table 25.5 (slide 81) "transmitted only by close, direct contact with infected tissues and secretions" against
#     slide 82 "direct or indirect contact" and slide 83 (variant disease from eating meat of cattle with bovine
#     spongiform encephalopathy): no item asks direct versus indirect; the transmission items key corneal grafts /
#     cattle meat, both stated outright.
#   - Table 25.1 (slides 65/78) labels the arenavirus example "California encephalitis": outside this range, unused.
#   - Slide 66 lists "HepA virus" under the genus Enterovirus; slide 72 calls it a "cubical picornavirus": both are
#     consistent (an enterovirus is a picornavirus), so the genus item keys Enterovirus.
# SPELLING: "Calciviruses" (slides 65, 66, 77, 78) -> caliciviruses; "mis-folding" -> misfolding; US spelling
#   throughout. "HepA/HepB/HepC" written as hepatitis A/B/C; "US" written out; prion protein written
#   "prion protein (PrP)" where used.
from micro_l19_common import *

POOL_D = [

# ================================================================ PICORNAVIRUSES (slides 65, 66, 68, 78)
Q("Picornaviruses", IO3,
  "Which picornavirus genus infects the heart and brain?",
  ("Cardiovirus",
   "Correct. The picornaviruses (small viruses with a small ribonucleic acid (RNA) genome) include the genera "
   "Enterovirus, Rhinovirus, Cardiovirus and Aphthovirus, and Cardiovirus is the one described as infecting the "
   "heart and brain. The name itself carries the tell: "
   "cardio for heart."),
  [("Aphthovirus",
    "Aphthovirus is the picornavirus genus behind foot-and-mouth disease in cloven-footed animals, not a heart "
    "and brain infection. The heart-and-brain genus is Cardiovirus; aphthovirus is the animal-hoof-and-mouth one.",
    "adjacent genus (animal disease)"),
   ("Rhinovirus",
    "Rhinovirus is the picornavirus genus that is one of the causative agents of the common cold, growing best at "
    "33 °C in the nasal cavities. Heart and brain infection belongs to Cardiovirus; rhino points to the nose.",
    "adjacent genus (common cold)"),
   ("Enterovirus",
    "Enterovirus is the genus that holds poliovirus, hepatitis A virus and the coxsackieviruses, which enter "
    "through the gut. The genus described as infecting heart and brain is Cardiovirus, a separate picornavirus "
    "genus.",
    "adjacent genus (poliovirus group)")],
  c(66)),

Q("Picornaviruses", IO3,
  "Hepatitis A virus belongs to which picornavirus genus?",
  ("Enterovirus",
   "Correct. The Enterovirus genus of the picornaviruses holds poliovirus, hepatitis A virus and the "
   "coxsackieviruses. Hepatitis A virus is a cubical picornavirus spread by the fecal-oral route that multiplies "
   "in the small intestine, fitting the gut-entry enterovirus group."),
  [("Cardiovirus",
    "Cardiovirus is the picornavirus genus that infects the heart and brain. Hepatitis A virus is listed with "
    "poliovirus and the coxsackieviruses under Enterovirus, and it targets the liver after multiplying in the "
    "small intestine.",
    "adjacent genus (heart and brain)"),
   ("Rhinovirus",
    "Rhinovirus is the common-cold genus, sensitive to acid and growing best at 33 °C in the nose. Hepatitis A "
    "virus is relatively acid-resistant and fecal-oral, which places it with poliovirus in the Enterovirus genus.",
    "adjacent genus (common cold)"),
   ("Aphthovirus",
    "Aphthovirus causes foot-and-mouth disease in cloven-footed animals, not human hepatitis. Hepatitis A virus "
    "sits in the Enterovirus genus alongside poliovirus and the coxsackieviruses.",
    "adjacent genus (animal disease)")],
  c(66, 72)),

Q("Picornaviruses", IO3,
  "How are the picornaviruses classed by envelope and genome?",
  ("Nonenveloped, single-stranded",
   "Correct. In the ribonucleic acid (RNA) virus chart, picornaviruses (polio, hepatitis A) sit with the "
   "caliciviruses under nonenveloped viruses with a single-stranded genome. Poliovirus is described as a naked "
   "capsid, which is what nonenveloped means."),
  [("Nonenveloped, double-stranded",
    "Nonenveloped double-stranded is the reovirus class (rotavirus diarrhea), the unusual double-stranded RNA "
    "(ribonucleic acid) group. Picornaviruses share the nonenveloped branch but carry a single-stranded genome.",
    "reovirus class"),
   ("Enveloped, single-stranded",
    "Enveloped single-stranded is the class of influenza, measles, rabies and the other enveloped RNA "
    "(ribonucleic acid) viruses. Poliovirus is a naked capsid with no envelope, so picornaviruses are "
    "nonenveloped.",
    "enveloped group"),
   ("Enveloped, double-stranded",
    "No ribonucleic acid (RNA) virus group in the chart is enveloped and double-stranded; the only "
    "double-stranded group, the reoviruses, is nonenveloped. Picornaviruses are nonenveloped and single-stranded.",
    "nonexistent class")],
  c(65, 67, 78)),

Q("Picornaviruses", IO3,
  "The drawing shows a many-sided capsid around a coiled ribonucleic acid (RNA) core with nothing outside the "
  "capsid; the micrograph shows many small round particles. How is this virus covered?",
  ("Naked capsid, no envelope",
   "Correct. The drawing is the typical picornavirus: a capsid enclosing an RNA (ribonucleic acid) core and no "
   "outer membrane. Poliovirus is described as exactly this, a naked capsid, and that bare capsid is what lets it "
   "resist acid, bile and detergents."),
  [("Envelope with spikes",
    "An envelope with spikes would show as an outer membrane studded with projections around the capsid, as in "
    "the enveloped RNA (ribonucleic acid) viruses such as influenza. Nothing lies outside this capsid, so it is a "
    "naked capsid.",
    "enveloped virus picture"),
   ("Envelope without spikes",
    "A smooth envelope would still appear as a membrane layer outside the capsid. The drawing shows only the "
    "capsid around the RNA (ribonucleic acid) core, so the virus is nonenveloped, which picornaviruses are.",
    "envelope assumed"),
   ("Head-and-tail capsid",
    "A head-and-tail build with a sheath and fibers is the complex capsid of bacteriophages. This drawing is a "
    "single many-sided capsid with no tail, the nonenveloped picornavirus shape.",
    "phage shape")],
  ci(68, 67), img=IMG + "/l19-fig-10.jpg",
  alt="Drawing of a many-sided geometric shell with a coiled line inside, labeled capsid and RNA core, above a "
      "dark micrograph of many small, round, yellow-orange particles packed together.",
  slide="Slide 68"),

Q("Picornaviruses", IO3,
  "The drawing shows a poliovirus-type particle: a bare many-sided capsid around a ribonucleic acid (RNA) core, "
  "with no envelope. What does this structure allow when the virus is swallowed?",
  ("Surviving stomach acid",
   "Correct. Poliovirus is a naked capsid resistant to acid, bile and detergents, so it can survive stomach acids "
   "when ingested. It seems counterintuitive, but these nonenveloped viruses are very hardy survivors, which suits "
   "fecal-oral spread."),
  [("Being destroyed by bile",
    "Bile does not destroy this virus: poliovirus is resistant to acid, bile and detergents. The bare capsid in "
    "the drawing is what makes it a hardy survivor in the gut, the opposite of being broken down there.",
    "reversed property"),
   ("Spreading by droplets",
    "Droplets are a lesser route for rhinovirus, which is acid-sensitive. Poliovirus, with this hardy naked "
    "capsid, is transmitted by the fecal-oral route and survives the stomach on the way to the intestine.",
    "wrong route"),
   ("Hiding in host genes",
    "Integration into host deoxyribonucleic acid (DNA) is not described for poliovirus. Its naked capsid matters "
    "because it resists acid, bile and detergents, letting the swallowed virus reach the intestine intact.",
    "integration confused")],
  ci(68, 67), img=IMG + "/l19-fig-10.jpg",
  alt="Drawing of a many-sided geometric shell with a coiled line inside, labeled capsid and RNA core, above a "
      "dark micrograph of many small, round, yellow-orange particles packed together.",
  slide="Slide 68"),

# ================================================================ POLIOVIRUS (slides 67-70)
Q("Poliovirus", IO4,
  "By which route is poliovirus transmitted?",
  ("Fecal-oral",
   "Correct. Polio is transmitted by the fecal-oral route: the virus is swallowed, adheres to mucosal cells of the "
   "oropharynx and intestine, multiplies, and is shed in throat secretions and feces. Its naked capsid survives "
   "stomach acid, which suits this route."),
  [("Respiratory droplets",
    "Droplets are named as a lesser route for rhinovirus, the common-cold picornavirus. Poliovirus is spread by "
    "the fecal-oral route; the tell is that it must survive stomach acid, which its naked capsid allows.",
    "rhinovirus route"),
   ("Hands and fomites",
    "Contaminated hands and fomites are the main way rhinovirus is acquired. Poliovirus is transmitted by the "
    "fecal-oral route, multiplying in the oropharynx and intestine and being shed in the feces.",
    "rhinovirus route"),
   ("Infected nervous tissue",
    "Contact with infected brain tissue, cerebrospinal fluid or corneal grafts transmits the prion diseases. "
    "Poliovirus reaches the spinal cord from inside the body after it is swallowed; it is spread by the "
    "fecal-oral route.",
    "prion route")],
  c(69, 68)),

Q("Poliovirus", IO3,
  "Why can poliovirus survive stomach acid when it is ingested?",
  ("A hardy naked capsid",
   "Correct. Poliovirus is a naked capsid (nonenveloped) that is resistant to acid, bile and detergents, so it "
   "survives stomach acids when ingested. It seems counterintuitive, but these nonenveloped viruses are very "
   "hardy survivors."),
  [("A protective envelope",
    "Poliovirus has no envelope at all; it is a naked capsid. The counterintuitive point is that the nonenveloped "
    "virus is the hardy one, resistant to acid, bile and detergents. The tell: an envelope is what such hardiness would wrongly be credited to.",
    "envelope assumed protective"),
   ("A double-stranded genome",
    "A double-stranded RNA (ribonucleic acid) genome is the unusual feature of the reoviruses such as rotavirus. "
    "Poliovirus is single-stranded; its survival in the stomach comes from its acid-resistant naked capsid.",
    "reovirus feature"),
   ("A protein-only particle",
    "Protein-only particles with no nucleic acid are prions, the agents of spongiform encephalopathies. "
    "Poliovirus has an RNA (ribonucleic acid) core inside a naked capsid, and the capsid is what resists acid.",
    "prion feature")],
  c(67, 68, 80)),

Q("Poliovirus", IO3,
  "After poliovirus is swallowed, where does it first adhere and multiply?",
  ("Oropharynx and intestine",
   "Correct. Polioviruses adhere to receptors of mucosal cells in the oropharynx and intestine, multiply, and are "
   "shed in the throat and feces, with some leaking into the blood. Only if the viremia persists does the virus "
   "usually spread to the spinal cord and brain."),
  [("Spinal cord and brain",
    "The spinal cord and brain are reached later, and only if viremia persists. The first sites are the mucosal "
    "cells of the oropharynx and intestine, where the virus multiplies before some leaks into the blood.",
    "late site taken as first"),
   ("Liver",
    "The liver is where hepatitis A virus is carried after it multiplies in the small intestine and enters the "
    "blood. Poliovirus first adheres to mucosal cells of the oropharynx and intestine, and its target is the "
    "spinal cord.",
    "hepatitis A path"),
   ("Nasal cavities",
    "The nasal cavities, at about 33 °C, are where rhinovirus grows best. Poliovirus adheres to mucosal cells in "
    "the oropharynx and intestine and is shed in throat secretions and feces.",
    "rhinovirus site")],
  c(69, 68)),

Q("Poliovirus", IO3,
  "Which condition, if it persists, lets poliovirus spread to the spinal cord and brain?",
  ("Viremia in the bloodstream",
   "Correct. Poliovirus multiplies in the oropharynx and intestine and some leaks into the blood. Most infections "
   "are a short-term, mild viremia (detectable virus in the bloodstream), but if the viremia persists, the virus "
   "usually spreads to the spinal cord and brain. The tell is the word persists: a passing viremia stays mild."),
  [("Growth in the nasal cavity",
    "Growth in the nasal cavities, at an optimum of 33 °C, describes rhinovirus, the common-cold virus. Poliovirus "
    "adheres to mucosal cells of the oropharynx and intestine, and a persisting viremia is what carries it to the "
    "spinal cord and brain.",
    "rhinovirus site"),
   ("Multiplication in the liver",
    "Multiplying in the small intestine and then the liver is the hepatitis A path. Poliovirus moves from the "
    "oropharynx and intestine into the blood, and persistent viremia carries it to the spinal cord and brain.",
    "hepatitis A path"),
   ("Vacuoles in brain tissue",
    "Vacuoles (spongiform lesions) in brain tissue are the damage caused by prions, not a route of spread. In "
    "polio, the condition that must persist before nervous system involvement is viremia in the bloodstream.",
    "prion damage")],
  c(69, 74)),

Q("Poliovirus", IO3,
  "Poliomyelitis is an acute enteroviral infection of the spinal cord. Which serious outcome can it cause?",
  ("Neuromuscular paralysis",
   "Correct. Poliomyelitis is defined as an acute enteroviral infection of the spinal cord that can cause "
   "neuromuscular paralysis. Respiratory failure may require artificial ventilation, and physical therapy may be "
   "part of rehabilitation."),
  [("Jaundice",
    "Jaundice belongs to liver infection, and even in hepatitis A it is seldom present. Poliovirus targets the "
    "spinal cord, and its serious outcome is neuromuscular paralysis. Jaundice points to the liver; paralysis points to the spinal cord.",
    "hepatitis A sign"),
   ("Hand-foot-mouth disease",
    "Hand-foot-mouth disease is caused by the nonpolio enteroviruses such as the coxsackieviruses, which are "
    "similar to poliovirus but less virulent. Poliovirus infection of the spinal cord causes neuromuscular "
    "paralysis.",
    "nonpolio enterovirus disease"),
   ("Spongiform brain damage",
    "Spongiform damage with nerve cell death is caused by abnormal prion protein accumulating in the brain. "
    "Poliomyelitis is a viral spinal cord infection whose feared outcome is neuromuscular paralysis.",
    "prion disease")],
  c(67, 70)),

Q("Poliovirus", IO3,
  "What course do most poliovirus infections take?",
  ("Short-term, mild viremia",
   "Correct. Most poliovirus infections are a short-term, mild viremia; some patients have mild nonspecific "
   "fever, headache, nausea, sore throat and myalgia. Spread to the spinal cord and brain usually follows only "
   "if the viremia persists."),
  [("Paralytic spinal disease",
    "Paralysis is the serious outcome when persistent viremia carries virus to the spinal cord, not the usual "
    "course. Most infections are a short-term, mild viremia, at most with mild nonspecific symptoms.",
    "severe form taken as usual"),
   ("Lifelong chronic carriage",
    "No chronic carriage is described for poliovirus; most infections are short-term. Not being carried "
    "chronically is also stressed for hepatitis A, whose reservoirs are short-term carriers and patients.",
    "chronic infection assumed"),
   ("Self-perpetuating brain disease",
    "A long-term, self-perpetuating disease is the prion pattern, where abnormal prion protein keeps converting "
    "normal protein. Poliovirus infection is usually a short-term, mild viremia.",
    "prion course")],
  c(69, 82)),

Q("Poliovirus", IO3,
  "A patient with poliomyelitis develops respiratory failure. Which treatment may be required?",
  ("Artificial ventilation",
   "Correct. Polio treatment is largely supportive: pain management, artificial ventilation when respiratory "
   "failure occurs, and physical therapy as part of rehabilitation. Respiratory failure in this patient is the "
   "decisive clue for ventilation."),
  [("Pooled immune globulin",
    "Pooled immune serum (gamma globulin) is recommended for people entering areas where hepatitis A is endemic, "
    "as prevention. Treatment of established polio is supportive, and respiratory failure calls for artificial "
    "ventilation.",
    "hepatitis A prevention"),
   ("Oral polio vaccine",
    "The oral (Sabin) vaccine is a prevention measure using attenuated virus, and it is no longer recommended in "
    "the United States. It does not treat a patient already in respiratory failure, who may need artificial "
    "ventilation.",
    "prevention confused with treatment"),
   ("Rehydration and electrolytes",
    "Rehydration and electrolyte replacement treat rotavirus diarrhea in infants and children. Respiratory failure "
    "from poliomyelitis is supported with artificial ventilation, alongside pain management and physical therapy.",
    "rotavirus treatment")],
  c(70, 73, 79)),

Q("Poliovirus", IO5,
  "Which polio vaccine is no longer recommended in the United States?",
  ("Attenuated (Sabin)",
   "Correct. Two polio vaccines are listed: the inactivated polio vaccine (Salk) and the oral polio vaccine "
   "(Sabin), which uses attenuated virus and is no longer recommended in the United States. Oral use ended there "
   "in 2000, and circulating vaccine-derived poliovirus is a concern."),
  [("Inactivated (Salk)",
    "The Salk vaccine is the inactivated polio vaccine, and it is not the one marked as no longer recommended. "
    "The vaccine dropped in the United States is the oral Sabin vaccine made with attenuated virus.",
    "vaccines swapped"),
   ("Inactivated (Sabin)",
    "Sabin is the right name but the wrong type: the Sabin oral vaccine uses attenuated virus, not inactivated "
    "virus. The inactivated vaccine is the Salk vaccine, which is not the one dropped.",
    "type and name mismatched"),
   ("Attenuated (Salk)",
    "Attenuated is the right type but the wrong name: Salk made the inactivated polio vaccine. The attenuated, "
    "oral vaccine no longer recommended in the United States is the Sabin vaccine.",
    "type and name mismatched")],
  c(70, 67)),

Q("Poliovirus", IO5,
  "A single case of vaccine-derived poliovirus is found in a state that has not used the oral polio vaccine in "
  "decades. Which explanation is most likely?",
  ("Travel-related exposure",
   "Correct. Circulating vaccine-derived poliovirus is found in at least 30 countries, including the United "
   "States, but the oral vaccine has not been used there since 2000, so a single such case is likely "
   "travel-related. The decisive clue is that no local oral vaccine is in use."),
  [("Local oral vaccine use",
    "Local oral vaccine use is ruled out by the stem: the oral (Sabin) attenuated vaccine is no longer used or "
    "recommended in the United States. A single case there is likely travel-related.",
    "ruled out by stem"),
   ("Salk vaccine reversion",
    "The Salk vaccine is the inactivated polio vaccine. The safety concerns raised are about the oral Sabin "
    "vaccine, made with attenuated virus, so a vaccine-derived case is not traced to the Salk vaccine.",
    "wrong vaccine"),
   ("Contaminated hormone injection",
    "Contaminated human growth hormone is implicated in spreading prion disease, not poliovirus. A lone "
    "vaccine-derived polio case where the oral vaccine is not used is most likely travel-related.",
    "prion route")],
  c(67, 70, 82)),

# ================================================================ NONPOLIO ENTEROVIRUSES (slide 71)
Q("Nonpolio enteroviruses", IO3,
  "A child has hand-foot-mouth disease. Which virus group is a common cause?",
  ("Coxsackieviruses",
   "Correct. Coxsackieviruses A and B, with the echoviruses, are the most common nonpolio enteroviruses, and "
   "these are responsible for respiratory infections, conjunctivitis and hand-foot-mouth disease. They resemble "
   "poliovirus but are less virulent."),
  [("Rhinoviruses",
    "Rhinoviruses cause the common cold, with headache, chills, sore throat, cough and nasal drainage, and are "
    "acquired from hands and fomites. Hand-foot-mouth disease is caused by nonpolio enteroviruses such as the coxsackieviruses.",
    "other picornavirus"),
   ("Caliciviruses",
    "Caliciviruses, best known as the Norwalk agent, cause acute gastroenteritis with nausea, vomiting, cramps "
    "and diarrhea. Hand-foot-mouth disease belongs to the nonpolio enteroviruses such as coxsackieviruses.",
    "gastroenteritis virus"),
   ("Reoviruses",
    "Reoviruses include rotavirus, the main viral cause of diarrhea in infants and children, and reovirus, a "
    "cause of cold-like illness and enteritis. Hand-foot-mouth disease is caused by nonpolio enteroviruses.",
    "diarrhea virus")],
  c(71)),

Q("Nonpolio enteroviruses", IO3,
  "How do coxsackieviruses and echoviruses compare with poliovirus?",
  ("Similar, but less virulent",
   "Correct. The nonpolio enteroviruses (coxsackieviruses A and B, echoviruses) are similar to poliovirus in "
   "epidemiological and infectious characteristics but less virulent. Paralysis, aseptic meningitis and "
   "encephalitis occur only in rare cases."),
  [("Similar, but more virulent",
    "They share poliovirus's epidemiological and infectious characteristics, but they are less virulent, not "
    "more. Paralysis from coxsackievirus or echovirus is rare, whereas polio is the paralytic spinal cord "
    "infection.",
    "virulence reversed"),
   ("Unrelated, spread by droplets",
    "They are not unrelated: coxsackieviruses sit with poliovirus in the Enterovirus genus and share its "
    "epidemiology. Spread mainly through hands, fomites and lesser droplets describes rhinovirus.",
    "relationship denied"),
   ("Unrelated, double-stranded",
    "A double-stranded RNA (ribonucleic acid) genome marks the reoviruses. Coxsackieviruses are enteroviruses, "
    "single-stranded picornaviruses like poliovirus, similar to it but less virulent.",
    "reovirus feature")],
  c(71, 66, 79)),

Q("Nonpolio enteroviruses", IO3,
  "Besides hand-foot-mouth disease, which illness do the nonpolio enteroviruses commonly cause?",
  ("Conjunctivitis",
   "Correct. Coxsackieviruses and echoviruses are responsible for respiratory infections, conjunctivitis and "
   "hand-foot-mouth disease. Paralysis, aseptic meningitis and encephalitis are listed only as rare cases."),
  [("Infant diarrhea",
    "Diarrhea in infants and children is chiefly a rotavirus illness; rotavirus is the primary viral cause of "
    "death and illness from diarrhea in that age group. The nonpolio enteroviruses cause conjunctivitis.",
    "rotavirus disease"),
   ("Infectious hepatitis",
    "Infectious hepatitis is hepatitis A, an enterovirus carried to the liver, but it is its own disease, not a "
    "coxsackievirus or echovirus illness. Those cause respiratory infections, conjunctivitis and "
    "hand-foot-mouth disease.",
    "sibling enterovirus disease"),
   ("Spongiform encephalopathy",
    "Spongiform encephalopathies are prion diseases with vacuoles and nerve cell death in the brain. The "
    "nonpolio enteroviruses cause conjunctivitis and respiratory infections, and only rarely encephalitis.",
    "prion disease")],
  c(71, 72, 79, 82)),

# ================================================================ HEPATITIS A (slides 72-73)
Q("Hepatitis A", IO3,
  "Which statement describes how hepatitis A virus is related to other hepatitis viruses?",
  ("A picornavirus, unrelated to B or C",
   "Correct. Hepatitis A virus is a cubical picornavirus, relatively resistant to heat and acid, and, despite the "
   "shared name, it is not related to hepatitis B or hepatitis C virus. It sits with poliovirus in the "
   "Enterovirus genus."),
  [("A close relative of hepatitis B",
    "The shared word hepatitis misleads: hepatitis A virus is not related to hepatitis B or C. It is a "
    "picornavirus in the Enterovirus genus, a cubical, nonenveloped virus spread by the fecal-oral route.",
    "name implies kinship"),
   ("A reovirus, related to rotavirus",
    "Reoviruses such as rotavirus have an unusual double-stranded RNA (ribonucleic acid) genome. Hepatitis A "
    "virus is a single-stranded picornavirus, grouped with poliovirus, and unrelated to hepatitis B or C.",
    "wrong family"),
   ("A calicivirus, like Norwalk",
    "The Norwalk agent is the best-known calicivirus, a cause of gastroenteritis. Hepatitis A virus shares the "
    "nonenveloped single-stranded branch but is a picornavirus, unrelated to hepatitis B or C.",
    "neighboring family")],
  c(72, 66, 65)),

Q("Hepatitis A", IO3,
  "What are the principal reservoirs of hepatitis A virus?",
  ("Short-term carriers and patients",
   "Correct. Hepatitis A is not carried chronically; its principal reservoirs are asymptomatic, short-term "
   "carriers and patients with clinical disease. The tell is the word short-term: there is no lifelong "
   "carrier state."),
  [("Lifelong chronic carriers",
    "Hepatitis A virus is specifically not carried chronically. The reservoirs are asymptomatic short-term "
    "carriers and patients with clinical disease, who shed virus by the fecal-oral route.",
    "chronic carriage assumed"),
   ("Cloven-footed livestock",
    "Cloven-footed animals are where aphthovirus causes foot-and-mouth disease. Hepatitis A virus is kept going "
    "in people: asymptomatic, short-term carriers and patients with clinical disease.",
    "animal reservoir"),
   ("Cattle with spongiform disease",
    "Cattle with bovine spongiform encephalopathy are the source of variant Creutzfeldt-Jakob disease, a prion "
    "disease. Hepatitis A virus reservoirs are short-term human carriers and patients.",
    "prion source")],
  c(72, 66, 83)),

Q("Hepatitis A", IO3,
  "After hepatitis A virus is swallowed, how does it reach the liver?",
  ("Blood, after intestinal growth",
   "Correct. Hepatitis A virus is transmitted by the fecal-oral route, multiplies in the small intestine, then "
   "enters the blood and is carried to the liver. Its relative resistance to heat and acid helps it through the "
   "stomach."),
  [("Nerves, after throat growth",
    "Travel toward the nervous system follows persistent viremia in polio, which targets the spinal cord. "
    "Hepatitis A virus multiplies in the small intestine and is carried to the liver in the blood.",
    "polio target"),
   ("Bile, straight from the stomach",
    "No bile route from the stomach is described. Hepatitis A virus first multiplies in the small intestine, "
    "then enters the blood, which carries it to the liver. The tell is the order: intestine first, then blood, then liver, with no bile route in between.",
    "invented route"),
   ("Lymph, after nasal growth",
    "Growth in the nasal cavities at 33 °C describes rhinovirus, the common-cold virus. Hepatitis A virus "
    "multiplies in the small intestine and reaches the liver through the blood. The tell: hepatitis A is fecal-oral, so it starts in the gut, not the nose.",
    "rhinovirus site")],
  c(72, 74)),

Q("Hepatitis A", IO3,
  "How do most hepatitis A infections present?",
  ("Subclinical or flu-like",
   "Correct. Most hepatitis A infections are subclinical, or vague flu-like symptoms occur, and jaundice is "
   "seldom present. There is no specific treatment once the symptoms begin. The tell is the word seldom: jaundice, the sign most people expect, is the exception."),
  [("With jaundice",
    "Jaundice is expected of a liver infection, but in hepatitis A it is seldom present. Most infections are "
    "subclinical or bring only vague, flu-like symptoms. The tell is that jaundice is seldom present, so it cannot describe most infections.",
    "classic sign over-weighted"),
   ("As chronic hepatitis",
    "Hepatitis A is not carried chronically; its reservoirs are short-term carriers and patients with clinical "
    "disease. Most infections are subclinical or vaguely flu-like. The tell is that hepatitis A is not carried chronically at all.",
    "chronic course assumed"),
   ("With acute paralysis",
    "Acute paralysis is the serious outcome of poliomyelitis, an enterovirus infection of the spinal cord. "
    "Hepatitis A targets the liver, and most infections are subclinical or flu-like.",
    "polio outcome")],
  c(72, 73, 67)),

Q("Hepatitis A", IO5,
  "A traveler is about to enter an area where hepatitis A is endemic. Which measure is recommended?",
  ("Pooled immune globulin",
   "Correct. Pooled immune serum (gamma globulin) is recommended for those entering areas where hepatitis A is "
   "endemic, and an inactivated or attenuated vaccine is available. Prevention matters because there is no "
   "specific treatment once symptoms begin."),
  [("Specific antiviral drug",
    "No specific treatment exists for hepatitis A once the symptoms begin. Protection for a traveler entering an "
    "endemic area comes from pooled immune serum (gamma globulin) or vaccination.",
    "treatment assumed"),
   ("Oral Sabin vaccine",
    "The oral Sabin vaccine is an attenuated polio vaccine, no longer recommended in the United States. For "
    "hepatitis A, pooled gamma globulin is recommended for travelers to endemic areas.",
    "polio vaccine"),
   ("Rehydration solution",
    "Rehydration and electrolyte replacement treat rotavirus diarrhea; they do not prevent infection. A traveler "
    "to a hepatitis A endemic area is advised to receive pooled immune serum (gamma globulin).",
    "rotavirus treatment")],
  c(73, 70, 79)),

Q("Hepatitis A", IO5,
  "Which types of vaccine are available against hepatitis A?",
  ("Inactivated or attenuated",
   "Correct. An inactivated or attenuated viral vaccine is available for hepatitis A, and pooled immune serum "
   "(gamma globulin) is recommended for those entering endemic areas. Prevention matters since there is no "
   "specific treatment once symptoms begin."),
  [("None is available",
    "No vaccine anytime soon is the outlook for rhinovirus, whose unique molecular surface stands in the way. "
    "Hepatitis A does have a vaccine, inactivated or attenuated. The tell: a missing vaccine belongs to the common-cold virus, not to hepatitis A.",
    "rhinovirus outlook"),
   ("Prion protein vaccine",
    "No vaccine is described for prion diseases; prevention relies on avoiding potentially contaminated tissue. "
    "Hepatitis A has an inactivated or attenuated viral vaccine. The tell: hepatitis A is a virus with a viral vaccine; prions are protein agents with none.",
    "prion prevention confused"),
   ("Pooled immune globulin only",
    "Pooled immune serum (gamma globulin) is recommended for travelers to endemic areas, but it is not the only "
    "protection: an inactivated or attenuated viral vaccine is also available.",
    "half of the measures")],
  c(73, 74, 83)),

# ================================================================ RHINOVIRUS (slides 74, 76)
Q("Rhinovirus", IO4,
  "How is human rhinovirus mainly acquired?",
  ("Hands and fomites",
   "Correct. Rhinovirus is acquired from contaminated hands and fomites, and only to a lesser extent from "
   "droplets. That is why diligent handwashing and care in handling nasal secretions or used tissues are "
   "stressed."),
  [("Mainly droplets",
    "Droplets are a route, but a lesser one. Rhinovirus is mainly acquired from contaminated hands and fomites, "
    "which is why handwashing and careful handling of nasal secretions are the emphasis.",
    "minor route over-weighted"),
   ("Fecal-oral route",
    "The fecal-oral route spreads poliovirus, hepatitis A virus, the Norwalk agent and rotavirus. Rhinovirus is "
    "acid-sensitive and grows in the nose, and it is acquired mainly from hands and fomites.",
    "enteric route"),
   ("Contaminated organ meat",
    "Eating organ meat, gland tissue or bone marrow is a known risk for variant Creutzfeldt-Jakob disease, a "
    "prion disease. Rhinovirus is acquired mainly from contaminated hands and fomites.",
    "prion route")],
  c(74, 76)),

QO("Rhinovirus", IO3,
   "What is the optimum growth temperature of human rhinovirus?",
   [("30 °C",
     "30 °C is below the stated optimum. Rhinovirus grows best at 33 °C, the temperature in the nasal cavities, "
     "which suits a common-cold virus living in the nose. Nasal-cavity temperature, 33 °C, is the number to remember.",
     "value too low"),
    ("33 °C",
     "Correct. The optimum temperature for human rhinovirus is 33 °C, the temperature in the nasal cavities. "
     "That fits where it causes the common cold, and it is also sensitive to acidic environments. The nose is the tell: the virus is matched to the cooler nasal cavities.",
     None),
    ("37 °C",
     "37 °C is not the stated optimum. Rhinovirus grows best at 33 °C, the cooler temperature of the nasal "
     "cavities, where it causes the common cold. The tell is the nose: the optimum is set by the nasal cavities, not the body core.",
     "body core temperature assumed"),
    ("40 °C",
     "40 °C is well above the stated optimum. Rhinovirus grows best at 33 °C in the nasal cavities, matching its "
     "role as one of the causes of the common cold. The tell is the nasal cavities, which set the optimum at 33 °C.",
     "value too high")],
   1, c(74)),

Q("Rhinovirus", IO5,
  "Why is a rhinovirus vaccine unlikely anytime soon?",
  ("Its unique molecular surface",
   "Correct. The unique molecular surface of rhinovirus makes development of a vaccine anytime soon highly "
   "unlikely. Many strains also circulate at any given time, so prevention rests on handwashing and careful "
   "handling of nasal secretions and fomites."),
  [("Its acid-resistant capsid",
    "Rhinovirus is sensitive to acidic environments, unlike acid-resistant poliovirus. The stated barrier to a "
    "vaccine is its unique molecular surface. The tell: acid resistance belongs to the poliovirus capsid, and rhinovirus is the acid-sensitive one.",
    "property reversed"),
   ("Its protein-only structure",
    "Protein-only particles with no nucleic acid are prions. Rhinovirus is a picornavirus with an RNA "
    "(ribonucleic acid) genome, and the vaccine barrier is its unique molecular surface.",
    "prion feature"),
   ("Its double-stranded genome",
    "A double-stranded RNA (ribonucleic acid) genome is the reovirus feature. Rhinovirus is a single-stranded "
    "picornavirus; a vaccine is unlikely because of its unique molecular surface.",
    "reovirus feature")],
  c(74, 80, 79)),

Q("Rhinovirus", IO3,
  "Unlike poliovirus, how does rhinovirus behave in acidic environments?",
  ("It is acid-sensitive",
   "Correct. Rhinovirus is sensitive to acidic environments and grows best at 33 °C in the nasal cavities. "
   "Poliovirus, by contrast, is a naked capsid resistant to acid, bile and detergents that survives stomach "
   "acid."),
  [("It resists acid and bile",
    "Resistance to acid, bile and detergents describes poliovirus, which survives stomach acid. The stem asks "
    "for the contrast: rhinovirus is sensitive to acidic environments. The tell is the word unlike in the stem.",
    "poliovirus property"),
   ("It is fairly acid-resistant",
    "Relative resistance to heat and acid describes hepatitis A virus, another fecal-oral picornavirus. "
    "Rhinovirus is sensitive to acidic environments and stays in the nose. The tell: of the picornaviruses here, only rhinovirus is acid-sensitive.",
    "hepatitis A property"),
   ("It needs acid to grow",
    "Rhinovirus does not need acid; it is sensitive to it. What it favors is a temperature of 33 °C, the "
    "temperature of the nasal cavities. The tell: sensitivity to acid is why rhinovirus is not a fecal-oral virus like poliovirus.",
    "reversed property")],
  c(74, 67, 72)),

Q("Rhinovirus", IO3,
  "A patient has a common cold with headache, chills, sore throat, cough and nasal drainage. What is the "
  "treatment approach?",
  ("Treat the symptoms",
   "Correct. For the rhinovirus cold (headache, chills, fatigue, sore throat, cough, nasal drainage) the "
   "approach is to treat the symptoms. Prevention is diligent handwashing and care with nasal secretions and "
   "fomites; no vaccine is expected soon."),
  [("Rhinovirus vaccine",
    "No rhinovirus vaccine exists: its unique molecular surface makes one highly unlikely anytime soon, and a "
    "vaccine would prevent rather than treat. The cold is managed by treating the symptoms.",
    "nonexistent vaccine"),
   ("Pooled immune globulin",
    "Pooled immune serum (gamma globulin) is recommended for travelers entering areas where hepatitis A is "
    "endemic. A rhinovirus cold is managed by treating the symptoms. The tell: immune globulin is a travel measure for hepatitis A, not cold care.",
    "hepatitis A measure"),
   ("Electrolyte replacement",
    "Rehydration and electrolyte replacement are the treatment for rotavirus diarrhea in infants and children. "
    "The common cold is managed by treating its symptoms. The tell: electrolyte loss comes from diarrhea, which a cold does not cause.",
    "rotavirus treatment")],
  c(76, 74, 73, 79)),

# ================================================================ CALICIVIRUSES (slide 77)
Q("Caliciviruses", IO3,
  "Passengers on a cruise ship develop acute nausea, vomiting, cramps, diarrhea and chills. Which agent is the "
  "best-known cause of such outbreaks?",
  ("Norwalk agent",
   "Correct. The Norwalk agent, the best-known calicivirus, is spread by the fecal-oral route in schools, camps, "
   "cruise ships and nursing homes and causes acute nausea, vomiting, cramps, diarrhea and chills. The setting "
   "and the adult patients point to it."),
  [("Rotavirus",
    "Rotavirus also spreads by the fecal-oral route, but it is the primary viral cause of diarrheal death and "
    "illness in infants and children. An outbreak among adult cruise passengers fits the Norwalk agent.",
    "age group ignored"),
   ("Hepatitis A virus",
    "Hepatitis A virus is fecal-oral too, but it multiplies in the small intestine and is carried to the liver, "
    "usually with subclinical or flu-like illness. Acute vomiting and diarrhea outbreaks fit the Norwalk agent.",
    "other fecal-oral virus"),
   ("Rhinovirus",
    "Rhinovirus causes the common cold, with sore throat, cough and nasal drainage, acquired from hands and "
    "fomites. Acute gastroenteritis on a cruise ship is the classic Norwalk agent picture.",
    "respiratory virus")],
  c(77, 79, 72, 74)),

Q("Caliciviruses", IO3,
  "After a full recovery from Norwalk agent gastroenteritis, why can a person catch it again?",
  ("Little immunity develops",
   "Correct. Rapid and complete recovery from Norwalk agent infection is possible, but little immunity occurs, "
   "so a person can get it again. Infection can occur at any age and any time of year. The tell is the phrase so you can get it again."),
  [("The virus stays latent",
    "No latent state is described for the Norwalk agent; recovery is rapid and complete. Repeat infection "
    "happens because little immunity develops after the first one. The tell: a full recovery leaves no hidden virus, only weak immunity.",
    "latency assumed"),
   ("It is carried chronically",
    "The Norwalk agent is not described as carried chronically; recovery can be rapid and complete. Reinfection "
    "occurs because little immunity follows infection. The tell: chronic carriage would not fit rapid and complete recovery.",
    "chronic carriage assumed"),
   ("Only infants gain immunity",
    "Infection can occur in all ages at any time of year, and no age group is described as gaining lasting "
    "protection. Little immunity occurs after Norwalk agent infection, so anyone can get it again.",
    "age restriction invented")],
  c(77)),

Q("Caliciviruses", IO4,
  "How is the Norwalk agent spread in schools, camps and nursing homes?",
  ("Fecal-oral route",
   "Correct. The Norwalk agent is transmitted by the fecal-oral route in group settings such as schools, camps, "
   "cruise ships and nursing homes. Infection can occur at all ages at any time of year, and little immunity "
   "follows."),
  [("Respiratory droplets",
    "Droplets are a lesser route of rhinovirus, the common-cold picornavirus. The Norwalk agent, a cause of "
    "acute gastroenteritis, is spread by the fecal-oral route in crowded settings.",
    "respiratory route"),
   ("Infected brain tissue",
    "Direct or indirect contact with infected brain tissue or cerebrospinal fluid transmits prion diseases. The "
    "Norwalk agent spreads by the fecal-oral route in schools, camps and nursing homes.",
    "prion route"),
   ("Corneal grafts",
    "Corneal grafts are implicated in spreading Creutzfeldt-Jakob disease, a prion disease. Gastroenteritis "
    "outbreaks from the Norwalk agent spread by the fecal-oral route. The tell: grafts carry infected tissue, the prion route, not outbreak spread.",
    "prion route")],
  c(77, 74, 82)),

# ================================================================ REOVIRUSES (slides 78-79)
Q("Reoviruses", IO3,
  "Which genome makes the reoviruses unusual among the ribonucleic acid (RNA) viruses?",
  ("Double-stranded",
   "Correct. Reoviruses have an unusual double-stranded RNA (ribonucleic acid) genome; in the RNA virus chart "
   "they are the only double-stranded group, nonenveloped. The two best known are rotavirus and reovirus."),
  [("Single-stranded, segmented",
    "A segmented single-stranded genome marks the orthomyxoviruses such as influenza, which are enveloped. "
    "Reoviruses stand apart with a double-stranded genome. The tell: influenza is enveloped, while reoviruses are on the nonenveloped double-stranded branch.",
    "influenza genome"),
   ("Encodes reverse transcriptase",
    "A single-stranded genome that encodes reverse transcriptase marks the retroviruses, such as the virus of "
    "acquired immunodeficiency syndrome (AIDS). Reoviruses have a double-stranded genome.",
    "retrovirus genome"),
   ("No nucleic acid at all",
    "Having no nucleic acid, protein only, describes prions, which are not viruses. Reoviruses carry an "
    "unusual double-stranded RNA (ribonucleic acid) genome. The tell: reoviruses are viruses with a genome, so a no-nucleic-acid answer cannot fit.",
    "prion feature")],
  ci(78, 79, 80)),

Q("Reoviruses", IO3,
  "Which virus is the primary viral cause of death and illness from diarrhea in infants and children?",
  ("Rotavirus",
   "Correct. Rotavirus, a reovirus with a double-stranded RNA (ribonucleic acid) genome, is spread by the "
   "oral-fecal route and is the primary viral cause of mortality and morbidity from diarrhea in infants and "
   "children. Treatment is rehydration and electrolyte replacement."),
  [("Norwalk agent",
    "The Norwalk agent causes gastroenteritis outbreaks at all ages, in schools, camps, cruise ships and nursing "
    "homes. The leading viral cause of diarrheal death in infants and children is rotavirus.",
    "other diarrhea virus"),
   ("Rhinovirus",
    "Rhinovirus is the picornavirus behind the common cold, growing best at 33 °C in the nasal cavities and "
    "spread by contaminated hands and fomites. The infant and child diarrhea killer is rotavirus. The tell: "
    "rhinovirus brings a cold, rotavirus the deadly infant diarrhea.",
    "common-cold virus"),
   ("Coxsackievirus",
    "Coxsackieviruses are nonpolio enteroviruses causing respiratory infections, conjunctivitis and "
    "hand-foot-mouth disease. Childhood diarrheal death is attributed to rotavirus. The tell: hand-foot-mouth disease, not infant diarrhea, is the coxsackievirus picture.",
    "enterovirus")],
  c(79, 77, 74, 71)),

Q("Reoviruses", IO3,
  "An infant has severe rotavirus diarrhea. Which treatment is described?",
  ("Rehydration and electrolytes",
   "Correct. Rotavirus, the primary viral cause of diarrheal death and illness in infants and children, is "
   "treated with rehydration and electrolyte replacement. The clue is the diarrhea: fluid and electrolyte loss "
   "is what is replaced."),
  [("Pooled immune globulin",
    "Pooled immune serum (gamma globulin) is recommended before entering hepatitis A endemic areas, as "
    "prevention. Rotavirus diarrhea is treated with rehydration and electrolyte replacement.",
    "hepatitis A measure"),
   ("Artificial ventilation",
    "Artificial ventilation supports polio patients with respiratory failure. An infant with rotavirus "
    "diarrhea needs rehydration and electrolyte replacement. The tell: ventilation answers respiratory failure, and diarrhea calls for fluid.",
    "polio treatment"),
   ("Brain biopsy and care",
    "Brain biopsy is how prion disease is diagnosed, with supportive care for the terminal patient. Rotavirus "
    "diarrhea is treated with rehydration and electrolyte replacement. The tell: biopsy is a diagnostic step for prions, not a treatment for diarrhea.",
    "prion workup")],
  c(79, 73, 70, 83)),

# ================================================================ PRIONS (slides 80-84)
Q("Prions", IO3,
  "What are prions made of?",
  ("Protein only",
   "Correct. Prions are proteinaceous infectious particles, smaller than viruses, with no nucleic acids: they "
   "are protein only. They cause the transmissible spongiform encephalopathies in humans and other mammals."),
  [("Protein and ribonucleic acid",
    "Prions contain no nucleic acid, so no RNA (ribonucleic acid). A protein capsid around an RNA core describes "
    "a virus such as poliovirus; prions are protein only. The tell: no nucleic acids are present in prions.",
    "virus structure assumed"),
   ("Protein and deoxyribonucleic acid",
    "No nucleic acids are present in prions, so there is no DNA (deoxyribonucleic acid) and nothing to integrate "
    "into host nucleic acid. Prions are protein only. The tell: no nucleic acids of any kind are present in prions.",
    "nucleic acid assumed"),
   ("Envelope and protein",
    "Prions have no envelope; they are proteinaceous particles smaller than viruses, made of protein only. An "
    "envelope is a feature of some viruses, not of prions. The tell: prions are smaller than viruses and lack every viral layer.",
    "virus envelope assumed")],
  ci(81, 80)),

Q("Prions", IO3,
  "Surgical instruments contaminated with brain tissue from a patient with a prion disease are autoclaved. "
  "What happens to the prions?",
  ("They can survive it",
   "Correct. The agents of spongiform encephalopathies are very resistant to chemicals, radiation and heat and "
   "can withstand autoclaving. That resistance matters because contact with infected brain tissue transmits the "
   "disease."),
  [("They are reliably killed",
    "Autoclaving is not reliable here: prions are very resistant to heat and can withstand it. They are also "
    "highly resistant to chemicals and radiation. The tell: prions withstand even autoclaving.",
    "standard sterilization assumed"),
   ("Their genome is destroyed",
    "Prions contain no nucleic acid, so there is no RNA (ribonucleic acid) to destroy. They are protein only and "
    "can withstand autoclaving. The tell: no nucleic acids are present in prions, only protein.",
    "nucleic acid assumed"),
   ("Their envelope breaks",
    "Prions have no envelope; they are protein-only particles. Whatever the mechanism, the stated property is "
    "that they withstand autoclaving and resist chemicals and radiation. The tell: no envelope exists to break.",
    "envelope assumed")],
  ci(81, 80, 82)),

Q("Prions", IO6,
  "A patient is suspected of having a prion disease. Which examination is required to diagnose it?",
  ("Brain tissue biopsy",
   "Correct. Prion disease is difficult to diagnose and requires examination of biopsied brain or nervous "
   "tissue, although an electroencephalogram (EEG) and magnetic resonance imaging (MRI) provide good diagnostic "
   "information. The biopsy shows the spongiform changes."),
  [("Serum antibody test",
    "Prion agents do not elicit antibody formation in the host, so an antibody test has nothing to find. "
    "Diagnosis requires examination of biopsied brain or nervous tissue. The tell: no antibody forms, so a serum test cannot find one.",
    "antibody response assumed"),
   ("Electron microscopy for virions",
    "Electron microscopy of infected brain does not show virus morphology, because prions are proteinaceous "
    "particles, not viruses. Diagnosis requires a biopsy of brain or nervous tissue.",
    "virus morphology assumed"),
   ("Rapid immunofluorescence test",
    "Rapid immunofluorescence detects influenza A antigens in a pharyngeal specimen; it has no prion antigen to "
    "find, since prions are protein only and elicit no immune response. Prion disease requires examination of "
    "biopsied brain or nervous tissue, with electroencephalogram and imaging giving supporting information.",
    "influenza antigen test borrowed")],
  ci(81, 83, 13)),

Q("Prions", IO6,
  "Why is a blood antibody test unhelpful in diagnosing prion disease?",
  ("No antibodies are formed",
   "Correct. The agents of spongiform encephalopathies do not elicit antibody formation in the host, nor an "
   "inflammatory reaction. With nothing for a serologic test to detect, diagnosis rests on biopsied brain or "
   "nervous tissue, supported by electroencephalogram and imaging."),
  [("Antibodies form too late",
    "No antibody response is described at any stage: prions do not elicit antibody formation at all. That, not "
    "timing, is why diagnosis relies on biopsy of brain or nervous tissue. The tell: no antibody forms at any stage.",
    "delayed response assumed"),
   ("Prions hide in host genes",
    "Prions are not integrated into the nucleic acid of infected host cells; they are protein only. A blood "
    "antibody test fails because no antibodies are formed. The tell: integration is denied outright for prion agents.",
    "integration assumed"),
   ("Antibodies cross-react",
    "Cross-reaction is not the problem; there is no antibody to react. Prions elicit no antibody formation, so "
    "biopsied brain or nervous tissue is required for diagnosis. The tell: there is no antibody at all, so nothing can cross-react.",
    "false positives assumed")],
  ci(81, 83)),

Q("Prions", IO4,
  "Which route is implicated in transmitting Creutzfeldt-Jakob disease between people?",
  ("Corneal grafts",
   "Correct. Creutzfeldt-Jakob disease is transmitted through direct or indirect contact with infected brain "
   "tissue, some organ meats or cerebrospinal fluid, and is also implicated from corneal grafts and contaminated "
   "human growth hormone."),
  [("Respiratory droplets",
    "Droplets are a lesser route for rhinovirus. Creutzfeldt-Jakob disease spreads through contact with infected "
    "brain tissue, organ meats or cerebrospinal fluid, and through corneal grafts.",
    "respiratory route"),
   ("Fecal-oral spread",
    "The fecal-oral route spreads poliovirus, hepatitis A, the Norwalk agent and rotavirus. Creutzfeldt-Jakob "
    "disease is implicated in corneal grafts and contaminated human growth hormone.",
    "enteric route"),
   ("Contaminated hands",
    "Contaminated hands and fomites are the main source of rhinovirus. Creutzfeldt-Jakob disease needs contact "
    "with infected tissue such as brain, cerebrospinal fluid or a corneal graft.",
    "rhinovirus route")],
  c(82, 74, 69)),

Q("Prions", IO4,
  "Variant Creutzfeldt-Jakob disease became apparent after people ate which food?",
  ("Meat from diseased cattle",
   "Correct. Variant Creutzfeldt-Jakob disease appeared after people ate meat from cattle afflicted with bovine "
   "spongiform encephalopathy (mad cow disease), best known in the United Kingdom and France. Organ meat, "
   "gland tissue and bone marrow are known risks."),
  [("Human tissue at funerals",
    "Eating human tissue in funeral practices was linked to kuru (the laughing disease) among the Fore people of "
    "New Guinea, another human prion disease. The variant disease came from meat of diseased cattle.",
    "kuru source"),
   ("Food soiled with feces",
    "Food contaminated with feces carries fecal-oral viruses such as hepatitis A and the Norwalk agent. The "
    "variant prion disease followed eating meat from cattle with bovine spongiform encephalopathy.",
    "enteric source"),
   ("Foot-and-mouth livestock",
    "Foot-and-mouth disease of cloven-footed animals is caused by aphthovirus, a picornavirus. The variant "
    "prion disease came from cattle with bovine spongiform encephalopathy, mad cow disease.",
    "aphthovirus confused")],
  c(83, 82, 66, 72, 77)),

Q("Prions", IO4,
  "Kuru, the laughing disease of the Fore people of New Guinea, was directly associated with which practice?",
  ("Cannibalism at funerals",
   "Correct. Kuru, a human transmissible spongiform encephalopathy, was directly associated with human "
   "cannibalism and funeral practices among the Fore people. Like other prion diseases, it spreads through "
   "contact with infected tissue."),
  [("Eating diseased cattle",
    "Eating meat from cattle with bovine spongiform encephalopathy produced variant Creutzfeldt-Jakob disease, "
    "not kuru. Kuru came from human cannibalism and funeral practices. The tell: cattle point to the variant disease, funerals to kuru.",
    "variant disease source"),
   ("Hormone injections",
    "Contaminated human growth hormone is implicated in Creutzfeldt-Jakob disease. Kuru among the Fore people "
    "was tied to cannibalism and funeral practices. The tell: hormone injections are a medical route, while kuru was tied to a cultural practice.",
    "iatrogenic route"),
   ("Corneal transplants",
    "Corneal grafts are implicated in Creutzfeldt-Jakob disease spread. Kuru was directly associated with human "
    "cannibalism and funeral practices. The tell: grafts are a medical route, while kuru was tied to cannibalism and funeral practices.",
    "iatrogenic route")],
  c(82, 83)),

Q("Prions", IO3,
  "How does abnormal prion protein spread its damage within the brain?",
  ("It refolds normal protein",
   "Correct. Any abnormal prion protein (PrP) converts normal prion protein into the abnormal form (protein "
   "misfolding), so the disease is long-term and self-perpetuating once it starts. Accumulation causes nerve "
   "cell death, spongiform damage and severe loss of brain function."),
  [("It joins host genes",
    "Prion agents are not integrated into the nucleic acid of infected host cells; they have no nucleic acid. "
    "They spread by converting normal prion protein (PrP) into the misfolded form.",
    "integration assumed"),
   ("It copies its own genome",
    "Prions have no nucleic acid, so no RNA (ribonucleic acid) to copy. Abnormal prion protein (PrP) propagates "
    "by misfolding normal prion protein into the abnormal form. The tell: with no nucleic acid, spread can only be protein converting protein.",
    "viral replication assumed"),
   ("It provokes inflammation",
    "Prion agents do not elicit an inflammatory reaction or cytopathic effects. Damage comes from abnormal prion "
    "protein (PrP) converting normal protein and accumulating, causing nerve cell death.",
    "immune damage assumed")],
  ci(81, 82)),

Q("Prions", IO3,
  "Which measure prevents variant Creutzfeldt-Jakob disease?",
  ("Avoiding organ meat and marrow",
   "Correct. Prevention relies on avoiding potentially contaminated tissue: cuisines that use organ meat, gland "
   "tissue and bone marrow are known risks. The disease came from eating meat of cattle with bovine spongiform "
   "encephalopathy."),
  [("Cooking meat thoroughly",
    "Cooking cannot be relied on: prions are very resistant to heat and can withstand even autoclaving. "
    "Prevention relies on avoiding organ meat, gland tissue and bone marrow. The tell: a particle that survives autoclaving will survive the kitchen.",
    "heat assumed to kill"),
   ("Diligent handwashing",
    "Diligent handwashing is the stressed prevention for rhinovirus, acquired from hands and fomites. Variant "
    "Creutzfeldt-Jakob disease is prevented by avoiding potentially contaminated tissue.",
    "rhinovirus prevention"),
   ("Pooled immune globulin",
    "Pooled immune serum (gamma globulin) protects travelers against hepatitis A. Prions elicit no antibody "
    "formation; prevention relies on avoiding organ meat, gland tissue and bone marrow.",
    "hepatitis A prevention")],
  ci(81, 83, 76, 73)),

Q("Prions", IO3,
  "Prion diseases were once called slow virus diseases. Which feature explains that name?",
  ("Extremely long incubation",
   "Correct. Prion diseases are neurodegenerative with extremely long incubation periods, which is why they were "
   "once called slow virus diseases. Variant Creutzfeldt-Jakob disease may incubate for decades."),
  [("A slow-replicating genome",
    "Prions have no nucleic acid, so there is no RNA (ribonucleic acid) genome to replicate slowly. The old name "
    "reflects their extremely long incubation periods. The tell: no nucleic acid is present in prions.",
    "nucleic acid assumed"),
   ("A gradual antibody rise",
    "Prion agents do not elicit antibody formation at all. The slow virus label came from their extremely long "
    "incubation periods before neurodegeneration appears. The tell: no antibody forms, so none can rise.",
    "antibody response assumed"),
   ("Slow fecal shedding",
    "Shedding in feces describes fecal-oral viruses such as poliovirus. Prion diseases earned the slow virus name "
    "from their extremely long incubation periods. The tell: shedding belongs to enteric viruses, not to brain disease.",
    "enteric virus feature")],
  ci(81, 80, 83)),

Q("Prions", IO3,
  "The micrograph shows brain tissue scattered with many clear, round holes among the nerve and glial cells. "
  "Which agent causes this change?",
  ("Prions",
   "Correct. The clear holes are spongiform lesions (vacuoles), the effect of spongiform encephalopathy. Prion "
   "agents are responsible for vacuoles and abnormal fibers forming in the brain, as abnormal prion protein "
   "accumulates and nerve cells die."),
  [("Poliovirus",
    "Poliovirus reaches the spinal cord and brain when viremia persists and can cause neuromuscular paralysis, "
    "but brain vacuoles are not its described effect. Spongiform holes are the mark of prion disease.",
    "neurotropic virus confused"),
   ("Coxsackievirus",
    "Coxsackieviruses rarely cause aseptic meningitis or encephalitis, and they are not described as producing "
    "spongiform vacuoles. These holes are the spongiform lesions of prion disease.",
    "rare encephalitis confused"),
   ("Rotavirus",
    "Rotavirus is a reovirus that causes diarrhea in infants and children; no brain lesions are described for it. "
    "Vacuoles riddling brain tissue are the spongiform change caused by prions. The tell: rotavirus is a gut virus, and nothing about the brain is described for it.",
    "unrelated virus")],
  ci(84, 81, 82, 69, 71, 79), img=IMG + "/l19-fig-11.jpg",
  alt="Pink-stained microscope section of tissue with scattered dark purple cell nuclei and many clear, round, "
      "empty-looking holes of different sizes; a few unlabeled pointer lines at the top edge.",
  slide="Slide 84"),

Q("Prions", IO3,
  "The micrograph shows brain tissue riddled with clear, round vacuoles but no clusters of inflammatory cells. "
  "Which process produces this damage?",
  ("Protein misfolding spread",
   "Correct. These are spongiform lesions: abnormal prion protein converts normal protein into the abnormal form, "
   "accumulates, and causes nerve cell death and vacuoles. Prion agents elicit no inflammatory reaction, which "
   "fits the absence of inflammatory cells."),
  [("Antibody-mediated attack",
    "Prion agents do not elicit antibody formation in the host, so antibodies are not the cause. The vacuoles "
    "come from misfolded prion protein accumulating and killing nerve cells. The tell: no antibody forms in the host.",
    "immune damage assumed"),
   ("Viral gene integration",
    "Prion agents are not integrated into the nucleic acid of host cells and contain no nucleic acid. The "
    "vacuoles come from spreading protein misfolding. The tell: prions are protein only, with no nucleic acid to integrate.",
    "integration assumed"),
   ("Inflammatory infiltration",
    "The stem notes no inflammatory clusters, and prion agents elicit no inflammatory reaction or cytopathic "
    "effects. The spongiform holes come from accumulating misfolded prion protein.",
    "inflammation assumed")],
  ci(84, 81, 82), img=IMG + "/l19-fig-11.jpg",
  alt="Pink-stained microscope section of tissue with scattered dark purple cell nuclei and many clear, round, "
      "empty-looking holes of different sizes; a few unlabeled pointer lines at the top edge.",
  slide="Slide 84"),
]

CLUSTERS_D = [
    # genus items: the Cardiovirus item's Enterovirus explanation names hepatitis A, and vice versa
    (1, ["Which picornavirus genus infects", "Hepatitis A virus belongs to which"]),
    # the two picture items on fig-10 and the stomach-acid item answer one another
    (1, ["The drawing shows a many-sided capsid", "The drawing shows a poliovirus-type",
         "Why can poliovirus survive stomach acid"]),
    # the polio course items share the persistent-viremia / mild-viremia key facts
    (1, ["Which condition, if it persists, lets poliovirus", "What course do most poliovirus"]),
    # Sabin no longer recommended and the vaccine-derived case share the Sabin/Salk facts
    (1, ["Which polio vaccine is no longer", "A single case of vaccine-derived"]),
    # hepatitis A traveler measure and vaccine-types item answer each other
    (1, ["A traveler is about to enter", "Which types of vaccine are available"]),
    # rotavirus as the infant diarrhea virus and the rotavirus treatment item
    (1, ["Which virus is the primary viral cause", "An infant has severe rotavirus"]),
    # prion diagnosis by biopsy and the antibody-test item
    (1, ["A patient is suspected of having a prion", "Why is a blood antibody test"]),
    # variant disease from cattle and kuru from funerals answer each other
    (1, ["Variant Creutzfeldt-Jakob disease became", "Kuru, the laughing disease"]),
    # the two spongiform picture items, and the misfolding mechanism item
    (1, ["The micrograph shows brain tissue scattered", "The micrograph shows brain tissue riddled",
         "How does abnormal prion protein"]),
    # Norwalk outbreak and Norwalk route share the setting and fecal-oral fact
    (1, ["Passengers on a cruise ship", "How is the Norwalk agent spread"]),
]
