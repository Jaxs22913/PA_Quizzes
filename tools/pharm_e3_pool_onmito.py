# -*- coding: utf-8 -*-
"""Pharmacology I Exam 3 -- Oncology Drugs (Lecture 13), topic: microtubule-targeting drugs and topoisomerase inhibitors.

KEYS ARE WRITTEN SHORT ON PURPOSE -- detail lives in the explanation. The key is authored FIRST (c == 0);
pharm_e3_partition.py rotates it.

SOURCE. Oncology Jax Pharmacology.pptx slides 35-43: microtubule-targeting drugs (35), taxanes (36), vinca alkaloids
(37), the microtubule figure (38), topoisomerase inhibitors (39), epipodophyllotoxins (40), anthracyclines (41-42) and
camptothecins (43). Slide 84 (extravasation: anthracyclines, vinca alkaloids, taxanes) is cited where it decides.
Every slide was viewed rendered; the plant photographs (36, 37, 40), structures and the daunorubicin vial (41) add no
fact. No speaker notes.

WRITER.md v1 + EXPLAIN_DEEP.md: mis on every distractor; slides only; slides win on conflict.

LEFT OUT ON PURPOSE:
  * topoisomerase I single-strand against II double-strand breaks (slide 39): Dr. Wood, 55:18, "I don't care if you
    memorize the difference"; drug-to-enzyme (camptothecins I; etoposide and anthracyclines II) is kept;
  * the microtubule binding-site figure (slide 38): Dr. Wood, 54:17, "not really so important";
  * etoposide "bind to tubulin" (slide 40, beside the bolded topoisomerase II line): keyed as topoisomerase II, and
    tubulin binding is never offered against etoposide;
  * vincristine "hand-foot syndrome" (slide 37): hand-foot syndrome is keyed to fluorouracil/capecitabine only;
  * myelosuppression, nausea, vomiting and alopecia as the thing that tells these drugs apart (Dr. Wood, 33:53); the
    vinblastine/vinorelbine dose-limiting myelosuppression is not asked;
  * routes, except the vinca alkaloids' fatal intrathecal route (Dr. Wood, 31:19 and 50:42);
  * which cancers the drugs treat (Dr. Wood, 31:32).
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


def Q(topic, io, slot, q, opts, slide, *more):
    cite = "%s, Slide %d" % (D, slide) if not more else "%s, Slides %s" % (D, ", ".join(str(s) for s in (slide,) + more))
    return {"topic": topic, "io": io, "slot": slot, "q": q, "opts": opts, "c": 0, "cite": cite}


QUESTIONS = [

# ---- microtubules (slide 35) ---------------------------------------------------------------------
Q("Microtubule drugs", IO_MOA, "mechanism",
  "Which cell process do the microtubule-targeting drugs disrupt?",
  [["Mitosis", "Correct. Microtubules are part of the cytoskeleton, help separate chromosomes and form the mitotic spindle during cell replication, so the taxanes and vinca alkaloids, which disrupt microtubule function, stop cells completing mitosis, the M phase."],
   ["DNA synthesis", "DNA synthesis (S phase) is disrupted by the antimetabolites, which mimic nucleotides. Microtubules form the mitotic spindle, so microtubule drugs disrupt mitosis.", MECH],
   ["Purine synthesis", "Purine synthesis is blocked by mercaptopurine and thioguanine, and indirectly by methotrexate. Microtubule-targeting drugs act on the mitotic spindle and so disrupt mitosis.", MECH],
   ["DNA unwinding", "Winding and unwinding of DNA depends on the topoisomerases, the target of etoposide, anthracyclines and camptothecins. Microtubule drugs disrupt the mitotic spindle and mitosis.", ADJ]], 35),

# ---- taxanes (slide 36) ----------------------------------------------------------------------------
Q("Taxanes", IO_CLASS, "class",
  "To which class do paclitaxel and docetaxel belong?",
  [["Taxanes", "Correct. Paclitaxel and docetaxel are the taxanes (plant alkaloids). They promote microtubule formation and prevent breakdown, leaving stable nonfunctional microtubules, and both need corticosteroid pretreatment."],
   ["Vinca alkaloids", "The vinca alkaloids are vincristine, vinblastine and vinorelbine, which bind tubulin and stop microtubules forming. Paclitaxel and docetaxel are the taxanes, which do the opposite.", MECH],
   ["Camptothecins", "The camptothecins are topotecan and irinotecan, which inhibit topoisomerase I and act on DNA strands rather than microtubules. Paclitaxel and docetaxel are microtubule drugs, the taxanes, which promote microtubule formation and prevent breakdown.", MECH],
   ["Epipodophyllotoxins", "The epipodophyllotoxins are etoposide and teniposide, which cause DNA strand breaks by inhibiting topoisomerase II. Paclitaxel and docetaxel are the taxanes, plant alkaloids that freeze microtubules in a stable nonfunctional form.", MECH]], 36),

Q("Taxanes", IO_MOA, "mechanism",
  "How do the taxanes disrupt microtubule function?",
  [["They prevent microtubule breakdown", "Correct. Taxanes promote microtubule formation and prevent their breakdown, forming stable nonfunctional microtubules that prevent functions like mitosis. The vinca alkaloids work the opposite way, by stopping formation."],
   ["They block microtubule formation", "Binding tubulin and disrupting microtubule formation is the vinca alkaloid mechanism. Taxanes do the reverse: they promote formation and prevent breakdown, leaving stable nonfunctional microtubules.", REV],
   ["They inhibit topoisomerase II", "Topoisomerase II inhibition belongs to etoposide and the anthracyclines, which break DNA rather than act on the spindle. Taxanes act on microtubules: they promote formation and prevent breakdown, leaving stable nonfunctional microtubules.", MECH],
   ["They intercalate into DNA", "Intercalation into DNA is an anthracycline mechanism, alongside topoisomerase II inhibition and free radicals. Taxanes act on microtubules instead, promoting their formation and preventing their breakdown so mitosis cannot proceed.", MECH]], 36),

Q("Taxanes", IO_AE, "adverse effect",
  "Which taxane is listed with fluid retention?",
  [["Docetaxel", "Correct. Docetaxel's listed toxicity is fluid retention, while paclitaxel's are neurotoxicity (peripheral neuropathy) and hypersensitivity. Both taxanes cause myelosuppression, and both require pretreatment with corticosteroids to limit side effects."],
   ["Paclitaxel", "Paclitaxel is the other taxane, but its listed toxicities are neurotoxicity (peripheral neuropathies) and hypersensitivity, not fluid retention. Fluid retention is the listed docetaxel toxicity, and both taxanes cause myelosuppression.", ADJ],
   ["Vincristine", "Vincristine is a vinca alkaloid whose dose-limiting toxicity is neurotoxicity with paralytic ileus and constipation. The taxane with fluid retention is docetaxel.", MECH],
   ["Vinorelbine", "Vinorelbine is a vinca alkaloid, not a taxane, and its listed dose limit is myelosuppression, not fluid retention. Among the taxanes, fluid retention belongs to docetaxel, while paclitaxel causes neuropathy and hypersensitivity.", MECH]], 36),

Q("Taxanes", IO_AE, "adverse effect",
  "Which toxicities set paclitaxel apart from docetaxel?",
  [["Peripheral neuropathy and hypersensitivity", "Correct. Paclitaxel causes neurotoxicity (peripheral neuropathies) and hypersensitivity, while docetaxel causes fluid retention. Both taxanes need pretreatment with corticosteroids to limit side effects."],
   ["Fluid retention and edema", "Fluid retention is the docetaxel toxicity, so it is what sets docetaxel apart, not paclitaxel. Paclitaxel is set apart by neurotoxicity (peripheral neuropathies) and hypersensitivity, and both taxanes need corticosteroid pretreatment.", ADJ],
   ["Cardiomyopathy and heart failure", "Cardiomyopathy and heart failure, with a lifetime maximum dose, belong to the anthracyclines. Paclitaxel is set apart by peripheral neuropathy and hypersensitivity.", ADJ],
   ["Hemorrhagic cystitis and encephalopathy", "Hemorrhagic cystitis (acrolein) and encephalopathy belong to cyclophosphamide and ifosfamide. Paclitaxel's distinguishing toxicities are peripheral neuropathy and hypersensitivity.", ADJ]], 36),

Q("Taxanes", IO_MON, "monitoring",
  "What is given before paclitaxel or docetaxel to limit their side effects?",
  [["Corticosteroids", "Correct. Both taxanes require pretreatment with corticosteroids to limit side effects, which covers paclitaxel's hypersensitivity and docetaxel's fluid retention. Myelosuppression is shared by both, so pretreatment is part of every taxane dose."],
   ["Leucovorin", "Leucovorin (folinic acid) is the reduced folate that rescues healthy cells from methotrexate's dihydrofolate reductase block; it does nothing for taxane reactions. Paclitaxel and docetaxel are preceded by corticosteroid pretreatment.", MECH],
   ["Dexrazoxane", "Dexrazoxane chelates iron to protect the heart from doxorubicin, an anthracycline antidote, and is not given before taxanes. The pretreatment that limits paclitaxel and docetaxel side effects is a corticosteroid.", MECH],
   ["Mesna", "Mesna inactivates acrolein to protect the bladder from cyclophosphamide and ifosfamide; taxanes make no acrolein. Paclitaxel and docetaxel are preceded by corticosteroids to limit hypersensitivity and other side effects.", MECH]], 36),

# ---- vinca alkaloids (slide 37) -------------------------------------------------------------------
Q("Vinca alkaloids", IO_MOA, "mechanism",
  "How do vincristine, vinblastine and vinorelbine stop cells completing mitosis?",
  [["They block microtubule formation", "Correct. The vinca alkaloids bind to tubulin and disrupt the formation of microtubules, so cells cannot complete mitosis. The taxanes reach the same end the opposite way, by preventing microtubule breakdown."],
   ["They prevent breakdown of microtubules", "Preventing microtubule breakdown, leaving stable nonfunctional microtubules, is the taxane mechanism. Vinca alkaloids bind tubulin and stop microtubules forming at all.", REV],
   ["They inhibit topoisomerases", "Topoisomerase inhibition belongs to the camptothecins (I) and to etoposide and the anthracyclines (II). Vinca alkaloids bind tubulin and block microtubule formation.", MECH],
   ["They cross-link the strands of DNA", "Cross-linking DNA strands is how alkylating agents work, in any phase of the cycle. Vinca alkaloids act in mitosis instead: they bind tubulin and block microtubule formation, so cells cannot complete mitosis.", MECH]], 37),

Q("Vinca alkaloids", IO_MON, "contraindication",
  "By which route must a vinca alkaloid such as vincristine never be given?",
  [["Intrathecally", "Correct. The vinca alkaloids (vincristine, vinblastine and vinorelbine) are fatal if given intrathecally. They bind tubulin and disrupt microtubule formation so cells cannot complete mitosis, and they are vesicants, so extravasation causes severe tissue damage."],
   ["Intravenously", "No warning is attached to the intravenous route for the vinca alkaloids; the route flagged as fatal for vincristine, vinblastine and vinorelbine, and never to be used, is intrathecal.", REV],
   ["Orally", "No warning is attached to an oral route for the vinca alkaloids. The single route flagged as fatal for vincristine, vinblastine and vinorelbine is intrathecal. Vincristine's dose-limiting toxicity is neurotoxicity, including paralytic ileus and constipation.", ADJ],
   ["Subcutaneously", "No subcutaneous warning is listed; the concern with tissue outside the vein is extravasation, because vinca alkaloids are vesicants. The route that is fatal for them is intrathecal.", ADJ]], 37),

Q("Vinca alkaloids", IO_AE, "adverse effect",
  "Which vinca alkaloid has neurotoxicity, including paralytic ileus and constipation, as its dose-limiting toxicity?",
  [["Vincristine", "Correct. Vincristine's dose-limiting toxicity is neurotoxicity, including paralytic ileus and constipation, while vinblastine and vinorelbine are limited instead by myelosuppression. All three are vesicants and fatal intrathecally."],
   ["Vinblastine", "Vinblastine's dose limit is set by myelosuppression, not neurotoxicity. The vinca alkaloid limited by neurotoxicity with paralytic ileus and constipation is vincristine.", ADJ],
   ["Vinorelbine", "Vinorelbine, like vinblastine, has dose-limiting myelosuppression, so its dose is limited by the marrow, not the nerves. Neurotoxicity with paralytic ileus and constipation is the dose limit for vincristine.", ADJ],
   ["Paclitaxel", "Paclitaxel also causes peripheral neuropathy, but it is a taxane, not a vinca alkaloid, and ileus is not listed for it. The vinca alkaloid limited by neurotoxicity is vincristine.", MECH]], 37),

Q("Vinca alkaloids", IO_MON, "adverse effect",
  "Which drug group shares the vesicant risk of the vinca alkaloids, causing severe tissue damage on extravasation?",
  [["Anthracyclines", "Correct. Extravasation causes severe tissue damage with the anthracyclines, the vinca alkaloids and the taxanes; vinca alkaloids are listed as vesicants and anthracyclines as strong vesicants. Most can be managed with cold or hot compresses."],
   ["Camptothecins", "The camptothecins (topotecan, irinotecan) are not listed among the vesicants; irinotecan is known for diarrhea. The anthracyclines share the vinca alkaloids' extravasation risk.", ADJ],
   ["Platinum analogs", "The platinum analogs are known for nephrotoxicity, ototoxicity and neuropathy, not extravasation injury. The anthracyclines, with the vinca alkaloids and taxanes, are the vesicants.", ADJ],
   ["Antimetabolites", "The antimetabolites (cytarabine, fluorouracil, methotrexate) are not listed as vesicants. Extravasation injury is listed for the anthracyclines, vinca alkaloids and taxanes.", ADJ]], 84, 37, 42),

# ---- topoisomerase inhibitors (slides 39-40) --------------------------------------------------------
Q("Epipodophyllotoxins", IO_CLASS, "class",
  "To which class of topoisomerase inhibitors do etoposide and teniposide belong?",
  [["Epipodophyllotoxins", "Correct. Etoposide and teniposide are the epipodophyllotoxins, one of the three topoisomerase inhibitor groups with the anthracyclines and the camptothecins. They cause DNA strand breakage by inhibiting topoisomerase II."],
   ["Camptothecins", "The camptothecins are topotecan and irinotecan, which inhibit topoisomerase I; they are a different group. Etoposide and teniposide are the epipodophyllotoxins, which inhibit topoisomerase II and cause DNA strand breakage.", MECH],
   ["Anthracyclines", "The anthracyclines are doxorubicin, daunorubicin and mitoxantrone, which also inhibit topoisomerase II but intercalate DNA and make free radicals. Etoposide and teniposide are the epipodophyllotoxins.", ADJ],
   ["Nitrosoureas", "The nitrosoureas are carmustine and lomustine, lipophilic alkylating agents, not topoisomerase inhibitors at all. Etoposide and teniposide are the epipodophyllotoxins, which cause DNA strand breakage by inhibiting topoisomerase II.", MECH]], 40),

Q("Epipodophyllotoxins", IO_MOA, "mechanism",
  "How does etoposide cause DNA strand breakage?",
  [["By inhibiting topoisomerase II", "Correct. Etoposide and teniposide cause DNA strand breakage by inhibiting topoisomerase II, the enzyme that breaks and reseals DNA so it can wind and unwind. Breaks that cannot be resealed kill the cell."],
   ["By inhibiting topoisomerase I", "Topoisomerase I is inhibited by the camptothecins, topotecan and irinotecan, not by etoposide. Etoposide is an epipodophyllotoxin and causes DNA strand breakage by inhibiting topoisomerase II, with dose-limiting myelosuppression.", ADJ],
   ["By methylating guanine", "Methylating guanine is the dacarbazine and temozolomide mechanism, through a metabolite, among the other alkylators. Etoposide works on the DNA-unwinding enzyme instead, causing strand breakage by inhibiting topoisomerase II.", MECH],
   ["By inhibiting DNA polymerase", "Inhibiting DNA polymerase is how cytarabine and gemcitabine stop DNA elongation as false nucleotides. Etoposide, an epipodophyllotoxin, causes DNA strand breakage by inhibiting topoisomerase II instead.", MECH]], 40),

# ---- anthracyclines (slides 41-42) ---------------------------------------------------------------
Q("Anthracyclines", IO_CLASS, "class",
  "Which drug is grouped with doxorubicin and daunorubicin as an anthracycline?",
  [["Mitoxantrone", "Correct. The anthracyclines are doxorubicin, daunorubicin and mitoxantrone, even though mitoxantrone's name does not end in -rubicin. All three inhibit topoisomerase II, intercalate into DNA and produce free radicals."],
   ["Irinotecan", "Irinotecan is a camptothecin that inhibits topoisomerase I, a different group of topoisomerase inhibitors. The third anthracycline beside doxorubicin and daunorubicin is mitoxantrone, which inhibits topoisomerase II and intercalates DNA.", MECH],
   ["Teniposide", "Teniposide is an epipodophyllotoxin with etoposide, a topoisomerase II inhibitor that does not intercalate into DNA. The drug grouped with doxorubicin and daunorubicin as an anthracycline is mitoxantrone.", ADJ],
   ["Vinorelbine", "Vinorelbine is a vinca alkaloid that binds tubulin and blocks microtubule formation, so it is not a topoisomerase inhibitor at all. The third anthracycline beside doxorubicin and daunorubicin is mitoxantrone.", MECH]], 41),

Q("Anthracyclines", IO_MOA, "mechanism",
  "Which mechanism is listed for the anthracyclines but not for etoposide?",
  [["Intercalation into DNA", "Correct. Etoposide and the anthracyclines both inhibit topoisomerase II, but only the anthracyclines also intercalate into DNA and produce free radicals, the mechanism listed for doxorubicin, daunorubicin and mitoxantrone."],
   ["Inhibition of topoisomerase II", "Topoisomerase II inhibition is shared: etoposide breaks DNA by inhibiting it too. What the anthracyclines add is intercalation into DNA and free radical production.", ADJ],
   ["Inhibition of topoisomerase I", "Topoisomerase I is the camptothecin target, inhibited by neither the anthracyclines nor etoposide. The anthracycline-only mechanism here is intercalation into DNA.", MECH],
   ["Binding of tubulin", "Tubulin binding is listed for etoposide and the vinca alkaloids, not for the anthracyclines, so it is the reverse of what is asked. Of the two topoisomerase II inhibitors, only the anthracyclines intercalate into DNA and produce free radicals.", MECH]], 41),

Q("Anthracyclines", IO_AE, "adverse effect",
  "Which organ toxicity is listed for the anthracyclines?",
  [["Cardiomyopathy", "Correct. Anthracyclines cause cardiomyopathy and heart failure because the myocardium has a limited ability to detoxify the free radicals they produce. That is why there is a lifetime maximum dose and a baseline echocardiogram."],
   ["Pulmonary fibrosis", "Pulmonary fibrosis is the lung toxicity of the alkylating agents, busulfan in particular. The anthracyclines' listed organ toxicity is cardiomyopathy and heart failure.", ADJ],
   ["Hemorrhagic cystitis", "Hemorrhagic cystitis comes from acrolein, the metabolite of cyclophosphamide and ifosfamide. The anthracyclines damage the heart: cardiomyopathy and heart failure.", ADJ],
   ["Ototoxicity", "Ototoxicity belongs to the platinum analogs (cisplatin, carboplatin, oxaliplatin), not to the anthracyclines. The anthracyclines are known for cardiomyopathy and heart failure, which is why a lifetime maximum dose applies.", ADJ]], 42),

Q("Anthracyclines", IO_MOA, "mechanism",
  "Why is the heart especially injured by the anthracyclines?",
  [["It cannot detoxify their free radicals well", "Correct. Anthracycline cardiomyopathy is due to the limited ability of the myocardium to detoxify free radicals, which the drugs generate. Dexrazoxane protects the heart by chelating iron so the free radicals are not generated."],
   ["It concentrates acrolein", "Acrolein is the cyclophosphamide and ifosfamide metabolite that injures the bladder. The heart is injured by anthracyclines because it cannot detoxify free radicals well.", MECH],
   ["Its cells divide rapidly", "Heart muscle is not among the rapidly dividing tissues (marrow, gut, hair, reproductive cells). Its anthracycline injury comes from a limited ability to detoxify free radicals.", LAY],
   ["The drug precipitates in its vessels", "Precipitation is methotrexate's mechanism of kidney injury, in the renal tubules. Anthracyclines injure the heart through free radicals the myocardium cannot detoxify well.", MECH]], 42),

Q("Anthracyclines", IO_MON, "monitoring",
  "Before starting doxorubicin, which test should be performed?",
  [["A baseline echocardiogram", "Correct. Anthracyclines cause cardiomyopathy and heart failure, and a patient can receive only a lifetime maximum dose, so a baseline echocardiogram should be performed before doxorubicin to know the starting heart function."],
   ["Pulmonary function tests", "Pulmonary function matters for the alkylating agents and busulfan, which cause pulmonary fibrosis. Doxorubicin's cardiac risk calls for a baseline echocardiogram.", ADJ],
   ["A hearing test", "Hearing testing fits the platinum analogs, which are ototoxic, not doxorubicin. Before an anthracycline such as doxorubicin, the listed test is a baseline echocardiogram, because of cardiomyopathy and heart failure.", ADJ],
   ["Methotrexate levels", "Drug levels guide leucovorin rescue for methotrexate, not anthracycline therapy. Doxorubicin's cardiomyopathy and heart failure call for a baseline echocardiogram before treatment and respect for the lifetime maximum dose.", ADJ]], 42),

Q("Anthracyclines", IO_MON, "monitoring",
  "Why can a patient receive only a limited lifetime amount of an anthracycline?",
  [["Cumulative cardiomyopathy", "Correct. Anthracyclines carry a lifetime maximum dose a patient can receive because of cardiomyopathy and heart failure, from the myocardium's limited ability to detoxify free radicals. A baseline echocardiogram is done for the same reason."],
   ["Cumulative hearing loss", "Hearing loss (ototoxicity) is a platinum analog toxicity and is not what limits anthracyclines. The lifetime maximum for anthracyclines exists because of cardiomyopathy and heart failure, from the heart's poor handling of free radicals.", ADJ],
   ["Cumulative bladder injury", "Bladder injury (hemorrhagic cystitis) comes from the acrolein of cyclophosphamide and ifosfamide, prevented with mesna. The anthracycline lifetime maximum is for cardiomyopathy.", ADJ],
   ["Cumulative liver injury", "Liver injury is not the listed reason for the anthracycline limit, and hepatotoxicity is not among their listed toxicities. The anthracycline lifetime maximum is set by cardiomyopathy and heart failure, so a baseline echocardiogram is done.", ADJ]], 42),

Q("Anthracyclines", IO_EDU, "education",
  "What should a patient starting doxorubicin be told about the color of body fluids?",
  [["Urine and sweat may turn red", "Correct. Anthracyclines can cause red discoloration of urine, sweat and other fluids, reflecting the red color of the drugs themselves. Warning the patient beforehand avoids alarm that the red urine means bleeding."],
   ["Stools may turn black", "Black stools are not listed for the anthracyclines. Their color effect comes from the red drug itself, so the urine and sweat may turn red; warning the patient prevents alarm.", LAY],
   ["Urine may turn green", "Green urine is not listed for doxorubicin or any anthracycline, so it is not the warning to give. Anthracyclines such as doxorubicin are red drugs and cause red discoloration of the urine and sweat.", LAY],
   ["Skin may turn yellow", "Yellow skin is not listed for doxorubicin. The anthracyclines are red drugs, and the color effect patients should expect is red discoloration of the urine and sweat.", LAY]], 42),

Q("Anthracyclines", IO_MON, "drug choice",
  "How does dexrazoxane protect the heart during doxorubicin therapy?",
  [["It chelates iron", "Correct. Dexrazoxane is the antidote listed for the anthracyclines: it chelates iron to prevent free radical generation and is cardioprotective, which targets the free radical cardiomyopathy of doxorubicin."],
   ["It supplies a reduced folate", "Supplying a reduced folate that bypasses the dihydrofolate reductase block is leucovorin's action for methotrexate. Dexrazoxane chelates iron to prevent free radical generation.", MECH],
   ["It inactivates acrolein", "Binding and inactivating acrolein is mesna's action, protecting the bladder from cyclophosphamide and ifosfamide. Dexrazoxane chelates iron so free radicals are not generated.", MECH],
   ["It metabolizes the drug", "Directly metabolizing a chemotherapy drug is glucarpidase's action on methotrexate. Dexrazoxane protects the heart by chelating iron and preventing free radical generation.", MECH]], 42),

# ---- camptothecins (slide 43) ---------------------------------------------------------------------
Q("Camptothecins", IO_MOA, "mechanism",
  "Which enzyme do topotecan and irinotecan inhibit?",
  [["Topoisomerase I", "Correct. Topotecan and irinotecan are the camptothecins, which inhibit topoisomerase I; their toxicities are dose-limiting myelosuppression and, for irinotecan, marked diarrhea. Etoposide and the anthracyclines inhibit topoisomerase II."],
   ["Topoisomerase II", "Topoisomerase II is inhibited by the epipodophyllotoxins and the anthracyclines, not by the camptothecins. Topotecan and irinotecan inhibit topoisomerase I, which is their listed mechanism.", ADJ],
   ["Thymidylate synthase", "Thymidylate synthase is fluorouracil's target, an antimetabolite enzyme, not a camptothecin one. Topotecan and irinotecan, the camptothecins, inhibit topoisomerase I, with irinotecan adding marked diarrhea.", MECH],
   ["Dihydrofolate reductase", "Dihydrofolate reductase is methotrexate's target in the folate pathway, an antimetabolite action. The camptothecins, topotecan and irinotecan, inhibit topoisomerase I instead.", MECH]], 43),

Q("Camptothecins", IO_AE, "adverse effect",
  "Which camptothecin causes far more diarrhea than the other?",
  [["Irinotecan", "Correct. Diarrhea is listed as irinotecan much greater than topotecan, and irinotecan also decreases cholinesterase activity. Both camptothecins inhibit topoisomerase I and share dose-limiting myelosuppression, nausea, vomiting and alopecia."],
   ["Topotecan", "Topotecan is the camptothecin with much LESS diarrhea, so it is the partner, not the answer. Irinotecan causes far more diarrhea, alongside its decreased cholinesterase activity; both inhibit topoisomerase I.", REV],
   ["Etoposide", "Etoposide is an epipodophyllotoxin that inhibits topoisomerase II, not a camptothecin, so it is outside the pair being compared. Of topotecan and irinotecan, irinotecan causes far more diarrhea.", MECH],
   ["Docetaxel", "Docetaxel is a taxane known for fluid retention, not a camptothecin and not a topoisomerase inhibitor. The camptothecin with much more diarrhea than topotecan is irinotecan, which also decreases cholinesterase activity.", MECH]], 43),

Q("Camptothecins", IO_AE, "adverse effect",
  "Which enzyme activity is decreased by irinotecan, in line with its diarrhea?",
  [["Cholinesterase", "Correct. Irinotecan decreases cholinesterase activity, which fits its marked diarrhea (irinotecan much greater than topotecan). It is a camptothecin that inhibits topoisomerase I, with dose-limiting myelosuppression."],
   ["Aromatase", "Aromatase activity is lowered by anastrozole, letrozole and exemestane to cut estrogen in breast cancer, a hormonal therapy. Irinotecan, a camptothecin, decreases cholinesterase activity, in line with its diarrhea.", MECH],
   ["Thymidylate synthase", "Thymidylate synthase is inhibited by fluorouracil, a false pyrimidine. The enzyme activity irinotecan lowers is cholinesterase, which fits its marked diarrhea compared with topotecan.", MECH],
   ["Ribonucleotide reductase", "Ribonucleotide reductase is inhibited by gemcitabine, a pyrimidine analog. Irinotecan decreases cholinesterase activity, the listed effect that sits beside its diarrhea (irinotecan much greater than topotecan).", MECH]], 43),
]

# Out of scope (Wood 49:11, "I don't care if you know whether the drugs are gonna be affecting the promotion of putting them
# together or preventing them"): the taxane-versus-vinca direction items are held too.
# Held after review (2026-11-27): still flagged by the audit after its repair, so held, not padded.
HELD_AFTER_REVIEW = [
 "How do the taxanes disrupt microtubule function?",
 "How do vincristine, vinblastine and vinorelbine stop cells completing mitosis?",
 "Which drug group shares the vesicant risk of the vinca alkaloids, causing severe tissue damage on extravasation?"
]
_n = len(QUESTIONS)
QUESTIONS = [x for x in QUESTIONS if x["q"] not in HELD_AFTER_REVIEW]
assert len(QUESTIONS) == _n - len(HELD_AFTER_REVIEW), "a held stem no longer matches"
