# -*- coding: utf-8 -*-
"""Pharmacology I Exam 3 -- Hematologic Medications (Lecture 12), topic: anemia (erythropoiesis stimulating agents and iron).

KEYS ARE WRITTEN SHORT ON PURPOSE -- detail lives in the explanation. The key is authored FIRST (c == 0);
pharm_e3_partition.py rotates it (numeric option sets are sorted ascending instead, WRITER.md rule 8).

SOURCE. Hematologic Medications.pptx slides 60-66 (no speaker notes): goals of anemia management (60), anemia of
chronic kidney disease and the hemoglobin targets (61), the erythropoiesis stimulating agents and their boxed warnings
(62), iron status (63), the oral and intravenous iron products (64), iron adverse effects (65), selecting a product
and monitoring (66).

WRITER.md v1 + EXPLAIN_DEEP.md; slides only; shared keying decisions: scratchpad L12_L13_KEYING.md.

LEFT OUT ON PURPOSE:
  * every dose and the dosing interval range ("3x/week to every 4 weeks");
  * the "~10% absorbed" figure and the "> 50%" GI-effect figure as keys (they appear only inside explanations);
  * brand names as keys (Epogen, Procrit, Aranesp, DexFerrum, Ferrlecit, Venofer, Feraheme);
  * the monthly hemoglobin check for patients on renal replacement therapy as a separate numeric key (kept to the
    every-3-months iron status item, to avoid two near-identical interval items).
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


T_GOAL = "Goals and hemoglobin targets"
T_ESA = "Erythropoiesis stimulating agents"
T_IRON = "Iron therapy"

QUESTIONS = [

# ---- goals and targets (slides 60, 61) ------------------------------------------------------------------------
Q(T_GOAL, IO_IND, "indication",
  "Which of these is a stated goal of managing anemia with drugs?",
  [["Decrease the need for transfusions",
    "Correct. The goals are to increase oxygen-carrying capacity, decrease the signs and symptoms of anemia and decrease the need for transfusions, using an erythropoiesis stimulating agent with iron supplementation."],
   ["Restore a normal hemoglobin above 13",
    "Pushing hemoglobin above 13 g/dL increases mortality and is part of the boxed warning; the agents are stopped once hemoglobin is above 10 g/dL. The goals include fewer transfusions, not a normal value.", REV],
   ["Lower the blood viscosity",
    "Lowering viscosity is not a goal of anemia therapy; raising hemoglobin does the opposite. The stated goals are more oxygen-carrying capacity, fewer symptoms and fewer transfusions.", LAY],
   ["Replace iron with vitamin B12",
    "Vitamin B12 and folate are maintained alongside iron, not instead of it; most patients on these agents need iron. The stated goals include decreasing the need for transfusions.", ADJ]], 60, 61),

Q(T_GOAL, IO_PROT, "monitoring",
  "Which laboratory value is used to monitor erythropoiesis stimulating agent therapy?",
  [["Hemoglobin",
    "Correct. Hemoglobin is used for monitoring: it sets when the agent is considered (9 to 10 g/dL in chronic kidney disease) and when it is stopped (above 10, or above 11 on renal replacement therapy). The tell is that both decisions are hemoglobin numbers."],
   ["Platelet count",
    "The platelet count is watched with heparin (heparin-induced thrombocytopenia) and with chemotherapy. Erythropoiesis stimulating agent therapy is monitored with hemoglobin.", ADJ],
   ["Prothrombin time",
    "The prothrombin time, as the international normalized ratio, monitors warfarin. Erythropoiesis stimulating agent therapy is followed with hemoglobin. The tell is that every start and stop threshold for these agents is written in g/dL of hemoglobin.", ADJ],
   ["Creatinine clearance",
    "Creatinine clearance guides edoxaban and dabigatran in kidney disease, not anemia therapy. Erythropoiesis stimulating agents are monitored with hemoglobin. Kidney disease sets who gets the agent, but the start and stop decisions are written as hemoglobin values.", ADJ]], 60),

Q(T_GOAL, IO_IND, "indication",
  "In a patient with chronic kidney disease, at what hemoglobin should an erythropoiesis stimulating agent be considered?",
  [["9-10 g/dL",
    "Correct. Erythropoiesis stimulating agents should be considered in all patients with chronic kidney disease when hemoglobin is between 9 and 10 g/dL, and discontinued once it is above 10 (above 11 on renal replacement therapy)."],
   ["11-12 g/dL",
    "Hemoglobin of 11 to 12 g/dL is above the point at which the agents are stopped (above 10, or above 11 on renal replacement therapy). They are considered at 9 to 10 g/dL.", STAGE],
   ["13-14 g/dL",
    "Keeping hemoglobin above 13 g/dL increases mortality, which is in the boxed warning, so this is never a starting point. The agents are considered at 9 to 10 g/dL.", REV],
   ["15-16 g/dL",
    "A hemoglobin of 15 to 16 g/dL is far above the stopping point and well past the 13 g/dL level at which mortality increases. The agents are considered at 9 to 10 g/dL.", REV]], 61),

Q(T_GOAL, IO_PROT, "protocol",
  "Above what hemoglobin should an erythropoiesis stimulating agent be discontinued in chronic kidney disease, for a patient not on renal replacement therapy?",
  [["Above 10 g/dL",
    "Correct. The agents are started at 9 to 10 g/dL and discontinued once hemoglobin is above 10 g/dL (above 11 in patients on renal replacement therapy), because mortality rises when hemoglobin is kept high."],
   ["Above 8 g/dL",
    "Stopping above 8 g/dL would end therapy before the patient reaches the 9 to 10 g/dL zone in which it is considered. The agents are stopped above 10 g/dL. That would mean stopping before ever starting, which is the tell that the number is too low.", STAGE],
   ["Above 13 g/dL",
    "Above 13 g/dL is where increased mortality is seen, which is why the agents are stopped well before it, once hemoglobin is above 10 g/dL. It is the danger line in the boxed warning, not the stopping point; patients on renal replacement therapy stop above 11 g/dL.", STAGE],
   ["Above 15 g/dL",
    "Waiting for 15 g/dL would leave the patient past the 13 g/dL level linked to increased mortality. The agents are discontinued above 10 g/dL. Any stopping point above 13 g/dL is the tell, since that is the level the boxed warning ties to death.", REV]], 61),

Q(T_GOAL, IO_TOX, "adverse effect",
  "Why should hemoglobin not be pushed to normal levels with an erythropoiesis stimulating agent?",
  [["Mortality increases above 13 g/dL",
    "Correct. Mortality increases when hemoglobin is kept above 13 g/dL, which is part of the boxed warning; so the agents are stopped once hemoglobin is above 10 g/dL (11 on renal replacement therapy). The goal is fewer transfusions, not a normal value."],
   ["Iron is used up above 13 g/dL",
    "Iron does matter: hemoglobin may fall if iron is not supplemented. But the reason not to push hemoglobin high is that mortality increases above 13 g/dL. Iron explains a hemoglobin that will not rise, not the reason for a ceiling; the ceiling exists because of the boxed warning.", ADJ],
   ["The drug stops working above 13 g/dL",
    "Nothing listed says the agents stop working at a high hemoglobin. They are stopped because mortality increases when hemoglobin is kept above 13 g/dL. The boxed warning lists death, myocardial infarction, stroke and venous thromboembolism, which is why the stop line sits at 10 g/dL.", LAY],
   ["Transfusions are needed above 13 g/dL",
    "Fewer transfusions is a goal of therapy, and a high hemoglobin does not create a need for them. The danger of a high hemoglobin is increased mortality. That mortality is in the boxed warning, so hemoglobin is held in the 9 to 10 g/dL range rather than pushed to normal.", REV]], 61),

# ---- erythropoiesis stimulating agents (slides 62, 63) ---------------------------------------------------------
Q(T_ESA, IO_CLASS, "class",
  "Which drug is an erythropoiesis stimulating agent?",
  [["Darbepoetin alfa",
    "Correct. The erythropoiesis stimulating agents are epoetin alfa and darbepoetin alfa. They carry boxed warnings for death, myocardial infarction, stroke, venous thromboembolism and some cancers. Both are monitored by hemoglobin."],
   ["Ferumoxytol",
    "Ferumoxytol is an intravenous iron preparation, given to supply iron, not to stimulate red cell production. Darbepoetin alfa is the erythropoiesis stimulating agent.", ADJ],
   ["Andexanet alfa",
    "Andexanet alfa is a modified factor Xa that reverses apixaban and rivaroxaban bleeding. Darbepoetin alfa, with epoetin alfa, is the erythropoiesis stimulating agent.", ADJ],
   ["Fondaparinux",
    "Fondaparinux is a synthetic pentasaccharide that selectively inhibits factor Xa. The erythropoiesis stimulating agents are epoetin alfa and darbepoetin alfa. The tell is the word stem: the agents that stimulate red cell production both end in -poetin alfa.", ADJ]], 62),

Q(T_ESA, IO_TOX, "adverse effect",
  "Which outcome is in the boxed warning for epoetin alfa and darbepoetin alfa?",
  [["Increased risk of stroke",
    "Correct. The boxed warnings list an increased risk of death, myocardial infarction, stroke and venous thromboembolism, plus an increased risk of some cancers (breast, non-small cell lung, lymphoid). This is why the agents are stopped above 10 g/dL."],
   ["Heparin-induced thrombocytopenia",
    "Heparin-induced thrombocytopenia is a heparin toxicity from antibodies to heparin and platelet factor 4. The erythropoiesis stimulating agents' boxed warning includes stroke.", ADJ],
   ["Increased risk of bleeding",
    "The boxed warning points the other way, toward clotting events: stroke, myocardial infarction and venous thromboembolism. Bleeding is the main risk of the anticoagulants.", REV],
   ["Increased risk of anaphylaxis",
    "Allergic reactions are listed for intravenous iron, and anaphylaxis for idarucizumab. The erythropoiesis stimulating agents' boxed warning lists stroke among its outcomes.", ADJ]], 62),

Q(T_ESA, IO_TOX, "adverse effect",
  "Besides cardiovascular events and death, what else is in the boxed warning for the erythropoiesis stimulating agents?",
  [["Increased risk of some cancers",
    "Correct. Alongside death, myocardial infarction, stroke and venous thromboembolism, the boxed warnings list an increased risk of some cancers, such as breast, non-small cell lung and lymphoid cancers."],
   ["Increased risk of hepatitis",
    "Hepatitis is not in this boxed warning. Besides the cardiovascular events and death, it lists an increased risk of some cancers. Those are breast, non-small cell lung and lymphoid cancers. The warning is about clotting events and tumor growth, never the liver.", ADJ],
   ["Increased risk of hypokalemia",
    "Hypokalemia is listed for idarucizumab, the dabigatran reversal agent. The erythropoiesis stimulating agents' boxed warning adds an increased risk of some cancers.", ADJ],
   ["Increased risk of kidney failure",
    "These agents are used in kidney disease; kidney failure is not their boxed warning. Besides the cardiovascular events and death, the warning lists some cancers.", REV]], 62),

Q(T_ESA, IO_AE, "adverse effect",
  "Which adverse effect is listed for the erythropoiesis stimulating agents?",
  [["Hypertension",
    "Correct. The listed adverse effects are hypertension and vascular access thrombosis, in addition to the boxed warnings for death, myocardial infarction, stroke, venous thromboembolism and some cancers."],
   ["Hypotension",
    "Hypotension (with dizziness and headache) is listed for intravenous iron and is limited by slower infusions. The erythropoiesis stimulating agents raise blood pressure.", REV],
   ["Black stools",
    "Blackened discoloration of the stools is an effect of oral iron, worth warning patients about. The erythropoiesis stimulating agents list hypertension and vascular access thrombosis. A gut effect points to iron, not to the agent that stimulates red cells.", ADJ],
   ["Constipation",
    "Constipation is one of oral iron's gastrointestinal effects. The erythropoiesis stimulating agents list hypertension and vascular access thrombosis. Oral iron's effects are gastrointestinal (constipation, nausea, cramping, black stools); the agent's effects are blood pressure and clotting.", ADJ]], 62, 65),

Q(T_ESA, IO_AE, "adverse effect",
  "A patient on hemodialysis receiving an erythropoiesis stimulating agent develops a clot in his dialysis graft. Which listed adverse effect is this?",
  [["Vascular access thrombosis",
    "Correct. Vascular access thrombosis is a listed adverse effect of the erythropoiesis stimulating agents, along with hypertension; their boxed warning also lists venous thromboembolism. A clot in a dialysis access on one of these agents should point straight to it."],
   ["Heparin-induced thrombocytopenia",
    "Heparin-induced thrombocytopenia causes clots through antibodies to heparin and platelet factor 4, 5 to 10 days into heparin; nothing here names heparin. Vascular access thrombosis is listed for the erythropoiesis stimulating agents.", COMP],
   ["Iron overload",
    "Iron overload is not a listed effect; iron is in fact required by most patients on these agents. A clotted access is the listed vascular access thrombosis. The agents' listed adverse effects are hypertension and vascular access thrombosis, and their boxed warning adds venous thromboembolism.", MECH],
   ["Skin necrosis",
    "Skin necrosis is a warfarin toxicity in protein C or S deficiency. A clotted dialysis access on an erythropoiesis stimulating agent is vascular access thrombosis.", ADJ]], 62),

Q(T_ESA, IO_PROT, "drug choice",
  "Hemoglobin keeps falling in a patient on an erythropoiesis stimulating agent. Which missing step is most likely?",
  [["Iron supplementation",
    "Correct. Hemoglobin may still decrease if iron is not correctly supplemented, and most patients with chronic kidney disease receiving an erythropoiesis stimulating agent require iron. Iron status is checked to catch this."],
   ["A higher hemoglobin target",
    "Raising the target does not fix a falling hemoglobin, and keeping it above 13 g/dL increases mortality. The usual missing step is iron supplementation. Most patients with chronic kidney disease on these agents need iron, and iron status is checked every 3 months to catch it.", LAY],
   ["Adding warfarin",
    "Warfarin is an anticoagulant and would only add bleeding risk. A falling hemoglobin on an erythropoiesis stimulating agent usually means iron is not being supplemented.", ADJ],
   ["Stopping vitamin B12",
    "Vitamin B12 and folate should be maintained, not stopped, because renal replacement therapy often diminishes them. The usual missing step is iron. Hemoglobin may still decrease if iron is not correctly supplemented, which most of these patients require.", REV]], 61, 63),

Q(T_ESA, IO_EDU, "education",
  "Besides iron, which nutrients should a patient on renal replacement therapy keep up while receiving an erythropoiesis stimulating agent?",
  [["Vitamin B12 and folate",
    "Correct. Patients should maintain adequate intake of iron, vitamin B12 and folate, which are often diminished by renal replacement therapy; without them hemoglobin will not rise as expected. Iron status is checked every 3 months."],
   ["Vitamin K and calcium",
    "Vitamin K matters to warfarin's effect, not to red cell production. Iron, vitamin B12 and folate are the nutrients to maintain with an erythropoiesis stimulating agent.", ADJ],
   ["Potassium and magnesium",
    "Potassium and magnesium are not listed for anemia therapy. The nutrients to keep up with an erythropoiesis stimulating agent are iron, vitamin B12 and folate. Renal replacement therapy often diminishes vitamin B12 and folate, which is why they, not electrolytes, are named.", ADJ],
   ["Vitamin C and zinc",
    "Vitamin C and zinc are not on the list. Iron, vitamin B12 and folate are the ones often diminished by renal replacement therapy and needed for the agent to work.", LAY]], 63),

# ---- iron therapy (slides 63-66) -----------------------------------------------------------------------------------
Q(T_IRON, IO_ADME, "physiology",
  "Why may oral iron alone be insufficient for a patient with chronic kidney disease?",
  [["Only a small fraction is absorbed",
    "Correct. Oral intake of iron alone may be insufficient in chronic kidney disease because only about 10 percent is absorbed; patients on renal replacement therapy are the most likely to need intravenous iron."],
   ["The kidneys excrete it immediately",
    "Rapid renal excretion is not the problem listed. Oral iron falls short in chronic kidney disease because only a small fraction, about 10 percent, is absorbed. That is why patients on renal replacement therapy are more likely to need intravenous iron.", MECH],
   ["It causes too much hypertension",
    "Hypertension is an adverse effect of the erythropoiesis stimulating agents, not of oral iron. Oral iron falls short because little of it is absorbed. Only about 10 percent of an oral dose is absorbed, so patients on renal replacement therapy often need intravenous iron.", ADJ],
   ["It blocks the erythropoiesis agent",
    "Iron does not block the erythropoiesis stimulating agent; the agent needs iron to work. Oral iron falls short because only about 10 percent is absorbed. Most patients on these agents need iron, which is why poor absorption, not interaction, is the problem.", REV]], 63),

Q(T_IRON, IO_CLASS, "class",
  "Which iron product is an oral preparation?",
  [["Ferrous fumarate",
    "Correct. The oral iron preparations are ferrous sulfate, ferrous gluconate and ferrous fumarate. Iron dextran, sodium ferric gluconate, iron sucrose and ferumoxytol are intravenous. The tell is the ferrous prefix on every oral salt."],
   ["Sodium ferric gluconate",
    "Sodium ferric gluconate is intravenous, despite sharing a word with oral ferrous gluconate. Ferrous fumarate is an oral preparation. The tell is the prefix: the oral preparations all begin with ferrous (sulfate, gluconate, fumarate).", ADJ],
   ["Iron sucrose",
    "Iron sucrose is an intravenous preparation. The oral ones are ferrous sulfate, ferrous gluconate and ferrous fumarate. The intravenous group is iron dextran, sodium ferric gluconate, iron sucrose and ferumoxytol; only the ferrous salts are swallowed.", ADJ],
   ["Ferumoxytol",
    "Ferumoxytol is an intravenous iron preparation. Ferrous fumarate, with ferrous sulfate and ferrous gluconate, is oral. Ferumoxytol joins iron dextran, sodium ferric gluconate and iron sucrose as the intravenous group, whose risks are allergic reactions and hypotension.", ADJ]], 64),

Q(T_IRON, IO_CLASS, "class",
  "Which iron product is given intravenously?",
  [["Iron dextran",
    "Correct. Iron dextran, sodium ferric gluconate, iron sucrose and ferumoxytol are the intravenous preparations; intravenous iron carries allergic reactions and infusion-related hypotension. Slower infusions limit those reactions."],
   ["Ferrous sulfate",
    "Ferrous sulfate is an oral preparation, with ferrous gluconate and ferrous fumarate. Iron dextran is intravenous. The tell is the ferrous prefix, which marks the oral salts; iron dextran, sodium ferric gluconate, iron sucrose and ferumoxytol are given intravenously.", ADJ],
   ["Ferrous gluconate",
    "Ferrous gluconate is oral; it is sodium ferric gluconate that is intravenous. Iron dextran is an intravenous preparation. The ferrous prefix marks the oral salts, so the gluconate on its own does not make it intravenous; iron dextran is intravenous.", ADJ],
   ["Ferrous fumarate",
    "Ferrous fumarate is oral, with ferrous sulfate and ferrous gluconate. Iron dextran is one of the intravenous preparations. Iron dextran, sodium ferric gluconate, iron sucrose and ferumoxytol make up the intravenous group, with its allergic and infusion reactions.", ADJ]], 64),

Q(T_IRON, IO_AE, "adverse effect",
  "Which adverse effects are typical of oral iron?",
  [["Constipation, nausea and cramping",
    "Correct. Oral iron's gastrointestinal effects are constipation, nausea and abdominal cramping, present in more than half of patients, plus blackened stools. Intravenous iron instead brings allergic reactions and hypotension."],
   ["Allergic reactions and hypotension",
    "Allergic reactions and hypotension (with dizziness and headache) belong to intravenous iron; slower infusions limit them. Oral iron's effects are gastrointestinal.", ADJ],
   ["Hypertension and access thrombosis",
    "Hypertension and vascular access thrombosis are listed for the erythropoiesis stimulating agents. Oral iron causes constipation, nausea and cramping. The tell for oral iron is the gut: those effects, plus black stools.", ADJ],
   ["Joint pain and arthritis",
    "Arthralgia and arthritis are listed for intravenous iron. Oral iron's typical effects are gastrointestinal: constipation, nausea and abdominal cramping. Patients should also be warned that oral iron turns the stool black.", ADJ]], 65),

Q(T_IRON, IO_EDU, "education",
  "What should a patient starting oral iron be told about the stool?",
  [["It may turn black",
    "Correct. Oral iron causes blackened discoloration of the stools. Its gastrointestinal effects, constipation, nausea and abdominal cramping, may be present in more than half of patients. Only about 10 percent of it is absorbed."],
   ["It may turn red",
    "Red stool is not a listed effect of oral iron; the listed change is blackened discoloration of the stools. Patients should be told about black stools, along with constipation, nausea and abdominal cramping.", ADJ],
   ["It will become loose",
    "Oral iron tends to cause constipation, not loose stools. Patients should also be warned that it turns the stool black. Its gastrointestinal effects are constipation, nausea and abdominal cramping, and loose stool is not among the listed effects.", REV],
   ["It will turn pale",
    "Oral iron darkens the stool rather than lightening it. Patients should expect black stools. Black stools are the listed change, and constipation, nausea and abdominal cramping also commonly occur with oral iron.", REV]], 65, 63),

Q(T_IRON, IO_PROT, "protocol",
  "How can hypotension, dizziness and headache from intravenous iron be limited?",
  [["Slower infusions",
    "Correct. Intravenous iron can cause allergic reactions and hypotension, dizziness and headaches, and those effects are limited by slower infusions. Arthralgia and arthritis can follow. Oral iron is cheaper and is used first."],
   ["Switching to oral iron daily",
    "Oral iron is preferred when possible, but a patient on renal replacement therapy may need intravenous iron. The infusion effects are limited by giving it more slowly.", STAGE],
   ["Faster infusions",
    "Faster infusions would make hypotension, dizziness and headache more likely. The listed way to limit them is slower infusions. The infusion-related effects of intravenous iron scale with the rate; allergic reactions and arthralgia are its other listed effects.", REV],
   ["Adding vitamin K",
    "Vitamin K reverses warfarin and has no role in iron infusion reactions. Slower infusions limit them. Intravenous iron's hypotension, dizziness and headaches are limited by slowing the infusion, not by any antidote.", ADJ]], 65),

Q(T_IRON, IO_PROT, "drug choice",
  "When an iron preparation is being chosen, which route should be used if possible, and why?",
  [["Oral: fewer side effects, cheaper",
    "Correct. Oral therapy is used if possible because it has fewer side effects and is cheaper; the product with the fewest side effects per dosage unit is chosen. Intravenous iron is more often needed on renal replacement therapy."],
   ["Intravenous: better absorbed, cheaper",
    "Intravenous iron avoids poor absorption, but it is not cheaper and it brings allergic and infusion reactions. Oral therapy is used first when possible. Intravenous iron is kept for those who need it, such as patients on renal replacement therapy.", REV],
   ["Intravenous: fewer side effects",
    "Intravenous iron carries allergic reactions, hypotension and arthralgia, so it does not have fewer side effects. Oral therapy does, and it is cheaper. Intravenous iron is kept for patients more likely to need it, such as those on renal replacement therapy.", REV],
   ["Oral: no stomach upset",
    "Oral iron is preferred, but gastrointestinal upset is common (constipation, nausea, cramping). The reasons it is preferred are fewer side effects overall and lower cost.", ADJ]], 66),

Q(T_IRON, IO_IND, "drug choice",
  "Which patients are more likely to need intravenous rather than oral iron?",
  [["Those on renal replacement therapy",
    "Correct. Patients on renal replacement therapy are more likely to need intravenous iron; in chronic kidney disease oral iron alone may be insufficient because only about 10 percent is absorbed. Slower infusions limit its infusion reactions."],
   ["Those with mild constipation",
    "Constipation is a common oral iron effect, but it alone does not move a patient to intravenous iron. Patients on renal replacement therapy are the ones more likely to need it.", STAGE],
   ["Those starting iron for the first time",
    "A first start is when oral therapy is preferred, because it has fewer side effects and is cheaper. Patients on renal replacement therapy are more likely to need intravenous iron.", REV],
   ["Those with a hemoglobin above 13",
    "A hemoglobin above 13 g/dL is a level to avoid with an erythropoiesis stimulating agent, not a reason for intravenous iron. Patients on renal replacement therapy are more likely to need it.", ADJ]], 66, 63),

Q(T_IRON, IO_PROT, "monitoring",
  "In a stable patient on erythropoiesis stimulating agent therapy, how often is iron status monitored?",
  [["Every 3 months",
    "Correct. Iron status is monitored every 3 months during erythropoiesis stimulating agent therapy, and monthly when the agent is being started or its dose titrated. This catches iron falling short before hemoglobin drops despite the agent."],
   ["Every 1 month",
    "Monthly checks are for when the agent is being started or its dose titrated. In a stable patient, iron status is monitored every 3 months. The tell is the word stable: monthly checks belong to the start or titration phase, after which iron status is checked every 3 months.", STAGE],
   ["Every 6 months",
    "Six months is too long a gap. Iron status is checked every 3 months on therapy, and monthly when starting or titrating. Hemoglobin can fall despite the agent if iron runs short, so a 6-month gap would miss it; stable patients are checked every 3 months.", REV],
   ["Every 12 months",
    "A yearly check would miss falling iron, which lets hemoglobin drop despite the agent. Iron status is monitored every 3 months on therapy. Monthly checks are kept for when the agent is being started or titrated, and every 3 months otherwise.", REV]], 66),
]
