# -*- coding: utf-8 -*-
"""Arcade decks for Pharmacology I Exam 3, Lecture 13 ("Oncology Jax Pharmacology.pptx": oncology drugs), drafted
2026-11-27.

Imported by add_pharm_e3_arcade.py next to the Lecture 9 to 12 modules. Seven decks, one per topic of the build
(TOPICS13 in render_pharm_e3.py: principles; antimetabolites; microtubule and topoisomerase inhibitors; alkylating
agents; hormonal therapies; targeted therapy, antibodies and immunotherapy; monitoring and supportive care). Atomic
question -> short answer cards per [[arcade_content_policy]], slide facts only (no speaker notes; picture-slide text
read by eye is in tools/pharm_e3/ocr.json under "L13"), no doses, US spelling, abbreviations written out.

Same contract as Lectures 9 to 11: every card is written with C(deck, question, answer, slide(s), verify...) and the
adder PROVES each verify substring is on the cited Lecture 13 slide. No recording quotes are carried (tf stays empty;
the Whisper transcript did not exist when this was written).

Deliberately NOT carried (Dr. Wood's scope and the keying decisions): which cancer each traditional chemotherapy drug
treats; routes, except that vinca alkaloids are fatal intrathecally; myelosuppression or nausea as the answer that
tells drugs apart; the carcinogen list (slide 5); the protocol sheet (slide 20) and emetogenic table (slide 83), both
printed with doses; drug abbreviations; microtubule binding sites (slide 38); topoisomerase I single against II double
strand breaks; imatinib's mutation names (slide 66); schedules (rituximab, fulvestrant, leuprolide); etoposide "binds
tubulin" (slide 40) and vincristine "hand-foot syndrome" (slide 37); bare numbers or percentages as answers.
"""
REG = []     # (deck id, question, [(slide, [verify])], [quotes])


def C(deck, q, a, slide, verify=(), tf=()):
    pairs = [(slide, list(verify))] if isinstance(slide, int) else [(s, list(v)) for s, v in slide]
    REG.append((deck, q, pairs, list(tf)))
    return (q, a)


CELL_ICON = '<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="3"/>'
HELIX_ICON = '<path d="M7 3c0 6 10 6 10 12s-10 6-10 6"/><path d="M17 3c0 6-10 6-10 12"/><path d="M8 7h8M8 17h8"/>'
SHIELD_ICON = '<path d="M12 3l8 3v6c0 5-3.5 8-8 9-4.5-1-8-4-8-9V6z"/>'

PRIN, ANTI, MITO, ALK = "pharm-on-principles", "pharm-on-antimetabolites", "pharm-on-microtubule-topo", "pharm-on-alkylating"
HORM, BIO, SUPP = "pharm-on-hormonal", "pharm-on-targeted", "pharm-on-supportive"

