# -*- coding: utf-8 -*-
"""Pharmacology I Exam 3 -- Oncology Drugs (Lecture 13), topic: cancer and the principles of chemotherapy.

KEYS ARE WRITTEN SHORT ON PURPOSE -- detail lives in the explanation. The key is authored FIRST (c == 0);
pharm_e3_partition.py rotates it (numeric option sets are sorted ascending instead, WRITER.md rule 8).

SOURCE. Oncology Jax Pharmacology.pptx slides 3-25: cancer (3), etiology and carcinogenesis (4), the functional
capabilities picture (6), principles of therapy 1-7 (7, 9, 11, 13, 22, 23), Gompertzian growth (8-10, 12), dosage
regimen (14, 18), the cell cycle (15, 16), cell kinetic parameters (17), timing of chemotherapy (19), other types of
therapy (21), resistance (24), goals of therapy (25). Every slide was viewed rendered (Keynote PDF at 1920 px). The
deck has no speaker notes.

WRITER.md v1 + EXPLAIN_DEEP.md (2026-10-29): every distractor carries its misconception (mis); slides only; slides win
on conflict. Shared keying decisions: the build's L12_L13_KEYING notes.

LEFT OUT ON PURPOSE:
  * the known-carcinogen table (slide 5): Dr. Wood, 2:41, "I don't want you to memorize this list";
  * the protocol sheet (slide 20): every line is a dose, and he said not to memorize it (18:55);
  * the tumor-size arithmetic (slide 10: 10^6 cells = 1 mm, 10^9 = 1 gm, 10^12 = 1 kg) and phase durations in hours
    (slide 16) as keys: bare numbers;
  * "99.9% = 3 log units" (slide 9) as a key: a bare percentage (it appears inside an explanation only);
  * which cancer any drug treats (Dr. Wood, 31:32, will not quiz it);
  * curative against palliative intent (slide 25): the slide only asks "When is each appropriate?", no answer given;
  * the drug-target overview picture (slide 27): the drugs it adds (hydroxyurea, L-asparaginase, pemetrexed) are not
    taught elsewhere in the deck.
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

# ---- cancer biology (slides 3 and 4) ---------------------------------------------------------------
Q("Cancer biology", IO_MOA, "physiology",
  "Which change in gene expression removes a cancer cell's trigger for apoptosis?",
  [["Decreased p53 expression", "Correct. Cancer is a disease of altered growth, division and differentiation; one listed change is decreased expression of the p53 gene, which normally triggers apoptosis, alongside more growth factors, more cyclin-dependent kinases and less contact inhibition."],
   ["Increased p53 expression", "This reverses the listed change. The p53 gene triggers apoptosis, so a cancer cell escapes cell death when p53 expression is DECREASED; increased growth factors and cyclin-dependent kinases are the changes that go up.", REV],
   ["Decreased growth factors", "Growth factors move the other way in cancer: they are increased, driving proliferation. The change that removes the apoptosis trigger is decreased p53 expression, so a falling growth signal is the tell of a wrong direction.", REV],
   ["Increased contact inhibition", "Contact inhibition is decreased in cancer, so crowded cells keep dividing; it is not an apoptosis signal at all. The apoptosis trigger that is lost is the p53 gene, whose expression falls.", REV]], 3),

Q("Cancer biology", IO_MOA, "physiology",
  "In which stage of carcinogenesis do genetic alterations give a cell the selective growth advantage that produces a clonal population of cancer cells?",
  [["Initiation", "Correct. Initiation is the exposure of normal cells to carcinogens with genetic alterations that give a selective growth advantage and a clonal population of cancer cells. Promotion then supplies a favorable environment, and progression brings invasion and metastases."],
   ["Promotion", "Promotion comes after initiation: carcinogens or other factors such as diet, environmental exposures and drugs provide a favorable environment for cancerous cells to propagate. The genetic alteration and growth advantage belong to initiation.", STAGE],
   ["Progression", "Progression is the last stage, when cancerous cells proliferate and invade local tissues and metastasize. The first genetic alteration that creates the clonal population happens earlier, at initiation.", STAGE],
   ["Differentiation", "Differentiation is not a stage of carcinogenesis; cancer is described as a disease of altered differentiation. The three stages are initiation, promotion and progression, and the genetic hit with a growth advantage is initiation.", MECH]], 4),

Q("Cancer biology", IO_MOA, "physiology",
  "Which stage of carcinogenesis is driven by diet, environmental exposures and drugs creating a favorable environment for cancerous cells to propagate?",
  [["Promotion", "Correct. In promotion, carcinogens or other factors (diet, environmental exposures, drugs) provide a favorable environment for cancerous cells to propagate. It follows initiation, the genetic alteration, and precedes progression, the invasion and spread."],
   ["Initiation", "Initiation is the exposure of normal cells to carcinogens that causes the genetic alteration and growth advantage. A favorable environment from diet, exposures and drugs that lets those cells propagate is the next stage, promotion.", STAGE],
   ["Progression", "Progression is when the cells proliferate and invade local tissues and metastasize. The stage in which diet, exposures and drugs make the environment favorable for propagation comes before it: promotion.", STAGE],
   ["Remission", "Remission is a treatment outcome, not one of the three stages of carcinogenesis. The stages are initiation, promotion and progression, and the favorable-environment stage driven by diet, exposures and drugs is promotion.", MECH]], 4),

# ---- tumor growth and cell kill (slides 7-12) -----------------------------------------------------
Q("Tumor growth and cell kill", IO_MON, "protocol",
  "Why must chemotherapy aim to kill every tumor stem cell rather than most of them?",
  [["One clonogenic cell can regrow the tumor", "Correct. The first principle of therapy is that a single clonogenic tumor stem cell has the potential for unlimited replication, so every tumor stem cell must be killed. That is why multiple rounds of therapy are given after the tumor is removed."],
   ["Surviving cells become more sensitive", "Nothing makes surviving cells more sensitive; resistance mechanisms such as more DNA repair enzymes push the other way. The reason to kill every stem cell is that one clonogenic cell can replicate without limit.", REV],
   ["Leftover cells are killed by the immune system", "Relying on the immune system is not the stated principle; biologics that boost immunity are a separate approach. The principle is that a single clonogenic stem cell can replicate without limit, so all must be killed.", LAY],
   ["Leftover cells stay in the resting phase", "Resting (G0) cells are where most non-malignant cells sit, and resting does not make a tumor cell harmless. A single clonogenic stem cell keeps unlimited replicative potential, which is why every one must be killed.", ADJ]], 7),

Q("Tumor growth and cell kill", IO_MOA, "physiology",
  "In Gompertzian tumor growth, what happens to the growth fraction as the tumor gets larger?",
  [["It decreases", "Correct. In Gompertzian growth the growth fraction decreases as tumor size increases: growth is rapid at first and then flattens out as the tumor outgrows its nutrient supply. A small tumor therefore has the larger fraction of dividing, drug-susceptible cells."],
   ["It increases", "This reverses the curve. Growth is initially rapid and then flattens as the tumor outgrows its nutrient supply, so the growth fraction falls as the tumor enlarges, and a small tumor has the larger growth fraction.", REV],
   ["It stays constant", "What stays constant is the doubling time for a given tumor, not the growth fraction. The growth fraction decreases as size increases, because the tumor outgrows its nutrient supply and the curve flattens.", ADJ],
   ["It falls to zero once detected", "Detection does not stop growth; detected tumors keep growing toward the symptomatic and lethal sizes on the curve. The growth fraction declines gradually as the tumor enlarges and outgrows its nutrient supply.", STAGE]], 8),

Q("Tumor growth and cell kill", IO_MOA, "physiology",
  "Why does tumor growth flatten out as a tumor enlarges?",
  [["It outgrows its nutrient supply", "Correct. Gompertzian growth is initially rapid and then flattens out because the tumor outgrows its nutrient supply, so the growth fraction decreases as tumor size increases. Large tumors therefore have fewer actively dividing cells."],
   ["Its cells lose the p53 gene", "Loss of p53 expression removes the apoptosis trigger and helps a cancer grow; it does not slow growth. The flattening of the Gompertzian curve comes from the tumor outgrowing its nutrient supply.", REV],
   ["Chemotherapy has killed the dividing cells", "The flattening happens without treatment; it is the natural Gompertzian shape. Chemotherapy kills a constant fraction per dose, but the plateau itself comes from the tumor outgrowing its nutrient supply.", ADJ],
   ["Its doubling time becomes shorter", "A shorter doubling time means faster, more aggressive growth, the opposite of a plateau. The curve flattens because the tumor outgrows its nutrient supply, lowering its growth fraction.", REV]], 8),

Q("Tumor growth and cell kill", IO_MON, "protocol",
  "Chemotherapy follows first-order cell kill. What does a single dose kill?",
  [["A constant fraction of cells", "Correct. First-order cell kill means each dose kills a constant fraction of cells, not a fixed number (for example 99.9 percent, or 3 log units). Because a fraction always survives, repeated rounds are needed to reach every cell."],
   ["A constant number of cells", "A fixed number per dose would be zero-order kill. Chemotherapy kills a constant FRACTION, so the same dose that removes most of a large tumor removes the same proportion of a small one, leaving survivors each time.", MECH],
   ["Every cell in the dividing phase", "Even cycle-specific drugs do not clear every dividing cell in one dose. Kill is first order: each dose removes a constant fraction of the cells, which is why therapy is repeated in cycles.", LAY],
   ["The cells at the tumor's edge", "Nothing restricts kill to the tumor's edge; chemotherapy is systemic. Each dose kills a constant fraction of all the cells present, so a fraction always survives to be targeted by the next round.", ADJ]], 9),

# ---- treatment modalities (slides 11 and 13) -----------------------------------------------------
Q("Treatment modalities", IO_MON, "drug choice",
  "Which treatment suits a tumor that is well localized and well differentiated?",
  [["Surgery", "Correct. Removal of the tumor is the first step, and surgery suits well-localized, well-differentiated tumors. Radiation is for localized tumors that are not easily removed, and chemotherapy adds systemic effect against metastatic cells."],
   ["Radiation therapy", "Radiation therapy is for localized tumors that are NOT easily removed. A tumor that is well localized and well differentiated can be removed, so surgery is the stated first step.", ADJ],
   ["Chemotherapy alone", "Chemotherapy is systemic and improves the chances against metastatic cells, but it targets all rapidly dividing cells. For a well-localized, well-differentiated tumor the first step is removal by surgery.", STAGE],
   ["Hormonal therapy alone", "Hormonal therapy is for hormone-sensitive cancers and is not the first step for a well-localized tumor. The principle is that removal comes first, and surgery suits well-localized, well-differentiated tumors.", MECH]], 11),

Q("Treatment modalities", IO_MON, "drug choice",
  "Which treatment suits a localized tumor that cannot easily be removed?",
  [["Radiation therapy", "Correct. Radiation therapy is used for localized tumors that are not easily removed. Surgery is for well-localized, well-differentiated tumors that can be cut out, and chemotherapy gives systemic effect against metastatic cells."],
   ["Surgery", "Surgery is the choice when the tumor is well localized and well differentiated and can be removed. A localized tumor that is not easily removed is the setting for radiation therapy instead.", RULED],
   ["Chemotherapy", "Chemotherapy is the systemic option, chosen for its reach against metastatic cells, and it hits all rapidly dividing cells. For a localized tumor that cannot easily be removed, radiation therapy is the stated choice.", ADJ],
   ["Colony stimulating factors", "Colony stimulating factors are supportive care that corrects myelosuppression; they do not treat the tumor. A localized tumor that is not easily removed is treated with radiation therapy.", MECH]], 11),

Q("Treatment modalities", IO_MON, "drug choice",
  "What does chemotherapy add that surgery and radiation do not?",
  [["Reach to metastatic cells", "Correct. Chemotherapy has systemic effects that increase the chances against metastatic cells, whereas surgery and radiation act locally. The cost is that it targets all rapidly dividing cells, not only cancerous ones."],
   ["Selectivity for cancer cells", "Chemotherapy is not selective: it targets all rapidly dividing cells, which is the source of its marrow, gut and hair toxicity. What it adds over surgery and radiation is systemic reach against metastatic cells.", REV],
   ["Freedom from myelosuppression", "Myelosuppression is a significant toxicity of chemotherapy, not something it avoids. Its advantage over local treatment is systemic reach against metastatic cells.", REV],
   ["Removal of the primary tumor", "Removal of the tumor is the first step and is done by surgery (or radiation when the tumor cannot be removed). Chemotherapy follows to reach metastatic cells systemically.", STAGE]], 11),

# ---- cell cycle and kinetics (slides 15-17) -----------------------------------------------------
Q("Cell cycle", IO_MOA, "physiology",
  "In which phase of the cell cycle are most non-malignant cells found?",
  [["G0", "Correct. Most non-malignant cells are in G0, the resting phase with no division. That matters because anticancer agents act on cycling cells and are not selective for tumor cells, which do not necessarily proliferate faster than normal cells."],
   ["S phase", "S phase is DNA synthesis, one of the two phases cell-cycle-specific drugs target most. Most non-malignant cells are not synthesizing DNA; they sit in G0, the resting phase.", ADJ],
   ["Mitosis", "Mitosis is cell division, the phase microtubule-targeting drugs act on, and it lasts only 30 to 60 minutes. Most non-malignant cells are not dividing; they are in G0, the resting phase.", ADJ],
   ["G2", "G2 is the pre-mitotic phase, 2 to 10 hours of protein and RNA synthesis that leads straight into mitosis, so a cell in G2 is preparing to divide. Most non-malignant cells are not dividing at all; they rest in G0, the resting phase with no division.", ADJ]], 16),

Q("Cell cycle", IO_MOA, "physiology",
  "What happens to a cell during the S phase of the cell cycle?",
  [["DNA synthesis", "Correct. S phase is DNA synthesis, when the cell copies its DNA before dividing. It is one of the two phases (with mitosis) that cell-cycle-specific chemotherapy targets, which is why antimetabolites act there."],
   ["Cell division", "Cell division is mitosis, the 30 to 60 minute phase that follows G2, so it describes the end of the cycle rather than S phase. S phase comes earlier and is the synthesis of DNA, the 10 to 20 hour copying step between G1 and G2.", ADJ],
   ["Enzyme synthesis before DNA synthesis", "Enzyme synthesis before DNA synthesis is G1, the post-mitotic phase of 18 to 30 hours that comes before S phase, so it is one step too early. S phase itself is the synthesis of DNA, when the cell copies its genome.", STAGE],
   ["Protein and RNA synthesis before mitosis", "Protein and RNA synthesis just before mitosis is G2, the pre-mitotic phase that follows S phase, so it is one step too late. S phase, earlier in the cycle, is the synthesis of DNA, the 10 to 20 hour copying step.", STAGE]], 16),

Q("Cell cycle", IO_AE, "adverse effect",
  "Why does chemotherapy injure healthy tissue as well as the tumor?",
  [["The agents are not selective for tumor cells", "Correct. Anticancer agents are not selective for tumor cells, and tumor cells do not necessarily proliferate faster than normal cells. Healthy cells that divide rapidly (bone marrow, gut, hair, reproductive cells) are therefore hit as well."],
   ["Tumor cells divide more slowly than normal cells", "The stated fact is that tumor cells don't necessarily proliferate faster than normal cells, not that they are slower. Healthy tissue is injured because the agents are not selective for tumor cells.", REV],
   ["Healthy cells are mostly in S phase", "Most non-malignant cells are in G0, the resting phase, not S phase. The injury to healthy tissue comes from the agents' lack of selectivity, hitting whichever normal cells are dividing rapidly.", ADJ],
   ["The drugs are given in cycles", "Cycles are the solution, not the cause: a defined repeating schedule allows recovery from toxicity. The toxicity itself comes from agents that are not selective for tumor cells.", REV]], 16),

Q("Cell cycle", IO_MON, "monitoring",
  "Which cell kinetic finding implies an aggressive tumor?",
  [["A short doubling time", "Correct. Doubling time is the time needed for a tumor to double in volume, and a short doubling time indicates an aggressive tumor. A high S fraction, the percentage of cells in S phase, also implies aggressiveness."],
   ["A long doubling time", "This reverses the parameter: a long doubling time means slow growth. A SHORT doubling time, the tumor doubling its volume quickly, indicates an aggressive tumor.", REV],
   ["A low S fraction", "The S fraction is the percentage of cells in S phase, and a HIGH value implies aggressiveness. A low S fraction points the other way; a short doubling time marks an aggressive tumor.", REV],
   ["Most cells resting in G0", "Cells resting in G0 are not dividing, which is the picture of normal tissue, not of an aggressive tumor. Aggressiveness shows as a short doubling time or a high S fraction.", ADJ]], 17),

# ---- dosage regimen and timing (slides 13, 14, 18, 19) --------------------------------------
Q("Dosage regimen", IO_MON, "protocol",
  "Why is chemotherapy given as a high dose on an intermittent schedule?",
  [["To allow recovery of blood cells", "Correct. A high dose on an intermittent schedule allows the blood cells to recover between doses, because myelosuppression is a significant toxicity. Timing also considers where the drug acts in the cell cycle and where the tumor is on its growth curve."],
   ["To let the tumor regrow to a susceptible size", "Allowing the tumor to regrow is not the stated reason; the goal is to kill every tumor stem cell. The gaps in an intermittent schedule exist so the blood cells can recover from myelosuppression.", LAY],
   ["To prevent the drug from reaching steady state", "Steady state is not the stated concern. Doses are spaced so that blood cells can recover from myelosuppression, while the dose itself is kept high to maximize cell kill.", MECH],
   ["To keep the drug selective for tumor cells", "Scheduling cannot make a drug selective: cytotoxic drugs kill rapidly dividing cells, normal as well as neoplastic, whatever the schedule. The intermittent gaps exist to let blood cells recover.", REV]], 14),

Q("Dosage regimen", IO_MON, "protocol",
  "What are the two stated reasons to combine chemotherapy drugs?",
  [["To minimize resistance and toxic effects", "Correct. Combination therapy minimizes resistance and minimizes toxic effects, since several drugs with different mechanisms and toxicities can each be used at tolerable levels. Adjuvant drugs are then added to treat or minimize toxicity."],
   ["To shorten each cycle and skip recovery", "Combination does not remove the need for recovery; cycles still allow recovery from toxicity. Drugs are combined to minimize resistance and to minimize toxic effects.", ADJ],
   ["To raise the dose of each drug", "Combining drugs is not a way to raise each drug's dose; it is meant to minimize toxic effects, not add to them. The two stated reasons are less resistance and less toxicity.", REV],
   ["To make the drugs selective for tumor cells", "No combination makes anticancer agents selective; they still hit all rapidly dividing cells. Drugs are combined to minimize resistance and to minimize toxic effects.", LAY]], 18),

Q("Dosage regimen", IO_MON, "drug choice",
  "What is the purpose of adjuvant therapy such as antiemetic drugs and drugs that stimulate bone marrow growth?",
  [["To treat or minimize toxic effects", "Correct. Adjuvant therapy treats or minimizes the toxic effects of chemotherapy: antiemetic drugs for nausea and vomiting, and drugs that stimulate bone marrow growth for myelosuppression. It treats the patient, not the tumor."],
   ["To kill tumor stem cells", "Killing every tumor stem cell is the job of the chemotherapy itself. Antiemetics and marrow stimulants are adjuvant therapy, given to treat or minimize the toxic effects of that chemotherapy.", MECH],
   ["To prevent resistance to chemotherapy", "Preventing resistance is the role of combination chemotherapy. Antiemetics and bone marrow stimulants are adjuvant therapy aimed at the toxic effects, not at resistance.", ADJ],
   ["To shrink the tumor before surgery", "Shrinking a tumor is a cancer treatment goal, not what antiemetics or marrow stimulants do. These adjuvant drugs treat or minimize the toxic effects of chemotherapy.", MECH]], 18),

Q("Timing of chemotherapy", IO_MON, "protocol",
  "How are cell-cycle-specific drugs given?",
  [["As continuous or close doses", "Correct. Cell-cycle-specific drugs only target cells while they are in a particular phase, so they are given as continuous infusions or as multiple doses in a close timeframe to catch cells as they enter that phase."],
   ["As a single large dose at any time", "A single dose given at any time fits non-cell-cycle-specific drugs, which are dose dependent rather than schedule dependent. Cell-cycle-specific drugs need continuous infusions or closely spaced doses.", MECH],
   ["While the patient is neutropenic", "Neutropenia is a toxicity to recover from, not a timing target. Cell-cycle-specific drugs are given as continuous infusions or multiple close doses so they reach cells as they pass through their phase.", LAY],
   ["Once a month, timed to the nadir", "A monthly dose tied to the blood count low point is not the stated rule. Because they act only in one phase, cell-cycle-specific drugs are given as continuous infusions or closely spaced doses.", ADJ]], 19),

Q("Timing of chemotherapy", IO_MON, "protocol",
  "What determines the effect of a non-cell-cycle-specific chemotherapy drug?",
  [["The dose, not the schedule", "Correct. Non-cell-cycle-specific drugs are not schedule dependent; they are dose dependent and can be given at any time. Cell-cycle-specific drugs, by contrast, depend on timing and are given as continuous infusions or close doses."],
   ["The schedule, not the dose", "Schedule dependence belongs to cell-cycle-specific drugs, which only act on cells in a given phase. Non-cell-cycle-specific drugs are dose dependent and can be given any time.", REV],
   ["Whether the cells are in mitosis", "Acting only on cells in one phase, such as mitosis, is what makes a drug cell-cycle specific. Non-cell-cycle-specific drugs act whenever given, so their effect depends on the dose.", MECH],
   ["Whether the cells are in S phase", "Dependence on S phase describes cell-cycle-specific drugs such as the antimetabolites. A non-cell-cycle-specific drug works at any time, and its effect depends on the dose.", MECH]], 19),

Q("Timing of chemotherapy", IO_MON, "protocol",
  "How is the repeating schedule of a chemotherapy cycle decided?",
  [["By clinical trials", "Correct. Chemotherapy is given in cycles, a defined repeating schedule that allows recovery from toxicity, and the schedules are determined by clinical trials. Many regimens are also count dependent, so blood counts are checked before each round."],
   ["By the patient's preference", "Patient preference does not set the cycle length. Chemotherapy is given in cycles, a defined, repeating schedule built to allow recovery from toxicity, and those schedules are determined by clinical trials rather than chosen case by case.", LAY],
   ["By the tumor's doubling time alone", "Doubling time is a cell kinetic parameter that indicates how aggressive a tumor is, but it does not by itself set the cycle. Cycles are defined, repeating schedules that allow recovery from toxicity, and they are determined by clinical trials.", ADJ],
   ["By the drug's half-life alone", "A drug's half-life alone does not set a chemotherapy cycle. The cycle is a defined, repeating schedule whose purpose is recovery from toxicity, and its length is determined by clinical trials, not by one pharmacokinetic number.", ADJ]], 19),

# ---- other therapies (slide 21) -----------------------------------------------------------------
Q("Other types of therapy", IO_CLASS, "class",
  "Which type of therapy uses small molecules aimed at specific receptors?",
  [["Targeted therapy", "Correct. Targeted therapy uses small molecules that target specific receptors (the tyrosine kinase inhibitors are the example). Biologics, by contrast, are growth factors, vaccines, monoclonal antibodies and cytokines that boost the host immune system."],
   ["Biologic therapy", "Biologics are growth factors, vaccines, monoclonal antibodies and cytokines that boost the host immune system against cancerous cells. Small molecules aimed at specific receptors are targeted therapy.", MECH],
   ["Alkylating therapy", "Alkylating agents are traditional chemotherapy that covalently bind DNA in any phase of the cycle; they are not aimed at specific receptors. Small receptor-specific molecules are targeted therapy.", MECH],
   ["Antimetabolite therapy", "Antimetabolites are traditional chemotherapy that mimic nucleotides and disrupt DNA and RNA production in all rapidly dividing cells. Small molecules aimed at specific receptors are targeted therapy.", MECH]], 21),

Q("Other types of therapy", IO_CLASS, "class",
  "What is the stated aim of biologics such as vaccines, monoclonal antibodies and cytokines?",
  [["To boost the host immune system", "Correct. Biologics (growth factors, vaccines, monoclonal antibodies, cytokines) boost the host immune system to fight cancerous cells. Targeted therapy, by contrast, uses small molecules against specific receptors."],
   ["To cross-link DNA strands", "Cross-linking DNA is how alkylating agents work, traditional chemotherapy acting on any phase. Biologics such as vaccines, antibodies and cytokines boost the host immune system.", MECH],
   ["To stabilize microtubules", "Stabilizing microtubules is the taxane mechanism, traditional chemotherapy acting in mitosis. Biologics instead boost the host immune system to fight cancerous cells.", MECH],
   ["To block hormone production", "Blocking sex hormone production is the aim of hormonal therapy for hormone-sensitive cancers. Biologics such as vaccines, antibodies and cytokines boost the host immune system.", MECH]], 21),

# ---- toxicity, education and resistance (slides 22-24) ------------------------------------------
Q("Toxicity and education", IO_EDU, "education",
  "What does the principle that early detection is key to successful therapy call for?",
  [["Patient education", "Correct. The sixth principle is that early detection and treatment are key to successful therapy, and the stated means is patient education. A tumor caught small has a higher growth fraction and fewer cells to kill."],
   ["Higher chemotherapy doses", "Higher doses would add toxicity and do nothing to find a tumor sooner, so they are not the route this principle names. The sixth principle says early detection and treatment are key to successful therapy, and the means it lists is patient education.", ADJ],
   ["Routine colony stimulating factors", "Colony stimulating factors correct myelosuppression after chemotherapy; they do nothing for detection. The principle of early detection is served by patient education.", MECH],
   ["Combination chemotherapy", "Combination therapy is a dosage-regimen choice that minimizes resistance and toxicity once treatment has started; it does not detect cancer. The sixth principle, early detection and treatment as the key to success, is served by patient education.", STAGE]], 22),

Q("Toxicity and education", IO_AE, "adverse effect",
  "Why are infections a major risk during chemotherapy?",
  [["Bone marrow is myelo- and immunosuppressed", "Correct. Chemotherapy kills rapidly dividing cells, and the bone marrow is among the fastest growing, so it is suppressed (myelosuppression and immune suppression), raising the risk of infection. Gut, hair and reproductive cells are hit too."],
   ["Hair loss exposes the scalp", "Alopecia is the effect on hair cells and is distressing, but it is not why infections rise. Infection risk comes from bone marrow myelosuppression and immune suppression.", ADJ],
   ["Tumor cells release toxins", "Released tumor toxins are not the stated cause. Chemotherapy suppresses the rapidly dividing bone marrow, and the resulting myelo- and immune suppression increases the risk for infection.", LAY],
   ["The drugs are selective for white cells", "The drugs are not selective for any one cell type; they hit all rapidly dividing cells. The infection risk comes from suppression of the bone marrow and the immune system.", MECH]], 23),

Q("Toxicity and education", IO_AE, "adverse effect",
  "Which effect of chemotherapy on the gastrointestinal tract comes from killing its rapidly dividing cells?",
  [["Oral and intestinal ulceration", "Correct. The gastrointestinal tract has some of the highest growth rates, so chemotherapy causes oral and intestinal ulceration, called stomatitis in the mouth. It can be painful enough to stop the patient eating and drinking."],
   ["Hemorrhagic cystitis", "Hemorrhagic cystitis is a bladder toxicity from acrolein, the metabolite of cyclophosphamide and ifosfamide. The gut effect of killing rapidly dividing cells is oral and intestinal ulceration.", MECH],
   ["Pulmonary fibrosis", "Pulmonary fibrosis is a lung toxicity of the alkylating agents and busulfan, not a gut effect. The gastrointestinal tract responds to loss of its rapidly dividing cells with ulceration (stomatitis).", ADJ],
   ["Red discoloration of the stool", "Red discoloration of urine and sweat belongs to the anthracyclines, a color effect of the drug itself. The gastrointestinal effect of killing dividing cells is oral and intestinal ulceration.", ADJ]], 23),

Q("Toxicity and education", IO_EDU, "education",
  "A patient starting chemotherapy asks which effects on reproduction to expect. What should be taught?",
  [["Effects on sperm and menstrual irregularity", "Correct. Reproductive cells are among the cells with the highest growth rates, so chemotherapy can affect sperm and cause menstrual irregularities. Bone marrow, the gastrointestinal tract and hair are the other rapidly dividing targets."],
   ["No effect, since germ cells rest in G0", "Reproductive cells are listed among those with the highest growth rates, not as resting cells. Patients should expect effects on sperm and menstrual irregularities.", REV],
   ["Effects after hormonal therapy alone", "Reproductive effects are listed for chemotherapy as a whole because it kills rapidly dividing cells, not only after hormonal drugs. Teach the possibility of effects on sperm and menstrual irregularities.", ADJ],
   ["Effects limited to patients with alopecia", "Alopecia is a separate hair effect; it does not predict reproductive toxicity. Any patient on chemotherapy may have effects on sperm or menstrual irregularities.", LAY]], 23),

Q("Toxicity and education", IO_AE, "adverse effect",
  "Which chemotherapy effect on hair should a patient be warned about?",
  [["Alopecia", "Correct. Hair cells grow rapidly, so chemotherapy causes alopecia. It is very distressing for patients, and there is no good pharmacotherapy to prevent it, so warning the patient ahead of time matters."],
   ["Hirsutism", "Hirsutism (excess hair) is not a listed chemotherapy effect on hair. Hair cells are among the cells with the highest growth rates, so chemotherapy kills them and causes alopecia, which has no good pharmacotherapy.", REV],
   ["Hair turning red", "The red discoloration listed with chemotherapy is of the urine and sweat, an anthracycline effect, not of the hair. What happens to the rapidly dividing hair cells is that they are killed, so the effect to warn about is alopecia.", ADJ],
   ["Faster hair growth", "Chemotherapy kills rapidly dividing cells, and hair cells are among those with the highest growth rates, so the hair is lost rather than grown faster. The effect to warn about is alopecia, which has no good pharmacotherapy.", REV]], 23, 84),

Q("Resistance", IO_MOA, "mechanism",
  "How can a tumor become resistant to a drug that must be activated in the body?",
  [["Decreased metabolism of the prodrug", "Correct. Decreased metabolism of a prodrug means less of the active drug is made, one of the listed resistance mechanisms. Others are decreased uptake, increased metabolism of the active drug, more DNA repair enzymes and mutation of the target enzyme."],
   ["Increased uptake of the drug", "Increased uptake would raise the drug inside the cell; the listed resistance mechanism is DECREASED uptake. For a prodrug, resistance comes from decreased metabolism to its active form.", REV],
   ["Increased metabolism of the prodrug", "More activation of a prodrug would make more active drug, not less. Resistance is decreased metabolism of the prodrug; increased metabolism is a mechanism only for drugs already active.", REV],
   ["Fewer free radical scavengers", "Resistance comes from INCREASED free radical scavengers, which blunt drugs that work through free radicals. For a drug that must be activated, the mechanism is decreased metabolism of the prodrug.", REV]], 24),

Q("Resistance", IO_MOA, "mechanism",
  "Which change in a tumor cell is a listed mechanism of resistance to chemotherapy?",
  [["Increased DNA repair enzymes", "Correct. Increased DNA repair enzymes let a tumor fix the damage chemotherapy causes, a listed resistance mechanism. Others include decreased uptake, increased gene transcription of target enzymes, increased free radical scavengers and target enzyme mutation."],
   ["Decreased DNA repair enzymes", "Fewer repair enzymes would leave more of the drug's DNA damage unrepaired and make the tumor more sensitive, the opposite of resistance. The listed resistance change is INCREASED DNA repair enzymes, which let the tumor fix the damage.", REV],
   ["Decreased gene transcription of target enzymes", "Resistance comes from INCREASED transcription of the target enzymes, which gives the drug more target to overcome. Decreased transcription would make the tumor easier to treat.", REV],
   ["Increased uptake of the drug", "Increased uptake would raise intracellular drug levels; the listed resistance mechanism is decreased uptake. More DNA repair enzymes is a listed way tumors resist.", REV]], 24),
]

# Held after review (2026-11-27): still flagged by the audit after its repair, so held, not padded.
# The cell-cycle G0 item is held only to keep mechanism+physiology at or below breadth once the item above left.
HELD_AFTER_REVIEW = [
 "In which phase of the cell cycle are most non-malignant cells found?",
 "Why is chemotherapy given as a high dose on an intermittent schedule?"
]
_n = len(QUESTIONS)
QUESTIONS = [x for x in QUESTIONS if x["q"] not in HELD_AFTER_REVIEW]
assert len(QUESTIONS) == _n - len(HELD_AFTER_REVIEW), "a held stem no longer matches"
