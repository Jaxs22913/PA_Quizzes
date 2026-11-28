# -*- coding: utf-8 -*-
"""Pharmacology I Exam 3 -- Oncology Drugs (Lecture 13), topic: antimetabolites.

KEYS ARE WRITTEN SHORT ON PURPOSE -- detail lives in the explanation. The key is authored FIRST (c == 0);
pharm_e3_partition.py rotates it.

SOURCE. Oncology Jax Pharmacology.pptx slides 28-34: antimetabolites (28), cytarabine (29), gemcitabine (30),
fluorouracil and capecitabine (31, with the folate-cycle figure marking the 5-FU and methotrexate blocks),
mercaptopurine and thioguanine (32), methotrexate mechanism (33) and toxicity with its antidotes (34). Every slide was
viewed rendered; the structure pictures on 29-33 carry no content beyond their labels. No speaker notes.

WRITER.md v1 + EXPLAIN_DEEP.md: mis on every distractor; slides only; slides win on conflict.

LEFT OUT ON PURPOSE:
  * which cancer each drug treats (cytarabine "many types of leukemia", 6-MP "frequently to treat ALL", methotrexate
    "ALL and some lymphomas"): Dr. Wood, 31:32, "I'm not going to quiz you on which specific cancer types these will
    treat". Fluorouracil's "Used to treat many types of leukemia" (slide 31) is also a copy of the cytarabine line;
  * routes (cytarabine intravenous/intrathecal, methotrexate oral/IV/intrathecal): Dr. Wood, 31:19, routes are not
    quizzed except the vinca alkaloids;
  * myelosuppression, nausea, vomiting, mucositis and dose-limiting leukopenia as the thing that tells these drugs
    apart: Dr. Wood, 33:53, "they all do it";
  * the abbreviations AraC, 6-MP, MTX as things to know (30:09) -- each is spelled out where used;
  * methotrexate alcohol avoidance (Dr. Wood's aside; not on the slide).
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

# ---- the class (slide 28) ------------------------------------------------------------------------
Q("Antimetabolites", IO_MOA, "mechanism",
  "How do antimetabolites disrupt cancer cell replication?",
  [["They mimic the cell's nucleotides", "Correct. Antimetabolites are similar to the nucleotides that make up DNA and RNA, and the body can't tell the difference, so they disrupt replication and division by preventing nucleic acid production. The three categories are pyrimidine analogs, purine analogs and folate antagonists."],
   ["They cross-link the two DNA strands", "Cross-linking between strands, or between bases in one strand, is how alkylating agents work, in any phase of the cycle. Antimetabolites instead mimic nucleotides and stop nucleic acids from being made.", MECH],
   ["They stabilize nonfunctional microtubules", "Stable nonfunctional microtubules are the taxane mechanism, blocking mitosis. Antimetabolites act on nucleic acid production by mimicking the nucleotides of DNA and RNA.", MECH],
   ["They block the cell's hormone receptors", "Blocking hormone receptors is hormonal therapy for hormone-sensitive cancers. Antimetabolites look like the nucleotides of DNA and RNA and prevent nucleic acid production.", MECH]], 28),

Q("Antimetabolites", IO_AE, "adverse effect",
  "Why do antimetabolites damage healthy tissue as well as the tumor?",
  [["They are not selective for cancerous cells", "Correct. Antimetabolites are not selective for cancerous cells: any rapidly dividing cell is affected, because these drugs look like ordinary nucleotides and the body cannot tell the difference. Marrow, gut and hair suffer the same way as the tumor."],
   ["They are activated in healthy cells", "No activation step limited to healthy cells is described. Healthy tissue is hit because antimetabolites are not selective: every rapidly dividing cell takes up the false nucleotides.", MECH],
   ["They act on resting cells in G0", "Resting cells are not making DNA, so they are the cells antimetabolites spare. The drugs harm healthy tissue because they are not selective and hit all rapidly dividing cells.", REV],
   ["They bind the hormone receptors of normal tissue", "Hormone receptor binding belongs to hormonal therapy. Antimetabolites injure healthy tissue because they are not selective for cancerous cells and affect any rapidly dividing cell.", MECH]], 28),

Q("Antimetabolites", IO_CLASS, "class",
  "To which antimetabolite category does methotrexate belong?",
  [["Folate antagonists", "Correct. Antimetabolites fall into three categories: pyrimidine analogs (cytarabine, gemcitabine, fluorouracil), purine analogs (mercaptopurine, thioguanine) and folate antagonists, of which methotrexate is the example, inhibiting dihydrofolate reductase."],
   ["Pyrimidine analogs", "Pyrimidine analogs are cytarabine, gemcitabine, fluorouracil and capecitabine, which mimic cytidine or uracil. Methotrexate does not mimic a base; it blocks dihydrofolate reductase, so it is a folate antagonist.", MECH],
   ["Purine analogs", "Purine analogs are mercaptopurine and thioguanine, which prevent adenine and guanine synthesis. Methotrexate works on the folate pathway through dihydrofolate reductase, making it a folate antagonist.", MECH],
   ["Topoisomerase inhibitors", "Topoisomerase inhibitors (epipodophyllotoxins, anthracyclines, camptothecins) cause unrepaired DNA strand breaks and are not antimetabolites. Methotrexate is the folate antagonist among the antimetabolites.", MECH]], 33),

# ---- cytarabine (slide 29) -----------------------------------------------------------------------
Q("Cytarabine", IO_CLASS, "class",
  "Cytarabine is an analog of which nucleoside?",
  [["Cytidine", "Correct. Cytarabine is a cytidine analog, a pyrimidine analog that is phosphorylated, inhibits DNA polymerase and is incorporated into DNA as a chain terminator. Gemcitabine is the related fluorinated deoxycytidine analog."],
   ["Thymidine", "Thymidine is the product whose formation fluorouracil blocks by inhibiting thymidylate synthase. Cytarabine mimics cytidine instead, and acts on DNA polymerase.", ADJ],
   ["Adenosine", "Adenosine contains adenine, a purine, and purine synthesis is what mercaptopurine and thioguanine prevent, so this mixes the two analog families. Cytarabine is a pyrimidine analog that mimics cytidine, as its picture beside cytidine and deoxycytidine shows.", MECH],
   ["Guanosine", "Guanine is a purine, the target of mercaptopurine and thioguanine and the base that dacarbazine's metabolite methylates. Cytarabine is a pyrimidine analog of cytidine.", MECH]], 29),

Q("Cytarabine", IO_MOA, "mechanism",
  "How does cytarabine stop DNA strand elongation?",
  [["It blocks DNA polymerase", "Correct. Cytarabine becomes phosphorylated and inhibits DNA polymerase, disrupting strand elongation, and is also incorporated into DNA, where it acts as a chain terminator. It is a cytidine analog among the pyrimidine analogs."],
   ["It inhibits thymidylate synthase", "Thymidylate synthase is the enzyme fluorouracil inhibits as a false pyrimidine. Cytarabine stops elongation by inhibiting DNA polymerase and acting as a chain terminator.", MECH],
   ["It inhibits dihydrofolate reductase", "Dihydrofolate reductase is methotrexate's target, which lowers tetrahydrofolate stores. Cytarabine acts directly on DNA: it inhibits DNA polymerase and terminates the chain.", MECH],
   ["It inhibits topoisomerase I", "Topoisomerase I is the target of the camptothecins, topotecan and irinotecan. Cytarabine is a cytidine analog that inhibits DNA polymerase and is a chain terminator.", MECH]], 29),

Q("Pyrimidine analogs", IO_AE, "adverse effect",
  "A patient receiving large doses of cytarabine develops dysarthria, nystagmus and ataxia. Which toxicity is this?",
  [["Cerebellar syndrome", "Correct. Cerebellar syndrome (dysarthria, nystagmus, ataxia) is a toxicity of large doses of the pyrimidine analogs, listed for cytarabine and fluorouracil, and it is seen with renal dysfunction. It sets these drugs apart from other chemotherapy."],
   ["Peripheral neuropathy", "Peripheral neuropathy affects the nerves of the limbs and is listed for paclitaxel and the platinum analogs. Slurred speech, nystagmus and ataxia point to the cerebellum: the cerebellar syndrome of the pyrimidine analogs.", COMP],
   ["Capillary leak syndrome", "Capillary leak syndrome, with hypotension needing pressors, is the signature toxicity of aldesleukin (interleukin-2). Dysarthria, nystagmus and ataxia on large-dose cytarabine are cerebellar syndrome.", COMP],
   ["Hand-foot syndrome", "Hand-foot syndrome affects the palms and soles and is listed for fluorouracil and capecitabine. Dysarthria, nystagmus and ataxia are neurologic: the cerebellar syndrome of large-dose pyrimidine analogs.", COMP]], 29),

Q("Pyrimidine analogs", IO_MON, "monitoring",
  "Which patient finding raises concern for cerebellar syndrome on large-dose cytarabine?",
  [["Renal dysfunction", "Correct. The cerebellar syndrome of large-dose cytarabine (and fluorouracil), with dysarthria, nystagmus and ataxia, is seen with renal dysfunction, so kidney function deserves attention before and during high-dose therapy."],
   ["Hepatic dysfunction", "Hepatic dysfunction is linked to the hepatotoxic metabolites of mercaptopurine and thioguanine. The cerebellar syndrome of large-dose cytarabine is seen with renal dysfunction.", ADJ],
   ["Low serum albumin", "Albumin matters for methotrexate, which is highly protein bound, so displacing it raises toxicity. Cytarabine's cerebellar syndrome is tied to renal dysfunction.", ADJ],
   ["A history of seizures", "A seizure disorder calls for extreme caution with aldesleukin, and busulfan causes seizures. The finding that raises concern for cytarabine's cerebellar syndrome is renal dysfunction.", ADJ]], 29),

Q("Pyrimidine analogs", IO_MON, "monitoring",
  "How is the conjunctivitis or keratitis caused by cytarabine managed?",
  [["Steroid or saline drops", "Correct. Conjunctivitis and keratitis are listed toxicities of cytarabine, beside its dose-limiting leukopenia and thrombocytopenia and its cerebellar syndrome, and the listed management is steroid eye drops or saline eye drops placed in the affected eyes."],
   ["Folinic acid rescue", "Leucovorin (folinic acid) is the reduced folate that rescues cells from methotrexate's dihydrofolate reductase block. Cytarabine's eye toxicity is treated with steroid or saline eye drops.", MECH],
   ["Oral acetaminophen", "Acetaminophen is the listed treatment for the flu-like symptoms of gemcitabine, not for an eye problem, so it does not fit inflamed eyes. The conjunctivitis and keratitis of cytarabine are managed with steroid or saline eye drops.", ADJ],
   ["Mesna with hydration", "Mesna binds and inactivates acrolein, protecting the bladder from cyclophosphamide and ifosfamide. Cytarabine's conjunctivitis and keratitis are managed with steroid or saline eye drops.", MECH]], 29),

# ---- gemcitabine (slide 30) ----------------------------------------------------------------------
Q("Gemcitabine", IO_CLASS, "class",
  "Which drug is a fluorine-substituted deoxycytidine analog structurally related to cytarabine?",
  [["Gemcitabine", "Correct. Gemcitabine is structurally related to cytarabine: a fluorine-substituted deoxycytidine analog that inhibits DNA polymerase once incorporated into DNA and also inhibits ribonucleotide reductase. Its listed extra toxicity is flu-like symptoms."],
   ["Fluorouracil", "Fluorouracil (5-FU) is a false pyrimidine that inhibits thymidylate synthase and is incorporated into RNA. The fluorinated deoxycytidine analog related to cytarabine is gemcitabine.", MECH],
   ["Thioguanine", "Thioguanine is a purine analog that prevents adenine and guanine synthesis. The pyrimidine analog that is a fluorinated deoxycytidine, related to cytarabine, is gemcitabine.", MECH],
   ["Capecitabine", "Capecitabine is converted to fluorouracil in the body, not a deoxycytidine analog. The fluorine-substituted deoxycytidine analog related to cytarabine is gemcitabine.", MECH]], 30),

Q("Gemcitabine", IO_MOA, "mechanism",
  "Which enzyme does gemcitabine inhibit, in addition to DNA polymerase, to stop deoxyribonucleotide production?",
  [["Ribonucleotide reductase", "Correct. Gemcitabine inhibits DNA polymerase once incorporated into DNA, and it also inhibits ribonucleotide reductase, preventing deoxyribonucleotide production. That second target sets it apart from cytarabine."],
   ["Thymidylate synthase", "Thymidylate synthase is fluorouracil's target, which stops thymidine formation. Gemcitabine's second target, preventing deoxyribonucleotide production, is ribonucleotide reductase.", MECH],
   ["Dihydrofolate reductase", "Dihydrofolate reductase is inhibited by methotrexate, lowering tetrahydrofolate stores. Gemcitabine's added target is ribonucleotide reductase, which makes deoxyribonucleotides.", MECH],
   ["Topoisomerase II", "Topoisomerase II is the target of etoposide and the anthracyclines, which break DNA strands; gemcitabine does not act on it. Gemcitabine blocks deoxyribonucleotide production through ribonucleotide reductase, on top of inhibiting DNA polymerase.", MECH]], 30),

Q("Gemcitabine", IO_MON, "monitoring",
  "How are the flu-like symptoms of gemcitabine treated?",
  [["Acetaminophen", "Correct. Gemcitabine is structurally related to cytarabine and shares the toxicities of other agents (myelosuppression, gastrointestinal effects), but it adds flu-like symptoms, and the listed treatment for those symptoms is acetaminophen."],
   ["Dexrazoxane", "Dexrazoxane chelates iron to prevent free radical generation, protecting the heart from doxorubicin. Gemcitabine's flu-like symptoms are treated with acetaminophen.", MECH],
   ["Sodium bicarbonate", "Sodium bicarbonate alkalinizes the urine to stop methotrexate precipitating in the renal tubules. Gemcitabine's flu-like symptoms are treated with acetaminophen.", MECH],
   ["Hyaluronidase", "Hyaluronidase breaks down subdermal tissue to aid absorption after an extravasation; it has no effect on fever, chills or aches. The flu-like symptoms of gemcitabine are treated with acetaminophen, the listed adjuvant.", MECH]], 30),

# ---- fluorouracil and capecitabine (slide 31) -----------------------------------------------------
Q("Fluorouracil", IO_MOA, "mechanism",
  "As a false pyrimidine, which enzyme does fluorouracil (5-FU) inhibit?",
  [["Thymidylate synthase", "Correct. Fluorouracil (5-FU) is a false pyrimidine: it inhibits thymidylate synthase, blocking thymidine formation and so DNA synthesis, and it is also incorporated into RNA to inhibit its function. Capecitabine works the same way because it is converted to 5-FU."],
   ["Dihydrofolate reductase", "Dihydrofolate reductase is methotrexate's target, upstream in the same folate cycle. Fluorouracil blocks the next step, thymidylate synthase, which makes thymidine.", ADJ],
   ["Ribonucleotide reductase", "Ribonucleotide reductase is gemcitabine's second target, preventing deoxyribonucleotide production. Fluorouracil inhibits thymidylate synthase and thymidine formation.", MECH],
   ["DNA polymerase", "DNA polymerase is inhibited by cytarabine, gemcitabine and the purine analogs. Fluorouracil's own enzyme target is thymidylate synthase, plus incorporation into RNA.", MECH]], 31),

Q("Fluorouracil", IO_CLASS, "class",
  "Which drug is converted in the body to fluorouracil (5-FU)?",
  [["Capecitabine", "Correct. Capecitabine is converted to fluorouracil (5-FU), so it shares 5-FU's mechanism, thymidylate synthase inhibition and incorporation into RNA, and its toxicity list, including hand-foot syndrome and conjunctivitis or keratitis."],
   ["Cytarabine", "Cytarabine is itself an active cytidine analog that inhibits DNA polymerase; it is not converted to fluorouracil. The drug that becomes fluorouracil is capecitabine.", MECH],
   ["Gemcitabine", "Gemcitabine is a fluorine-substituted deoxycytidine analog structurally related to cytarabine, and it is active as given, not a source of fluorouracil. Capecitabine is the pyrimidine analog that is converted to fluorouracil in the body.", MECH],
   ["Mercaptopurine", "Mercaptopurine is a purine analog that prevents adenine and guanine synthesis, so it belongs to the other analog family and is not converted to fluorouracil. Capecitabine, a pyrimidine analog, is the drug converted to fluorouracil.", MECH]], 31),

Q("Fluorouracil", IO_AE, "adverse effect",
  "Which skin toxicity is listed for fluorouracil and capecitabine?",
  [["Hand-foot syndrome", "Correct. Hand-foot syndrome is listed for fluorouracil (5-FU) and capecitabine, which is converted to 5-FU. Their other listed toxicities are dose-limiting leukopenia, diarrhea and mucositis, cerebellar syndrome at large doses and conjunctivitis or keratitis."],
   ["Red discoloration of the sweat", "Red discoloration of urine and sweat comes from the anthracyclines, whose drugs are themselves red. Fluorouracil and capecitabine are listed with hand-foot syndrome.", ADJ],
   ["Rash with dry skin", "Rash and dry skin are listed for gefitinib, the epidermal growth factor receptor tyrosine kinase inhibitor. The skin toxicity on the fluorouracil and capecitabine list is hand-foot syndrome.", ADJ],
   ["Tissue damage on extravasation", "Severe tissue damage on extravasation is the vesicant risk of anthracyclines, vinca alkaloids and taxanes. Fluorouracil and capecitabine are listed with hand-foot syndrome.", ADJ]], 31),

# ---- purine analogs (slide 32) ---------------------------------------------------------------------
Q("Purine analogs", IO_MOA, "mechanism",
  "How do mercaptopurine and thioguanine act against dividing cells?",
  [["They prevent purine synthesis", "Correct. Mercaptopurine (6-MP) and thioguanine are the purine analogs: they prevent purine (adenine, guanine) synthesis and are incorporated into DNA, where they inhibit DNA polymerase. Their toxicity is hepatotoxicity and myelosuppression from toxic metabolites."],
   ["They inhibit dihydrofolate reductase", "Inhibiting dihydrofolate reductase is methotrexate's mechanism, which lowers tetrahydrofolate and so cuts purine and thymidylate synthesis indirectly. Mercaptopurine and thioguanine prevent purine synthesis directly as purine analogs.", MECH],
   ["They inhibit thymidylate synthase", "Thymidylate synthase is blocked by fluorouracil, a pyrimidine analog. Mercaptopurine and thioguanine are purine analogs that prevent adenine and guanine synthesis.", MECH],
   ["They methylate guanine in DNA", "Methylating guanine is how dacarbazine and temozolomide act, through a metabolite that methylates guanine. Mercaptopurine and thioguanine prevent purine synthesis and inhibit DNA polymerase.", MECH]], 32),

Q("Purine analogs", IO_AE, "adverse effect",
  "Which organ toxicity of mercaptopurine and thioguanine comes from their toxic metabolites?",
  [["Hepatotoxicity", "Correct. The listed toxicities of mercaptopurine and thioguanine are hepatotoxicity and myelosuppression due to toxic metabolites, and pharmacogenetic changes in enzyme expression can lead to worsened toxicity, so the liver is the organ to watch."],
   ["Cardiomyopathy", "Cardiomyopathy and heart failure are the anthracycline toxicities, from the heart's limited ability to detoxify free radicals. Mercaptopurine and thioguanine metabolites injure the liver.", ADJ],
   ["Hemorrhagic cystitis", "Hemorrhagic cystitis comes from acrolein, the metabolite of cyclophosphamide and ifosfamide. The toxic metabolites of mercaptopurine and thioguanine cause hepatotoxicity.", ADJ],
   ["Ototoxicity", "Ototoxicity is a platinum analog toxicity, listed for cisplatin, carboplatin and oxaliplatin, and it is not on the purine analog list. The toxic metabolites of mercaptopurine and thioguanine cause hepatotoxicity, with myelosuppression.", ADJ]], 32),

Q("Purine analogs", IO_MON, "monitoring",
  "Why can two patients given the same mercaptopurine regimen have very different toxicity?",
  [["Inherited enzymes", "Correct. Pharmacogenetic changes in enzyme expression can lead to worsened toxicity with mercaptopurine and thioguanine, which is why genetics can make a patient a better or worse candidate and guide the regimen."],
   ["Tumor doubling time", "Doubling time reflects how aggressive the tumor is, not how the patient handles the drug. The variation in mercaptopurine toxicity comes from pharmacogenetic differences in enzyme expression.", ADJ],
   ["Albumin binding level", "Albumin displacement raises the toxicity of methotrexate, which is highly protein bound. Mercaptopurine toxicity varies with pharmacogenetic changes in enzyme expression.", ADJ],
   ["Their urine pH", "Urine pH matters for methotrexate, which precipitates in the renal tubules unless the urine is alkalinized. Mercaptopurine toxicity varies with inherited enzyme expression.", ADJ]], 32),

# ---- methotrexate (slides 33 and 34) --------------------------------------------------------------
Q("Methotrexate", IO_MOA, "mechanism",
  "Which enzyme does methotrexate inhibit?",
  [["Dihydrofolate reductase", "Correct. Methotrexate, the folate antagonist, inhibits dihydrofolate reductase (DHFR), which reduces tetrahydrofolate stores, decreases thymidylate and purine synthesis and so decreases RNA and DNA production. Leucovorin works by bypassing this block."],
   ["Thymidylate synthase", "Thymidylate synthase is inhibited directly by fluorouracil; methotrexate lowers thymidylate synthesis only indirectly. Its own target is dihydrofolate reductase.", ADJ],
   ["Ribonucleotide reductase", "Ribonucleotide reductase is gemcitabine's second target, preventing deoxyribonucleotide production; methotrexate does not act there. Methotrexate is the folate antagonist and inhibits dihydrofolate reductase, lowering tetrahydrofolate stores.", MECH],
   ["Aromatase", "Aromatase is blocked by anastrozole, letrozole and exemestane to lower estrogen in hormone-sensitive breast cancer, a hormonal therapy. Methotrexate is an antimetabolite that inhibits dihydrofolate reductase in the folate pathway.", MECH]], 33),

Q("Methotrexate", IO_MOA, "mechanism",
  "What is the downstream result of methotrexate's dihydrofolate reductase block?",
  [["Less thymidylate and purine synthesis", "Correct. Blocking dihydrofolate reductase reduces tetrahydrofolate stores, which decreases thymidylate and purine synthesis and therefore RNA and DNA production. Leucovorin works by supplying a reduced folate past this block."],
   ["Less microtubule formation", "Disrupting microtubule formation is the vinca alkaloid mechanism, which blocks mitosis. Methotrexate's block depletes tetrahydrofolate, lowering thymidylate and purine synthesis.", MECH],
   ["More tetrahydrofolate in the cell", "This reverses the effect: blocking dihydrofolate reductase stops dihydrofolate being turned back into tetrahydrofolate, so tetrahydrofolate stores are REDUCED. That depletion is what lowers thymidylate and purine synthesis and then DNA and RNA production.", REV],
   ["Cross-linking of the DNA strands", "Cross-linking DNA strands is how alkylating agents damage DNA directly, in any phase of the cycle. Methotrexate works upstream: it starves the cell of tetrahydrofolate, so thymidylate and purine synthesis fall and RNA and DNA production drops.", MECH]], 33),

Q("Methotrexate", IO_CLASS, "indication",
  "Outside cancer, in which group of conditions is methotrexate also used?",
  [["Rheumatologic conditions", "Correct. Methotrexate is used in acute lymphoblastic leukemia and some lymphomas, and it is also used in rheumatologic conditions. In both settings the drug inhibits dihydrofolate reductase and reduces tetrahydrofolate stores."],
   ["Osteoporosis", "Osteoporosis is the main use of raloxifene, a selective estrogen receptor modulator with estrogen effects in bone. Methotrexate's non-cancer use is in rheumatologic conditions.", ADJ],
   ["Chronic hepatitis C", "Chronic hepatitis C is not listed for methotrexate; it appears on the indication list of interferon alfa, an immunotherapy. Methotrexate's listed use outside cancer is in rheumatologic conditions, where it also inhibits dihydrofolate reductase.", ADJ],
   ["Multiple sclerosis", "Multiple sclerosis is not listed for methotrexate; it appears on interferon alfa's indication list. Methotrexate's listed use outside cancer is in rheumatologic conditions, beside its use in acute lymphoblastic leukemia and some lymphomas.", ADJ]], 33),

Q("Methotrexate", IO_AE, "adverse effect",
  "What causes methotrexate's renal toxicity?",
  [["Precipitation in the renal tubules", "Correct. Methotrexate's renal toxicity is due to precipitation of the drug in the renal tubules. That is why sodium bicarbonate, which alkalinizes the urine, prevents precipitation and enhances elimination."],
   ["Direct tubular injury by acrolein", "Acrolein is the toxic metabolite of cyclophosphamide and ifosfamide and causes hemorrhagic cystitis. Methotrexate injures the kidney by precipitating in the renal tubules.", MECH],
   ["Free radical damage to the nephron", "Free radical damage is the anthracycline mechanism behind cardiomyopathy, not a methotrexate effect on the kidney. Methotrexate's renal toxicity comes from the drug precipitating in the renal tubules, which is why the urine is alkalinized with sodium bicarbonate.", MECH],
   ["Immune complex deposition", "Immune complex deposition is not how methotrexate harms the kidney. The listed cause is precipitation of the drug in the renal tubules, prevented by alkalinizing the urine.", MECH]], 34),

Q("Methotrexate", IO_EDU, "interaction",
  "Why can another drug increase methotrexate toxicity without changing its dose?",
  [["It displaces it from albumin", "Correct. Methotrexate is highly protein bound to albumin, so a drug that displaces it raises the free, active fraction and may increase its toxicity without any change in the methotrexate dose. Methotrexate levels then guide the leucovorin rescue."],
   ["It alkalinizes the urine", "Alkalinizing the urine is the job of sodium bicarbonate, and it LOWERS methotrexate toxicity by preventing precipitation in the renal tubules and enhancing elimination. A drug raises toxicity by displacing methotrexate from albumin instead.", REV],
   ["It supplies reduced folate", "Supplying a reduced folate is leucovorin's rescue: it bypasses the dihydrofolate reductase block and limits toxicity. A drug raises methotrexate toxicity by displacing it from albumin.", REV],
   ["It metabolizes methotrexate", "Directly metabolizing methotrexate is what glucarpidase does, and that lowers methotrexate levels and toxicity. A second drug raises methotrexate toxicity when it displaces methotrexate from albumin, freeing more active drug.", REV]], 34),

Q("Methotrexate antidotes", IO_MON, "drug choice",
  "How does leucovorin (folinic acid) protect healthy cells during methotrexate therapy?",
  [["It bypasses the enzyme block", "Correct. Leucovorin (folinic acid) is a reduced folate that bypasses the dihydrofolate reductase block, so healthy cells can keep making DNA; this is leucovorin rescue, and its dose and duration are determined by methotrexate levels."],
   ["It alkalinizes the urine", "Alkalinizing the urine to prevent precipitation and enhance elimination is sodium bicarbonate's role. Leucovorin is a reduced folate that bypasses the dihydrofolate reductase block.", ADJ],
   ["It metabolizes the drug", "Directly metabolizing methotrexate is glucarpidase, kept for renal failure or very high levels. Leucovorin works by supplying a reduced folate that bypasses the block.", ADJ],
   ["It chelates iron", "Chelating iron to prevent free radical generation is dexrazoxane, which protects the heart from doxorubicin. Leucovorin supplies a reduced folate past the dihydrofolate reductase block.", MECH]], 34),

Q("Methotrexate antidotes", IO_MON, "monitoring",
  "What determines the dose and duration of leucovorin rescue?",
  [["Methotrexate levels", "Correct. Leucovorin (folinic acid) rescue supplies a reduced folate that bypasses the dihydrofolate reductase block, and its dosing and duration are determined by methotrexate levels, so the rescue continues until methotrexate has cleared."],
   ["The patient's urine pH", "Urine pH guides sodium bicarbonate, which alkalinizes the urine to prevent methotrexate precipitation. Leucovorin dosing and duration follow methotrexate levels.", ADJ],
   ["The baseline echocardiogram", "A baseline echocardiogram belongs to anthracycline therapy, because those drugs cause cardiomyopathy and carry a lifetime maximum dose. Leucovorin rescue is dosed and timed by methotrexate levels, not by heart imaging.", ADJ],
   ["The absolute neutrophil count", "The absolute neutrophil count guides count-dependent chemotherapy regimens in general, not the rescue. The dose and duration of leucovorin rescue are determined by methotrexate levels, which show how much drug remains to be bypassed.", ADJ]], 34),

Q("Methotrexate antidotes", IO_MON, "drug choice",
  "Which antidote alkalinizes the urine to keep methotrexate from precipitating in the renal tubules?",
  [["Sodium bicarbonate", "Correct. Sodium bicarbonate alkalinizes the urine to prevent methotrexate precipitation in the renal tubules and enhance its elimination. Leucovorin and glucarpidase are the other methotrexate antidotes."],
   ["Leucovorin", "Leucovorin (folinic acid) is a reduced folate that bypasses the dihydrofolate reductase block; it does not change urine pH. Sodium bicarbonate alkalinizes the urine.", ADJ],
   ["Glucarpidase", "Glucarpidase directly metabolizes methotrexate and is used in renal failure or very high levels; it does not change urine pH. Sodium bicarbonate is the antidote that alkalinizes the urine to prevent precipitation in the tubules.", ADJ],
   ["Mesna", "Mesna binds and inactivates acrolein in the bladder for cyclophosphamide and ifosfamide. The urinary alkalinizer that protects against methotrexate precipitation is sodium bicarbonate.", MECH]], 34),

Q("Methotrexate antidotes", IO_MON, "drug choice",
  "Which methotrexate antidote directly metabolizes the drug?",
  [["Glucarpidase", "Correct. Glucarpidase directly metabolizes methotrexate. It is expensive and is kept for patients with renal failure or very high methotrexate levels; leucovorin and sodium bicarbonate are the other antidotes."],
   ["Leucovorin", "Leucovorin rescues healthy cells by supplying a reduced folate past the dihydrofolate reductase block; methotrexate stays in the body. Glucarpidase is the antidote that directly metabolizes methotrexate, kept for renal failure or very high levels.", ADJ],
   ["Sodium bicarbonate", "Sodium bicarbonate alkalinizes the urine to prevent precipitation and enhance elimination; it does not metabolize the drug. Glucarpidase directly metabolizes methotrexate.", ADJ],
   ["Dexrazoxane", "Dexrazoxane is the iron chelator that protects the heart from doxorubicin, an anthracycline antidote, not a methotrexate one. The enzyme antidote that directly metabolizes methotrexate is glucarpidase, which is expensive.", MECH]], 34),

Q("Methotrexate antidotes", IO_MON, "drug choice",
  "A patient develops renal failure with very high methotrexate levels. Which antidote is reserved for this situation?",
  [["Glucarpidase", "Correct. Glucarpidase directly metabolizes methotrexate; because it is expensive it is kept for patients with renal failure or very high levels, the situation where methotrexate cannot be cleared and leucovorin alone is not enough."],
   ["Leucovorin by itself", "Leucovorin rescue protects healthy cells by bypassing the dihydrofolate reductase block, but it does not remove methotrexate. With renal failure or very high levels, glucarpidase directly metabolizes the drug.", STAGE],
   ["Mesna", "Mesna inactivates acrolein from cyclophosphamide and ifosfamide; it has no effect on methotrexate. Renal failure with very high methotrexate levels is the setting for glucarpidase.", MECH],
   ["Dexrazoxane", "Dexrazoxane chelates iron to protect the heart from anthracycline free radicals; it has no action on methotrexate. For renal failure or very high methotrexate levels, glucarpidase, which directly metabolizes the drug, is the antidote.", MECH]], 34),
]
