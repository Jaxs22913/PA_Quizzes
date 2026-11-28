# -*- coding: utf-8 -*-
# Microbiology Exam 3, Lecture 19 — RNA Viruses of Medical Importance (Dr. Fair, 20 November 2026), pool C: deck
# slides 43-64 — hepatitis C virus (43); the arboviruses (44-48: arthropod vectors, female mosquitoes, humans as
# dead-end / accidental hosts or maintenance reservoir, vector control, the slide-46 world map, mild fever against
# viral encephalitis, Colorado tick fever, western and eastern equine encephalitis, the California and LaCrosse
# strains, St. Louis encephalitis, West Nile and travel-related Zika); the hemorrhagic fevers (49: yellow fever urban
# and sylvan cycles, Aedes aegypti, dengue and "break-bone fever"); human immunodeficiency virus and acquired
# immunodeficiency syndrome (50-64: retrovirus, Lentivirus, reverse transcriptase, integration, CD4 plus
# co-receptor, gp41 / gp120, transmission and the fluids not considered infectious, pathogenesis steps, primary
# against secondary effects, signs and the 200 threshold, two-level testing, retest at 3-6 months, the case
# criteria, Table 25.A, prevention, the drug targets, no vaccine).
#
# FROM THE VISIBLE SLIDES ONLY (text and pictures; speaker notes not used). Picture-only content used: slide 46
# (world map: West Nile fever outlined across the United States, Mexico, Africa, southern Europe, the Middle East and
# India; Colorado tick fever and western equine encephalitis arrowed as restricted in the western United States;
# Japanese encephalitis hatched in east and south Asia), slide 50 (Table 25.1: retroviruses enveloped, "single-
# stranded genome encodes reverse transcriptase", AIDS; flaviviruses dengue; togaviruses rubella; reoviruses
# rotavirus; paramyxoviruses measles mumps), slide 53 (HIV diagram: gp120 head and gp41 stem in the envelope; protease,
# integrase and reverse transcriptase molecules and two RNA strands inside the capsid; panel b: gp120 engaging the
# CD4 receptor and the co-receptor on a white blood cell), slide 55 (portals: needles, lacerations during sexual
# intercourse, semen / vaginal fluid; dendritic cells beneath the skin shelter and amplify virus; spread to lymphatic
# organs, bone marrow, circulation), slide 63 (Table 25.A AIDS-defining illnesses: Pneumocystis jiroveci pneumonia,
# toxoplasmosis of the brain, and the rest). Facts from other slides (hepatitis A 72-73, rubella 41-42, measles 24,
# mumps 22, influenza 6-13, paramyxoviruses / syncytia 19, respiratory syncytial virus 28, bunyaviruses 14,
# arenaviruses 16, rabies 30 and 36, SARS 39, rhinovirus 74, norovirus 77, prions 80) appear only inside
# explanations, as the replacing fact for a distractor.
#
# No quiz pictures exist for slides 43-64, so this pool has NO picture items.
#
# KEYS ARE WRITTEN SHORT ON PURPOSE — detail lives in the explanation. Four options throughout; every key authored at
# position 0 with the only "Correct." opener; one ordered numeric item (QO, the CD4 threshold) keeps ascending order.
#
# HELD, and why:
#   - slide 51 (GRID, 1959, chimpanzee origin, the TED talk) and slide 56 (1984, 70% of new infections, 40-41 million,
#     sub-Saharan Africa): dates, percentages, case counts and a person's name, not keyed. Slide 57 (prevalence map):
#     not asked.
#   - slide 43's Harvoni / $100,000 and "Baby boomer" line: brand and dollar trivia, not keyed. The 75-85% figure is
#     used only inside an explanation.
#   - slide 44's "more than 400 viruses" and slide 49's Hawaii 2005 / Miami: counts and dates, not keyed.
#   - slide 46 map beyond West Nile: the yellow-fever and dengue hatching are hard to tell apart in the picture
#     (yellow diagonal hatching also spreads over east Asia), so no item keys yellow fever or dengue to a map region;
#     Japanese encephalitis appears only as a distractor with "east Asia".
#   - "accidental host" (slide 45): never offered as a distractor on the dead-end item, because a person who passes
#     the virus to no one can be called both.
#   - slide 52's T-cell lymphotropic viruses I and II: used only inside one explanation (leukemia), not keyed.
#   - slide 54's "1% or less" with prenatal treatment: a percentage, not keyed.
#   - slide 64's CRISPR line (a question on the slide itself) and the pre-exposure prophylaxis URL: not keyed;
#     pre-exposure prophylaxis appears only inside explanations.
#   - Protease and integrase are never distractors where "an enzyme HIV encodes" is asked, because the slide 53
#     diagram shows both inside the virion.
# CONFLICTS:
#   - slide 52: "another critical enzyme for HIV is RNA-dependent RNA polymerase. These two enzymes are critical" —
#     not keyed and never offered as an option or named in an explanation; slides 52, 53, 58 and 64 otherwise give
#     reverse transcriptase (and integration / integrase, protease) as the HIV enzymes.
#   - slide 60 "below 200/mL" against slide 62 "200 cells/ml": the threshold item and the case-definition item give
#     the number without a unit, so the unit never decides an answer.
#   - slide 50 (Table 25.1) files California encephalitis under arenaviruses; slide 14 lists it under the bunyaviruses
#     and slide 44 says "some bunyaviruses" are arboviruses: no item asks the family of California encephalitis.
# SPELLING: "Pneumocystis (carinii) jiroveci" kept as on slide 63 (taxonomic); "leukoencephalopathy" as on the slide;
#   "LaCrosse" as on slides 46 and 48; US spelling throughout.
from micro_l19_common import *

