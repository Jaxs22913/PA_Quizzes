# -*- coding: utf-8 -*-
"""Pharmacology I Exam 3 -- Oncology Drugs (Lecture 13), topic: alkylating agents.

KEYS ARE WRITTEN SHORT ON PURPOSE -- detail lives in the explanation. The key is authored FIRST (c == 0);
pharm_e3_partition.py rotates it (numeric option sets are sorted ascending instead, WRITER.md rule 8).

SOURCE. Oncology Jax Pharmacology.pptx (85 slides; Adam Wood, Pharm.D., DABAT; no speaker notes): the class
(slide 44: mustard gas origin, covalent binding and cross-linking, cell-cycle non-specific, class toxicities including
pulmonary fibrosis), nitrogen mustards (45: acrolein, hemorrhagic cystitis, ifosfamide encephalopathy, mesna with
vigorous hydration), nitrosoureas (46: lipophilic, brain cancers, delayed nadir), platinum analogs (47), dacarbazine and
temozolomide (48), busulfan (49); slide 19 for how non-cell-cycle-specific drugs are scheduled. Every picture on
slides 44-49 was viewed (mustard gas poster, mustard and platinum adduct diagrams, the Gliadel wafer label and
operative photograph): none adds a fact used here.

WRITER.md v1 + EXPLAIN_DEEP.md: every distractor carries its misconception (mis); slides only; slides win on conflict.
Shared keying decisions: scratchpad L12_L13_KEYING.md.

LEFT OUT ON PURPOSE:
  * which cancers each drug treats ("many solid tumors and hematologic cancers", slide 45): Dr. Wood, 31:32, "I'm not
    going to quiz you on which specific cancer types these will treat". The nitrosoureas' use for brain cancers is
    asked only as the consequence of their lipophilicity;
  * myelosuppression and nausea/vomiting as the thing that tells drugs apart (Dr. Wood, 33:53: "they all do it");
  * the Gliadel wafer (slide 46): its label prints a dose, and a wafer route is a route (routes are not quizzed);
  * nitrosoureas for bone marrow transplant preparation as a drug-identification key (other alkylators are used the
    same way in practice, so two answers could be defended);
  * the carcinogen table (slide 5; Dr. Wood: "I don't want you to memorize this list");
  * the full chemical name of dacarbazine's active metabolite (slide 48 gives only the abbreviation MTIC); items say
    "an active metabolite that methylates guanine";
  * pulmonary function tests as the monitoring answer (said aloud, not printed).
"""

D = "Oncology Jax Pharmacology.pptx"
IO_CLASS = "Identify drug classes used in the treatment of cancer in the following categories: Traditional chemotherapy"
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


T_CLS = "Alkylating agents: the class"
T_MUS = "Nitrogen mustards and mesna"
T_NIT = "Nitrosoureas"
T_PLT = "Platinum analogs"
T_OTH = "Dacarbazine, temozolomide and busulfan"

