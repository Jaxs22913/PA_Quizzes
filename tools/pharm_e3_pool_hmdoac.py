# -*- coding: utf-8 -*-
"""Pharmacology I Exam 3 -- Hematologic Medications (Lecture 12), topic: the oral anticoagulants and their reversal agents.

KEYS ARE WRITTEN SHORT ON PURPOSE -- detail lives in the explanation. The key is authored FIRST (c == 0);
pharm_e3_partition.py rotates it.

SOURCE. Hematologic Medications.pptx slides 53-59 (no speaker notes): alternatives to warfarin (53), dabigatran
etexilate (54), idarucizumab (55), rivaroxaban (56), apixaban (57), edoxaban (58), andexanet alfa (59). Slide 52
(warfarin reversal) and slide 43 (the parenteral direct thrombin inhibitors) are cited where a distractor needs them.

WRITER.md v1 + EXPLAIN_DEEP.md; slides only; shared keying decisions: scratchpad L12_L13_KEYING.md.

LEFT OUT ON PURPOSE:
  * every dose, and edoxaban's "reduce dose by 50% if CrCl is 15-50 mL/min" (a dose adjustment). The CrCl > 95 mL/min
    threshold for atrial fibrillation is a contraindication threshold and is asked;
  * dabigatran "requires dose adjustment for CrCl" as a key (a dosing point); its renal excretion and dialyzability
    are asked;
  * the factors whose activation dabigatran prevents (V, VIII, XI, XIII) as a key: a list to recognize, not to recall;
  * andexanet alfa for edoxaban as a key or a distractor (the slide says it "theoretically will work");
  * prothrombin complex concentrate for dabigatran as a distractor: offered only against warfarin or heparin facts;
  * "easily reversible" as a warfarin key against the newer agents: the slide lists it under warfarin therapy but
    the newer agents now have reversal agents too, so it is two-edged.
mis = misconception tag on every distractor (WRITER.md rule 5)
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


def Q(topic, io, slot, q, opts, slide, *more):
    cite = "%s, Slide %d" % (D, slide) if not more else "%s, Slides %s" % (D, ", ".join(str(s) for s in (slide,) + more))
    return {"topic": topic, "io": io, "slot": slot, "q": q, "opts": opts, "c": 0, "cite": cite}


T_WHY = "Why move beyond warfarin"
T_DAB = "Dabigatran and idarucizumab"
T_XA = "Factor Xa inhibitors"
T_AND = "Andexanet alfa"

QUESTIONS = [

# ---- alternatives to warfarin (slide 53) ------------------------------------------------------------------------
Q(T_WHY, IO_PROT, "drug choice",
  "Which drawback of warfarin therapy do the newer oral anticoagulants avoid?",
  [["Frequent monitoring",
    "Correct. Warfarin therapy is listed as highly diet dependent, needing frequent monitoring and carrying multiple drug interactions. Dabigatran, rivaroxaban, apixaban and edoxaban need no routine monitoring; warfarin's listed advantage is that it is easily reversible."],
   ["Oral dosing",
    "Oral dosing is not a drawback, and the newer agents are oral too: dabigatran, rivaroxaban, apixaban and edoxaban are all taken by mouth. What they avoid is warfarin's need for frequent monitoring.", RULED],
   ["Any risk of bleeding",
    "Bleeding remains the main adverse effect of every newer oral anticoagulant, which is why each has a reversal agent. What they avoid is warfarin's frequent monitoring.", LAY],
   ["Need for a reversal agent",
    "The newer agents still need reversal agents: idarucizumab for dabigatran, prothrombin complex concentrate or andexanet alfa for the factor Xa inhibitors. Their real advantage over warfarin is no routine monitoring.", REV]], 53, 54, 56, 59),

Q(T_WHY, IO_CLASS, "class",
  "Which oral anticoagulant inhibits thrombin directly rather than factor Xa?",
  [["Dabigatran",
    "Correct. Dabigatran etexilate is the oral direct thrombin inhibitor: it prevents fibrinogen becoming fibrin and the activation of factors V, VIII, XI and XIII. Rivaroxaban, apixaban and edoxaban are oral factor Xa inhibitors."],
   ["Rivaroxaban",
    "Rivaroxaban is an oral factor Xa inhibitor, reversed with prothrombin complex concentrate or andexanet alfa. The oral agent that inhibits thrombin directly is dabigatran.", MECH],
   ["Apixaban",
    "Apixaban is an oral factor Xa inhibitor, set apart by being a P-glycoprotein substrate metabolized by cytochrome P450 3A4 (CYP3A4). Dabigatran is the oral direct thrombin inhibitor.", MECH],
   ["Edoxaban",
    "Edoxaban is an oral factor Xa inhibitor, avoided in atrial fibrillation when kidney function is very good. Dabigatran is the oral one that inhibits thrombin directly.", MECH]], 54, 56),

# ---- dabigatran and idarucizumab (slides 54, 55) ---------------------------------------------------------------
Q(T_DAB, IO_IND, "indication",
  "Which use is listed for dabigatran?",
  [["Atrial fibrillation",
    "Correct. Dabigatran's listed uses are deep vein thrombosis, pulmonary embolism and atrial fibrillation, the same three uses listed for the oral factor Xa inhibitors. It needs no routine monitoring. Its bleeding is reversed with idarucizumab."],
   ["Heparin-induced thrombocytopenia",
    "Heparin-induced thrombocytopenia is treated with the parenteral direct thrombin inhibitors lepirudin and argatroban, or danaparoid. Dabigatran's listed uses are deep vein thrombosis, pulmonary embolism and atrial fibrillation.", ADJ],
   ["Anemia of chronic kidney disease",
    "Anemia of chronic kidney disease is treated with erythropoiesis stimulating agents and iron. Dabigatran is an anticoagulant listed for atrial fibrillation, deep vein thrombosis and pulmonary embolism.", ADJ],
   ["Prevention of restenosis after angioplasty",
    "Preventing restenosis after angioplasty is listed for abciximab, given with aspirin and heparin. Dabigatran's uses are atrial fibrillation, deep vein thrombosis and pulmonary embolism.", ADJ]], 54, 26, 56, 37, 61),

Q(T_DAB, IO_ADME, "monitoring",
  "Which property is listed for dabigatran?",
  [["It is removed by dialysis",
    "Correct. Dabigatran is listed as renally excreted and dialyzable, and it requires dose adjustment for creatinine clearance. It is an oral direct thrombin inhibitor that needs no routine monitoring, and its bleeding is reversed with idarucizumab."],
   ["It is metabolized by cytochrome P450 3A4",
    "Metabolism by cytochrome P450 3A4 (CYP3A4) is a property of apixaban, which is also a P-glycoprotein substrate. Dabigatran is listed as renally excreted and dialyzable, and it requires dose adjustment for creatinine clearance.", ADJ],
   ["It is monitored by the international normalized ratio",
    "The international normalized ratio (INR) is how warfarin is monitored. Dabigatran needs no routine monitoring, and it is listed as renally excreted and dialyzable. Frequent monitoring is one of the listed drawbacks of warfarin therapy.", ADJ],
   ["It is cleared by the liver",
    "Hepatic clearance belongs to argatroban among the direct thrombin inhibitors. Dabigatran is listed as renally excreted and dialyzable. The parenteral direct thrombin inhibitors differ: lepirudin and bivalirudin are renally excreted, argatroban hepatically.", REV]], 54, 43),

Q(T_DAB, IO_AE, "adverse effect",
  "Besides bleeding, which adverse reaction is listed for dabigatran?",
  [["Gastritis and dyspepsia",
    "Correct. Dabigatran's listed adverse reactions are bleeding (reversed with idarucizumab) and gastritis and dyspepsia. The factor Xa inhibitors list bleeding and gastrointestinal upset. Dabigatran is also renally excreted and dialyzable."],
   ["Increased uric acid",
    "Increased uric acid is a listed adverse effect of ticagrelor, the adenosine diphosphate receptor blocker. Dabigatran's non-bleeding reaction is gastritis and dyspepsia.", ADJ],
   ["Skin necrosis",
    "Skin necrosis is a warfarin toxicity in protein C or S deficiency. Dabigatran's listed non-bleeding reaction is gastritis and dyspepsia. Dabigatran acts on thrombin directly rather than through vitamin K, so the protein C problem behind warfarin necrosis does not arise.", ADJ],
   ["Thrombocytopenia",
    "Thrombocytopenia is listed for heparin (heparin-induced thrombocytopenia) and the glycoprotein IIb/IIIa blockers. Dabigatran lists gastritis and dyspepsia besides bleeding.", ADJ]], 54),

Q(T_DAB, IO_IND, "drug choice",
  "Which agent reverses bleeding caused by dabigatran?",
  [["Idarucizumab",
    "Correct. Idarucizumab (Praxbind) is a monoclonal antibody targeted against dabigatran, indicated for rapid reversal before emergency surgery or in uncontrolled bleeding. Coagulation risk increases once it is given, so alternative anticoagulation such as heparin is then considered."],
   ["Protamine sulfate",
    "Protamine sulfate binds heparin and reverses unfractionated heparin bleeding. Dabigatran, an oral direct thrombin inhibitor, is reversed by the antibody idarucizumab.", ADJ],
   ["Phytonadione",
    "Phytonadione (vitamin K1) reverses warfarin by letting the liver make new clotting factors. Dabigatran is reversed with idarucizumab, an antibody against the drug itself.", ADJ],
   ["Andexanet alfa",
    "Andexanet alfa is a modified factor Xa designed to reverse apixaban and rivaroxaban. Dabigatran blocks thrombin, not factor Xa, and is reversed with idarucizumab.", MECH]], 54, 55),

Q(T_DAB, IO_MOA, "mechanism",
  "How does idarucizumab work?",
  [["It is an antibody that binds dabigatran",
    "Correct. Idarucizumab is a monoclonal antibody targeted against dabigatran, so it neutralizes the drug itself. It is indicated for rapid reversal in dabigatran-treated patients needing emergency surgery or with uncontrolled bleeding."],
   ["It is a modified factor Xa decoy",
    "A modified version of factor Xa is andexanet alfa, designed to reverse apixaban and rivaroxaban. Idarucizumab is a monoclonal antibody that binds dabigatran. Dabigatran inhibits thrombin, not factor Xa, so a factor Xa decoy would not reverse it.", MECH],
   ["It binds and neutralizes heparin",
    "Binding heparin is how protamine sulfate reverses unfractionated heparin. Idarucizumab is a monoclonal antibody aimed at dabigatran. Dabigatran is a direct thrombin inhibitor that needs no antithrombin, so a heparin binder has nothing to act on.", MECH],
   ["It restores vitamin K-dependent factors",
    "Restoring the vitamin K-dependent factors is what vitamin K1 and fresh frozen plasma do for warfarin. Idarucizumab is a monoclonal antibody that binds dabigatran.", MECH]], 55),

Q(T_DAB, IO_IND, "indication",
  "In which situation is idarucizumab indicated for a patient taking dabigatran?",
  [["Emergency surgery",
    "Correct. Idarucizumab is indicated for rapid reversal of anticoagulation in dabigatran-treated patients who need emergency surgery or who have uncontrolled bleeding. Because clotting risk rises once it is given, it is kept for those urgent situations only."],
   ["Before every dental cleaning",
    "Routine minor procedures are not listed; idarucizumab is for rapid reversal before emergency surgery or in uncontrolled bleeding, and clotting risk rises once it is given.", STAGE],
   ["A routine level check",
    "Dabigatran needs no routine monitoring, and idarucizumab is not part of any check. It is given for emergency surgery or uncontrolled bleeding. Giving it needlessly would only raise the patient's clotting risk.", LAY],
   ["Stopping long-term therapy",
    "Ending long-term therapy does not call for an antidote. Idarucizumab is reserved for rapid reversal before emergency surgery or in uncontrolled bleeding. Once given, it raises clotting risk, so it is never used just to finish a course.", STAGE]], 55),

Q(T_DAB, IO_PROT, "protocol",
  "After idarucizumab reverses dabigatran, what must the team consider next?",
  [["Alternative anticoagulation",
    "Correct. Coagulation risk increases once idarucizumab is given, because the patient's protection is gone, so alternative anticoagulation such as heparin should be considered once it is safe. Heparin can be used for that."],
   ["Restart dabigatran at once",
    "Restarting dabigatran right after reversing it for surgery or bleeding defeats the reversal. The listed step is to consider alternative anticoagulation, such as heparin, because clotting risk rises.", STAGE],
   ["Daily prothrombin time checks",
    "The prothrombin time and its international normalized ratio follow warfarin, not dabigatran or its reversal. After idarucizumab, the concern is rising clotting risk, so alternative anticoagulation such as heparin is considered.", ADJ],
   ["Vitamin K to finish reversal",
    "Vitamin K reverses warfarin, not dabigatran, and idarucizumab already neutralizes the drug. What follows is rising clotting risk, so alternative anticoagulation is considered.", MECH]], 55),

Q(T_DAB, IO_AE, "adverse effect",
  "Which adverse reaction is listed for idarucizumab?",
  [["Anaphylaxis",
    "Correct. Anaphylaxis is listed among idarucizumab's adverse reactions, with hypokalemia, delirium and constipation. Idarucizumab is a monoclonal antibody against dabigatran, indicated for rapid reversal of its anticoagulation for emergency surgery or uncontrolled bleeding."],
   ["Hyperkalemia",
    "The potassium problem listed for idarucizumab is the opposite, hypokalemia, not hyperkalemia. Its listed reactions are anaphylaxis, hypokalemia, delirium and constipation, and coagulation risk increases once it is given.", REV],
   ["Skin necrosis",
    "Skin necrosis belongs to warfarin in protein C or S deficiency. Idarucizumab's listed reactions are anaphylaxis, hypokalemia, delirium and constipation; it is a monoclonal antibody targeted against dabigatran.", ADJ],
   ["Hemorrhagic cystitis",
    "Hemorrhagic cystitis is a toxicity of the chemotherapy metabolite acrolein, not of a reversal agent. Idarucizumab's listed reactions are anaphylaxis, hypokalemia, delirium and constipation.", ADJ]], 55),

# ---- factor Xa inhibitors (slides 56-58) ------------------------------------------------------------------------
Q(T_XA, IO_MOA, "mechanism",
  "How do rivaroxaban, apixaban and edoxaban produce their anticoagulant effect?",
  [["They inhibit factor Xa directly",
    "Correct. Rivaroxaban, apixaban and edoxaban are oral factor Xa inhibitors. They need no antithrombin and no routine monitoring, and their bleeding can be reversed with prothrombin complex concentrate (PCC)."],
   ["They inhibit thrombin directly",
    "Direct thrombin inhibition is dabigatran's mechanism among the oral agents, and lepirudin's, bivalirudin's and argatroban's among the parenteral ones. These three inhibit factor Xa.", MECH],
   ["They antagonize vitamin K",
    "Vitamin K antagonism is warfarin's mechanism, cutting the synthesis of factors II, VII, IX and X. These three inhibit factor Xa directly. That is why warfarin needs the international normalized ratio while these three need no routine monitoring.", MECH],
   ["They activate antithrombin III",
    "Activating antithrombin is how heparin and fondaparinux work, and both are injected. The oral agents rivaroxaban, apixaban and edoxaban inhibit factor Xa directly.", MECH]], 56, 57, 58),

Q(T_XA, IO_PROT, "monitoring",
  "Which laboratory follow-up does rivaroxaban need?",
  [["No routine monitoring",
    "Correct. Like apixaban, edoxaban and dabigatran, rivaroxaban needs no routine monitoring, unlike warfarin (international normalized ratio) or unfractionated heparin (activated partial thromboplastin time)."],
   ["International normalized ratio",
    "The international normalized ratio is how warfarin is monitored, and frequent monitoring is one of warfarin's drawbacks. Rivaroxaban needs no routine monitoring.", ADJ],
   ["Activated partial thromboplastin time",
    "The activated partial thromboplastin time follows unfractionated heparin and the parenteral direct thrombin inhibitors. Rivaroxaban needs no routine monitoring.", ADJ],
   ["Anti-factor Xa assay",
    "The anti-factor Xa assay is used for low molecular weight heparin in renal failure or at extremes of weight. Rivaroxaban, though it blocks factor Xa, needs no routine monitoring.", ADJ]], 56),

Q(T_XA, IO_IND, "drug choice",
  "A patient on rivaroxaban is bleeding. Which product is listed to reverse it?",
  [["Prothrombin complex concentrate",
    "Correct. Bleeding on rivaroxaban, apixaban or edoxaban can be reversed with prothrombin complex concentrate (PCC); andexanet alfa was later designed specifically for apixaban and rivaroxaban. Its boxed warning is secondary thrombosis."],
   ["Idarucizumab (Praxbind)",
    "Idarucizumab is a monoclonal antibody against dabigatran and reverses only dabigatran. Rivaroxaban bleeding is reversed with prothrombin complex concentrate or andexanet alfa.", ADJ],
   ["Protamine sulfate injection",
    "Protamine sulfate binds heparin and reverses unfractionated heparin. Rivaroxaban, an oral factor Xa inhibitor, is reversed with prothrombin complex concentrate.", ADJ],
   ["Vitamin K1 (phytonadione)",
    "Vitamin K1 reverses warfarin by letting the liver make new vitamin K-dependent factors; rivaroxaban blocks factor Xa directly, so vitamin K does not undo it. Its bleeding is reversed with prothrombin complex concentrate.", MECH]], 56),

Q(T_XA, IO_ADME, "physiology",
  "How is rivaroxaban handled by the body?",
  [["Renal excretion, no specific dose adjustment",
    "Correct. Rivaroxaban is renally excreted, but no specific dosage adjustment is listed for it. Dabigatran, also renally excreted, is dialyzable and does need adjustment for creatinine clearance. Apixaban is the one metabolized mainly by cytochrome P450 3A4."],
   ["Hepatic excretion, used in renal failure",
    "Hepatic excretion is listed for argatroban, a direct thrombin inhibitor used in heparin-induced thrombocytopenia, not for rivaroxaban. Rivaroxaban is renally excreted, with no specific dosage adjustment listed.", ADJ],
   ["Renal excretion, removed by dialysis",
    "Being renally excreted and dialyzable is listed for dabigatran. Rivaroxaban is renally excreted with no specific dosage adjustment listed. Dabigatran is also the one that needs adjustment for creatinine clearance; rivaroxaban needs none listed.", ADJ],
   ["P-glycoprotein and cytochrome P450 3A4 metabolism",
    "Being a P-glycoprotein substrate metabolized mainly by cytochrome P450 3A4 (CYP3A4) is what sets apixaban apart. Rivaroxaban is renally excreted, with no specific dosage adjustment listed.", ADJ]], 56, 54, 57, 43),

Q(T_XA, IO_INTER, "interaction",
  "Which oral factor Xa inhibitor is a P-glycoprotein substrate metabolized mainly by cytochrome P450 3A4 (CYP3A4), making drug interactions a particular concern?",
  [["Apixaban",
    "Correct. Apixaban is a P-glycoprotein substrate metabolized mainly by cytochrome P450 3A4 (CYP3A4), so drugs that affect those pathways can raise its level and the bleeding risk. That interaction profile sets it apart within the group."],
   ["Rivaroxaban",
    "Rivaroxaban is listed as renally excreted with no specific dosage adjustment. The factor Xa inhibitor listed as a P-glycoprotein substrate and cytochrome P450 3A4 (CYP3A4) substrate is apixaban.", ADJ],
   ["Edoxaban",
    "Edoxaban's distinguishing point is that it should not be used in atrial fibrillation when creatinine clearance is above 95 mL/min. The P-glycoprotein and cytochrome P450 3A4 (CYP3A4) substrate is apixaban.", ADJ],
   ["Dabigatran",
    "Dabigatran is a direct thrombin inhibitor, not a factor Xa inhibitor, and is renally excreted and dialyzable. Apixaban is the P-glycoprotein and cytochrome P450 3A4 (CYP3A4) substrate.", MECH]], 57),

Q(T_XA, IO_CONTRA, "contraindication",
  "A patient with atrial fibrillation has a creatinine clearance above 95 mL/min. Which oral anticoagulant should not be used?",
  [["Edoxaban",
    "Correct. Edoxaban shouldn't be used in atrial fibrillation in patients whose creatinine clearance is above 95 mL/min, because of an increased risk of stroke. Kidney function that is too good is its unusual contraindication."],
   ["Apixaban",
    "Apixaban carries no creatinine clearance ceiling; its distinguishing concern is drug interactions through P-glycoprotein and cytochrome P450 3A4. Edoxaban is the one avoided when clearance exceeds 95 mL/min.", ADJ],
   ["Rivaroxaban",
    "Rivaroxaban is renally excreted with no specific dosage adjustment and no ceiling on kidney function. Edoxaban is avoided in atrial fibrillation with creatinine clearance above 95 mL/min.", ADJ],
   ["Dabigatran",
    "Dabigatran is renally excreted and adjusted for poor kidney function, not avoided for good function. Edoxaban is avoided above 95 mL/min because of a higher stroke risk.", REV]], 58),

Q(T_XA, IO_TOX, "adverse effect",
  "Why should edoxaban not be used for atrial fibrillation in a patient with very good kidney function?",
  [["Stroke risk increases",
    "Correct. In atrial fibrillation with a creatinine clearance above 95 mL/min, edoxaban carries an increased risk of stroke, so it shouldn't be used. This is the point that sets it apart from the other factor Xa inhibitors."],
   ["Bleeding risk increases",
    "Bleeding is the shared adverse effect of every factor Xa inhibitor, not the reason edoxaban is avoided with good kidney function. The listed reason is an increased risk of stroke.", REV],
   ["Its reversal agent fails",
    "Reversal is not the issue: prothrombin complex concentrate is listed for edoxaban bleeding. Edoxaban is avoided above a creatinine clearance of 95 mL/min because stroke risk increases.", ADJ],
   ["It accumulates to toxic levels",
    "Accumulation is a problem of poor kidney function, the opposite situation. With very good function, edoxaban is avoided because the stroke risk increases. For moderate impairment the edoxaban dose is reduced rather than the drug avoided.", REV]], 58),

Q(T_XA, IO_AE, "adverse effect",
  "Besides bleeding, which adverse effect is listed for rivaroxaban, apixaban and edoxaban?",
  [["Gastrointestinal upset",
    "Correct. Each oral factor Xa inhibitor lists bleeding, reversible with prothrombin complex concentrate, and gastrointestinal upset. Dabigatran's comparable listing is gastritis and dyspepsia. None of them needs routine monitoring."],
   ["High blood pressure",
    "Hypertension is listed for prasugrel and for the erythropoiesis stimulating agents. The factor Xa inhibitors list gastrointestinal upset besides bleeding. Bleeding and gastrointestinal upset are the shared listing for rivaroxaban, apixaban and edoxaban.", ADJ],
   ["Shortness of breath",
    "Dyspnea is a listed adverse effect of ticagrelor, the adenosine diphosphate receptor blocker. The oral factor Xa inhibitors list gastrointestinal upset besides bleeding.", ADJ],
   ["Slow heart rate",
    "Bradycardia is listed for tirofiban, a glycoprotein IIb/IIIa blocker. The oral factor Xa inhibitors list gastrointestinal upset besides bleeding. Tirofiban is an intravenous infusion given with heparin; the oral Xa inhibitors carry no heart-rate effect in their listing.", ADJ]], 56, 57, 58),

Q(T_XA, IO_IND, "indication",
  "Which set of uses is listed for each of rivaroxaban, apixaban and edoxaban?",
  [["Deep vein thrombosis, pulmonary embolism, atrial fibrillation",
    "Correct. Each oral factor Xa inhibitor lists deep vein thrombosis, atrial fibrillation and pulmonary embolism, the same uses as dabigatran. None needs routine monitoring. Their bleeding is reversed with prothrombin complex concentrate or andexanet alfa."],
   ["Heparin-induced thrombocytopenia, angioplasty, acute coronary events",
    "Heparin-induced thrombocytopenia belongs to lepirudin and argatroban, and angioplasty and acute coronary events to bivalirudin and the glycoprotein IIb/IIIa blockers. The oral Xa inhibitors list deep vein thrombosis, pulmonary embolism and atrial fibrillation.", ADJ],
   ["Stroke, myocardial infarction, peripheral artery disease",
    "Preventing stroke, myocardial infarction and peripheral artery disease are the listed indications of the adenosine diphosphate receptor blockers. The oral Xa inhibitors list deep vein thrombosis, pulmonary embolism and atrial fibrillation.", ADJ],
   ["Knee replacement, hip replacement, renal failure",
    "Knee and hip replacement are listed for fondaparinux, which is not used in renal failure. The oral factor Xa inhibitors list deep vein thrombosis, pulmonary embolism and atrial fibrillation.", ADJ]], 56, 57, 58),

# ---- andexanet alfa (slide 59) -------------------------------------------------------------------------------------
Q(T_AND, IO_MOA, "mechanism",
  "What is andexanet alfa?",
  [["A modified version of factor Xa",
    "Correct. Andexanet alfa is a modified version of factor Xa, designed to reverse bleeding due to apixaban and rivaroxaban by giving those drugs a decoy to bind. It carries a boxed warning for secondary thrombosis."],
   ["An antibody against dabigatran",
    "A monoclonal antibody against dabigatran is idarucizumab. Andexanet alfa is a modified factor Xa that reverses apixaban and rivaroxaban. Idarucizumab neutralizes the drug itself; andexanet alfa acts as a factor Xa stand-in that the inhibitors bind.", MECH],
   ["A plasma product of clotting factors",
    "Ready-made clotting factors come in fresh frozen plasma (for serious warfarin bleeding) and prothrombin complex concentrate. Andexanet alfa is a modified version of factor Xa.", MECH],
   ["A protein that binds heparin",
    "A protein that binds heparin is protamine sulfate, the heparin reversal agent. Andexanet alfa is a modified version of factor Xa that reverses apixaban and rivaroxaban.", MECH]], 59),

Q(T_AND, IO_IND, "drug choice",
  "Andexanet alfa was designed to reverse bleeding caused by which drugs?",
  [["Apixaban and rivaroxaban",
    "Correct. Andexanet alfa, a modified factor Xa, was designed to reverse bleeding due to apixaban and rivaroxaban; it is only theoretically expected to work for edoxaban. It carries a boxed warning for secondary thrombosis."],
   ["Dabigatran and argatroban",
    "Dabigatran and argatroban inhibit thrombin directly, so a factor Xa decoy does not reverse them; dabigatran's reversal agent is idarucizumab. Andexanet alfa targets apixaban and rivaroxaban.", MECH],
   ["Warfarin and heparin",
    "Warfarin is reversed with vitamin K1 and fresh frozen plasma, and heparin with protamine sulfate. Andexanet alfa was designed for apixaban and rivaroxaban. Neither acts by blocking factor Xa directly, so a factor Xa decoy would not reverse them.", ADJ],
   ["Clopidogrel and aspirin",
    "Clopidogrel and aspirin are antiplatelet drugs, not factor Xa inhibitors. Andexanet alfa was designed to reverse apixaban and rivaroxaban. They act on the platelet P2Y12 receptor and cyclooxygenase, which a factor Xa decoy cannot reach.", MECH]], 59),

Q(T_AND, IO_TOX, "adverse effect",
  "What is the boxed warning for andexanet alfa?",
  [["Secondary thrombosis",
    "Correct. Andexanet alfa carries a boxed warning for secondary thrombosis: myocardial infarction, ischemic stroke, venous thromboembolism and death. Once the factor Xa inhibitor is reversed, the patient is left unprotected."],
   ["Uncontrolled bleeding",
    "Andexanet alfa is given to stop bleeding on apixaban or rivaroxaban, so bleeding is not its warning. Its boxed warning is the opposite problem, secondary thrombosis.", REV],
   ["Increased cancer risk",
    "An increased risk of some cancers is in the boxed warning of the erythropoiesis stimulating agents. Andexanet alfa's boxed warning is secondary thrombosis. That secondary thrombosis covers myocardial infarction, ischemic stroke, venous thromboembolism and death.", ADJ],
   ["Heparin-induced thrombocytopenia",
    "Heparin-induced thrombocytopenia is a heparin toxicity driven by antibodies to heparin and platelet factor 4. Andexanet alfa's boxed warning is secondary thrombosis.", ADJ]], 59),
]