DECKS = [
 (PRIN, "Cancer &amp; the Principles of Chemotherapy", "accent1", CELL_ICON, [
  C(PRIN, "Cancer is a disease of altered what?", "Cell growth, cell division and differentiation.", 3, ["A Disease of altered cell growth, cell division and differentiation"]),
  C(PRIN, "What happens to the p53 gene in cancer?", "Its expression falls; p53 normally triggers apoptosis.", 3, ["p53 gene, triggers apoptosis"]),
  C(PRIN, "What are the three stages of carcinogenesis?", "Initiation, promotion and progression.", 4, ["Initiation", "Promotion", "Progression"]),
  C(PRIN, "What happens to the growth fraction as a tumor grows?", "It decreases.", 8, ["Growth fraction decreases as tumor size increases"]),
  C(PRIN, "Why does Gompertzian tumor growth flatten out?", "The tumor outgrows its nutrient supply.", 8, ["Tumor outgrows nutrient supply"]),
  C(PRIN, "Which cells does chemotherapy target?", "All rapidly dividing cells.", 11, ["Targets all rapidly dividing cells"]),
  C(PRIN, "Which non-tumor tissues suffer chemotherapy toxicity?", "Bone marrow, the gastrointestinal tract, hair and reproductive cells.", 23, ["Bone marrow", "GI tract", "Hair - alopecia", "reproductive cells"]),
  C(PRIN, "In which phase are most non-malignant cells?", "G0, the resting phase.", 16, ["Most non-malignant cells are in G0", "G0: resting phase, no division"]),
  C(PRIN, "What happens in the S phase of the cell cycle?", "DNA synthesis.", 16, ["S: DNA synthesis"]),
  C(PRIN, "How is a cell-cycle specific drug given?", "As a continuous infusion or multiple doses in a close timeframe.", 19, ["Given as continuous infusions or as multiple doses in a close timeframe"]),
  C(PRIN, "Is non-cell-cycle specific chemotherapy schedule or dose dependent?", "Dose dependent; it can be given any time.", 19, ["Not schedule dependent (dose dependent) and can be given anytime"]),
  C(PRIN, "Why is chemotherapy given in cycles?", "To allow recovery from toxicity.", 19, ["Allows for recovery from toxicity"]),
  C(PRIN, "What two things does combination chemotherapy minimize?", "Resistance and toxic effects.", 18, ["Minimizes resistance", "Minimizes toxic effects"]),
  C(PRIN, "Which DNA change in a tumor causes chemotherapy resistance?", "Increased DNA repair enzymes.", 24, ["Increased DNA repair enzymes"]),
  C(PRIN, "Which chemotherapy classes are cell-cycle phase-nonspecific?", "Alkylating agents, anthracyclines and nitrosoureas.", 15, ["Cell-cycle phase-nonspecific agents", "Classic alkylating agents", "Anthracycline antibiotics", "Nitrosoureas"]),
 ]),
 (ANTI, "Antimetabolites", "accent2", HELIX_ICON, [
  C(ANTI, "How do antimetabolites disrupt cell division?", "They mimic nucleotides and prevent production of nucleic acids.", 28, ["Similar to nucleotides that make up DNA and RNA", "preventing production of nucleic acids"]),
  C(ANTI, "What are the three categories of antimetabolites?", "Pyrimidine analogs, purine analogs and folate antagonists.", 28, ["Pyrimidine analogs", "Purine analogs", "Folate antagonists"]),
  C(ANTI, "Cytarabine is an analog of which nucleoside?", "Cytidine.", 29, ["Cytidine analog"]),
  C(ANTI, "Which enzyme does cytarabine inhibit?", "DNA polymerase; it also acts as a chain terminator.", 29, ["inhibits DNA polymerase", "acts as a chain terminator"]),
  C(ANTI, "Which neurologic syndrome do the pyrimidine analogs cause at large doses?", "Cerebellar syndrome: dysarthria, nystagmus and ataxia.", [(29, ["Cerebellar syndrome (large doses) – dysarthria, nystagmus, and ataxia"]), (31, ["Cerebellar syndrome"])]),
  C(ANTI, "Which eye problem do cytarabine and fluorouracil cause, and its treatment?", "Conjunctivitis or keratitis; steroid or saline eye drops.", [(29, ["Conjunctivitis/keratitis", "Steroid eye drops or saline eye drops"]), (31, ["Conjunctivitis/keratitis"])]),
  C(ANTI, "Besides DNA polymerase, which enzyme does gemcitabine inhibit?", "Ribonucleotide reductase.", 30, ["Inhibits ribonucleotide reductase"]),
  C(ANTI, "How are gemcitabine's flu-like symptoms treated?", "With acetaminophen.", 30, ["Flu like symptoms – can be treated with acetaminophen"]),
  C(ANTI, "Which enzyme does fluorouracil inhibit?", "Thymidylate synthase.", 31, ["inhibits thymidylate synthase"]),
  C(ANTI, "Which drug is converted to fluorouracil?", "Capecitabine.", 31, ["converted to 5-FU"]),
  C(ANTI, "Which skin toxicity do fluorouracil and capecitabine cause?", "Hand-foot syndrome.", 31, ["Hand-foot syndrome"]),
  C(ANTI, "Which organ toxicity marks mercaptopurine and thioguanine?", "Hepatotoxicity, from toxic metabolites.", 32, ["Hepatotoxicity and myelosuppression due to toxic metabolites"]),
  C(ANTI, "Why can mercaptopurine toxicity vary between patients?", "Pharmacogenetic changes in enzyme expression.", 32, ["Pharmacogenetic changes in enzyme expression can lead to worsened toxicity"]),
  C(ANTI, "Which enzyme does methotrexate inhibit?", "Dihydrofolate reductase.", 33, ["Inhibits dihydrofolate reductase (DHFR)"]),
  C(ANTI, "Why does methotrexate cause renal toxicity?", "It precipitates in the renal tubules.", 34, ["Due to precipitation of MTX in the renal tubules"]),
  C(ANTI, "Why can other drugs increase methotrexate toxicity?", "Methotrexate is highly bound to albumin and they displace it.", 34, ["MTX is highly protein bound to albumin and drugs displacing it may increase toxicity"]),
  C(ANTI, "How does leucovorin rescue a patient from methotrexate?", "As a reduced folate it bypasses the dihydrofolate reductase block.", 34, ["Reduced folate and bypasses DHFR block"]),
  C(ANTI, "What determines leucovorin dosing and duration?", "Methotrexate levels.", 34, ["Dosing and duration determined by MTX levels"]),
  C(ANTI, "How does sodium bicarbonate protect against methotrexate?", "It alkalinizes the urine, preventing precipitation and enhancing elimination.", 34, ["Alkalinizes urine to prevent precipitation and enhance elimination"]),
  C(ANTI, "What does glucarpidase do to methotrexate?", "It directly metabolizes it.", 34, ["Directly metabolizes methotrexate"]),
  C(ANTI, "Which patients is glucarpidase good for?", "Patients with renal failure or very high methotrexate levels.", 34, ["Good for patients with renal failure or very high levels"]),
 ]),
 (MITO, "Microtubule &amp; Topoisomerase Inhibitors", "accent3", HELIX_ICON, [
  C(MITO, "How do taxanes affect microtubules?", "They promote formation and prevent breakdown, making stable nonfunctional microtubules.", 36, ["Promotes microtubule formation, prevents breakdown", "Forms stable nonfunctional microtubules"]),
  C(MITO, "Which taxane causes fluid retention?", "Docetaxel.", 36, ["Docetaxel – fluid retention"]),
  C(MITO, "Which taxane causes peripheral neuropathy and hypersensitivity?", "Paclitaxel.", 36, ["Paclitaxel – neurotoxicity (peripheral neuropathies) and hypersensitivity"]),
  C(MITO, "What pretreatment do both taxanes require?", "Corticosteroids, to limit side effects.", 36, ["Both require pretreatment with corticosteroids to limit side effects"]),
  C(MITO, "How do vinca alkaloids affect microtubules?", "They bind tubulin and disrupt microtubule formation.", 37, ["Bind to tubulin and disrupts formation of microtubules"]),
  C(MITO, "Which route is fatal for vinca alkaloids?", "Intrathecal.", 37, ["Fatal if given intrathecally!"]),
  C(MITO, "What is vincristine's dose-limiting toxicity?", "Neurotoxicity, including paralytic ileus and constipation.", 37, ["VCR – dose limiting neurotoxicity", "paralytic ileus/constipation"]),
  C(MITO, "What is the dose-limiting toxicity of vinblastine and vinorelbine?", "Myelosuppression.", 37, ["VBL and vinorelbine – dose limiting myelosuppression"]),
  C(MITO, "What do topoisomerases I and II normally do?", "Break and reseal DNA strands so DNA can wind and unwind.", 39, ["Break and reseal DNA strands allowing for winding/unwinding of DNA structure"]),
  C(MITO, "Which topoisomerase do etoposide and teniposide inhibit?", "Topoisomerase II.", 40, ["Cause DNA strand breakage by inhibiting topoisomerase II"]),
  C(MITO, "What are the three mechanisms of the anthracyclines?", "Topoisomerase II inhibition, DNA intercalation and free radical production.", 41, ["Inhibit topoisomerase II", "Intercalate into DNA", "Free radical production"]),
  C(MITO, "Which cardiac toxicity marks the anthracyclines?", "Cardiomyopathy and heart failure.", 42, ["Cardiomyopathy and CHF"]),
  C(MITO, "Why is the heart vulnerable to anthracyclines?", "The myocardium has limited ability to detoxify free radicals.", 42, ["Due to limited ability of myocardium to detoxify free radicals"]),
  C(MITO, "Which dose limit is unique to the anthracyclines?", "A lifetime maximum dose.", 42, ["Lifetime max dose a patient can receive"]),
  C(MITO, "Which test should precede anthracycline therapy?", "A baseline echocardiogram.", 42, ["Should have baseline echo performed"]),
  C(MITO, "Which color change do anthracyclines cause?", "Red discoloration of urine and sweat.", 42, ["Red discoloration of urine, sweat, etc."]),
  C(MITO, "How does dexrazoxane protect the heart?", "It chelates iron to prevent free radical generation.", 42, ["Chelates iron to prevent free radical generation - cardioprotective"]),
  C(MITO, "Which topoisomerase do topotecan and irinotecan inhibit?", "Topoisomerase I.", 43, ["Inhibit topoisomerase I"]),
  C(MITO, "Which camptothecin causes far more diarrhea?", "Irinotecan.", 43, ["Diarrhea (Irinotecan >> Topotecan)"]),
  C(MITO, "Which enzyme effect explains irinotecan's diarrhea?", "Decreased cholinesterase activity.", 43, ["Cholinesterase activity (Irinotecan)"]),
 ]),
 (ALK, "Alkylating Agents", "accent4", HELIX_ICON, [
  C(ALK, "Which exposure led to the alkylating agents?", "Mustard gas in World War I.", 44, ["exposure to mustard gas in WWI"]),
  C(ALK, "How do alkylating agents damage DNA?", "They covalently bind it and cross-link strands or bases.", 44, ["Covalently bind to alkyl groups in proteins and DNA", "May cross link between strands or between bases in same strand"]),
  C(ALK, "Are alkylating agents cell-cycle specific?", "No; they are cell-cycle non-specific.", 44, ["Cell cycle non-specific"]),
  C(ALK, "Which lung toxicity is listed for the alkylating agents as a class?", "Pulmonary fibrosis.", 44, ["Pulmonary fibrosis"]),
  C(ALK, "Which toxic metabolite do cyclophosphamide and ifosfamide form?", "Acrolein.", 45, ["Forms toxic metabolites – acrolein"]),
  C(ALK, "What does acrolein cause?", "Hemorrhagic cystitis.", 45, ["Acrolein causes a hemorrhagic cystitis"]),
  C(ALK, "Which nitrogen mustard causes more encephalopathy?", "Ifosfamide.", 45, ["encephalopathy (more with ifosfamide)"]),
  C(ALK, "How does mesna prevent hemorrhagic cystitis?", "It binds to and inactivates acrolein.", 45, ["Binds to and inactivates acrolein"]),
  C(ALK, "What should accompany mesna?", "Vigorous hydration.", 45, ["Should be administered with vigorous hydration"]),
  C(ALK, "Why are carmustine and lomustine used for brain cancers?", "They are lipophilic.", 46, ["Used to treat brain cancers due to lipophilicity"]),
  C(ALK, "What is unusual about nitrosourea myelosuppression?", "The nadir may be delayed 4 to 6 weeks.", 46, ["Nadir may be delayed 4-6 weeks"]),
  C(ALK, "How do platinum analogs damage DNA?", "They bind and distort it so the bases cannot line up.", 47, ["Bind to and distort DNA structure preventing bases from lining up appropriately"]),
  C(ALK, "Which three toxicities mark the platinum analogs?", "Nephrotoxicity, ototoxicity and peripheral neuropathy.", 47, ["Nephrotoxicity", "Ototoxicity", "Peripheral neuropathy"]),
  C(ALK, "How is platinum nephrotoxicity managed?", "With vigorous hydration.", 47, ["Nephrotoxicity – managed with vigorous hydration"]),
  C(ALK, "What do dacarbazine and temozolomide become?", "MTIC, which methylates guanine.", 48, ["Metabolized to MTIC that methylates guanine"]),
  C(ALK, "Which lung toxicity marks busulfan?", "Pulmonary fibrosis, alongside hepatotoxicity.", 49, ["Pulmonary fibrosis", "Hepatotoxicity"]),
  C(ALK, "Besides lung toxicity, which neurologic effect does busulfan cause?", "Seizures.", 49, ["Seizures"]),
 ]),
 (HORM, "Hormonal Therapies", "accent5", SHIELD_ICON, [
  C(HORM, "What do hormonal cancer therapies aim to do?", "Antagonize sex hormone receptors or prevent sex hormone production.", 51, ["Therapies aim to antagonize receptors or prevent production of sex hormones"]),
  C(HORM, "Why are corticosteroids used in cancer therapy?", "For lymphotoxic effects, and for chemotherapy-induced nausea and vomiting.", 51, ["Used for lymphotoxic effects", "chemo induced nausea and vomiting"]),
  C(HORM, "Where is tamoxifen an estrogen antagonist?", "Breast tissue.", 54, ["Antagonist on breast tissue"]),
  C(HORM, "Where is tamoxifen an estrogen agonist?", "Endometrium, bone and liver.", 54, ["Agonist in endometrium, bone, liver"]),
  C(HORM, "Which cancer is linked to tamoxifen?", "Endometrial cancer.", 55, ["Linked to endometrial cancer"]),
  C(HORM, "Which clotting events can tamoxifen cause?", "Deep vein thrombosis and pulmonary embolism.", 55, ["deep vein thrombosis, pulmonary embolism"]),
  C(HORM, "Where is raloxifene an estrogen antagonist?", "Breast and uterine tissue.", 56, ["Antagonist in Breast and uterine tissue"]),
  C(HORM, "What is raloxifene mainly used for?", "Osteoporosis.", 56, ["Used mainly in osteoporosis"]),
  C(HORM, "What kind of estrogen drug is fulvestrant?", "A selective estrogen receptor down regulator: a pure anti-estrogen.", 57, ["Selective estrogen receptor down regulator", "Pure anti-estrogen"]),
  C(HORM, "How do anastrozole and letrozole lower estrogen?", "Competitive aromatase inhibition.", 58, ["Competitive Aromatase inhibitors"]),
  C(HORM, "How does exemestane differ from anastrozole?", "It is an irreversible aromatase inhibitor.", 59, ["Irreversible aromatase inhibitor"]),
  C(HORM, "Which patients receive exemestane?", "Women no longer sensitive to tamoxifen.", 59, ["Used in women no longer sensitive to Tamoxifen"]),
  C(HORM, "How do flutamide and bicalutamide work?", "They bind the androgen receptor, blocking testosterone stimulation.", 60, ["Binds androgen receptor to block testosterone stimulation of cancer cells"]),
  C(HORM, "Which drugs are anti-androgens usually given with?", "Leuprolide or goserelin.", 60, ["Usually given with leuprolide or goserelin"]),
  C(HORM, "How do leuprolide and goserelin lower testosterone?", "Continuous pituitary receptor occupation desensitizes it, cutting follicle-stimulating and luteinizing hormone.", 61, ["occupy LHRH receptor in pituitary continuously, desensitize and inhibit release of FSH and LH"]),
  C(HORM, "Which breast effect do anti-androgens and leuprolide share?", "Gynecomastia.", [(60, ["Gynecomastia"]), (61, ["gynecomastia"])]),
 ]),
 (BIO, "Targeted Therapy, Monoclonal Antibodies &amp; Immunotherapy", "accent1", SHIELD_ICON, [
  C(BIO, "What are the two types of tyrosine kinases?", "Receptor tyrosine kinases and enzymatic tyrosine kinases.", 63, ["Receptor tyrosine kinases", "Enzymatic tyrosine kinases"]),
  C(BIO, "Which kinases does imatinib inhibit?", "Myeloid tyrosine kinases responsible for cell proliferation.", 66, ["Myeloid Tyrosine Kinase Inhibitors", "myeloid TK’s responsible for cell proliferation"]),
  C(BIO, "Which toxicity is listed for imatinib besides nausea?", "Edema.", 66, ["Nausea, vomiting, edema"]),
  C(BIO, "Which receptor does gefitinib target?", "The epidermal growth factor receptor tyrosine kinase.", 66, ["Epidermal growth factor Tyrosine kinase inhibitor"]),
  C(BIO, "Which skin effects does gefitinib cause?", "Rash and dry skin.", 66, ["Diarrhea, rash, Nausea, vomiting, dry skin"]),
  C(BIO, "What does the antibody suffix -ximab mean?", "Chimeric.", 67, ["ximab-chimeric"]),
  C(BIO, "What does the antibody suffix -umab mean?", "Humanized.", 67, ["umab–humanized"]),
  C(BIO, "What does rituximab target?", "CD20 on B lymphocytes.", 68, ["antibody to CD20 antigen on b-lymphocytes"]),
  C(BIO, "Which infusion toxicity marks rituximab?", "An infusion-related flu-like syndrome.", 69, ["infusion related flu like syndrome"]),
  C(BIO, "What does alemtuzumab bind?", "The CD52 antigen.", 70, ["Binds CD 52 antigen"]),
  C(BIO, "Which infection risk follows alemtuzumab?", "Opportunistic infections, from decreased T cells.", 70, ["decreased T-cells, opportunistic infections"]),
  C(BIO, "What does bevacizumab block?", "Vascular endothelial growth factor, and so angiogenesis.", 71, ["Antibody to vascular-endothelial growth factor (VEGF) – angiogenesis"]),
  C(BIO, "Which two toxicities mark bevacizumab?", "Severe hypertension and proteinuria.", 71, ["Severe hypertension,  proteinuria"]),
  C(BIO, "Why are tumor cells hard for the immune system to attack?", "They are less antigenic than foreign cells.", 72, ["Tumor cells less antigenic than foreign cells"]),
  C(BIO, "Which immune cells does interferon alfa boost?", "Natural killer cells and macrophages.", 73, ["Increases cytotoxicity of natural killer cells", "Increases phagocytic ability of macrophages"]),
  C(BIO, "What happens to interferon's flu-like symptoms with daily use?", "They diminish with time.", 75, ["diminish with time with daily administration"]),
  C(BIO, "Which mood effect can interferon alfa cause?", "Depression.", 75, ["depression"]),
  C(BIO, "Is interferon alfa safe in pregnancy?", "No; it is contraindicated and passes to the fetus.", 75, ["Contraindicated in pregnancy", "passes to fetus"]),
  C(BIO, "What is interleukin 2?", "The T-cell growth factor.", 76, ["IL-2, T- cell growth factor"]),
  C(BIO, "Which syndrome marks aldesleukin?", "Capillary leak syndrome, with hypotension needing pressors.", 77, ["Capillary leak syndrome", "require pressor therapy"]),
  C(BIO, "What should patients understand about aldesleukin?", "Serious adverse effects occur at normal therapeutic doses.", 78, ["Patients should understand serious adverse effects with normal therapeutic doses"]),
 ]),
 (SUPP, "Monitoring, Safe Handling &amp; Supportive Care", "accent2", SHIELD_ICON, [
  C(SUPP, "Which blood counts are monitored for count-dependent regimens?", "Platelets and the absolute neutrophil count.", 79, ["Many regiments are count dependent", "Monitor platelets, absolute neutrophil count (ANC)"]),
  C(SUPP, "Which organ functions are monitored during chemotherapy?", "Renal function, urinalysis and hepatic function.", 79, ["Renal function", "Urinalysis", "Hepatic function"]),
  C(SUPP, "What protective equipment is worn to handle chemotherapy?", "Gloves, gowns and shoe covers; mask and eye protection if aerosols.", 80, ["Gloves/gowns/shoe covers", "Mask/eye protection if risk for Aerosolization"]),
  C(SUPP, "How should a chemotherapy patient's excreta be treated?", "As hazardous, for a time that depends on the drug.", 80, ["Patient excreta should be considered hazardous", "Time depends on chemo being given"]),
  C(SUPP, "What is the most common dose-limiting side effect of chemotherapy?", "Myelosuppression.", 81, ["Myelosuppression is most common dose-limiting side effect"]),
  C(SUPP, "Why do white cells fall before platelets after chemotherapy?", "Their life span is shorter: hours against days.", 81, ["White blood cells deplete faster than platelets due to life span"]),
  C(SUPP, "Why can anemia appear months after chemotherapy?", "Red cells live about 120 days.", 81, ["Anemia can occur months after chemo (120 day lifespan)"]),
  C(SUPP, "Which route is avoided in neutropenic patients?", "Rectal administration.", 81, ["Avoid rectal administration in neutropenic patients"]),
  C(SUPP, "Which foods and gifts should neutropenic patients avoid?", "Fresh flowers and fruits that don't need to be peeled.", 81, ["Avoid fresh flowers or fruits that don’t need to be peeled"]),
  C(SUPP, "How can low blood counts be corrected?", "Time, replacement or colony stimulating factors.", 81, ["Can be corrected with time, replacement, or colony stimulating factors"]),
  C(SUPP, "How is chemotherapy mucositis managed?", "Good oral hygiene, salt rinses and chlorhexidine.", 82, ["Need good oral hygiene", "Salt rinses", "Chlorhexidine"]),
  C(SUPP, "Is there good drug therapy for chemotherapy alopecia?", "No.", 84, ["no good pharmacotherapy for this"]),
  C(SUPP, "Which drug classes cause severe tissue damage on extravasation?", "Anthracyclines, vinca alkaloids and taxanes.", 84, ["Anthracyclines, vinca alkaloids, taxanes", "Severe tissue damage"]),
  C(SUPP, "How is most extravasation managed?", "Cold or hot compresses, depending on the drug.", 84, ["Most can be managed with cold/hot compresses depending on drug"]),
  C(SUPP, "What does hyaluronidase do after extravasation?", "Breaks down subdermal tissue to aid absorption.", 84, ["can break down subdermal tissue to aid absorption"]),
 ]),
]
