# -*- coding: utf-8 -*-
"""Pharmacology I Exam 3 -- Hematologic Medications (Lecture 12), topic: ADP receptor blockers and glycoprotein IIb/IIIa
blockers.

KEYS ARE WRITTEN SHORT ON PURPOSE -- detail lives in the explanation. The key is authored FIRST (c == 0);
pharm_e3_partition.py rotates it.

SOURCE. "Hematologic Medications.pptx" slides 21-28 (Adam Wood, Pharm.D., DABAT; no speaker notes): the ADP receptors
and what blocking them does (21), the three ADP receptor blockers, their timing, synergy with aspirin and indications
(22), clopidogrel (23), prasugrel (24), ticagrelor (25), abciximab (26), eptifibatide (27), tirofiban (28). The
chemical structures on 23, 27 and 28 were viewed (no content). Slide 13's receptor figure (ticlopidine/clopidogrel on
the ADP receptor, glycoprotein IIb/IIIa antagonists on fibrinogen) supports the receptor items.
Shared keying decisions: scratchpad L12_L13_KEYING.md. WRITER.md v1 + EXPLAIN_DEEP.md.

LEFT OUT ON PURPOSE:
  * which drug is a PRODRUG (clopidogrel, prasugrel; ticagrelor "not a prodrug, but has active metabolite"): Dr. Wood,
    26:25, "I wouldn't spend a lot of time on the tests asking like which one of these is a prodrug. Like I don't
    really care". No key and no distractor turns on it;
  * every adverse-effect percentage (hemorrhage, neutropenia, thrombotic thrombocytopenic purpura, hypertension 8%,
    uric acid 22%, dyspnea 12-14%, bleeding 10%, antibodies 3-5%) as a key; the effects themselves are asked;
  * abciximab's half-life (30 minutes) and eptifibatide's "up to 96 hours" as keys;
  * abciximab "humanized" against "chimeric": slide 26 says humanized, while the Lecture 13 deck says -ximab names a
    chimeric antibody; the decks conflict, so nothing turns on it;
  * "binds sulfur on P2Y12" as a key (chemistry trivia);
  * the loading-dose AMOUNTS (none are on the slides; only the loading-dose principle is asked).
"""

D = "Hematologic Medications.pptx"
IO_CLASS = "Identify hematologic drug classes and commonly used hematologic drugs"
IO_MOA = "Describe the molecular mechanism of action of hematologic drugs"
IO_IND = "Identify indications for commonly used hematologic drugs"
IO_ADME = "Describe absorption, distribution, metabolism, and excretion of hematologic drugs"
IO_TOX = "Summarize side effects and toxic manifestations of hematologic drugs"
IO_AE = "Describe adverse effects of hematologic drugs"
IO_CONTRA = "Identify contraindications for hematologic drugs"
IO_INTER = "Discuss potential drug-drug, drug-food, and drug-herb interactions with hematologic drugs"
IO_PROT = "List commonly used protocols and patient monitoring for hematologic drugs"
IO_EDU = "Outline appropriate patient education for hematologic drugs"

MECH, ADJ, REV, LAY, STAGE, RULED, COMP = ("confused mechanism or drug class", "adjacent fact", "reversed direction or value",
                                           "common lay belief", "wrong stage or severity", "ruled out by a stated finding",
                                           "competing diagnosis")


def Q(topic, io, slot, q, opts, slide):
    cite = "%s, Slide %d" % (D, slide) if isinstance(slide, int) else "%s, Slides %s" % (D, ", ".join(str(s) for s in slide))
    return {"topic": topic, "io": io, "slot": slot, "q": q, "opts": opts, "c": 0, "cite": cite}


