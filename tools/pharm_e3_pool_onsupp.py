# -*- coding: utf-8 -*-
"""Pharmacology I Exam 3 -- Oncology Drugs (Lecture 13), topic: monitoring, safe handling and supportive care.

KEYS ARE WRITTEN SHORT ON PURPOSE -- detail lives in the explanation. The key is authored FIRST (c == 0);
pharm_e3_partition.py rotates it.

SOURCE. Oncology Jax Pharmacology.pptx slides 79-84: dosing and administration (79), safety and handling (80),
hematologic supportive care with the hematopoiesis figure (81), gastrointestinal supportive care (82) and skin
(alopecia, extravasation; 84). Every slide was viewed rendered. No speaker notes.

WRITER.md v1 + EXPLAIN_DEEP.md: mis on every distractor; slides only; slides win on conflict.

LEFT OUT ON PURPOSE:
  * the emetogenic-potential table (slide 83): every line carries a dose; antiemetics are "discussed in GI" later;
  * the hematopoiesis figure's growth factor labels (slide 81) as keys: the slide names colony stimulating factors only
    as a correction for myelosuppression;
  * any number of hours or days as a bare key (cell lifespans appear as the reason, not as the answer);
  * the extravasation protocols drug by drug (which compress for which drug): not on the slide.
mis = misconception tag on every distractor (WRITER.md rule 5)
"""

D = "Oncology Jax Pharmacology.pptx"
IO_CLASS = "Identify drug classes used in the treatment of cancer in the following categories: traditional chemotherapy, small molecule inhibitors, monoclonal antibodies, immunotherapies"
IO_MOA = "Describe the molecular mechanisms of action for different classes of cancer medications"
IO_AE = "Identify unique and common adverse events of drug classes used in the treatment of cancer"
IO_MON = "Describe clinical monitoring and clinical interventions for common side effects of drug classes used in the treatment of cancer"
IO_EDU = "Discuss appropriate patient education related to commonly used oncology drug classes"

MECH, ADJ, REV, LAY, STAGE, RULED, COMP = ("confused mechanism or drug class", "adjacent fact", "reversed direction or value",
                                           "common lay belief", "wrong stage or severity", "ruled out by a stated finding",
                                           "competing diagnosis")


def Q(topic, io, slot, q, opts, slide):
    return {"topic": topic, "io": io, "slot": slot, "q": q, "opts": opts, "c": 0, "cite": "%s, Slide %d" % (D, slide)}