POOL_C = [

# ---------------------------------------------------------------- Hepatitis C (5)
Q("Hepatitis C", IO4,
  "A man who shared needles to inject drugs years ago is found to have hepatitis C virus infection. By which route "
  "is this virus acquired?",
  ("Blood contact",
   "Correct. Hepatitis C virus is acquired through blood contact: blood transfusions or needle sharing by people who "
   "inject drugs. His past needle sharing is the decisive clue, and the infection often settles into chronic liver "
   "disease without overt symptoms, which is how it can surface years later."),
  [("Fecal-oral spread",
    "Fecal-oral spread is the route of hepatitis A virus, a picornavirus that multiplies in the small intestine and "
    "is carried to the liver, and of the Norwalk agent. Hepatitis C is a blood-borne flavivirus. Tell: a needle "
    "history points to blood, not food or water.",
    "hepatitis A route"),
   ("Mosquito bites",
    "Mosquito bites carry other flaviviruses, such as dengue fever virus, spread by Aedes mosquitoes. Hepatitis C, "
    "though also a flavivirus, is acquired through blood transfusions or shared needles. Tell: same family, but no "
    "arthropod vector for hepatitis C.",
    "flavivirus family taken for arbovirus"),
   ("Respiratory droplets",
    "Respiratory droplets and aerosols spread measles, rubella and the SARS (severe acute respiratory syndrome) coronavirus. Hepatitis C virus is "
    "acquired through blood contact, as in transfusion or needle sharing. Tell: a liver virus with a needle history "
    "is a blood-borne infection.",
    "respiratory route")],
  c(43, 72, 49)),

Q("Hepatitis C", IO3,
  "Routine blood work finds hepatitis C virus in a patient who feels well. Which course is most common with this "
  "infection?",
  ("Silent chronic liver disease",
   "Correct. With hepatitis C, most people (75-85%) remain infected indefinitely, and chronic liver disease without "
   "overt symptoms is more common than a severe illness. A well-feeling patient with the virus on blood work fits "
   "that silent chronic course, which can later lead to liver cancer."),
  [("Brief illness, then cleared",
    "A short illness that is not carried chronically describes hepatitis A virus, whose reservoirs are short-term "
    "carriers or patients with clinical disease. Hepatitis C usually persists. Tell: hepatitis C stays for years; "
    "hepatitis A comes and goes.",
    "hepatitis A course"),
   ("Encephalitis, then brain damage",
    "Encephalitis with possible permanent brain damage in survivors is the severe form of arbovirus infection, with "
    "convulsions, tremor and paralysis. Hepatitis C targets the liver and most often becomes chronic liver disease "
    "without overt symptoms.",
    "arbovirus encephalitis"),
   ("Hemorrhage, then kidney failure",
    "Bleeding with liver and kidney damage is the picture of yellow fever, a mosquito-borne hemorrhagic fever. "
    "Hepatitis C is blood-borne, and its usual course is silent chronic liver disease rather than an acute "
    "hemorrhagic illness.",
    "yellow fever course")],
  c(43, 72, 47, 49)),

Q("Hepatitis C", IO3,
  "Which drug pair is used to lessen liver damage in chronic hepatitis C virus infection?",
  ("Interferon, ribavirin",
   "Correct. Treatment of hepatitis C with interferon and ribavirin is used to lessen liver damage. Newer antiviral "
   "drug combinations are now having some success in eradicating the virus, but the classic pair named for limiting "
   "liver damage is interferon with ribavirin."),
  [("Pooled gamma globulin",
    "Pooled immune serum or gamma globulin is given to people entering areas where hepatitis A is endemic, and gamma "
    "globulin is infused into a rabies wound. It is prevention, not hepatitis C treatment, which uses interferon and "
    "ribavirin.",
    "hepatitis A prophylaxis"),
   ("Monoclonal antibodies",
    "Monoclonal antibodies are given to newborns as passive immunization against respiratory syncytial virus. "
    "Hepatitis C is treated with interferon and ribavirin to lessen liver damage. Tell: antibodies here are "
    "prevention for infants, not liver therapy.",
    "respiratory syncytial virus prophylaxis"),
   ("Integrase inhibitors",
    "Inhibiting integrase blocks the step where human immunodeficiency virus inserts its genes into the host "
    "chromosome; hepatitis C, a flavivirus, is not described that way. Its therapy is interferon and ribavirin. "
    "Tell: integrase belongs to the retrovirus.",
    "human immunodeficiency virus drug class")],
  c(43, 73, 36, 28, 64)),

Q("Hepatitis C", IO3,
  "Which serious complication may result from long-standing hepatitis C virus infection?",
  ("Liver cancer",
   "Correct. Cancer may result from chronic hepatitis C infection: liver cancer, sometimes leading to liver "
   "transplantation. It follows the usual course of this virus, which most people carry indefinitely as chronic "
   "liver disease, often without overt symptoms."),
  [("Leukemia",
    "Leukemia and lymphoma are closely associated with the T-cell lymphotropic viruses I and II, retroviruses related "
    "to human immunodeficiency virus. Hepatitis C is a liver virus, and its cancer is liver cancer. Tell: blood "
    "cancers go with the T-cell viruses.",
    "T-cell lymphotropic virus"),
   ("Kaposi sarcoma",
    "Kaposi sarcoma is one of the acquired immunodeficiency syndrome (AIDS)-defining illnesses of the skin and mucous "
    "membranes. Chronic hepatitis C virus infection leads instead to liver cancer. Tell: Kaposi sarcoma signals "
    "advanced immunodeficiency, not hepatitis.",
    "AIDS-defining illness"),
   ("Cervical carcinoma",
    "Invasive cervical carcinoma is listed among the acquired immunodeficiency syndrome (AIDS)-defining illnesses of "
    "the genitourinary tract. The cancer that may follow chronic hepatitis C infection is liver cancer, sometimes "
    "needing transplantation.",
    "AIDS-defining illness")],
  c(43, 52, 63)),

Q("Hepatitis C", IO3,
  "Hepatitis C virus belongs to the same virus family as which other virus?",
  ("Dengue fever virus",
   "Correct. Hepatitis C virus is a flavivirus (from the word for yellow, since these viruses tend to cause "
   "jaundice), and dengue fever is caused by a flavivirus carried by Aedes mosquitoes. The two share a family but "
   "not a route: hepatitis C is blood-borne."),
  [("Rubella virus",
    "Rubella is caused by Rubivirus, a togavirus, a single-stranded RNA (ribonucleic acid) virus with a loose "
    "envelope. Hepatitis C is a flavivirus, the family of dengue. Tell: togavirus means toga-like envelope; "
    "flavivirus means yellow, for jaundice.",
    "togavirus"),
   ("Hepatitis A virus",
    "Hepatitis A virus is a picornavirus and is not related to hepatitis B or hepatitis C. Hepatitis C is a "
    "flavivirus, like dengue. Tell: sharing the word hepatitis means a shared target organ, not a shared family.",
    "same organ, same family"),
   ("Rotavirus",
    "Rotavirus is a reovirus, the nonenveloped double-stranded RNA (ribonucleic acid) group that causes diarrhea. "
    "Hepatitis C is an enveloped flavivirus, in the same family as dengue fever virus. Tell: reoviruses are the "
    "double-stranded ones.",
    "reovirus")],
  c(43, 49, 50, 41, 72)),

# ---------------------------------------------------------------- Arboviruses (6)
Q("Arboviruses", IO4,
  "Arboviruses are named for the way they reach humans. Which kind of vector carries them?",
  ("Arthropods",
   "Correct. Arboviruses are arthropod-borne: they are spread by arthropod vectors such as mosquitoes, ticks, flies "
   "and gnats. Their life cycles are closely tied to the ecology of those vectors, so infections peak when the "
   "arthropod is actively feeding and reproducing."),
  [("Rodents",
    "Rodents are the hosts of the arenaviruses, spread through aerosols and contact with animal excreta, and of the "
    "hantaviruses, spread by dried animal waste. Arboviruses travel instead by arthropod vectors such as mosquitoes "
    "and ticks.",
    "arenavirus / hantavirus reservoir"),
   ("Bats",
    "Bat urine is linked to Nipah virus, not to the arboviruses. Arboviruses are carried by arthropods (mosquitoes, "
    "ticks, flies and gnats). Tell: the name arbovirus is short for arthropod-borne virus.",
    "Nipah reservoir"),
   ("Wild mammals",
    "Wild mammals are the primary reservoirs of rabies, which spreads by bites, scratches and saliva droplets. "
    "Arboviruses are spread by arthropod vectors such as mosquitoes and ticks. Tell: arbovirus means "
    "arthropod-borne.",
    "rabies reservoir")],
  c(44, 45, 14, 16, 30)),

Q("Arboviruses", IO4,
  "Arbovirus infections peak when the mosquito vector is actively feeding. Which mosquitoes must consume blood?",
  ("Adult females",
   "Correct. For mosquitoes, it is only the females that must consume blood (hematophagous, blood eating). That is "
   "why infections show a peak incidence when the arthropod is actively feeding and reproducing, and why controlling "
   "the vector helps control the disease."),
  [("Adult males",
    "Male mosquitoes are not the blood feeders: only the females must consume blood. Tell: the blood meal is tied to "
    "reproduction, which is why infections peak when the vector is both feeding and reproducing.",
    "reversed sex"),
   ("Both sexes",
    "Blood feeding is not shared by both sexes; only female mosquitoes must consume blood. Tell: the word "
    "hematophagous (blood eating) applies to the females alone, so only they pass arboviruses during a meal.",
    "both sexes"),
   ("Larvae in water",
    "Standing water matters because removing it is a means of mosquito control, but the blood feeders are the "
    "female mosquitoes. Tell: draining water controls the vector; the female's blood meal is what transmits the "
    "virus.",
    "breeding site taken for feeding stage")],
  c(45)),

Q("Arboviruses", IO4,
  "A person bitten by an infected mosquito develops an arbovirus illness but passes the virus on to no one. What "
  "role does this person play in transmission?",
  ("Dead-end host",
   "Correct. Humans can serve as a dead end of transmission, as accidental hosts, or as a maintenance reservoir. A "
   "person who is infected but passes the virus to no one is the dead end: the chain of arthropod and host stops "
   "there."),
  [("Maintenance reservoir",
    "A maintenance reservoir keeps the virus circulating, as humans do with Aedes aegypti in the urban cycle of "
    "yellow fever. This person passes the virus to no one, which makes him a dead end. Tell: a reservoir feeds the "
    "cycle; a dead end stops it.",
    "reservoir role"),
   ("Arthropod vector",
    "The vector is the arthropod that carries the virus between hosts, such as the mosquito that bit him. A human is "
    "the host, and this one, passing the virus to no one, is a dead end of transmission. Tell: vectors are mosquitoes, "
    "ticks, flies and gnats.",
    "host confused with vector"),
   ("Sylvan host",
    "Sylvan hosts are the forest monkeys that keep yellow fever going with mosquitoes, mainly in South America. A "
    "human who passes the virus to no one is a dead end of transmission. Tell: sylvan means forest, and its hosts "
    "are monkeys.",
    "sylvan cycle")],
  c(45, 44, 49)),

Q("Arboviruses", IO3,
  "Which community measure best controls the spread of a mosquito-borne arbovirus?",
  ("Draining standing water",
   "Correct. Controlling the vector helps to control the disease: mosquito control by biological or chemical means "
   "and elimination of standing water. Because arbovirus life cycles are tied to the ecology of the vector, removing "
   "where mosquitoes breed breaks the chain."),
  [("Frequent hand washing",
    "Hand washing targets viruses acquired from contaminated hands and fomites, such as rhinovirus, or spread by the "
    "fecal-oral route, such as the Norwalk agent. A mosquito-borne arbovirus is controlled by controlling the vector, "
    "including removing standing water.",
    "contact / fecal-oral control"),
   ("Wearing face masks",
    "Masks address droplet spread, the route of the SARS (severe acute respiratory syndrome) coronavirus and other respiratory viruses. An arbovirus is "
    "carried by a mosquito, so control means mosquito control and eliminating standing water. Tell: no droplets, a "
    "bite.",
    "droplet control"),
   ("Isolating sick patients",
    "Isolation suits person-to-person spread. With arboviruses the mosquito carries the virus, and humans are often "
    "a dead end of transmission, so the measure that works is vector control, such as eliminating standing water.",
    "person-to-person control")],
  c(45, 74, 77, 39)),

Q("Arboviruses", IO3,
  "After mosquito bites, a camper has fever, headache, myalgia, joint stiffness and a rash, then recovers with no "
  "lasting effects. Which arbovirus syndrome fits?",
  ("Mild undifferentiated fever",
   "Correct. Acute arbovirus infection may result in an undifferentiated mild fever with rash and no long-term "
   "effects; the prominent symptoms are fever, headache, myalgia, joint stiffness and rash, so it may be frequently "
   "ignored. Most arbovirus illnesses are these mild fevers."),
  [("Viral encephalitis",
    "Viral encephalitis involves the brain, meninges and spinal cord, with convulsions, tremor, paralysis, memory "
    "deficits or coma, and survivors may have permanent brain damage. This camper recovered fully with only fever, "
    "aches and rash.",
    "severe form"),
   ("Hemorrhagic fever",
    "Hemorrhagic fever, such as yellow fever, may progress to oral hemorrhage, nosebleed, vomiting, jaundice and liver "
    "and kidney damage. This camper had no bleeding and recovered with no lasting effects, which is the mild fever.",
    "hemorrhagic form"),
   ("Hantavirus lung disease",
    "Hantavirus (Sin Nombre) disease brings high fever, lung edema and pulmonary failure, and it comes from airborne "
    "dried rodent waste, not mosquito bites. This camper's mild fever with rash after bites is an arbovirus mild "
    "fever.",
    "hantavirus")],
  c(47, 44, 49, 14)),

Q("Arboviruses", IO3,
  "An adult with an arbovirus encephalitis has convulsions, tremor, loss of coordination and personality change, "
  "and survives. Which long-term outcome may follow?",
  ("Permanent brain damage",
   "Correct. In viral encephalitis the brain, meninges and spinal cord are involved, with convulsions, tremor, "
   "paralysis, loss of coordination, memory deficits, changes in speech and personality, and coma; survivors may "
   "experience permanent brain damage."),
  [("No long-term effects",
    "No long-term effects is the outcome of the mild undifferentiated fever with rash, the commonest arbovirus "
    "illness. Once the brain, meninges and spinal cord are involved, survivors may have permanent brain damage. "
    "Tell: convulsions mean encephalitis, not mild fever.",
    "mild-fever outcome"),
   ("Chronic liver disease",
    "Chronic liver disease, often without symptoms, is the usual course of hepatitis C virus, a blood-borne "
    "flavivirus. Arbovirus encephalitis damages the nervous system, and survivors may be left with permanent brain "
    "damage.",
    "hepatitis C outcome"),
   ("Liver and kidney damage",
    "Liver and kidney damage, with jaundice and bleeding, belong to yellow fever, a hemorrhagic fever. This patient's "
    "convulsions, tremor and personality change point to encephalitis, whose lasting harm is to the brain.",
    "yellow fever outcome")],
  c(47, 43, 49)),

# ---------------------------------------------------------------- Arboviral encephalitis (6)
Q("Arboviral encephalitis", IO3,
  "A hiker in the Rocky Mountain states develops a fever after a tick bite. Which arbovirus disease is most likely?",
  ("Colorado tick fever",
   "Correct. Colorado tick fever is the most common tick-borne viral fever in the United States, especially in the "
   "Rocky Mountain states, and the map of arboviral diseases marks it as restricted to the western United States. "
   "The tick bite and the region together point to it."),
  [("St. Louis encephalitis",
    "St. Louis encephalitis is the most common arboviral encephalitis in America, with epidemics in midwestern and "
    "southern states and very common inapparent infections. A tick bite in the Rocky Mountain states points to "
    "Colorado tick fever instead.",
    "commonest encephalitis"),
   ("Eastern equine encephalitis",
    "Eastern equine encephalitis is found in the eastern United States and Canada, not the Rocky Mountain states. A "
    "fever after a tick bite there is the most common tick-borne viral fever in the country, Colorado tick fever.",
    "wrong region"),
   ("Yellow fever",
    "Yellow fever has been eliminated in the United States and remains a risk for travelers to endemic countries; "
    "it is spread by mosquitoes such as Aedes aegypti. A tick-borne fever in the Rocky Mountain states is Colorado "
    "tick fever.",
    "hemorrhagic fever")],
  c(48, 46, 49)),

Q("Arboviral encephalitis", IO3,
  "Which arboviral encephalitis of the western United States and Canada is extremely dangerous to infants and small "
  "children?",
  ("Western equine encephalitis",
   "Correct. Western equine encephalitis occurs in the western United States and Canada and is extremely dangerous "
   "to infants and small children. The map also marks it in the western United States. Its eastern counterpart, "
   "eastern equine encephalitis, is found in the eastern United States and Canada."),
  [("Eastern equine encephalitis",
    "Eastern equine encephalitis is found in the eastern United States and Canada. The equine encephalitis of the "
    "west singled out as extremely dangerous to infants and small children is western equine encephalitis. Tell: "
    "match the compass point to the region.",
    "east/west swap"),
   ("California encephalitis",
    "The California strain of California encephalitis occurs in the western states but has little human impact. The "
    "western disease extremely dangerous to infants and small children is western equine encephalitis.",
    "western strain, low impact"),
   ("St. Louis encephalitis",
    "St. Louis encephalitis is the most common in America, with epidemics in midwestern and southern states and "
    "frequent inapparent infections. The western disease that endangers infants and small children is western "
    "equine encephalitis.",
    "commonest encephalitis")],
  c(48, 46)),

Q("Arboviral encephalitis", IO3,
  "Which statement describes the LaCrosse strain of California encephalitis?",
  ("Common in the east",
   "Correct. California encephalitis has two strains: the California strain of the western states, with little "
   "human impact, and the LaCrosse strain of the eastern United States and Canada, a prevalent cause of viral "
   "encephalitis. The map marks LaCrosse encephalitis in the east."),
  [("Little impact on humans",
    "Little human impact describes the other strain, the California strain of the western states. The LaCrosse "
    "strain, in the eastern United States and Canada, is a prevalent cause of viral encephalitis. Tell: the "
    "western strain is the mild one.",
    "strain swap"),
   ("Most common in America",
    "Most common of all in America is said of St. Louis encephalitis, with epidemics in midwestern and southern "
    "states. The LaCrosse strain is a prevalent cause of viral encephalitis in the eastern United States and Canada.",
    "St. Louis encephalitis"),
   ("Carried mainly by ticks",
    "The tick-borne arboviral fever of the United States is Colorado tick fever, in the Rocky Mountain states. The "
    "LaCrosse strain of California encephalitis is instead a prevalent cause of viral encephalitis in the eastern "
    "United States and Canada.",
    "Colorado tick fever")],
  c(48, 46)),

Q("Arboviral encephalitis", IO3,
  "Which arboviral encephalitis is the most common in America, with epidemics in midwestern and southern states and "
  "very common inapparent infections?",
  ("St. Louis encephalitis",
   "Correct. St. Louis encephalitis is the most common of all in America, with epidemics in midwestern and southern "
   "states, and inapparent infections are very common. The map shows its stippled range across much of the United "
   "States."),
  [("Western equine encephalitis",
    "Western equine encephalitis is found in the western United States and Canada and is extremely dangerous to "
    "infants and small children. The most common one in America, with midwestern and southern epidemics, is St. "
    "Louis encephalitis.",
    "western equine"),
   ("Eastern equine encephalitis",
    "Eastern equine encephalitis is described only by its range, the eastern United States and Canada. The most "
    "common arboviral encephalitis in America, with midwestern and southern epidemics, is St. Louis encephalitis.",
    "eastern equine"),
   ("West Nile encephalitis",
    "West Nile encephalitis has been in the local news, and the map outlines West Nile fever across several "
    "continents. The one named most common of all in America, with frequent inapparent infections, is St. Louis "
    "encephalitis.",
    "newsworthy taken for commonest")],
  c(48, 46)),

Q("Arboviral encephalitis", IO4,
  "A patient in the United States is diagnosed with Zika virus infection. How have such cases in the United States "
  "been acquired?",
  ("Through travel",
   "Correct. Zika has been in the international news, and any United States cases of Zika were travel-related. The "
   "decisive point is where the exposure happened: abroad, not from a local source, which sets Zika apart from the "
   "locally spread arboviruses such as West Nile."),
  [("Through local tick bites",
    "Local tick bites in the United States suggest Colorado tick fever, the most common tick-borne viral fever, "
    "especially in the Rocky Mountain states. United States cases of Zika were travel-related. Tell: Zika is the "
    "imported one.",
    "Colorado tick fever"),
   ("Through transfusion",
    "Blood transfusion and needle sharing are how hepatitis C virus is acquired. Zika is an arbovirus, and its "
    "United States cases were travel-related. Tell: a blood route is the hallmark of hepatitis C and human "
    "immunodeficiency virus.",
    "blood-borne route"),
   ("Through droplets",
    "Droplet or direct contact with infectious droplets is the route of the SARS (severe acute respiratory syndrome) coronavirus. Zika is "
    "arthropod-borne, and any United States cases were travel-related. Tell: arboviruses need a vector, not a "
    "cough.",
    "respiratory route")],
  c(48, 43, 39)),

Q("Arboviral encephalitis", IO3,
  "On a world map of major arboviral diseases, one disease's range is outlined across the United States, Mexico, "
  "Africa, southern Europe, the Middle East and India. Which disease is it?",
  ("West Nile fever",
   "Correct. The map of major arboviral diseases outlines West Nile fever in red across the United States and "
   "Mexico, Africa, southern Europe, the Middle East and India. West Nile encephalitis has also been in the local "
   "news. The other diseases on the map are hatched or arrowed into smaller areas."),
  [("Yellow fever",
    "Yellow fever has been eliminated in the United States and is a risk for travelers to endemic countries, with "
    "its sylvan cycle mainly in South America. The range outlined across the United States and the Old World is "
    "West Nile fever.",
    "hemorrhagic fever"),
   ("Japanese encephalitis",
    "Japanese encephalitis is hatched in east Asia on the map, not across the United States, Africa and Europe. The "
    "one outlined across all of those regions is West Nile fever. Tell: the outlined areas are the West Nile ones.",
    "Asian encephalitis"),
   ("Colorado tick fever",
    "Colorado tick fever is arrowed on the map as a restricted distribution in the western United States, the Rocky "
    "Mountain states. The range spanning several continents is West Nile fever. Tell: arrows mark small, restricted "
    "ranges.",
    "restricted range")],
  c(46, 48, 49)),

# ---------------------------------------------------------------- Hemorrhagic fevers (5)
Q("Hemorrhagic fevers", IO4,
  "In the urban cycle of yellow fever, which hosts and vector keep the virus circulating?",
  ("Humans and Aedes aegypti",
   "Correct. Yellow fever has two patterns of transmission. The urban cycle runs between humans and mosquitoes, "
   "Aedes aegypti; the sylvan cycle runs between forest monkeys and mosquitoes, mainly in South America. Urban "
   "means the human host."),
  [("Monkeys and mosquitoes",
    "Forest monkeys and mosquitoes make up the sylvan cycle, found mainly in South America. The urban cycle is "
    "humans and Aedes aegypti. Tell: sylvan means forest, so its hosts are monkeys; urban means town, so its hosts "
    "are people.",
    "sylvan cycle"),
   ("Rodents and excreta",
    "Rodents and their excreta spread the arenaviruses, and dried rodent waste spreads the Sin Nombre hantavirus. "
    "Yellow fever is a mosquito-borne flavivirus whose urban cycle runs between humans and Aedes aegypti.",
    "rodent-borne viruses"),
   ("Humans and ticks",
    "Ticks carry Colorado tick fever and some bunyaviruses, not yellow fever. The urban cycle of yellow fever runs "
    "between humans and the mosquito Aedes aegypti. Tell: yellow fever and dengue are both carried by Aedes "
    "mosquitoes.",
    "tick vector")],
  c(49, 14, 16, 48)),

Q("Hemorrhagic fevers", IO4,
  "A traveler to a South American forest region is at risk from the sylvan cycle of yellow fever. Which animals "
  "maintain that cycle with mosquitoes?",
  ("Forest monkeys",
   "Correct. The sylvan cycle of yellow fever runs between forest monkeys and mosquitoes, mainly in South America; "
   "the urban cycle runs between humans and Aedes aegypti. Yellow fever is eliminated in the United States but "
   "remains a risk for travelers to endemic countries."),
  [("City-dwelling humans",
    "Humans with Aedes aegypti form the urban cycle, not the sylvan one. The forest (sylvan) cycle is kept going by "
    "forest monkeys and mosquitoes, mainly in South America. Tell: forest means monkeys; city means people.",
    "urban cycle"),
   ("Wild rodents",
    "Rodents are the hosts of the arenaviruses and the hantaviruses, which spread through excreta or dried waste "
    "rather than mosquitoes. The sylvan cycle of yellow fever is maintained by forest monkeys and mosquitoes.",
    "rodent hosts"),
   ("Fruit bats",
    "Bats are linked to Nipah virus through bat urine, not to yellow fever. The yellow fever sylvan cycle is forest "
    "monkeys and mosquitoes, mainly in South America. Tell: the sylvan host of yellow fever is a primate.",
    "Nipah reservoir")],
  c(49, 14, 16)),

Q("Hemorrhagic fevers", IO3,
  "A traveler returns from an endemic country with fever, headache and muscle pain that progress to nosebleed, "
  "vomiting, jaundice and liver and kidney damage. Which disease fits?",
  ("Yellow fever",
   "Correct. Yellow fever starts with acute fever, headache and muscle pain and may progress to oral hemorrhage, "
   "nosebleed, vomiting, jaundice, and liver and kidney damage, with a significant mortality rate. It is eliminated "
   "in the United States but still a risk for travelers to endemic countries."),
  [("Dengue fever",
    "Dengue fever is usually a mild infection; its severe form, dengue hemorrhagic shock syndrome or break-bone "
    "fever, is marked by extreme muscle and joint pain. Jaundice with liver and kidney damage after travel points to "
    "yellow fever.",
    "other hemorrhagic flavivirus"),
   ("Hepatitis C",
    "Hepatitis C causes jaundice too, but it is acquired through blood contact and most often becomes chronic liver "
    "disease without overt symptoms. An acute travel fever with bleeding and kidney damage is yellow fever.",
    "jaundice taken alone"),
   ("Colorado tick fever",
    "Colorado tick fever is the most common tick-borne viral fever in the United States, in the Rocky Mountain "
    "states; it is not a travel illness with bleeding and jaundice. Those findings after a trip abroad point to "
    "yellow fever.",
    "domestic arbovirus")],
  c(49, 43, 48)),

Q("Hemorrhagic fevers", IO3,
  "A traveler with dengue develops extreme muscle and joint pain in the severe hemorrhagic shock form. What nickname "
  "is given to this form?",
  ("Break-bone fever",
   "Correct. Dengue hemorrhagic shock syndrome is called break-bone fever for its extreme muscle and joint pain, and "
   "it can be fatal in some cases. Ordinary dengue fever, a flavivirus carried by the Aedes mosquito, is usually a "
   "mild infection."),
  [("Hydrophobia",
    "Hydrophobia, fear of water, is another name for rabies, a slow, progressive zoonotic disease spread by mammal "
    "bites. The dengue form with extreme muscle and joint pain is break-bone fever. Tell: the dengue nickname "
    "describes the pain.",
    "rabies nickname"),
   ("German measles",
    "German measles is rubella, a togavirus infection that is generally mild after birth. The severe dengue form "
    "with extreme muscle and joint pain is break-bone fever, also called dengue hemorrhagic shock syndrome.",
    "rubella nickname"),
   ("Red measles",
    "Red measles, or rubeola, is measles, caused by morbillivirus and spread by respiratory aerosols. The severe "
    "dengue form with extreme muscle and joint pain is break-bone fever. Tell: measles nicknames describe a rash, "
    "not pain.",
    "measles nickname")],
  c(49, 30, 41, 24)),

Q("Hemorrhagic fevers", IO4,
  "Dengue fever virus reaches humans through which vector?",
  ("Aedes mosquitoes",
   "Correct. Dengue fever is caused by a flavivirus carried by the Aedes mosquito; it is not common in the "
   "continental United States. Aedes aegypti also carries yellow fever in its urban cycle, so the two hemorrhagic "
   "fevers share a mosquito genus."),
  [("Biting ticks",
    "Ticks carry Colorado tick fever, the most common tick-borne viral fever in the United States, and some "
    "bunyaviruses. Dengue is carried by the Aedes mosquito. Tell: both hemorrhagic flaviviruses here, dengue and "
    "yellow fever, ride on Aedes.",
    "tick vector"),
   ("Rodent droppings",
    "Dried rodent waste spreads the Sin Nombre hantavirus, and rodent excreta spread the arenaviruses. Dengue fever "
    "is carried by the Aedes mosquito. Tell: dengue is an arbovirus, so it needs an arthropod, not an animal "
    "reservoir's waste.",
    "rodent-borne viruses"),
   ("Infected bat urine",
    "Bat urine is linked to Nipah virus. Dengue fever, a flavivirus, is carried by the Aedes mosquito and is not "
    "common in the continental United States. Tell: dengue is arthropod-borne.",
    "Nipah reservoir")],
  c(49, 48, 14, 16)),

# ---------------------------------------------------------------- Human immunodeficiency virus (19)
Q("Human immunodeficiency virus", IO3,
  "Human immunodeficiency virus is placed in which group of RNA (ribonucleic acid) viruses?",
  ("Retrovirus",
   "Correct. Human immunodeficiency virus (types 1 and 2) is a retrovirus with single-stranded RNA (ribonucleic "
   "acid), genus Lentivirus. Retroviruses are the enveloped group whose single-stranded genome encodes reverse "
   "transcriptase, and the disease listed for them is acquired immunodeficiency syndrome."),
  [("Flavivirus",
    "Flaviviruses are the enveloped group of dengue fever, yellow fever and hepatitis C, named for yellow because "
    "they tend to cause jaundice. Human immunodeficiency virus is a retrovirus whose genome encodes reverse "
    "transcriptase.",
    "flavivirus"),
   ("Togavirus",
    "Togaviruses, such as Rubivirus of rubella, have single-stranded RNA (ribonucleic acid) with a loose envelope. "
    "Human immunodeficiency virus is a retrovirus, genus Lentivirus. Tell: among these RNA viruses, only the "
    "retroviruses encode reverse transcriptase.",
    "togavirus"),
   ("Paramyxovirus",
    "Paramyxoviruses (measles, mumps, respiratory syncytial virus) also form syncytia, which may suggest a link, but "
    "human immunodeficiency virus is a retrovirus whose genome encodes reverse transcriptase. Tell: shared giant "
    "cells, different family.",
    "syncytia shared with paramyxoviruses")],
  c(52, 50, 41, 19)),

Q("Human immunodeficiency virus", IO2,
  "What does the reverse transcriptase of human immunodeficiency virus make from the single-stranded viral genome?",
  ("Double-stranded DNA (deoxyribonucleic acid)",
   "Correct. Human immunodeficiency virus encodes reverse transcriptase, which makes a double-stranded DNA "
   "(deoxyribonucleic acid) from the single-stranded RNA (ribonucleic acid) genome. That DNA copy is then "
   "permanently integrated into the host DNA, which is how the virus writes its genes into the cell."),
  [("Single-stranded DNA (deoxyribonucleic acid)",
    "The enzyme's product is double-stranded, not single-stranded. Reverse transcriptase turns the single-stranded "
    "RNA (ribonucleic acid) genome into double-stranded DNA (deoxyribonucleic acid), which is then integrated into "
    "the host chromosome.",
    "strand count"),
   ("Double-stranded RNA (ribonucleic acid)",
    "Double-stranded RNA (ribonucleic acid) is the genome of the reoviruses, such as rotavirus. Reverse "
    "transcriptase makes DNA (deoxyribonucleic acid). Tell: reverse means backward from the usual flow, RNA to "
    "DNA.",
    "reovirus genome"),
   ("Single-stranded RNA (ribonucleic acid)",
    "Single-stranded RNA (ribonucleic acid) is what the virus carries in, the template the enzyme reads, not what it "
    "makes. Reverse transcriptase builds a double-stranded DNA (deoxyribonucleic acid) copy of it.",
    "template taken for product")],
  c(52, 58, 50)),

Q("Human immunodeficiency virus", IO1,
  "Which sequence matches the early steps of human immunodeficiency virus replication in a host cell?",
  ("Attach, fuse, reverse transcribe, integrate",
   "Correct. The virus attaches to CD4 (cluster of differentiation 4) and a co-receptor, fuses with the cell "
   "membrane, then reverse transcriptase makes a DNA (deoxyribonucleic acid) copy of the viral RNA (ribonucleic "
   "acid), and that viral DNA is integrated into the host chromosome. It can then produce a lytic infection or "
   "remain latent."),
  [("Fuse, attach, integrate, reverse transcribe",
    "Fusion cannot come before attachment: the virus first binds CD4 (cluster of differentiation 4) and a "
    "co-receptor, then fuses. Integration also needs the DNA (deoxyribonucleic acid) copy that reverse "
    "transcription makes first.",
    "order reversed"),
   ("Attach, integrate, fuse, reverse transcribe",
    "Integration cannot precede fusion and reverse transcription: the genome must enter by fusion and be copied into "
    "DNA (deoxyribonucleic acid) before it can be inserted into the host chromosome. Order: attach, fuse, reverse "
    "transcribe, integrate.",
    "integration too early"),
   ("Attach, fuse, integrate, reverse transcribe",
    "Integration inserts viral DNA (deoxyribonucleic acid), and that DNA exists only after reverse transcriptase "
    "copies the viral RNA (ribonucleic acid). Reverse transcription therefore comes before integration, not after.",
    "last two swapped")],
  c(58, 52)),

Q("Human immunodeficiency virus", IO1,
  "Human immunodeficiency virus binds the CD4 (cluster of differentiation 4) marker on a white blood cell. What else "
  "must the cell carry for infection?",
  ("A co-receptor",
   "Correct. The virus can only infect host cells that have the required CD4 (cluster of differentiation 4) marker "
   "plus a co-receptor, such as T-helper cells. The viral gp120 (glycoprotein 120) engages both the CD4 receptor and "
   "the co-receptor before the virus fuses with the cell membrane."),
  [("A ciliated surface",
    "Cilia are what influenza A binds, on ciliated cells of the respiratory mucosa. Human immunodeficiency virus needs "
    "CD4 (cluster of differentiation 4) plus a co-receptor. Tell: the cells it targets are T-helper cells, not "
    "airway lining.",
    "influenza target"),
   ("Glycoprotein 120 spikes",
    "Glycoprotein 120 (gp120) spikes sit on the virus, not the cell; they are what binds the cell's receptors. The "
    "cell must carry the CD4 (cluster of differentiation 4) marker and a co-receptor.",
    "viral part taken for cell part"),
   ("Integrase molecules",
    "Integrase molecules are carried inside the virion, next to reverse transcriptase and protease; integrase acts "
    "after entry. To be infected, the cell must carry the CD4 (cluster of differentiation 4) marker plus a "
    "co-receptor.",
    "viral enzyme taken for receptor")],
  c(52, 53, 58, 12)),

Q("Human immunodeficiency virus", IO1,
  "Which spike glycoprotein of human immunodeficiency virus engages the cell's CD4 (cluster of differentiation 4) "
  "receptor and co-receptor?",
  ("gp120 (glycoprotein 120)",
   "Correct. In the diagram of the virus's attachment, the gp120 (glycoprotein 120) head of each spike engages the "
   "CD4 (cluster of differentiation 4) receptor and the co-receptor on the white blood cell, while gp41 "
   "(glycoprotein 41) forms the stem in the envelope. Binding is the first step before fusion."),
  [("gp41 (glycoprotein 41)",
    "gp41 (glycoprotein 41) is the stem anchoring each spike in the envelope, and it shows promise as a drug "
    "target. The head that engages CD4 (cluster of differentiation 4) and the co-receptor is gp120 (glycoprotein "
    "120).",
    "other envelope glycoprotein"),
   ("Hemagglutinin (H spike)",
    "Hemagglutinin is the influenza spike that allows binding to host cells, its most important virulence factor. "
    "Human immunodeficiency virus binds with gp120 (glycoprotein 120). Tell: H and N spikes belong to influenza.",
    "influenza spike"),
   ("Neuraminidase (N spike)",
    "Neuraminidase is the influenza spike that hydrolyzes mucus and assists budding and release, not binding. "
    "Human immunodeficiency virus binds CD4 (cluster of differentiation 4) and a co-receptor with gp120 "
    "(glycoprotein 120).",
    "influenza spike")],
  ci(53, 58, 7)),

Q("Human immunodeficiency virus", IO1,
  "After human immunodeficiency virus genes are integrated into the host chromosome, which outcome can follow?",
  ("Lytic or latent infection",
   "Correct. Once reverse transcriptase has made a DNA (deoxyribonucleic acid) copy and that viral DNA is integrated "
   "into the host chromosome, the virus can produce a lytic infection or remain latent, possibly for years or "
   "decades. The integration is permanent."),
  [("Removal of the viral genes",
    "The viral genes are not removed: they are permanently integrated into host DNA (deoxyribonucleic acid), and "
    "there is no cure yet. The outcomes that follow integration are a lytic infection or latency.",
    "integration reversible"),
   ("Leukemic transformation",
    "Leukemia and lymphoma are associated with the T-cell lymphotropic viruses I and II, related retroviruses. After "
    "integration, human immunodeficiency virus either produces a lytic infection or remains latent.",
    "T-cell lymphotropic virus"),
   ("Fusion with the membrane",
    "Fusion with the cell membrane happens before reverse transcription and integration, right after attachment to "
    "CD4 (cluster of differentiation 4) and a co-receptor. What follows integration is a lytic infection or "
    "latency.",
    "step out of order")],
  c(58, 52, 64)),

Q("Human immunodeficiency virus", IO2,
  "How does human immunodeficiency virus permanently add its genes to the DNA (deoxyribonucleic acid) of a host cell?",
  ("Reverse transcribe, integrate",
   "Correct. Reverse transcriptase makes a double-stranded DNA (deoxyribonucleic acid) from the single-stranded RNA "
   "(ribonucleic acid) genome, and the viral genes are then permanently integrated into the host DNA. These two "
   "steps are what let a retrovirus write its genetics into the cell."),
  [("Antigenic shift between hosts",
    "Antigenic shift is the influenza A recombination event in which a gene or RNA (ribonucleic acid) strand is "
    "swapped with one from an influenza virus of another animal host. It changes the virus, not the host's DNA "
    "(deoxyribonucleic acid).",
    "influenza shift"),
   ("Antigenic drift by mutation",
    "Antigenic drift is the constant, random mutation that gradually changes influenza H and N spikes. It alters the "
    "virus's own genes. Human immunodeficiency virus inserts its genes into host DNA (deoxyribonucleic acid) by "
    "reverse transcription and integration.",
    "influenza drift"),
   ("Segments entering the nucleus",
    "Genome segments entering the nucleus to be transcribed and translated is the influenza infection process, a "
    "segmented RNA (ribonucleic acid) virus. Human immunodeficiency virus copies its RNA into DNA (deoxyribonucleic "
    "acid) and integrates it.",
    "influenza replication")],
  c(52, 58, 6, 9)),

Q("Human immunodeficiency virus", IO5,
  "Which envelope glycoprotein of human immunodeficiency virus is showing some promise as a vaccine target?",
  ("gp120 (glycoprotein 120)",
   "Correct. The envelope glycoproteins gp41 and gp120 are showing some promise as a drug target and a vaccine "
   "target, respectively, so gp120 (glycoprotein 120), the spike head that binds the cell's receptors, is the "
   "vaccine target. No vaccine is presently available."),
  [("gp41 (glycoprotein 41)",
    "gp41 (glycoprotein 41) is the envelope glycoprotein showing promise as a drug target, not a vaccine target; the "
    "pairing is respective, gp41 for drugs and gp120 for a vaccine. Tell: gp41 is the stem, gp120 the head.",
    "drug target swapped"),
   ("Reverse transcriptase",
    "Reverse transcriptase is an enzyme inside the virion and a drug target: therapies inhibit it, along with "
    "protease and integrase. It is not an envelope glycoprotein. The vaccine target named is gp120 (glycoprotein "
    "120).",
    "enzyme drug target"),
   ("The capsid protein",
    "The capsid lies inside the envelope and holds the RNA (ribonucleic acid) strands and enzymes; it is not one of "
    "the envelope glycoproteins named as targets. The vaccine target showing promise is gp120 (glycoprotein 120).",
    "internal protein")],
  c(53, 64)),

Q("Human immunodeficiency virus", IO5,
  "A patient asks to be immunized against human immunodeficiency virus. What is the current status of a vaccine?",
  ("None is available yet",
   "Correct. No vaccine for human immunodeficiency virus is presently available, though the envelope glycoprotein "
   "gp120 (glycoprotein 120) shows some promise as a vaccine target. Prevention relies on strategies that limit "
   "exposure, such as condoms, mutually monogamous relationships, universal precautions and pre-exposure "
   "prophylaxis."),
  [("Live attenuated vaccine",
    "An attenuated viral vaccine, MMR (measles, mumps, rubella), prevents measles, mumps and rubella. There is no "
    "vaccine for human immunodeficiency virus. Tell: the virus's prevention list is about limiting exposure, not "
    "immunization.",
    "MMR model"),
   ("Inactivated vaccine series",
    "An inactivated vaccine series is used for rabies after exposure (human diploid cell vaccine, 6 doses with 2 "
    "boosters) and for polio (Salk). No vaccine is presently available for human immunodeficiency virus.",
    "rabies / polio model"),
   ("Monoclonal antibody shot",
    "Monoclonal antibodies give newborns passive immunization against respiratory syncytial virus. No vaccine or "
    "such product is described for human immunodeficiency virus; prevention means limiting exposure. Tell: passive "
    "antibodies are the infant airway virus.",
    "respiratory syncytial virus model")],
  c(64, 53, 42, 36, 28)),

Q("Human immunodeficiency virus", IO4,
  "A mother with human immunodeficiency virus asks how the virus could reach her infant after delivery. Which route "
  "is a recognized one?",
  ("Breast milk",
   "Correct. Transmission occurs by direct and specific routes, mainly sexual intercourse and blood or blood "
   "products, and babies may be infected in utero, during birth, and from breast feeding. After delivery, breast "
   "feeding is the route that remains."),
  [("Her saliva",
    "Saliva is not considered a likely source of infection, because the virus does not survive long outside the "
    "body. Of the routes to an infant, the one that continues after delivery is breast feeding.",
    "saliva"),
   ("Her tears",
    "Tears, like urine, sweat and saliva, are not considered likely sources of infection; the virus does not survive "
    "long outside the body. A baby may be infected in utero, during birth, or from breast feeding.",
    "tears"),
   ("Her sweat",
    "Sweat is not considered a likely source of infection. Transmission needs direct and specific routes: sexual "
    "intercourse, blood or blood products, and for babies in utero, at birth or from breast feeding.",
    "sweat")],
  c(54)),

Q("Human immunodeficiency virus", IO4,
  "Why is the receptive partner in anal intercourse more likely to acquire human immunodeficiency virus?",
  ("Trauma to rectal mucosa",
   "Correct. Anal sex provides a portal of entry for the virus, and the receptive partner is more likely to be "
   "infected because of trauma to the rectal mucosa. Lacerations during sexual intercourse let infected blood or "
   "semen reach the dendritic cells beneath the surface."),
  [("Exposure to saliva",
    "Saliva is not considered a likely source of infection, since the virus does not survive long outside the body. "
    "The receptive partner's extra risk comes from trauma to the rectal mucosa, a portal of entry.",
    "saliva"),
   ("Exposure to sweat",
    "Sweat, with urine and tears, is not considered a likely source of infection. The receptive partner is at more "
    "risk because trauma to the rectal mucosa opens a portal of entry for infected secretions or blood.",
    "sweat"),
   ("Skin contact alone",
    "Intact skin contact is not the portal. The virus enters through mucous membranes or skin breaks such as "
    "lacerations during intercourse, and the receptive partner's risk comes from trauma to the rectal mucosa.",
    "casual contact")],
  c(56, 54, 55, 58)),

Q("Human immunodeficiency virus", IO3,
  "After human immunodeficiency virus crosses a mucous membrane, which cells beneath the epithelium shelter and "
  "amplify it first?",
  ("Dendritic cells",
   "Correct. The virus enters through mucous membrane or skin and travels to dendritic phagocytes beneath the "
   "epithelium, where it multiplies and is shed; dendritic cells underlying the skin shelter and amplify it. It then "
   "spreads to lymphatic organs, bone marrow and the circulation, amplified by macrophages."),
  [("Ciliated cells",
    "Ciliated cells of the respiratory mucosa are where influenza A binds. Human immunodeficiency virus, after "
    "crossing a membrane or skin, travels to the dendritic cells beneath the epithelium. Tell: the first shelter is a "
    "phagocyte, not airway lining.",
    "influenza target"),
   ("Liver cells",
    "The liver is the destination of hepatitis A virus, carried there in the blood, and the target of hepatitis C. "
    "Human immunodeficiency virus is first sheltered and amplified by dendritic cells under the epithelium.",
    "hepatitis target"),
   ("Salivary gland cells",
    "The parotid salivary glands swell in mumps, a paramyxovirus infection. Human immunodeficiency virus is taken "
    "up first by dendritic cells beneath the epithelium, then amplified by macrophages in lymph organs, marrow and "
    "blood.",
    "mumps target")],
  ci(55, 58, 12, 72, 22)),

Q("Human immunodeficiency virus", IO3,
  "In human immunodeficiency virus infection, giant T cells and other multinucleate syncytia form. What does this "
  "allow the virus to do?",
  ("Spread directly cell to cell",
   "Correct. A primary effect of the infection is the formation of giant T cells and other syncytia (multinucleate "
   "enlarged host cells), which allow the virus to spread directly from cell to cell. Respiratory syncytial virus "
   "shows the same syncytium formation."),
  [("Evade by antigenic drift",
    "Antigenic drift is the constant mutation of influenza H and N spikes that lowers the host immune response. "
    "Syncytia work differently: fused giant cells let human immunodeficiency virus spread directly from cell to "
    "cell.",
    "influenza drift"),
   ("Bud with a stolen envelope",
    "Budding off the host cell with an envelope stolen from host material is the influenza exit. Syncytia, the fused "
    "giant T cells of human immunodeficiency virus infection, allow spread directly from cell to cell.",
    "influenza release"),
   ("Release virus in the brain",
    "Release of virus in the central nervous system, with toxic effect and inflammation, is done by infected "
    "macrophages, a separate primary effect. Syncytia are the fused giant cells that allow spread from cell to cell.",
    "other primary effect")],
  c(59, 19, 6, 9)),

Q("Human immunodeficiency virus", IO3,
  "Which effect of human immunodeficiency virus infection is classed as secondary rather than primary?",
  ("Opportunistic infections",
   "Correct. The secondary effect is destruction of CD4 (cluster of differentiation 4) lymphocytes, the T-helper "
   "cells, which allows opportunistic infections and malignancies; tuberculosis is one of the most frequent causes "
   "of death among people living with the virus."),
  [("Extreme leukopenia",
    "Extreme leukopenia, lymphocytes in particular, is a primary effect of the infection. Secondary effects follow "
    "from the loss of CD4 (cluster of differentiation 4) T-helper cells: opportunistic infections and malignancies.",
    "primary effect"),
   ("Giant T-cell syncytia",
    "Giant T cells and other syncytia are a primary effect, letting the virus spread cell to cell. The secondary "
    "effects are what the loss of T-helper cells permits: opportunistic infections and malignancies.",
    "primary effect"),
   ("Toxic brain inflammation",
    "Release of virus in the central nervous system by infected macrophages, with toxic effect and inflammation, is "
    "a primary effect. Opportunistic infections, enabled by the destruction of T-helper cells, are secondary.",
    "primary effect")],
  c(59)),

Q("Human immunodeficiency virus", IO3,
  "A young adult has a mononucleosis-like illness after infection with human immunodeficiency virus, and the symptoms "
  "soon disappear. What usually follows?",
  ("Years without symptoms",
   "Correct. Initial infection often involves mononucleosis-like symptoms that soon disappear, and an asymptomatic "
   "phase follows that can last 2-15 years (about 10 on average). Symptoms track the viral blood level and the "
   "level of T-helper cells."),
  [("Rapid fatal encephalitis",
    "Encephalitis with convulsions, paralysis and coma is the severe form of arbovirus infection. After the passing "
    "mononucleosis-like illness, human immunodeficiency virus usually enters an asymptomatic phase lasting years.",
    "arbovirus encephalitis"),
   ("Full clearance of virus",
    "The virus is not cleared: its genes are permanently integrated into host DNA (deoxyribonucleic acid), and "
    "there is no cure yet. After the early illness comes an asymptomatic phase that can last years.",
    "clearance"),
   ("Chronic liver failure",
    "Chronic liver disease is the course of hepatitis C virus. After the early mononucleosis-like illness of human "
    "immunodeficiency virus, the next phase is asymptomatic and can last 2-15 years.",
    "hepatitis C course")],
  c(60, 47, 52, 64, 43)),

Q("Human immunodeficiency virus", IO6,
  "A person with a suspected exposure to human immunodeficiency virus needs a first-level screening test. Which "
  "test fits that level?",
  ("Latex agglutination",
   "Correct. Testing detects antibodies specific to the virus and is done at two levels. Initial screening, as after "
   "a suspected exposure, uses ELISA (enzyme-linked immunosorbent assay), latex agglutination and rapid antibody "
   "tests, which give rapid results but may give false positives."),
  [("Western blot",
    "Western blot analysis is the second level, the follow-up that detects proteins and antibodies to rule out "
    "false positives. It does not come first. Tell: screening is fast and may give false positives; the Western "
    "blot confirms.",
    "confirmatory test first"),
   ("Rapid immunofluorescence",
    "Rapid immunofluorescence tests detect influenza A antigens in a pharyngeal specimen. Screening for human "
    "immunodeficiency virus detects antibodies with ELISA (enzyme-linked immunosorbent assay), latex agglutination "
    "or rapid antibody tests.",
    "influenza test"),
   ("Diagnosis by exclusion",
    "Diagnosis by exclusion of other likely agents is how SARS (severe acute respiratory syndrome) coronavirus was diagnosed. Human immunodeficiency "
    "virus has specific antibody tests, starting with screening by latex agglutination, ELISA (enzyme-linked "
    "immunosorbent assay) or rapid tests.",
    "SARS approach")],
  c(61, 13, 39)),

Q("Human immunodeficiency virus", IO6,
  "A rapid antibody test for human immunodeficiency virus comes back positive. Which test follows to rule out a "
  "false positive?",
  ("Western blot",
   "Correct. Screening tests such as ELISA (enzyme-linked immunosorbent assay), latex agglutination and rapid "
   "antibody tests give rapid results but may give false positives, so the second level is Western blot analysis, "
   "detecting proteins and antibodies, to rule out any false positive."),
  [("Latex agglutination",
    "Latex agglutination is another first-level screening test, rapid but prone to false positives like the rapid "
    "test already done. The confirmatory second level is Western blot analysis.",
    "second screening test"),
   ("Retest in 3 to 6 months",
    "Retesting 3-6 months later answers a different problem, a possible false negative in someone who may have been "
    "exposed. A positive screen needs Western blot analysis to rule out a false positive.",
    "false-negative step"),
   ("A second rapid test",
    "Repeating a rapid antibody test repeats a screening method that may give false positives. The follow-up that "
    "rules out a false positive is Western blot analysis, detecting viral proteins and antibodies.",
    "repeat screening")],
  c(61)),

Q("Human immunodeficiency virus", IO6,
  "A person tests negative for antibodies to human immunodeficiency virus shortly after a possible exposure. What "
  "is advised?",
  ("Retest in 3 to 6 months",
   "Correct. False negatives can occur, so persons who may have been exposed should be tested a second time 3-6 "
   "months later. Testing detects antibodies specific to the virus, so an early negative does not settle the "
   "question."),
  [("Western blot now",
    "Western blot analysis is the follow-up used to rule out false positives after a positive screen. This test was "
    "negative; the concern is a false negative, answered by testing again 3-6 months later.",
    "false-positive step"),
   ("No further testing",
    "Stopping after one negative ignores false negatives, which can also occur because testing detects antibodies. "
    "A person who may have been exposed should be tested a second time 3-6 months later.",
    "negative taken as final"),
   ("Start vaccination",
    "There is no vaccine presently available for human immunodeficiency virus. After a negative antibody test "
    "following possible exposure, the advice is to test a second time 3-6 months later.",
    "vaccine exists")],
  c(61, 64)),

Q("Human immunodeficiency virus", IO1,
  "A drug that inhibits integrase blocks which step of human immunodeficiency virus replication?",
  ("Viral integration",
   "Correct. Integrase inserts the viral DNA (deoxyribonucleic acid) made by reverse transcriptase into the host "
   "chromosome, so inhibiting it (inhibiting viral integration) stops that step. Therapies also inhibit reverse "
   "transcriptase and protease, and fusion."),
  [("Reverse transcription",
    "Reverse transcription is blocked by reverse transcriptase inhibitors, a separate class. It comes just before "
    "integration: the enzyme makes the DNA (deoxyribonucleic acid) copy that integrase then inserts into the host "
    "chromosome.",
    "neighboring step"),
   ("Fusion with the membrane",
    "Fusion of the virus with the cell membrane is the target of fusion inhibitors, another class. Integrase acts "
    "later, inserting the viral DNA (deoxyribonucleic acid) into the host chromosome.",
    "fusion inhibitor"),
   ("Attachment to the cell",
    "Attachment is the binding of gp120 (glycoprotein 120) to CD4 (cluster of differentiation 4) and a co-receptor, "
    "the first step. Integrase works after entry and reverse transcription, inserting viral genes into host DNA "
    "(deoxyribonucleic acid).",
    "first step")],
  c(64, 58, 53)),

Q("Human immunodeficiency virus", IO3,
  "Current drug therapy for human immunodeficiency virus, including highly active antiretroviral therapy, is mainly "
  "geared toward which aim?",
  ("Slowing disease progress",
   "Correct. There is no cure yet; therapies are most often geared toward slowing down the progress of the disease "
   "or diminishing the symptoms. They inhibit the viral enzymes reverse transcriptase, protease and integrase, "
   "inhibit fusion and integration, and are combined as highly active antiretroviral therapy."),
  [("Eradicating the virus",
    "Eradication is not the stated aim: there is no cure yet, and the viral genes are permanently integrated into "
    "host DNA (deoxyribonucleic acid). Newer drugs are succeeding at eradicating hepatitis C virus, not this one.",
    "cure"),
   ("Inducing lasting immunity",
    "Lasting immunity would need a vaccine, and none is presently available for this virus. Drug therapy inhibits "
    "viral enzymes, fusion and integration to slow the progress of the disease or diminish its symptoms.",
    "vaccine-like effect"),
   ("Reversing liver damage",
    "Lessening liver damage is the aim of interferon and ribavirin in hepatitis C. Therapy for human "
    "immunodeficiency virus aims to slow the progress of the disease or diminish its symptoms.",
    "hepatitis C therapy")],
  c(64, 52, 43)),

# ---------------------------------------------------------------- Acquired immunodeficiency syndrome (4)
QO("Acquired immunodeficiency syndrome", IO3,
   "Symptoms of acquired immunodeficiency syndrome appear when the CD4 (cluster of differentiation 4) cell level "
   "falls below which number?",
   [("50",
     "50 is far lower than the threshold. Symptoms of acquired immunodeficiency syndrome (fever, swollen nodes, "
     "diarrhea, weight loss, opportunistic infections) appear once CD4 (cluster of differentiation 4) cells fall "
     "below 200.",
     "too low"),
    ("100",
     "100 is below the threshold, not the threshold itself. Symptoms of acquired immunodeficiency syndrome appear "
     "when CD4 (cluster of differentiation 4) cell levels fall below 200, the same number used in the case "
     "definition.",
     "too low"),
    ("200",
     "Correct. When CD4 (cluster of differentiation 4) cell levels fall below 200, symptoms of acquired "
     "immunodeficiency syndrome appear: fever, swollen lymph nodes, diarrhea, weight loss, neurological symptoms, "
     "opportunistic infections and cancers. A count below 200 is also one of the case criteria.",
     None),
    ("500",
     "500 is above the threshold. Symptoms of acquired immunodeficiency syndrome appear only once CD4 (cluster of "
     "differentiation 4) cell levels fall below 200, the count also used in the clinical case definition.",
     "too high")],
   2, c(60, 62)),

Q("Acquired immunodeficiency syndrome", IO6,
  "A man positive for human immunodeficiency virus has a CD4 (cluster of differentiation 4) count well above 200, "
  "but his CD4 cells are 12% of all lymphocytes, and he has no defining illness. Does he meet the case definition "
  "of acquired immunodeficiency syndrome?",
  ("Yes, by the percentage rule",
   "Correct. The clinical diagnosis needs a positive test for the virus plus ONE additional guideline: a CD4 "
   "(cluster of differentiation 4) count under 200, CD4 cells under 14% of all lymphocytes, or one or more "
   "defining illnesses on the list. At 12%, he meets the percentage guideline even with a higher count."),
  [("No, his count is too high",
    "A count under 200 is only one of three alternative guidelines; any one suffices with a positive test. His CD4 "
    "(cluster of differentiation 4) cells at 12% of lymphocytes fall below the 14% guideline, so he qualifies.",
    "count is the only criterion"),
   ("No, he needs a defining illness",
    "A defining illness is one option, not a requirement. With a positive test, either a CD4 (cluster of "
    "differentiation 4) count under 200 or CD4 cells under 14% of lymphocytes also meets the definition, and his "
    "12% does.",
    "illness required"),
   ("No, two guidelines are needed",
    "The definition asks for a positive test and ONE of the additional guidelines, not two. His CD4 (cluster of "
    "differentiation 4) share of 12% of lymphocytes, below 14%, is enough on its own.",
    "two criteria needed")],
  c(62)),

Q("Acquired immunodeficiency syndrome", IO3,
  "Which respiratory illness is on the list of AIDS-defining (acquired immunodeficiency syndrome-defining) illnesses?",
  ("Pneumocystis pneumonia",
   "Correct. Pneumocystis jiroveci pneumonia is listed under the respiratory tract among the AIDS-defining "
   "(acquired immunodeficiency syndrome-defining) illnesses, with tuberculosis, Mycobacterium avium complex, "
   "herpes simplex bronchitis and candidiasis of the airways. A defining illness meets the case definition."),
  [("Hantavirus pulmonary syndrome",
    "Hantavirus (Sin Nombre) pulmonary syndrome, with high fever, lung edema and pulmonary failure, comes from "
    "airborne dried rodent waste and is not on the AIDS-defining (acquired immunodeficiency syndrome-defining) "
    "list. Pneumocystis pneumonia is.",
    "other viral lung disease"),
   ("Mumps parotitis",
    "Mumps causes epidemic parotitis, painful swelling of the parotid salivary glands, and is not an AIDS-defining "
    "(acquired immunodeficiency syndrome-defining) illness. The respiratory one on that list is Pneumocystis "
    "jiroveci pneumonia.",
    "unrelated viral illness"),
   ("Hepatitis A infection",
    "Hepatitis A is a picornavirus infection, spread fecal-orally and not carried chronically; it is not on the "
    "AIDS-defining (acquired immunodeficiency syndrome-defining) list. That list's respiratory entries include "
    "Pneumocystis pneumonia.",
    "unrelated viral illness")],
  ci(63, 62, 14, 22, 72)),

Q("Acquired immunodeficiency syndrome", IO3,
  "Which nervous system illness is on the list of AIDS-defining (acquired immunodeficiency syndrome-defining) "
  "illnesses?",
  ("Brain toxoplasmosis",
   "Correct. Toxoplasmosis of the brain is listed under the nervous system among the AIDS-defining (acquired "
   "immunodeficiency syndrome-defining) illnesses, with extrapulmonary cryptococcosis, encephalopathy from the "
   "virus, lymphoma of the brain and progressive multifocal leukoencephalopathy."),
  [("Spongiform encephalopathy",
    "Spongiform encephalopathies are prion diseases, neurodegenerative with extremely long incubation periods, and "
    "not on the AIDS-defining (acquired immunodeficiency syndrome-defining) list. A listed brain infection is "
    "toxoplasmosis.",
    "prion disease"),
   ("Rabies encephalitis",
    "Rabies is a slow, progressive zoonotic disease spread by mammal bites and scratches; it is not an AIDS-defining "
    "(acquired immunodeficiency syndrome-defining) illness. A listed brain infection is toxoplasmosis of the "
    "brain.",
    "zoonotic encephalitis"),
   ("LaCrosse encephalitis",
    "LaCrosse encephalitis is an arboviral encephalitis of the eastern United States and Canada, not an "
    "AIDS-defining (acquired immunodeficiency syndrome-defining) illness. A listed brain infection is "
    "toxoplasmosis of the brain.",
    "arboviral encephalitis")],
  ci(63, 62, 80, 30, 48)),
]