QUESTIONS = [

# ---- the class (slide 44; scheduling slide 19) ---------------------------------------------------------------------
Q(T_CLS, IO_MOA, "mechanism",
  "How do alkylating agents damage the DNA of cancer cells?",
  [["They bind covalently and cross-link DNA",
    "Correct. Alkylating agents covalently bind to alkyl groups in proteins and DNA and may cross-link between strands or between bases in the same strand. Because the damage does not depend on the cell copying DNA or dividing at that moment, the class is cell-cycle non-specific."],
   ["They block dihydrofolate reductase in folate recycling",
    "Blocking dihydrofolate reductase is how methotrexate works: it lowers tetrahydrofolate stores and so thymidylate and purine synthesis. Alkylating agents instead bind DNA covalently and cross-link it, which is why they act in any phase of the cell cycle.", MECH],
   ["They make stable microtubules that cannot work",
    "Stable, nonfunctional microtubules are the taxane mechanism (paclitaxel, docetaxel), which stops mitosis. Alkylating agents act on DNA itself, covalently binding it and cross-linking strands or bases, so the tell here is DNA damage, not the spindle.", MECH],
   ["They stop topoisomerase I from resealing DNA",
    "Topoisomerase I inhibition is the camptothecin mechanism (topotecan, irinotecan). Alkylating agents do not work through a topoisomerase; they bind DNA covalently and may cross-link it between strands or between bases in the same strand.", MECH]], 44),

Q(T_CLS, IO_MOA, "mechanism",
  "Where in the cell cycle do alkylating agents act?",
  [["In any phase: they are cell-cycle non-specific",
    "Correct. Alkylating agents are cell-cycle non-specific: their covalent binding and cross-linking of DNA does not wait for one phase. Non-specific drugs are dose dependent rather than schedule dependent and can be given at any time, unlike drugs tied to the S or M phase."],
   ["Mainly in the S phase, while DNA is copied",
    "Drugs tied to the S phase are the antimetabolites, false nucleotides that disrupt DNA synthesis and are given as continuous infusions or close repeated doses. Alkylating agents bind and cross-link DNA in any phase, so they are cell-cycle non-specific.", MECH],
   ["Mainly in the M phase, during mitosis",
    "The M phase is where the microtubule drugs act: taxanes and vinca alkaloids stop the spindle that separates chromosomes. Alkylating agents damage DNA by covalent binding and cross-linking at any point in the cycle, so they are non-specific.", MECH],
   ["Mainly in resting cells in the G0 phase",
    "Most normal cells rest in G0, and resting cells are the least susceptible to chemotherapy. Alkylating agents are not confined to any one phase: they are cell-cycle non-specific, binding and cross-linking DNA whenever they reach it.", REV]], 44, 15),

Q(T_CLS, IO_MON, "protocol",
  "Because alkylating agents are cell-cycle non-specific, how does that shape when they are given?",
  [["Effect depends on dose, not timing; give any time",
    "Correct. Non-cell-cycle-specific drugs are not schedule dependent: their effect is dose dependent and they can be given at any time. Cell-cycle specific drugs are the ones given as continuous infusions or repeated close doses to catch cells in their phase."],
   ["Effect depends on catching cells in their phase",
    "Catching cells in one phase is the problem for cell-cycle specific drugs, which are given as continuous infusions or as multiple doses close together. A non-specific alkylating agent acts in any phase, so its effect depends on dose, not timing.", REV],
   ["They must be given as continuous infusions",
    "Continuous infusions belong to cell-cycle specific drugs, which only kill cells passing through their phase during the exposure. Alkylating agents are non-specific: dose dependent and able to be given at any time within the treatment cycle.", REV],
   ["They need no rest periods between cycles",
    "Every chemotherapy, specific or not, is given in cycles: a defined, repeating schedule that allows recovery from toxicity. Being cell-cycle non-specific means the drug is dose dependent and can be given at any time, not that recovery time is skipped.", ADJ]], 19, 44),

Q(T_CLS, IO_AE, "adverse effect",
  "Which toxicity is listed for the alkylating agents as a class?",
  [["Pulmonary fibrosis",
    "Correct. Pulmonary fibrosis is listed among the class toxicities of alkylating agents, beside cytotoxic, mutagenic, teratogenic, carcinogenic and myelosuppressive effects; busulfan is singled out for it as well. The lung is the organ named for this class."],
   ["Cardiomyopathy and heart failure",
    "Cardiomyopathy and heart failure are a listed toxicity of the anthracyclines (doxorubicin, daunorubicin), which is why they carry a lifetime maximum dose and need a baseline echocardiogram. The lung toxicity of the alkylating agents is pulmonary fibrosis.", ADJ],
   ["Cerebellar syndrome",
    "Cerebellar syndrome (dysarthria, nystagmus and ataxia, at large doses and with renal dysfunction) belongs to the pyrimidine analogs cytarabine and fluorouracil. The alkylating agents' listed lung toxicity is pulmonary fibrosis, a different organ entirely.", ADJ],
   ["Hand-foot syndrome",
    "Hand-foot syndrome is listed for fluorouracil and capecitabine, the pyrimidine analog and its oral prodrug form. It affects the skin of the palms and soles; the class toxicity of the alkylating agents in the lung is pulmonary fibrosis.", ADJ]], 44),

Q(T_CLS, IO_EDU, "education",
  "Which property of alkylating agents is the reason to counsel patients about pregnancy?",
  [["They are teratogenic",
    "Correct. Alkylating agents are listed as cytotoxic, mutagenic, teratogenic, carcinogenic and myelosuppressive. Teratogenic means harmful to a developing fetus, which is the property that pregnancy counseling addresses; their DNA cross-linking does not spare a fetus's dividing cells."],
   ["They are cardioprotective",
    "Cardioprotection describes dexrazoxane, which chelates iron to stop free radical formation by doxorubicin. Alkylating agents protect nothing; they are listed as teratogenic, mutagenic and carcinogenic, and teratogenicity is what makes pregnancy counseling necessary.", MECH],
   ["They are vesicants that blister skin",
    "The strong vesicants named are the anthracyclines and vinca alkaloids, which damage tissue if they leak from the vein. Mustard gas itself was a vesicant, but the drug property behind pregnancy counseling for alkylating agents is that they are teratogenic.", ADJ],
   ["They are ototoxic",
    "Ototoxicity is a platinum analog toxicity (cisplatin, carboplatin, oxaliplatin), together with nephrotoxicity and peripheral neuropathy. It is not what drives pregnancy counseling; the alkylating agents are listed as teratogenic, harmful to a developing fetus.", ADJ]], 44),

Q(T_CLS, IO_CLASS, "class",
  "Which observation in World War I led to the alkylating agents?",
  [["Marrow and lymph node loss after mustard gas",
    "Correct. Alkylating agents were developed after myelosuppression and lymph node shrinkage were seen in people exposed to mustard gas in World War I, and clinical trials proved their usefulness in the mid-1940s. They are the oldest and among the most useful classes of chemotherapy."],
   ["Hair loss after battlefield radiation",
    "Radiation therapy is a separate modality used for localized tumors that are not easily removed. The alkylating agents came from the mustard gas observation: exposed people developed myelosuppression and shrunken lymph nodes, which pointed to an effect on rapidly dividing cells.", ADJ],
   ["Bleeding in cattle fed spoiled clover",
    "Bleeding in cattle that ate spoiled sweet clover is the story of the anticoagulant dicoumarol and warfarin. The alkylating agents trace instead to mustard gas in World War I, where exposure caused myelosuppression and lymph node shrinkage.", ADJ],
   ["Tumor shrinkage after hormone removal",
    "Tumor shrinkage after removing a hormone is the logic of hormonal therapy for hormone-sensitive cancers such as prostate and breast cancer. The alkylating agents came from mustard gas: exposed soldiers had myelosuppression and shrunken lymph nodes.", MECH]], 44),

# ---- nitrogen mustards and mesna (slide 45) ------------------------------------------------------------------------
Q(T_MUS, IO_CLASS, "class",
  "Which drug is a nitrogen mustard?",
  [["Ifosfamide",
    "Correct. The nitrogen mustards named are cyclophosphamide and ifosfamide. Both form the toxic metabolite acrolein, which causes hemorrhagic cystitis and is bound by mesna; ifosfamide carries more central nervous system toxicity (encephalopathy) than cyclophosphamide."],
   ["Carmustine",
    "Carmustine is a nitrosourea, grouped with lomustine. Nitrosoureas are lipophilic, reach the brain and have a nadir that may be delayed 4 to 6 weeks. The nitrogen mustards are cyclophosphamide and ifosfamide, the drugs that form acrolein.", MECH],
   ["Busulfan",
    "Busulfan is listed among the other alkylators; it acts similarly to the nitrogen mustards but is its own drug, known for pulmonary fibrosis, seizures and hepatotoxicity. The named nitrogen mustards are cyclophosphamide and ifosfamide.", ADJ],
   ["Carboplatin",
    "Carboplatin is a platinum analog (with cisplatin and oxaliplatin), which binds and distorts DNA and causes nephrotoxicity, ototoxicity and neuropathy. The nitrogen mustards are cyclophosphamide and ifosfamide, which form acrolein instead.", MECH]], 45),

Q(T_MUS, IO_AE, "adverse effect",
  "Which toxic metabolite of cyclophosphamide and ifosfamide injures the bladder?",
  [["Acrolein",
    "Correct. Cyclophosphamide and ifosfamide form a toxic metabolite, acrolein, which causes hemorrhagic cystitis. Mesna is the antidote: it binds to and inactivates acrolein, and it is given with vigorous hydration."],
   ["Tetrahydrofolate",
    "Tetrahydrofolate is not a toxic metabolite at all; it is the reduced folate whose stores methotrexate depletes by blocking dihydrofolate reductase. The bladder toxin formed from cyclophosphamide and ifosfamide is acrolein, which mesna inactivates.", MECH],
   ["Folinic acid",
    "Folinic acid (leucovorin) is an antidote, not a toxin: a reduced folate that bypasses the dihydrofolate reductase block of methotrexate. The metabolite of cyclophosphamide and ifosfamide that causes hemorrhagic cystitis is acrolein.", MECH],
   ["Free radicals",
    "Free radicals are the anthracycline problem: doxorubicin generates them and the myocardium cannot detoxify them, leading to cardiomyopathy (dexrazoxane prevents their formation). The nitrogen mustards injure the bladder through acrolein.", ADJ]], 45),

Q(T_MUS, IO_AE, "adverse effect",
  "Which toxicity does acrolein cause?",
  [["Hemorrhagic cystitis",
    "Correct. Acrolein, the toxic metabolite of cyclophosphamide and ifosfamide, causes hemorrhagic cystitis, bleeding inflammation of the bladder. Mesna binds and inactivates acrolein and is given with vigorous hydration to protect the bladder."],
   ["Ototoxicity",
    "Ototoxicity is a platinum analog toxicity (cisplatin, carboplatin, oxaliplatin), together with nephrotoxicity and peripheral neuropathy. Acrolein acts in the bladder, where it causes hemorrhagic cystitis, which mesna and hydration protect against.", ADJ],
   ["Cardiomyopathy",
    "Cardiomyopathy comes from anthracycline free radicals that the heart cannot detoxify, and dexrazoxane protects against it. Acrolein is a nitrogen mustard metabolite that injures the bladder, causing hemorrhagic cystitis.", ADJ],
   ["Paralytic ileus",
    "Paralytic ileus and constipation belong to vincristine's dose-limiting neurotoxicity. Acrolein, made from cyclophosphamide and ifosfamide, is a bladder toxin that causes hemorrhagic cystitis, and mesna is its antidote.", ADJ]], 45),

Q(T_MUS, IO_MON, "drug choice",
  "Which drug is given with cyclophosphamide to prevent hemorrhagic cystitis?",
  [["Mesna",
    "Correct. Mesna is the antidote listed for the nitrogen mustards: it binds to and inactivates acrolein, the metabolite of cyclophosphamide and ifosfamide that causes hemorrhagic cystitis. It should be administered with vigorous hydration."],
   ["Leucovorin",
    "Leucovorin (folinic acid) is the methotrexate antidote: a reduced folate that bypasses the dihydrofolate reductase block in leucovorin rescue. It does nothing to acrolein; mesna is the drug that binds acrolein and protects the bladder.", ADJ],
   ["Dexrazoxane",
    "Dexrazoxane protects the heart from doxorubicin by chelating iron and preventing free radical formation. It does not touch the bladder; the drug paired with cyclophosphamide against hemorrhagic cystitis is mesna, which inactivates acrolein.", ADJ],
   ["Glucarpidase",
    "Glucarpidase directly metabolizes methotrexate and is kept for renal failure or very high methotrexate levels. Cyclophosphamide's bladder toxicity comes from acrolein, and the antidote that binds acrolein is mesna, given with vigorous hydration.", ADJ]], 45),

Q(T_MUS, IO_MOA, "mechanism",
  "How does mesna protect the bladder?",
  [["It binds and inactivates acrolein",
    "Correct. Mesna binds to and inactivates acrolein, the toxic metabolite of cyclophosphamide and ifosfamide that causes hemorrhagic cystitis. It is given together with vigorous hydration, which dilutes and clears what reaches the bladder."],
   ["It chelates iron to stop free radicals",
    "Chelating iron to prevent free radical generation is what dexrazoxane does to protect the heart from doxorubicin. Mesna works on a different toxin: it binds and inactivates acrolein, the bladder-damaging metabolite of the nitrogen mustards.", ADJ],
   ["It alkalinizes the urine to stop crystals",
    "Alkalinizing the urine is the job of sodium bicarbonate with methotrexate, preventing precipitation in the renal tubules and enhancing elimination. Mesna does not change urine pH; it binds and inactivates acrolein, the nitrogen mustard metabolite.", ADJ],
   ["It supplies a reduced folate",
    "Supplying a reduced folate that bypasses the dihydrofolate reductase block is leucovorin rescue after methotrexate. Mesna is the nitrogen mustard antidote: it binds and inactivates acrolein so it cannot cause hemorrhagic cystitis.", ADJ]], 45),

Q(T_MUS, IO_MON, "protocol",
  "Along with mesna, what else is part of preventing hemorrhagic cystitis from cyclophosphamide?",
  [["Vigorous hydration",
    "Correct. Mesna should be administered with vigorous hydration. Mesna binds and inactivates acrolein, the toxic metabolite of cyclophosphamide and ifosfamide, and the extra fluid keeps what reaches the bladder dilute and moving."],
   ["Fluid restriction",
    "Restricting fluid is the reverse of what is done: mesna is given with vigorous hydration. Concentrated urine would leave more acrolein in contact with the bladder lining, the cause of cyclophosphamide's hemorrhagic cystitis.", REV],
   ["Leucovorin rescue",
    "Leucovorin rescue belongs to methotrexate, supplying a reduced folate that bypasses the dihydrofolate reductase block. It has no role against acrolein; mesna plus vigorous hydration is the bladder protection for cyclophosphamide and ifosfamide.", ADJ],
   ["Pretreatment with corticosteroids",
    "Corticosteroid pretreatment belongs to the taxanes, given before paclitaxel and docetaxel to limit side effects such as hypersensitivity. Hemorrhagic cystitis is prevented by mesna, which inactivates acrolein, together with vigorous hydration.", ADJ]], 45),

Q(T_MUS, IO_AE, "adverse effect",
  "Which toxicity is seen more with ifosfamide than with cyclophosphamide?",
  [["Encephalopathy",
    "Correct. Both nitrogen mustards cause central nervous system toxicity, but encephalopathy is listed as more common with ifosfamide. Both also form acrolein (hemorrhagic cystitis, prevented by mesna) and cause renal toxicity, alopecia and myelosuppression."],
   ["Hemorrhagic cystitis",
    "Hemorrhagic cystitis is shared: both cyclophosphamide and ifosfamide form acrolein, and mesna with vigorous hydration protects both. The toxicity that is singled out as more common with ifosfamide is central nervous system toxicity, encephalopathy.", ADJ],
   ["Ototoxicity",
    "Ototoxicity is a platinum analog toxicity, beside nephrotoxicity and peripheral neuropathy. It is not listed for the nitrogen mustards; what distinguishes ifosfamide from cyclophosphamide is more central nervous system toxicity, encephalopathy.", ADJ],
   ["Cardiomyopathy",
    "Cardiomyopathy and heart failure are the anthracycline toxicity, from free radicals the heart cannot detoxify. Neither nitrogen mustard lists it; ifosfamide stands apart from cyclophosphamide by causing more encephalopathy.", ADJ]], 45),

Q(T_MUS, IO_EDU, "education",
  "Which instruction best targets the bladder toxicity of cyclophosphamide?",
  [["Drink plenty of fluids",
    "Correct. Cyclophosphamide forms the toxic metabolite acrolein, which causes hemorrhagic cystitis. The antidote mesna binds to and inactivates acrolein and should be given with vigorous hydration, so teaching the patient to keep fluids up targets exactly that bladder toxicity."],
   ["Report ringing in the ears or hearing loss",
    "Ringing or hearing loss points to ototoxicity, a platinum analog toxicity (cisplatin, carboplatin, oxaliplatin). Cyclophosphamide's organ-specific danger is the bladder: acrolein causes hemorrhagic cystitis, so keeping fluids up is the teaching point, since mesna is given with vigorous hydration.", ADJ],
   ["Expect red urine; it is a harmless dye",
    "Harmless red discoloration of urine and sweat belongs to the anthracyclines, which are red drugs. In a patient on cyclophosphamide, red urine may be blood from hemorrhagic cystitis caused by acrolein, so it should be reported, not dismissed.", COMP],
   ["Keep fluid intake low to limit swelling",
    "Low fluid intake is the opposite of the bladder protection used with cyclophosphamide: the antidote mesna, which binds to and inactivates acrolein, should be given with vigorous hydration to guard against hemorrhagic cystitis.", REV]], 45),

# ---- nitrosoureas (slide 46) --------------------------------------------------------------------------------------
Q(T_NIT, IO_CLASS, "class",
  "Which drug is a nitrosourea?",
  [["Lomustine",
    "Correct. The nitrosoureas named are carmustine and lomustine. They are lipophilic, which is why they are used for brain cancers, and their myelosuppression is possibly fatal, with a nadir that may be delayed 4 to 6 weeks and can last up to 2 weeks."],
   ["Cyclophosphamide",
    "Cyclophosphamide is a nitrogen mustard (with ifosfamide); it forms acrolein, causes hemorrhagic cystitis and is paired with mesna. The nitrosoureas are carmustine and lomustine, the lipophilic alkylators used for brain cancers.", MECH],
   ["Temozolomide",
    "Temozolomide is grouped with dacarbazine among the other alkylators: both are converted to an active metabolite that methylates guanine. The nitrosoureas are carmustine and lomustine, set apart by lipophilicity and a delayed nadir.", ADJ],
   ["Cisplatin",
    "Cisplatin is a platinum analog that binds and distorts DNA and causes nephrotoxicity, ototoxicity and neuropathy. The nitrosoureas are carmustine and lomustine, which are lipophilic and used for brain cancers.", MECH]], 46),

Q(T_NIT, IO_CLASS, "indication",
  "Why are carmustine and lomustine used for brain cancers?",
  [["They are lipophilic",
    "Correct. The nitrosoureas carmustine and lomustine are used to treat brain cancers due to their lipophilicity, which lets them cross into brain tissue. They are alkylating agents, so they also cause myelosuppression, with a nadir that may be delayed 4 to 6 weeks."],
   ["They are highly water soluble",
    "Water solubility would work against reaching the brain. The reason given for using carmustine and lomustine in brain cancers is the reverse: they are lipophilic, which carries them into brain tissue.", REV],
   ["They are cell-cycle specific",
    "Nitrosoureas are alkylating agents, a cell-cycle non-specific class (the cell-cycle figure even lists them as acting in G0). Their use in brain cancers rests on lipophilicity, not on phase specificity.", MECH],
   ["They inhibit topoisomerase I",
    "Topoisomerase I inhibition is the camptothecin mechanism (topotecan, irinotecan). Carmustine and lomustine are alkylating agents that bind DNA covalently; they are used in brain cancers because they are lipophilic.", MECH]], 46),

Q(T_NIT, IO_MON, "monitoring",
  "After carmustine or lomustine, when may the lowest blood counts (the nadir) be delayed to?",
  [["4-6 weeks",
    "Correct. The nitrosourea nadir may be delayed 4 to 6 weeks and can last up to 2 weeks, and their myelosuppression is possibly fatal. Blood counts therefore need watching long after the dose, which matters for count-dependent regimens and infection risk."],
   ["1-2 days",
    "One to two days is far too early for these drugs. The nitrosourea nadir may be delayed 4 to 6 weeks and can last up to 2 weeks, so counts that look fine soon after a dose do not mean the danger has passed.", REV],
   ["7-10 days",
    "A week or so is not the figure given for the nitrosoureas: their nadir may be delayed 4 to 6 weeks and can last up to 2 weeks. Monitoring has to continue well past the first weeks after carmustine or lomustine.", REV],
   ["4-6 months",
    "Four to six months is too late; months-later effects are the delayed anemia that follows any chemotherapy because red cells live about 120 days. The nitrosourea nadir may be delayed 4 to 6 weeks and lasts up to 2 weeks.", REV]], 46),

# ---- platinum analogs (slide 47) ----------------------------------------------------------------------------------
Q(T_PLT, IO_CLASS, "class",
  "Which drug is a platinum analog?",
  [["Oxaliplatin",
    "Correct. The platinum analogs are cisplatin, carboplatin and oxaliplatin. They bind to and distort DNA so the bases cannot line up, and they cause nephrotoxicity (managed with vigorous hydration), ototoxicity, peripheral neuropathy, hypersensitivity and severe nausea and vomiting."],
   ["Ifosfamide",
    "Ifosfamide is a nitrogen mustard with cyclophosphamide; it forms acrolein (hemorrhagic cystitis) and causes more encephalopathy. The platinum analogs are cisplatin, carboplatin and oxaliplatin.", MECH],
   ["Carmustine",
    "Carmustine is a nitrosourea with lomustine, lipophilic and used for brain cancers, with a delayed nadir. The platinum analogs are cisplatin, carboplatin and oxaliplatin, which bind and distort DNA.", MECH],
   ["Dacarbazine",
    "Dacarbazine is grouped with temozolomide: converted to an active metabolite that methylates guanine. The platinum analogs are cisplatin, carboplatin and oxaliplatin.", ADJ]], 47),

Q(T_PLT, IO_MOA, "mechanism",
  "How do the platinum analogs damage DNA?",
  [["They bind and distort the DNA",
    "Correct. Cisplatin, carboplatin and oxaliplatin bind to and distort the structure of DNA, preventing bases from lining up appropriately. Their listed toxicities include nephrotoxicity managed with vigorous hydration, ototoxicity, peripheral neuropathy and a hypersensitivity or anaphylaxis risk."],
   ["A metabolite of each methylates guanine",
    "Conversion to an active metabolite that methylates guanine is how dacarbazine and temozolomide work. The platinum analogs bind DNA directly and distort its structure so that the bases cannot line up appropriately.", ADJ],
   ["They block thymidylate synthase",
    "Blocking thymidylate synthase is the fluorouracil mechanism, a false pyrimidine that stops thymidine formation. The platinum analogs instead bind to DNA and distort it so the bases cannot line up appropriately.", MECH],
   ["They block microtubule formation",
    "Blocking microtubule formation by binding tubulin is the vinca alkaloid mechanism, which stops mitosis. Cisplatin, carboplatin and oxaliplatin act on DNA: they bind and distort it so the bases misalign.", MECH]], 47),

Q(T_PLT, IO_AE, "adverse effect",
  "Which set of toxicities belongs to cisplatin, carboplatin and oxaliplatin?",
  [["Nephrotoxicity, ototoxicity, peripheral neuropathy",
    "Correct. The platinum analogs cause nephrotoxicity (managed with vigorous hydration), ototoxicity, peripheral neuropathy, hypersensitivity or anaphylaxis risk, and severe nausea and vomiting. Kidney, ear and nerve is the pattern that sets them apart."],
   ["Hemorrhagic cystitis, encephalopathy, alopecia",
    "Hemorrhagic cystitis (from acrolein), encephalopathy and alopecia are the nitrogen mustard profile of cyclophosphamide and ifosfamide. The platinum analogs instead hit the kidney, the ear and the peripheral nerves.", ADJ],
   ["Pulmonary fibrosis, seizures, hepatotoxicity",
    "Pulmonary fibrosis, seizures and hepatotoxicity are listed for busulfan. The platinum analogs' signature toxicities are nephrotoxicity, ototoxicity and peripheral neuropathy, with hypersensitivity and severe nausea and vomiting.", ADJ],
   ["Cardiomyopathy, red urine, vesicant injury",
    "Cardiomyopathy, red discoloration of urine and strong vesicant injury describe the anthracyclines such as doxorubicin. The platinum analogs cause nephrotoxicity, ototoxicity and peripheral neuropathy instead.", ADJ]], 47),

Q(T_PLT, IO_AE, "adverse effect",
  "Which alkylating agent is listed as causing ototoxicity?",
  [["Cisplatin",
    "Correct. Ototoxicity is a platinum analog toxicity (cisplatin, carboplatin, oxaliplatin), alongside nephrotoxicity managed with vigorous hydration, peripheral neuropathy, hypersensitivity and severe nausea and vomiting."],
   ["Cyclophosphamide",
    "Cyclophosphamide's organ toxicity is the bladder: its metabolite acrolein causes hemorrhagic cystitis, prevented with mesna and hydration. Ototoxicity is listed for the platinum analogs, such as cisplatin.", ADJ],
   ["Busulfan",
    "Busulfan is known for pulmonary fibrosis, seizures and hepatotoxicity, not for hearing loss. The alkylating agents that cause ototoxicity are the platinum analogs, such as cisplatin.", ADJ],
   ["Lomustine",
    "Lomustine is a nitrosourea: lipophilic, used for brain cancers, with a delayed and possibly fatal myelosuppression. Ototoxicity belongs to the platinum analogs, such as cisplatin.", ADJ]], 47),

Q(T_PLT, IO_MON, "protocol",
  "How is the nephrotoxicity of the platinum analogs managed?",
  [["Vigorous hydration",
    "Correct. Nephrotoxicity from cisplatin, carboplatin and oxaliplatin is managed with vigorous hydration, and renal function is among the organ functions monitored during chemotherapy. Hydration is the intervention named for this kidney toxicity."],
   ["Mesna",
    "Mesna binds and inactivates acrolein to prevent the hemorrhagic cystitis of cyclophosphamide and ifosfamide; it has no listed role against platinum kidney injury. Platinum nephrotoxicity is managed with vigorous hydration.", ADJ],
   ["Sodium bicarbonate",
    "Sodium bicarbonate alkalinizes the urine to stop methotrexate precipitating in the renal tubules. Platinum kidney injury is not a crystal problem; it is managed with vigorous hydration.", ADJ],
   ["Glucarpidase",
    "Glucarpidase directly metabolizes methotrexate, for renal failure or very high methotrexate levels. It does not break down platinum drugs; their nephrotoxicity is managed with vigorous hydration.", ADJ]], 47, 79),

Q(T_PLT, IO_MON, "monitoring",
  "During a platinum analog infusion, which reaction should the team be ready for?",
  [["Hypersensitivity, including anaphylaxis",
    "Correct. Hypersensitivity and anaphylaxis risk are listed for cisplatin, carboplatin and oxaliplatin, so the infusion is watched for an allergic reaction. Their other toxicities are nephrotoxicity, ototoxicity, peripheral neuropathy and severe nausea and vomiting."],
   ["Capillary leak syndrome",
    "Capillary leak syndrome, often with hypotension that needs pressor therapy, is the signature toxicity of aldesleukin (interleukin-2). During a platinum infusion the listed acute danger is hypersensitivity, including anaphylaxis.", ADJ],
   ["Fatal effects if given intrathecally",
    "Being fatal if given intrathecally is the warning for the vinca alkaloids, the one route error that kills. Platinum analogs carry a listed risk of hypersensitivity and anaphylaxis during treatment.", ADJ],
   ["Red discoloration of urine",
    "Red discoloration of urine and sweat comes from the anthracyclines, which are red drugs; it is expected and harmless. The platinum analogs carry a risk of hypersensitivity and anaphylaxis, the reaction to prepare for.", ADJ]], 47),

# ---- dacarbazine, temozolomide, busulfan (slides 48-49) ----------------------------------------------------------
Q(T_OTH, IO_MOA, "mechanism",
  "How do dacarbazine and temozolomide work?",
  [["A metabolite methylates guanine",
    "Correct. Dacarbazine and temozolomide are metabolized to an active compound that methylates guanine, inhibiting DNA, RNA and protein synthesis. Their listed toxicities are vomiting, alopecia and myelosuppression."],
   ["They bind and distort DNA directly",
    "Binding and distorting DNA directly so the bases misalign is the platinum analog mechanism. Dacarbazine and temozolomide need metabolism first: their active metabolite methylates guanine.", ADJ],
   ["They form acrolein in the bladder",
    "Acrolein is the toxic metabolite of the nitrogen mustards cyclophosphamide and ifosfamide; it causes hemorrhagic cystitis rather than killing tumor cells. Dacarbazine and temozolomide are converted to a metabolite that methylates guanine.", ADJ],
   ["They inhibit dihydrofolate reductase",
    "Inhibiting dihydrofolate reductase is methotrexate's mechanism, which lowers tetrahydrofolate and thymidylate and purine synthesis. Dacarbazine and temozolomide are alkylators whose active metabolite methylates guanine.", MECH]], 48),

Q(T_OTH, IO_CLASS, "class",
  "Busulfan is described as acting similarly to which group?",
  [["The nitrogen mustards",
    "Correct. Busulfan acts similarly to the nitrogen mustards, binding DNA like the other alkylating agents. Its own listed toxicities are myelosuppression, gastrointestinal effects, pulmonary fibrosis, seizures and hepatotoxicity."],
   ["The platinum analogs",
    "The platinum analogs (cisplatin, carboplatin, oxaliplatin) bind and distort DNA and cause kidney, ear and nerve toxicity. Busulfan is said to act like the nitrogen mustards, and its toxicities are pulmonary fibrosis, seizures and hepatotoxicity.", ADJ],
   ["The taxanes",
    "The taxanes (paclitaxel, docetaxel) are microtubule drugs that form stable nonfunctional microtubules. Busulfan is an alkylating agent that acts similarly to the nitrogen mustards.", MECH],
   ["The anthracyclines",
    "The anthracyclines (doxorubicin, daunorubicin, mitoxantrone) inhibit topoisomerase II, intercalate into DNA and make free radicals. Busulfan is an alkylator that acts like the nitrogen mustards.", MECH]], 49),

Q(T_OTH, IO_AE, "adverse effect",
  "Which alkylating agent is listed as causing seizures along with pulmonary fibrosis?",
  [["Busulfan",
    "Correct. Busulfan's listed toxicities are myelosuppression, gastrointestinal effects, pulmonary fibrosis, seizures and hepatotoxicity. Pulmonary fibrosis is shared with the alkylating class, but seizures alongside it point to busulfan."],
   ["Carmustine",
    "Carmustine is a nitrosourea, lipophilic and used for brain cancers; its listed toxicity is possibly fatal myelosuppression with a nadir delayed 4 to 6 weeks. Seizures with pulmonary fibrosis are listed for busulfan.", ADJ],
   ["Temozolomide",
    "Temozolomide's listed toxicities are vomiting, alopecia and myelosuppression; its metabolite methylates guanine. The alkylator listed for both seizures and pulmonary fibrosis is busulfan.", ADJ],
   ["Cisplatin",
    "Cisplatin causes nephrotoxicity, ototoxicity, peripheral neuropathy and hypersensitivity. Seizures together with pulmonary fibrosis and hepatotoxicity are the profile listed for busulfan.", ADJ]], 49),
]

# Held after review (2026-11-27): still flagged by the audit after its repair, so held, not padded.
HELD_AFTER_REVIEW = [
 "Which toxicity is listed for the alkylating agents as a class?"
]
_n = len(QUESTIONS)
QUESTIONS = [x for x in QUESTIONS if x["q"] not in HELD_AFTER_REVIEW]
assert len(QUESTIONS) == _n - len(HELD_AFTER_REVIEW), "a held stem no longer matches"