QUESTIONS = [

# ---- dosing and administration (slide 79) -------------------------------------------------------
Q("Dosing and administration", IO_MON, "monitoring",
  "Many chemotherapy regimens are count dependent. Which counts are monitored before a dose?",
  [["Platelets and neutrophils", "Correct. Many regimens are count dependent because the blood-forming system needs varying time to recover, so platelets and the absolute neutrophil count (ANC) are monitored before the next dose, along with renal and hepatic function."],
   ["Hemoglobin and red cells", "Red cell indices are not the listed counts; anemia appears months after chemotherapy because red cells live about 120 days. Count-dependent regimens follow platelets and the absolute neutrophil count.", ADJ],
   ["Monocytes and eosinophils", "These cell counts are not what count-dependent chemotherapy follows. The listed counts are platelets and the absolute neutrophil count, which recover on different timescales after each dose.", ADJ],
   ["Lymphocytes and basophils", "Lymphocyte and basophil counts are not the listed triggers for dosing. Count-dependent regimens are timed to recovery of the platelets and the absolute neutrophil count.", ADJ]], 79),

Q("Dosing and administration", IO_MON, "monitoring",
  "Which organ monitoring is listed for patients receiving chemotherapy?",
  [["Renal function, urinalysis, hepatic function", "Correct. Besides platelets and the absolute neutrophil count, chemotherapy patients need organ function monitoring: renal function, urinalysis and hepatic function. Many regimens are count dependent because the blood system needs varying time to recover."],
   ["Thyroid function, lipids, bone density", "These tests are not on the chemotherapy monitoring list. The organ monitoring listed is renal function, urinalysis and hepatic function, alongside blood counts.", ADJ],
   ["Pulmonary function, sputum, chest film", "Pulmonary function testing matters for drugs that cause pulmonary fibrosis, but the general organ list for chemotherapy is renal function, urinalysis and hepatic function.", ADJ],
   ["Vision, hearing, skin examination", "Specific drugs threaten hearing (platinum analogs) or the eyes (cytarabine), but the general monitoring list is renal function, urinalysis and hepatic function.", ADJ]], 79),

Q("Dosing and administration", IO_MON, "protocol",
  "What should be checked about how a chemotherapy drug is dosed?",
  [["Its age, size or weight basis", "Correct. One point under dosing and administration is to watch how drugs are being dosed: chemotherapy doses may be age dependent, based on body surface area, or weight based, so the basis of each order is checked before giving it."],
   ["Its timing with food", "Food timing is not the listed concern for chemotherapy orders. The check is the basis of the dose, whether it is age dependent, based on body surface area or weight based, along with count-dependent timing and organ function.", ADJ],
   ["Its brand name", "Brand matching is not the listed point. What to watch is how the drug is dosed, by age, by body surface area or by weight, together with platelets, absolute neutrophil count and organ function before the dose.", LAY],
   ["The patient's symptoms", "The listed dosing check is the basis of the dose, not symptoms: whether it is age dependent, based on body surface area or weight based, while blood counts and renal and hepatic function decide whether the dose can be given.", LAY]], 79),

# ---- safety and handling (slide 80) ---------------------------------------------------------------
Q("Safety and handling", IO_EDU, "protocol",
  "Which protective equipment is listed for staff handling or administering chemotherapy?",
  [["Gloves, gowns and shoe covers", "Correct. Proper personal protective equipment (PPE) must be used when handling or administering chemotherapy: gloves, gowns and shoe covers, with a mask and eye protection added when there is a risk of aerosolization."],
   ["Gloves alone, no gown", "Gloves alone are not enough protection for staff handling chemotherapy. The listed equipment is gloves, gowns and shoe covers, with a mask and eye protection added when aerosolization of hazardous materials is a risk.", STAGE],
   ["A mask, with no gloves", "A mask and eye protection are added when aerosolization is a risk, and gloves remain part of the baseline equipment. The listed equipment is gloves, gowns and shoe covers.", REV],
   ["No equipment once the bag is sealed", "Protective equipment is required when handling or administering chemotherapy, and the patient's excreta are hazardous afterward too. The listed equipment is gloves, gowns and shoe covers.", LAY]], 80),

Q("Safety and handling", IO_EDU, "protocol",
  "When should a mask and eye protection be added while handling chemotherapy?",
  [["When aerosolization is a risk", "Correct. Proper personal protective equipment must be used with chemotherapy: gloves, gowns and shoe covers as the baseline, with a mask and eye protection added when there is a risk of aerosolization of hazardous materials."],
   ["When the patient is neutropenic", "Neutropenia calls for protecting the patient from infection (no rectal administration, no fresh flowers). Staff add a mask and eye protection when aerosolization is a risk.", ADJ],
   ["When the drug is given orally", "An oral route is not the listed trigger for extra protection. A mask and eye protection are added to gloves, gowns and shoe covers when there is a risk of aerosolization of hazardous materials.", ADJ],
   ["When handling the patient's urine", "Excreta are hazardous and are handled with protective equipment, but they are not the stated trigger for a mask and eye protection. That trigger is a risk of aerosolization of hazardous materials.", ADJ]], 80),

Q("Safety and handling", IO_EDU, "education",
  "What should families and staff be taught about a chemotherapy patient's excreta, such as diapers and blood?",
  [["They are hazardous for a time", "Correct. Patient excreta (diapers, blood and so on) should be considered hazardous, and how long depends on the chemotherapy being given, so families and staff handle them with protective equipment for that period."],
   ["They are safe once the infusion ends", "Excreta stay hazardous after the infusion ends; how long depends on the chemotherapy given. Diapers, blood and other excreta should be handled as hazardous materials for that time, with protective equipment.", STAGE],
   ["They are hazardous with oral drugs alone", "The hazard is not limited to oral drugs. Patient excreta, such as diapers and blood, should be considered hazardous for a time that depends on the chemotherapy being given, whatever its route.", ADJ],
   ["They are hazardous to pregnant staff alone", "The hazard is not limited to pregnant staff; excreta are treated as hazardous for everyone who handles them, for a time that depends on the chemotherapy given, with gloves, gowns and shoe covers.", ADJ]], 80),

# ---- hematologic supportive care (slide 81) ---------------------------------------------------------
Q("Hematologic supportive care", IO_AE, "adverse effect",
  "What is the most common dose-limiting side effect of chemotherapy?",
  [["Myelosuppression", "Correct. Myelosuppression is the most common dose-limiting side effect of chemotherapy. It generally takes time to develop, raises the risk of infection, anemia and bleeding, and is corrected with time, replacement or colony stimulating factors."],
   ["Alopecia", "Alopecia is very distressing and has no good pharmacotherapy, but it does not limit the dose that can be given. The most common dose-limiting side effect is myelosuppression, which raises the risk of infection, anemia and bleeding.", ADJ],
   ["Mucositis", "Mucositis is very painful and can stop the patient eating and drinking, but it is not the most common dose limit. The most common dose-limiting side effect is myelosuppression, the reason counts are checked before each dose.", ADJ],
   ["Extravasation", "Extravasation is a local injury limited to vesicant drugs (anthracyclines, vinca alkaloids, taxanes). The most common dose-limiting side effect is myelosuppression.", ADJ]], 81),

Q("Hematologic supportive care", IO_MON, "physiology",
  "Why do white blood cell counts fall sooner than platelet counts after chemotherapy?",
  [["White cells have a shorter lifespan", "Correct. White blood cells deplete faster than platelets because of their lifespan: about 6 to 12 hours for white cells against 5 to 10 days for platelets. Red cells, living about 120 days, fall last, so anemia can appear months later."],
   ["Platelets have a shorter lifespan", "This reverses the lifespans: platelets live 5 to 10 days and white cells only 6 to 12 hours. The shorter-lived white cells are therefore depleted first after chemotherapy, and platelets fall later.", REV],
   ["Chemotherapy targets white cells selectively", "Chemotherapy is not selective for any cell line; it hits all rapidly dividing cells in the marrow. White cells fall first simply because they have the shortest lifespan, 6 to 12 hours against 5 to 10 days for platelets.", LAY],
   ["Platelets are stored in the spleen", "Splenic storage is not the reason given. White cells deplete faster than platelets because their lifespan is shorter, about 6 to 12 hours against 5 to 10 days, so the loss of new production shows in them first.", ADJ]], 81),

Q("Hematologic supportive care", IO_EDU, "adverse effect",
  "A patient finished chemotherapy two months ago and is newly anemic. What explains the timing?",
  [["Red cells live about 120 days", "Correct. Anemia can occur months after chemotherapy because red blood cells have a 120-day lifespan: the existing cells keep circulating until they age out, and only then does the reduced production of new red cells show as anemia."],
   ["Red cells live about 6 to 12 hours", "Six to 12 hours is the white blood cell lifespan, which is why white counts fall first. Red cells live about 120 days, so chemotherapy anemia appears months later, as in this patient two months out.", ADJ],
   ["The anemia must be from bleeding", "Bleeding can cause anemia, but this timing is expected without it: red cells have a 120-day lifespan, so the fall in red cells after chemotherapy is delayed for months while existing cells age out.", COMP],
   ["Chemotherapy spares the marrow at first", "Chemotherapy suppresses the marrow from the start; it does not spare it. Anemia shows late because red cells live about 120 days, so the drop in production takes months to appear in the blood.", REV]], 81),

Q("Hematologic supportive care", IO_MON, "contraindication",
  "Which route of administration should be avoided in a neutropenic patient on chemotherapy?",
  [["Rectal", "Correct. Rectal administration should be avoided in neutropenic patients. Myelosuppression is the most common dose-limiting side effect and raises the risk of infection, anemia and bleeding; fresh flowers and fruits that do not need to be peeled are avoided too."],
   ["Oral", "Oral administration is not listed as a route to avoid in neutropenia. Rectal administration is the route to avoid in neutropenic patients, who are at increased risk for infection, anemia and bleeding.", ADJ],
   ["Intravenous", "Chemotherapy and supportive drugs are commonly given intravenously; that route is not on the avoid list. Rectal administration is avoided in neutropenic patients.", ADJ],
   ["Topical", "Topical use is not listed as a concern for neutropenic patients. In neutropenia the route to avoid is rectal, along with exposure to fresh flowers and fruits that don't need to be peeled.", ADJ]], 81),

Q("Hematologic supportive care", IO_EDU, "education",
  "What should a neutropenic patient be taught to avoid at home?",
  [["Fresh flowers and unpeeled fruits", "Correct. Neutropenic patients have an increased risk of infection, so they should avoid fresh flowers and fruits that don't need to be peeled, and rectal administration should be avoided, until counts recover."],
   ["Peeled fruits such as bananas", "Fruits that need peeling, such as bananas, are acceptable; the advice is to avoid fruits that do NOT need to be peeled, along with fresh flowers, because of the infection risk in neutropenia.", REV],
   ["Dairy and grain products", "Dairy and grains are not on the avoid list for neutropenic patients. The listed precautions are fresh flowers, fruits that don't need to be peeled, and avoiding rectal administration.", LAY],
   ["Showering and hand washing", "Washing lowers infection risk and is not something to avoid. A neutropenic patient, at increased risk of infection, should avoid fresh flowers and fruits that don't need to be peeled.", REV]], 81),

Q("Hematologic supportive care", IO_MON, "drug choice",
  "How can chemotherapy-induced myelosuppression be corrected?",
  [["Colony stimulating factors", "Correct. Myelosuppression, the most common dose-limiting side effect, can be corrected with time, replacement (for example platelets) or colony stimulating factors that drive the marrow to produce cells."],
   ["Hyaluronidase injections", "Hyaluronidase breaks down subdermal tissue to aid absorption after extravasation; it does nothing for the marrow. Myelosuppression is corrected with time, replacement or colony stimulating factors.", MECH],
   ["Salt rinses and chlorhexidine", "Salt rinses and chlorhexidine are oral hygiene for mucositis, not treatment for low counts. Myelosuppression is corrected with time, replacement (such as platelets) or colony stimulating factors that drive the marrow.", ADJ],
   ["Cold or hot compresses", "Cold or hot compresses manage extravasation injury at the infusion site. Myelosuppression is corrected with time, replacement or colony stimulating factors, which stimulate the marrow to produce cells.", ADJ]], 81),

# ---- gastrointestinal supportive care (slide 82) ---------------------------------------------------
Q("Gastrointestinal supportive care", IO_EDU, "education",
  "Which measures are taught to a patient with chemotherapy mucositis?",
  [["Oral hygiene, salt rinses, chlorhexidine", "Correct. Mucositis is very painful, may keep the patient from eating and drinking, and can become infected, so good oral hygiene is needed, with salt rinses and chlorhexidine (Peridex) as the listed measures."],
   ["Cold compresses and hyaluronidase", "Cold compresses and hyaluronidase are used for extravasation injury at an infusion site, not for the mouth. Mucositis care is good oral hygiene, salt rinses and chlorhexidine, which limit pain and infection.", ADJ],
   ["Avoiding fresh flowers and fruit", "Avoiding fresh flowers and unpeeled fruits protects a neutropenic patient from infection, a hematologic precaution. Mucositis care is good oral hygiene, salt rinses and chlorhexidine.", ADJ],
   ["Steroid or saline eye drops", "Steroid or saline eye drops treat the conjunctivitis or keratitis of cytarabine and fluorouracil, an eye toxicity. Mucositis is managed with oral hygiene, salt rinses and chlorhexidine.", ADJ]], 82),

Q("Gastrointestinal supportive care", IO_AE, "adverse effect",
  "Why does chemotherapy mucositis threaten nutrition?",
  [["Its pain can stop eating and drinking", "Correct. Mucositis is very painful and may prevent the patient from eating and drinking; it also carries a risk of infection, so good oral hygiene with salt rinses and chlorhexidine is part of care to keep the patient eating."],
   ["It blocks nutrient absorption", "The listed problem is not malabsorption but pain: mucositis is very painful and may prevent the patient from eating and drinking at all, and it can also become infected without good oral hygiene.", MECH],
   ["It causes hemorrhagic cystitis", "Hemorrhagic cystitis is a bladder injury from acrolein (cyclophosphamide, ifosfamide), unrelated to the mouth. Mucositis threatens nutrition because the pain can stop eating and drinking.", COMP],
   ["It turns food red", "Red discoloration involves urine and sweat with the anthracyclines, not food or the mouth. Mucositis threatens nutrition because its pain can stop the patient eating and drinking.", LAY]], 82),

# ---- skin (slide 84) ---------------------------------------------------------------------------
Q("Skin supportive care", IO_EDU, "education",
  "What can a patient be told about drug treatment for chemotherapy alopecia?",
  [["There is no good pharmacotherapy", "Correct. Alopecia is very distressing for patients, and there is no good pharmacotherapy for it, so patients are prepared for the hair loss in advance rather than promised a preventive or reversing drug."],
   ["Dexrazoxane prevents it", "Dexrazoxane chelates iron to protect the heart from anthracycline free radicals; it does not prevent hair loss. There is no good pharmacotherapy for alopecia, so patients are counseled ahead of time.", MECH],
   ["Leucovorin reverses it", "Leucovorin rescues healthy cells from methotrexate's folate block; it is not a hair treatment and does not reverse alopecia. There is no good pharmacotherapy for alopecia, which is very distressing for patients.", MECH],
   ["Hyaluronidase prevents it", "Hyaluronidase is used after extravasation to break down subdermal tissue and aid absorption of leaked drug; it does not affect hair. There is no good pharmacotherapy for alopecia.", MECH]], 84),

Q("Skin supportive care", IO_AE, "adverse effect",
  "Which drug is listed among the agents that cause severe tissue damage if they extravasate?",
  [["Paclitaxel", "Correct. Extravasation causes severe tissue damage with the anthracyclines, the vinca alkaloids and the taxanes, and paclitaxel is a taxane. Most can be managed with cold or hot compresses depending on the drug, and hyaluronidase can aid absorption."],
   ["Cytarabine", "Cytarabine is a pyrimidine analog and is not on the extravasation list. The groups listed for severe tissue damage on extravasation are the anthracyclines, vinca alkaloids and taxanes, and paclitaxel is a taxane.", ADJ],
   ["Methotrexate", "Methotrexate is a folate antagonist known for renal precipitation, not extravasation injury. The vesicant groups are anthracyclines, vinca alkaloids and taxanes.", ADJ],
   ["Cisplatin", "Cisplatin is a platinum analog known for nephrotoxicity and ototoxicity. Extravasation injury is listed for anthracyclines, vinca alkaloids and taxanes such as paclitaxel.", ADJ]], 84),

Q("Skin supportive care", IO_MON, "monitoring",
  "How is most chemotherapy extravasation managed locally?",
  [["Cold or hot compresses by drug", "Correct. Extravasation of anthracyclines, vinca alkaloids or taxanes causes severe tissue damage; most can be managed with cold or hot compresses, the choice depending on the drug, and hyaluronidase can aid absorption."],
   ["Salt rinses and chlorhexidine", "Salt rinses and chlorhexidine are oral hygiene for mucositis, not a skin measure. Extravasation is managed locally with cold or hot compresses depending on the drug, plus hyaluronidase to aid absorption.", ADJ],
   ["Leucovorin at the site", "Leucovorin is the reduced folate that rescues cells from methotrexate; it is not a local extravasation treatment. Cold or hot compresses are used, depending on the drug.", MECH],
   ["Restarting the same vein", "Continuing to infuse into the same site is not a treatment. Extravasation is managed with cold or hot compresses depending on the drug, with hyaluronidase to aid absorption.", LAY]], 84),

Q("Skin supportive care", IO_MON, "drug choice",
  "How does hyaluronidase help after chemotherapy extravasation?",
  [["It breaks down subdermal tissue", "Correct. Hyaluronidase can break down subdermal tissue to aid absorption of the extravasated drug, limiting the severe local damage from anthracyclines, vinca alkaloids and taxanes; it is used alongside cold or hot compresses."],
   ["It chelates the leaked drug", "Chelation is dexrazoxane's action, binding iron to prevent anthracycline free radicals in the heart. Hyaluronidase does not chelate anything; it breaks down subdermal tissue to aid absorption of the leaked drug.", MECH],
   ["It neutralizes acrolein", "Neutralizing acrolein is mesna's action for cyclophosphamide and ifosfamide in the bladder. Hyaluronidase breaks down subdermal tissue to aid absorption of a drug that has leaked out of the vein.", MECH],
   ["It constricts nearby vessels", "Hyaluronidase is not described as a vasoconstrictor. It breaks down subdermal tissue so that the extravasated drug is absorbed more readily, used with cold or hot compresses depending on the drug.", MECH]], 84),
]