CLUSTERS_C = [
    # the two yellow-fever cycle items answer each other (urban = humans + Aedes aegypti; sylvan = forest monkeys)
    (1, ["In the urban cycle of yellow fever", "A traveler to a South American forest region"]),
    # the dengue-vector item and the urban-cycle item both key Aedes; the hepatitis C family item names dengue's vector
    (1, ["Dengue fever virus reaches humans", "In the urban cycle of yellow fever"]),
    # gp120 binding and gp120 vaccine target share a key; the co-receptor item names gp120 binding in its explanation
    (1, ["Which spike glycoprotein of human immunodeficiency virus", "Which envelope glycoprotein of human",
         "Human immunodeficiency virus binds the CD4"]),
    # the replication-sequence item answers the lytic/latent, integrase-step and reverse-transcription items
    (1, ["Which sequence matches the early steps", "After human immunodeficiency virus genes are integrated",
         "A drug that inhibits integrase"]),
    (1, ["Which sequence matches the early steps", "How does human immunodeficiency virus permanently add"]),
    (1, ["What does the reverse transcriptase", "How does human immunodeficiency virus permanently add"]),
    # screening level, confirmation and retest answer each other
    (1, ["A person with a suspected exposure", "A rapid antibody test for human", "A person tests negative"]),
    # the two vaccine items
    (1, ["A patient asks to be immunized", "Which envelope glycoprotein of human"]),
    # CD4 threshold and the case definition share the 200 figure
    (1, ["Symptoms of acquired immunodeficiency syndrome appear", "A man positive for human immunodeficiency virus"]),
    # the two Table 25.A items
    (1, ["Which respiratory illness is on the list", "Which nervous system illness is on the list"]),
    # three hepatitis C items cross-reference the chronic course
    (1, ["Routine blood work finds hepatitis C", "Which serious complication may result"]),
    # mild fever vs encephalitis outcome
    (1, ["After mosquito bites, a camper", "An adult with an arbovirus encephalitis"]),
    # western equine vs St. Louis vs LaCrosse descriptors appear in each other's distractors
    (1, ["Which arboviral encephalitis of the western", "Which arboviral encephalitis is the most common",
         "Which statement describes the LaCrosse"]),
    # Colorado tick fever: the hiker item and the map item
    (1, ["A hiker in the Rocky Mountain states", "On a world map of major arboviral"]),
    # transmission items for the blood route
    (1, ["Why is the receptive partner", "A mother with human immunodeficiency virus"]),
]