QUESTIONS = [

# ---- ADP receptor blockers: mechanism (slides 21-22) ---------------------------------------------
Q("How the ADP blockers work", IO_MOA, "mechanism",
  "Clopidogrel, prasugrel and ticagrelor all act on which platelet receptor?",
  [["The P2Y12 receptor", "Correct. Clopidogrel, prasugrel and ticagrelor are ADP (adenosine diphosphate) receptor blockers that bind the P2Y12 receptor. Because both ADP receptor types are needed for complete platelet activation, blocking just one limits activation."],
   ["Glycoprotein IIb/IIIa", "Glycoprotein IIb/IIIa is the fibrinogen receptor blocked by the intravenous drugs abciximab, eptifibatide and tirofiban. The oral ADP (adenosine diphosphate) receptor blockers act on the P2Y12 receptor.", MECH],
   ["Platelet cyclooxygenase-1", "Platelet cyclooxygenase-1 is the enzyme aspirin irreversibly acetylates to stop thromboxane A2. Clopidogrel, prasugrel and ticagrelor act on a receptor instead, the P2Y12 ADP (adenosine diphosphate) receptor.", MECH],
   ["The PAR1 and PAR4 receptors", "PAR1 and PAR4 are the receptors through which thrombin stimulates platelet activation; these drugs do not block them. Clopidogrel, prasugrel and ticagrelor block the P2Y12 ADP (adenosine diphosphate) receptor.", ADJ]], [23, 21]),

Q("How the ADP blockers work", IO_MOA, "mechanism",
  "Why does blocking only the P2Y12 ADP (adenosine diphosphate) receptor still limit platelet activation?",
  [["Both receptors are needed", "Correct. ADP (adenosine diphosphate) acts through P2Y1, which induces shape change and aggregation, and P2Y12; activation of both receptor types is needed for complete platelet activation, so blocking just one limits activation."],
   ["ADP binds no other receptor", "ADP (adenosine diphosphate) binds two platelet receptors, P2Y1 and P2Y12. Blocking P2Y12 works because both are needed for complete activation, not because it is the sole ADP receptor.", ADJ],
   ["It also stops thromboxane A2", "Thromboxane A2 production is blocked by aspirin through cyclooxygenase-1, not through P2Y12. Blocking P2Y12 limits activation because both ADP (adenosine diphosphate) receptor types are needed for complete activation.", MECH],
   ["It dissolves the fibrin clot", "Dissolving fibrin is fibrinolysis by plasmin, not an effect of ADP (adenosine diphosphate) receptor blockade. Blocking P2Y12 limits activation because complete activation needs both receptor types.", STAGE]], 21),

Q("How the ADP blockers work", IO_PROT, "protocol",
  "How long does an ADP (adenosine diphosphate) receptor blocker take to produce a clinical effect?",
  [["2-3 days, maximal at 8-11 days", "Correct. ADP (adenosine diphosphate) receptor blockers give a concentration-dependent inhibition of platelet activation that is delayed 2-3 days for a clinical effect and is maximal at 8-11 days, which is why a loading dose is used when a fast effect is needed."],
   ["Within minutes, like abciximab", "An immediate onset describes abciximab, the intravenous glycoprotein IIb/IIIa blocker. The oral ADP (adenosine diphosphate) receptor blockers are delayed 2-3 days for a clinical effect, maximal at 8-11 days.", ADJ],
   ["About 24 hours, like ibuprofen", "Twenty-four hours is the duration of ibuprofen's reversible platelet effect, not an onset time. The ADP (adenosine diphosphate) receptor blockers take 2-3 days for a clinical effect, maximal at 8-11 days.", ADJ],
   ["5-7 days, like warfarin", "Five to 7 days is warfarin's antithrombotic delay, set by the half-lives of existing clotting factors. The ADP (adenosine diphosphate) receptor blockers take 2-3 days for a clinical effect, maximal at 8-11 days.", ADJ]], 22),

Q("How the ADP blockers work", IO_PROT, "protocol",
  "A patient with an acute myocardial infarction needs an ADP (adenosine diphosphate) receptor blocker to work quickly. What speeds the onset?",
  [["A loading dose", "Correct. Without one, ADP (adenosine diphosphate) receptor blockers take 2-3 days for a clinical effect and 8-11 days for the maximal effect. A loading dose, listed for clopidogrel, speeds the effect before maintenance dosing."],
   ["A switch to aspirin alone", "Aspirin does not replace the ADP (adenosine diphosphate) receptor blocker here; the two are synergistic and are given together. The problem to solve is the 2-3 day delay, which a loading dose addresses.", ADJ],
   ["A second ADP receptor blocker", "A second ADP (adenosine diphosphate) receptor blocker is not a listed strategy: the ADP receptor blockers are listed as synergistic with aspirin, not with each other. A fast effect comes from giving a loading dose.", MECH],
   ["Protamine before the first dose", "Protamine sulfate binds heparin to reverse its bleeding; it has no role in speeding an ADP (adenosine diphosphate) receptor blocker. The delayed onset is handled with a loading dose.", ADJ]], [22, 23]),

# ---- indications and synergy (slides 22-25) ----------------------------------------------------------
Q("Indications and synergy", IO_IND, "indication",
  "Which use is an indication for the ADP (adenosine diphosphate) receptor blockers such as clopidogrel?",
  [["Preventing stroke and myocardial infarction", "Correct. The ADP (adenosine diphosphate) receptor blockers clopidogrel, ticagrelor and prasugrel are indicated to prevent stroke, myocardial infarction and peripheral artery disease events, and for angioplasty; they are synergistic with aspirin."],
   ["Treating heparin-induced thrombocytopenia", "Heparin-induced thrombocytopenia is treated by stopping heparin and giving lepirudin, argatroban or danaparoid. ADP (adenosine diphosphate) receptor blockers are indicated to prevent stroke, myocardial infarction and peripheral artery disease events.", ADJ],
   ["Reversing warfarin before surgery", "Warfarin is reversed with vitamin K1 (phytonadione), plus fresh frozen plasma for serious bleeding. ADP (adenosine diphosphate) receptor blockers are antiplatelet drugs indicated to prevent stroke and myocardial infarction.", ADJ],
   ["Raising hemoglobin in kidney disease", "Raising hemoglobin in chronic kidney disease is the job of the erythropoiesis stimulating agents with iron. ADP (adenosine diphosphate) receptor blockers are indicated to prevent stroke, myocardial infarction and peripheral artery disease events.", ADJ]], 22),

Q("Indications and synergy", IO_PROT, "drug choice",
  "Which two-drug antiplatelet combination is listed as synergistic?",
  [["Clopidogrel plus aspirin", "Correct. Each ADP (adenosine diphosphate) receptor blocker, clopidogrel, prasugrel and ticagrelor, is listed as synergistic with aspirin. Clopidogrel binds the P2Y12 receptor, while aspirin irreversibly acetylates cyclooxygenase and inhibits thromboxane A2 for the life of the platelet."],
   ["Clopidogrel plus ticagrelor", "Clopidogrel and ticagrelor both bind the P2Y12 receptor, and synergy is not listed for giving them together. The synergy listed for the ADP (adenosine diphosphate) receptor blockers is with aspirin, which acts on cyclooxygenase instead.", MECH],
   ["Tirofiban plus eptifibatide", "Tirofiban and eptifibatide both block glycoprotein IIb/IIIa, and synergy is not listed for giving them together; each is given with heparin. The listed synergy is an ADP (adenosine diphosphate) receptor blocker such as clopidogrel with aspirin.", MECH],
   ["Prasugrel plus ticagrelor", "Prasugrel and ticagrelor both bind the P2Y12 receptor, and synergy is not listed for giving them together. The listed synergistic pairing is an ADP (adenosine diphosphate) receptor blocker such as clopidogrel with aspirin.", MECH]], [22, 23, 25]),

Q("Indications and synergy", IO_PROT, "drug choice",
  "Why are prasugrel and ticagrelor recommended over clopidogrel?",
  [["They give more platelet inhibition", "Correct. Prasugrel and ticagrelor both bind the P2Y12 receptor, are synergistic with aspirin and are recommended over clopidogrel because they produce more platelet inhibition. The trade is their own adverse effects and bleeding risk."],
   ["They carry no bleeding risk", "Both still cause bleeding: bleeding risk is listed for prasugrel and major bleeding for ticagrelor. They are preferred over clopidogrel because they give more platelet inhibition.", REV],
   ["They block glycoprotein IIb/IIIa as well", "Neither blocks glycoprotein IIb/IIIa; that is the target of abciximab, eptifibatide and tirofiban. Prasugrel and ticagrelor, like clopidogrel, bind the P2Y12 receptor but give more platelet inhibition.", MECH],
   ["They work without being combined with aspirin", "Like clopidogrel, prasugrel and ticagrelor are synergistic with aspirin, and the pairing is the point. They are preferred over clopidogrel because they give more platelet inhibition.", ADJ]], [24, 25]),

Q("Indications and synergy", IO_EDU, "education",
  "A patient leaves the hospital on aspirin plus clopidogrel after a coronary stent. What should teaching emphasize?",
  [["Recognize and report bleeding", "Correct. Hemorrhage is a listed adverse effect of clopidogrel, and the ADP (adenosine diphosphate) receptor blockers are synergistic with aspirin, so the two together intensify the antiplatelet effect and the bleeding risk."],
   ["Expect orange-colored urine", "Discolored urine is not an effect of clopidogrel or aspirin. With two synergistic antiplatelet drugs, teaching should cover recognizing and reporting bleeding, a listed adverse effect of clopidogrel.", ADJ],
   ["Stop aspirin once clopidogrel works", "The two are given together on purpose: ADP (adenosine diphosphate) receptor blockers are synergistic with aspirin. Teaching should instead cover the bleeding risk that this combination brings.", REV],
   ["Avoid green leafy vegetables", "Vitamin K in green leafy vegetables decreases the action of warfarin, not of antiplatelet drugs. For aspirin plus clopidogrel, teaching should cover recognizing and reporting bleeding.", ADJ]], [22, 23]),

# ---- clopidogrel, prasugrel, ticagrelor (slides 23-25) --------------------------------------------
Q("Clopidogrel, prasugrel and ticagrelor", IO_AE, "adverse effect",
  "Which rare but serious hematologic adverse effect is listed for clopidogrel?",
  [["Thrombotic thrombocytopenic purpura", "Correct. Clopidogrel's listed adverse effects are hemorrhage, neutropenia, thrombotic thrombocytopenic purpura (rare), nausea, vomiting, diarrhea and rash. Thrombotic thrombocytopenic purpura is the rare serious hematologic one to recognize."],
   ["Heparin-induced thrombocytopenia", "Heparin-induced thrombocytopenia is caused by antibodies to heparin and platelet factor 4 after 5-10 days of heparin. The rare serious hematologic effect listed for clopidogrel is thrombotic thrombocytopenic purpura.", COMP],
   ["Increased uric acid", "Increased uric acid is a listed adverse effect of ticagrelor, not of clopidogrel. Clopidogrel's rare serious hematologic adverse effect is thrombotic thrombocytopenic purpura.", ADJ],
   ["Vascular access thrombosis", "Vascular access thrombosis is an adverse effect of the erythropoiesis stimulating agents. For clopidogrel, the rare serious hematologic adverse effect listed is thrombotic thrombocytopenic purpura.", ADJ]], 23),

Q("Clopidogrel, prasugrel and ticagrelor", IO_AE, "adverse effect",
  "A patient with a history of gout needs a P2Y12 receptor blocker. Which one raises uric acid?",
  [["Ticagrelor", "Correct. Ticagrelor's listed adverse effects are increased uric acid, major bleeding and dyspnea. In a patient with gout, the uric acid rise can provoke attacks, so it is the P2Y12 blocker to weigh carefully."],
   ["Clopidogrel", "Clopidogrel's listed adverse effects are hemorrhage, neutropenia, thrombotic thrombocytopenic purpura, gastrointestinal upset and rash, not hyperuricemia. Increased uric acid is listed for ticagrelor.", ADJ],
   ["Prasugrel", "Prasugrel's listed adverse effects are hypertension, headache, hyperlipidemia and bleeding risk, and uric acid is not among them. The P2Y12 receptor blocker that raises uric acid, the concern in a patient with gout, is ticagrelor, which is also listed with dyspnea.", ADJ],
   ["Tirofiban", "Tirofiban is not a P2Y12 blocker; it is an intravenous glycoprotein IIb/IIIa blocker whose effects are bleeding, bradycardia and dizziness. The P2Y12 blocker that raises uric acid is ticagrelor.", MECH]], 25),

Q("Clopidogrel, prasugrel and ticagrelor", IO_AE, "adverse effect",
  "A patient started on an oral antiplatelet drug complains of new shortness of breath at rest with no other cause found. Which drug is listed with dyspnea?",
  [["Ticagrelor", "Correct. Dyspnea is one of ticagrelor's three listed adverse effects, with increased uric acid and major bleeding. Clopidogrel and prasugrel carry different profiles, so new breathlessness points to ticagrelor."],
   ["Clopidogrel", "Clopidogrel's listed adverse effects are hemorrhage, neutropenia, thrombotic thrombocytopenic purpura, gastrointestinal upset and rash; shortness of breath is not on that list. Dyspnea is listed for ticagrelor.", ADJ],
   ["Prasugrel", "Prasugrel is listed with hypertension, headache, hyperlipidemia and bleeding risk, not dyspnea. The oral antiplatelet drug with dyspnea among its adverse effects is ticagrelor.", ADJ],
   ["Aspirin", "Aspirin's listed concerns are those of the NSAID (nonsteroidal anti-inflammatory drug) group, gastrointestinal effects and bleeding, not breathlessness. The oral antiplatelet drug listed with dyspnea is ticagrelor, which also raises uric acid.", ADJ]], [25, 23, 19, 20]),

Q("Clopidogrel, prasugrel and ticagrelor", IO_AE, "adverse effect",
  "Which set of adverse effects is listed for prasugrel?",
  [["Hypertension, headache, hyperlipidemia", "Correct. Prasugrel, a P2Y12 receptor blocker, is listed with hypertension, headache, hyperlipidemia and bleeding risk. It is recommended over clopidogrel because it gives more platelet inhibition, which keeps bleeding the effect to watch."],
   ["Uric acid rise, dyspnea, major bleeding", "Increased uric acid, dyspnea and major bleeding make up the profile of ticagrelor, a different P2Y12 receptor blocker. Prasugrel is listed with hypertension, headache, hyperlipidemia and bleeding risk, so the uric acid and breathing effects point away from it.", ADJ],
   ["Neutropenia, rash, purpura", "Neutropenia, rash and thrombotic thrombocytopenic purpura are on clopidogrel's list. Prasugrel's listed adverse effects are hypertension, headache, hyperlipidemia and bleeding risk.", ADJ],
   ["Bradycardia and dizziness", "Bradycardia and dizziness are listed for tirofiban, an intravenous glycoprotein IIb/IIIa blocker. Prasugrel's listed adverse effects are hypertension, headache, hyperlipidemia and bleeding risk.", ADJ]], 24),

Q("Clopidogrel, prasugrel and ticagrelor", IO_CLASS, "class",
  "Which drug belongs to the ADP (adenosine diphosphate) receptor blocker class?",
  [["Prasugrel", "Correct. The ADP (adenosine diphosphate) receptor blockers are clopidogrel, ticagrelor and prasugrel; all bind the P2Y12 receptor and are synergistic with aspirin. Abciximab, eptifibatide and tirofiban are glycoprotein IIb/IIIa blockers."],
   ["Eptifibatide", "Eptifibatide is a peptide inhibitor of fibrinogen binding to glycoprotein IIb/IIIa, given by infusion. The ADP (adenosine diphosphate) receptor blockers are clopidogrel, ticagrelor and prasugrel.", MECH],
   ["Tirofiban", "Tirofiban is a non-peptide glycoprotein IIb/IIIa blocker given by infusion with heparin. Prasugrel, with clopidogrel and ticagrelor, makes up the ADP (adenosine diphosphate) receptor blocker class.", MECH],
   ["Abciximab", "Abciximab is a monoclonal antibody glycoprotein IIb/IIIa blocker given by infusion. The ADP (adenosine diphosphate) receptor blockers are clopidogrel, ticagrelor and prasugrel.", MECH]], 22),

# ---- glycoprotein IIb/IIIa blockers (slides 26-28) ----------------------------------------------------
Q("Glycoprotein IIb/IIIa blockers", IO_MOA, "mechanism",
  "Which step of platelet aggregation do abciximab, eptifibatide and tirofiban block?",
  [["Fibrinogen binding to glycoprotein IIb/IIIa", "Correct. These glycoprotein IIb/IIIa blockers stop fibrinogen binding to glycoprotein IIb/IIIa, the step in which fibrinogen cross-links activated platelets into a plug. Eptifibatide, for example, is a peptide inhibitor of that binding."],
   ["ADP binding to the P2Y12 receptor", "ADP (adenosine diphosphate) binding to P2Y12 is blocked by clopidogrel, prasugrel and ticagrelor. Abciximab, eptifibatide and tirofiban act later, preventing fibrinogen from binding glycoprotein IIb/IIIa.", MECH],
   ["Thromboxane A2 synthesis by cyclooxygenase", "Thromboxane A2 synthesis is blocked by aspirin's irreversible acetylation of cyclooxygenase-1. The glycoprotein IIb/IIIa blockers stop fibrinogen from cross-linking platelets.", MECH],
   ["Von Willebrand factor binding to glycoprotein Ib", "Glycoprotein Ib binding von Willebrand factor is the adhesion step at the start of the process. The glycoprotein IIb/IIIa blockers act at the final step, fibrinogen binding to glycoprotein IIb/IIIa.", STAGE]], [27, 12]),

Q("Glycoprotein IIb/IIIa blockers", IO_IND, "indication",
  "In which setting are the intravenous glycoprotein IIb/IIIa blockers used, together with heparin?",
  [["Angioplasty and acute coronary events", "Correct. Abciximab is given in angioplasty with aspirin and heparin to prevent restenosis, eptifibatide with aspirin and heparin for acute coronary events and angioplasty, and tirofiban with heparin. All three are infusions."],
   ["Long-term outpatient stroke prevention", "Long-term oral prevention of stroke and myocardial infarction is the role of the ADP (adenosine diphosphate) receptor blockers. The glycoprotein IIb/IIIa blockers are infusions used in angioplasty and acute coronary events.", ADJ],
   ["Heparin-induced thrombocytopenia", "Heparin-induced thrombocytopenia is treated with lepirudin, argatroban or danaparoid after heparin is stopped. The glycoprotein IIb/IIIa blockers are given with heparin in angioplasty and acute coronary events.", ADJ],
   ["Anemia of chronic kidney disease", "Anemia of chronic kidney disease is treated with erythropoiesis stimulating agents and iron. Glycoprotein IIb/IIIa blockers are antiplatelet infusions used in angioplasty and acute coronary events.", ADJ]], [26, 27, 28]),

Q("Glycoprotein IIb/IIIa blockers", IO_PROT, "protocol",
  "After an abciximab infusion is stopped, how long does the drug stay bound to platelets?",
  [["18-24 hours", "Correct. Abciximab has an immediate onset and stays bound to platelets 18-24 hours after the infusion is stopped, even though its own half-life in the circulation is about 30 minutes. It is also expensive and immunogenic."],
   ["30 minutes", "Thirty minutes is abciximab's half-life in the circulation, which is why free drug clears quickly once the drip stops. Bound drug is a different matter: once on the platelet, abciximab stays bound 18-24 hours after the infusion stops.", ADJ],
   ["2-3 days", "A 2-3 day delay describes the onset of the oral ADP (adenosine diphosphate) receptor blockers without a loading dose. Abciximab stays bound 18-24 hours after its infusion stops.", ADJ],
   ["7-10 days", "Seven to 10 days is aspirin's effect, the life span of the platelet after irreversible cyclooxygenase acetylation. Abciximab is an antibody against the platelet receptor rather than an enzyme blocker, and it stays bound 18-24 hours after its infusion stops.", ADJ]], 26),

Q("Glycoprotein IIb/IIIa blockers", IO_AE, "adverse effect",
  "A patient received abciximab during angioplasty two years ago and now needs another procedure. Which concern is specific to repeated use?",
  [["Antibodies against the drug", "Correct. Abciximab is a monoclonal antibody and is immunogenic: some patients develop antibodies to it, which raises the question of repeated use. Eptifibatide, a peptide, is listed with less immunogenicity."],
   ["Heparin-induced thrombocytopenia", "Heparin-induced thrombocytopenia comes from antibodies to heparin and platelet factor 4 during heparin therapy. The repeated-use concern specific to abciximab is that patients develop antibodies to the drug itself.", COMP],
   ["Increased uric acid", "Increased uric acid is listed for ticagrelor, the oral P2Y12 receptor blocker, not for abciximab. The concern with giving abciximab a second time is its immunogenicity: some patients develop antibodies to the drug after the first exposure.", ADJ],
   ["Fluid retention", "Fluid retention is not among abciximab's adverse effects, which are bleeding, thrombocytopenia and immunogenicity. The issue specific to repeated use is the last of these: antibodies formed against the drug after an earlier infusion.", ADJ]], 26),

Q("Glycoprotein IIb/IIIa blockers", IO_PROT, "drug choice",
  "Which drug is listed as LESS immunogenic than abciximab?",
  [["Eptifibatide", "Correct. Eptifibatide is a peptide inhibitor of fibrinogen binding to glycoprotein IIb/IIIa, given by infusion with aspirin and heparin, and it is listed with less immunogenicity. Abciximab, a monoclonal antibody, is immunogenic."],
   ["Ticagrelor", "Ticagrelor is not a glycoprotein IIb/IIIa blocker; it is an oral P2Y12 ADP (adenosine diphosphate) receptor blocker. The glycoprotein IIb/IIIa blocker listed with less immunogenicity is eptifibatide.", MECH],
   ["Clopidogrel", "Clopidogrel is an oral P2Y12 receptor blocker, not a glycoprotein IIb/IIIa blocker, so immunogenicity is not its comparison. Eptifibatide is the glycoprotein IIb/IIIa blocker listed as less immunogenic.", MECH],
   ["Prasugrel", "Prasugrel is an oral P2Y12 receptor blocker, recommended over clopidogrel, not a glycoprotein IIb/IIIa blocker. The less immunogenic glycoprotein IIb/IIIa blocker is eptifibatide.", MECH]], 27),

Q("Glycoprotein IIb/IIIa blockers", IO_ADME, "class",
  "Which glycoprotein IIb/IIIa blocker is a non-peptide inhibitor eliminated by the kidneys?",
  [["Tirofiban", "Correct. Tirofiban is a non-peptide inhibitor with renal elimination, given by infusion with heparin; its listed adverse effects are bleeding, bradycardia and dizziness. Eptifibatide, by contrast, is a peptide."],
   ["Eptifibatide", "Eptifibatide is a PEPTIDE inhibitor of fibrinogen binding to glycoprotein IIb/IIIa, listed with less immunogenicity. The non-peptide, renally eliminated glycoprotein IIb/IIIa blocker is tirofiban.", ADJ],
   ["Abciximab", "Abciximab is a monoclonal antibody, not a small non-peptide molecule, and it stays bound to platelets 18-24 hours after the infusion. The non-peptide glycoprotein IIb/IIIa inhibitor with renal elimination is tirofiban, listed with bradycardia.", MECH],
   ["Clopidogrel", "Clopidogrel is an oral P2Y12 receptor blocker that needs hepatic activation, not a glycoprotein IIb/IIIa blocker. The non-peptide, renally eliminated glycoprotein IIb/IIIa blocker is tirofiban.", MECH]], 28),

Q("Glycoprotein IIb/IIIa blockers", IO_AE, "adverse effect",
  "During a tirofiban infusion, the heart rate falls to 48 beats per minute. How should this be read?",
  [["Bradycardia is a listed drug effect", "Correct. Tirofiban's listed adverse effects are bleeding, bradycardia and dizziness. A falling heart rate during the infusion fits the drug itself, and bleeding remains the effect to watch most closely with any glycoprotein IIb/IIIa blocker."],
   ["It signals heparin-induced thrombocytopenia", "Heparin-induced thrombocytopenia shows as a falling platelet count with clotting after 5-10 days of heparin, not as a slow heart rate. Bradycardia is a listed adverse effect of tirofiban.", COMP],
   ["It reflects antibodies to abciximab", "Antibody formation is abciximab's immunogenicity concern, and tirofiban is a different, non-peptide drug. Bradycardia during a tirofiban infusion is one of its listed adverse effects.", MECH],
   ["It shows the dose is too low", "A slower heart rate is not a sign of underdosing; the drug's intended effect is on platelets, not on the heart rate. Bradycardia is one of tirofiban's own listed adverse effects, alongside bleeding and dizziness, so it points to the drug itself.", REV]], 28),

Q("Glycoprotein IIb/IIIa blockers", IO_AE, "adverse effect",
  "Besides bleeding, which adverse effect is shared by abciximab and eptifibatide?",
  [["Thrombocytopenia", "Correct. Both abciximab and eptifibatide list bleeding and thrombocytopenia among their adverse effects, fitting drugs that act on the platelet receptor. Abciximab adds immunogenicity, while eptifibatide is listed with less immunogenicity."],
   ["Dyspnea", "Dyspnea is listed for ticagrelor, an oral P2Y12 receptor blocker, not for the glycoprotein IIb/IIIa infusions. Besides bleeding, the adverse effect abciximab and eptifibatide share is thrombocytopenia, a fall in the platelet count.", ADJ],
   ["Hyperlipidemia", "Hyperlipidemia is listed for prasugrel, an oral P2Y12 receptor blocker, alongside hypertension and headache. The effect abciximab and eptifibatide share besides bleeding is thrombocytopenia, a fall in the platelet count during therapy.", ADJ],
   ["Hypertension", "Hypertension is listed for prasugrel and for the erythropoiesis stimulating agents, not for these glycoprotein IIb/IIIa infusions. Abciximab and eptifibatide share bleeding and thrombocytopenia, and abciximab adds immunogenicity.", ADJ]], [26, 27]),

Q("Glycoprotein IIb/IIIa blockers", IO_PROT, "drug choice",
  "Which antiplatelet drug has an IMMEDIATE onset but is expensive?",
  [["Abciximab", "Correct. Abciximab is given by infusion, has an immediate onset, stays bound 18-24 hours after the infusion is stopped and is expensive. The oral ADP (adenosine diphosphate) receptor blockers, by contrast, need 2-3 days without a loading dose."],
   ["Clopidogrel", "Clopidogrel's clinical effect is delayed 2-3 days without a loading dose and is maximal at 8-11 days. The antiplatelet drug with an immediate onset that is described as expensive is abciximab.", REV],
   ["Ticagrelor", "Ticagrelor is an oral P2Y12 receptor blocker; like the others in its class it is not described as immediate. Abciximab, an intravenous glycoprotein IIb/IIIa blocker, has an immediate onset and is expensive.", ADJ],
   ["Prasugrel", "Prasugrel is an oral P2Y12 receptor blocker, and a fast effect from it needs a loading dose rather than starting at once. Abciximab is the glycoprotein IIb/IIIa infusion with an immediate onset, described as expensive and immunogenic.", ADJ]], 26),
]

# Held after review (2026-11-27): still flagged by the audit after its repair, so held, not padded.
HELD_AFTER_REVIEW = [
 "A patient with an acute myocardial infarction needs an ADP (adenosine diphosphate) receptor blocker to work quickly. What speeds the onset?"
]
_n = len(QUESTIONS)
QUESTIONS = [x for x in QUESTIONS if x["q"] not in HELD_AFTER_REVIEW]
assert len(QUESTIONS) == _n - len(HELD_AFTER_REVIEW), "a held stem no longer matches"
