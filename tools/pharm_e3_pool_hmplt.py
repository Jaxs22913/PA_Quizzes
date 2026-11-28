# -*- coding: utf-8 -*-
"""Pharmacology I Exam 3 -- Hematologic Medications (Lecture 12), topic: hemostasis, aspirin and the other NSAIDs.

KEYS ARE WRITTEN SHORT ON PURPOSE -- detail lives in the explanation. The key is authored FIRST (c == 0);
pharm_e3_partition.py rotates it (numeric option sets are sorted ascending instead, WRITER.md rule 8).

SOURCE. "Hematologic Medications.pptx" slides 4-20 (Adam Wood, Pharm.D., DABAT; no speaker notes): hemostasis (4-8),
the clot photograph (9), the adhesion-activation-aggregation figure (10, viewed), platelet activation (11-12), the
platelet receptor figure (13 and 16, viewed: aspirin on the thromboxane A2 receptor arm, ticlopidine/clopidogrel on
ADP, glycoprotein IIb/IIIa antagonists on fibrinogen), the platelet photographs (14), aspirin (15, 18), the
cyclooxygenase pathway (17, an embedded drawing rendered with tools/emf_render.py and read by eye), NSAIDs (19-20).
Shared keying decisions: scratchpad L12_L13_KEYING.md.

WRITER.md v1 + EXPLAIN_DEEP.md (2026-10-29): every distractor carries its misconception (mis); slides only; slides win.

LEFT OUT ON PURPOSE:
  * the aspirin dose at which cyclooxygenase is maximally inhibited (slide 15): a dose; only the concept that
    HIGHER doses also inhibit prostacyclin is asked;
  * the bruising percentage (slide 20) and every other bare percentage as a key;
  * the per-drug hour values of the reversible NSAIDs (slide 19) as bare-number keys: asked only as drug names
    (which reversible NSAID lasts longest / shortest), never ibuprofen beside diflunisal (both 24 hours);
  * the 50 coagulation factors (slide 8) and heparin's mast-cell origin as trivia (heparin is its own topic);
  * arterial (platelet-rich) against venous (cascade-driven) clots: a recorded aside, not on the slides;
  * rofecoxib (Vioxx): named aloud only; the slide states the class fact (cyclooxygenase-2 inhibitors block
    prostacyclin and not thromboxane A2), which is what is asked;
  * the clopidogrel/ticlopidine arm of the receptor figure (topic hmadp).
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


def Q(topic, io, slot, q, opts, slide):
    cite = "%s, Slide %d" % (D, slide) if isinstance(slide, int) else "%s, Slides %s" % (D, ", ".join(str(s) for s in slide))
    return {"topic": topic, "io": io, "slot": slot, "q": q, "opts": opts, "c": 0, "cite": cite}


QUESTIONS = [

# ---- hemostasis (slides 4-8) ----------------------------------------------------------------------
Q("Hemostasis", IO_MOA, "physiology",
  "Which local mediator drives vasospasm, the first step of hemostasis after a vessel is injured?",
  [["Thromboxane A2", "Correct. Hemostasis runs in four steps: vasospasm, driven by local mediators such as thromboxane A2, then the platelet plug, the fibrin clot and finally fibrinolysis by plasmin. Thromboxane A2 also stimulates platelet activation, which is why aspirin targets it."],
   ["Prostacyclin", "Prostacyclin (prostaglandin I2) works against this step: it inhibits platelet activation and causes vasodilation. The vasospasm that follows injury is driven by thromboxane A2, the mediator with the opposite effects.", REV],
   ["Plasmin", "Plasmin belongs to the last step, fibrinolysis, where it digests fibrin and breaks the clot into split products. Vasospasm is the first step and is driven by local mediators such as thromboxane A2.", STAGE],
   ["Tissue factor", "Tissue factor starts the fibrin clot, the third step, by activating the extrinsic pathway of the cascade. The first step, vasospasm, is driven by local mediators such as thromboxane A2.", STAGE]], [5, 8, 17]),

Q("Hemostasis", IO_MOA, "physiology",
  "Activated protein C keeps blood fluid by inactivating which clotting factors?",
  [["Factors V and VIII", "Correct. When thrombomodulin binds thrombin on the endothelium, the complex activates protein C, which inactivates factors V and VIII. Plasmin also inactivates factors V and VIII, along with factor XII, while it digests fibrin."],
   ["Factors II and VII", "Factors II and VII are vitamin K dependent factors made in the liver, the ones warfarin reduces. Activated protein C works further along, inactivating factors V and VIII after thrombomodulin binds thrombin.", ADJ],
   ["Factors IX and XI", "Factors IX and XI are among those heparin, through antithrombin III, helps inactivate, along with factors X and XII. Activated protein C targets a different pair: factors V and VIII.", ADJ],
   ["Factors X and XIII", "Factor X sits in the common pathway and factor XIII stabilizes fibrin; neither is the target of activated protein C. Protein C, activated by the thrombomodulin-thrombin complex, inactivates factors V and VIII.", ADJ]], 7),

Q("Prostaglandins", IO_MOA, "physiology",
  "Which effect on platelets does prostacyclin (prostaglandin I2) have?",
  [["It inhibits platelet activation", "Correct. Prostacyclin (prostaglandin I2) inhibits platelet activation, while thromboxane A2 stimulates it; the two are made from the same cyclooxygenase products. That balance is why sparing prostacyclin matters when cyclooxygenase is blocked."],
   ["It stimulates platelet activation", "Stimulating platelet activation is the action of thromboxane A2, the mediator aspirin aims to suppress. Prostacyclin (prostaglandin I2) has the opposite effect and inhibits platelet activation.", REV],
   ["It digests fibrin", "Digesting fibrin is plasmin's role in fibrinolysis, where it also inactivates factors V, VIII and XII. Prostacyclin (prostaglandin I2) acts on platelets instead, inhibiting their activation.", ADJ],
   ["It binds von Willebrand factor", "Binding von Willebrand factor is the job of platelet glycoprotein Ib, the first contact of platelets with an injured vessel. Prostacyclin (prostaglandin I2) instead inhibits platelet activation.", MECH]], 8),

# ---- platelet activation (slides 10-13) ------------------------------------------------------------
Q("Platelet activation", IO_MOA, "physiology",
  "When collagen is exposed in an injured vessel, which platelet glycoprotein binds von Willebrand factor?",
  [["Glycoprotein Ib", "Correct. Once collagen is exposed, platelet glycoprotein Ib binds von Willebrand factor and collagen binds glycoprotein Ia/IIa, which releases thromboxane A2 and ADP. Those then expose glycoprotein IIb/IIIa for aggregation."],
   ["Glycoprotein IIb/IIIa", "Glycoprotein IIb/IIIa is exposed only after ADP and thromboxane A2 change the platelet's shape, and it binds fibrinogen to cross-link platelets. Adhesion to von Willebrand factor is by glycoprotein Ib.", STAGE],
   ["Glycoprotein Ia/IIa", "Glycoprotein Ia/IIa is the receptor that binds collagen itself, and that contact triggers the platelet to release thromboxane A2 and ADP (adenosine diphosphate). The receptor that grabs von Willebrand factor is a different one, glycoprotein Ib.", ADJ],
   ["The P2Y12 receptor", "The P2Y12 receptor responds to ADP and helps activate platelets; it is the target of clopidogrel. Binding von Willebrand factor at the site of injury is done by glycoprotein Ib.", MECH]], 11),

Q("Platelet activation", IO_MOA, "physiology",
  "What causes the conformational change that exposes glycoprotein IIb/IIIa on an activated platelet?",
  [["ADP and thromboxane A2", "Correct. Collagen binding through glycoprotein Ia/IIa releases thromboxane A2 and ADP, and these two cause the conformational change that exposes glycoprotein IIb/IIIa. Fibrinogen then binds it and cross-links the platelet plug."],
   ["Prostacyclin and plasmin", "Prostacyclin inhibits platelet activation and plasmin digests fibrin; neither exposes the receptor. The shape change that exposes glycoprotein IIb/IIIa is caused by ADP and thromboxane A2.", REV],
   ["Antithrombin and heparin", "Antithrombin and heparin act on the coagulation cascade, inactivating thrombin and factor Xa, not on platelet shape. Glycoprotein IIb/IIIa is exposed by ADP and thromboxane A2.", MECH],
   ["Protein C and protein S", "Proteins C and S are natural anticoagulants that inactivate clotting factors. The conformational change exposing glycoprotein IIb/IIIa is driven by ADP and thromboxane A2 released from the platelet.", MECH]], 11),

Q("Platelet activation", IO_MOA, "physiology",
  "What binds glycoprotein IIb/IIIa to cross-link platelets into a plug?",
  [["Fibrinogen", "Correct. Fibrinogen binds glycoprotein IIb/IIIa on neighboring activated platelets and cross-links them into the platelet plug. Blocking that binding is how the glycoprotein IIb/IIIa receptor antagonists stop aggregation."],
   ["Collagen", "Collagen starts the process: exposed collagen binds glycoprotein Ia/IIa and triggers release of thromboxane A2 and ADP. The cross-link between platelets through glycoprotein IIb/IIIa is fibrinogen.", STAGE],
   ["Thrombomodulin", "Thrombomodulin sits on intact endothelium and, bound to thrombin, activates protein C to stop clotting. Platelets are cross-linked through glycoprotein IIb/IIIa by fibrinogen.", REV],
   ["Plasminogen", "Plasminogen is the inactive precursor of plasmin, the enzyme that digests fibrin when a clot is broken down during fibrinolysis. The molecule that bridges glycoprotein IIb/IIIa receptors on two neighboring platelets, cross-linking them into a plug, is fibrinogen.", ADJ]], 12),

Q("Aspirin's mechanism", IO_MOA, "mechanism",
  "How does aspirin inhibit cyclooxygenase?",
  [["It irreversibly acetylates it", "Correct. Aspirin irreversibly acetylates the cyclooxygenase enzymes, both cyclooxygenase-1 and cyclooxygenase-2. As a result, thromboxane A2 stays inhibited for the life of the platelet, 7-10 days, while endothelial prostacyclin (PGI2), made by cyclooxygenase-2, is inhibited only partially."],
   ["It competes reversibly with substrate", "Reversible inhibition describes the other NSAIDs (nonsteroidal anti-inflammatory drugs), whose platelet effect wears off in 24-72 hours. Aspirin is different: it irreversibly acetylates cyclooxygenase.", MECH],
   ["It blocks the P2Y12 receptor", "Blocking the P2Y12 ADP receptor is the mechanism of clopidogrel, an ADP receptor blocker that is synergistic with aspirin. Aspirin itself irreversibly acetylates cyclooxygenase.", MECH],
   ["It blocks phospholipase A", "Phospholipase A acts one step earlier in the pathway, freeing arachidonic acid from membrane phospholipids, and aspirin does not block it. Aspirin acts on the next enzyme, irreversibly acetylating cyclooxygenase so the platelet cannot make thromboxane A2.", ADJ]], [15, 17, 19, 23]),

Q("Aspirin and other NSAIDs", IO_EDU, "education",
  "A patient stops daily aspirin before a planned procedure and asks how long the antiplatelet effect lasts. Which answer is correct?",
  [["7-10 days, the platelet life span", "Correct. Aspirin irreversibly acetylates cyclooxygenase-1, so thromboxane A2 stays inhibited for the life of each platelet, 7-10 days. The effect fades only as new platelets replace the inhibited ones."],
   ["About 24 hours, like ibuprofen", "Twenty-four hours is the platelet effect of ibuprofen and diflunisal, which are reversible inhibitors. Aspirin binds irreversibly, so its effect lasts the life of the platelet, 7-10 days.", MECH],
   ["About 72 hours, like piroxicam", "Seventy-two hours is the platelet effect of piroxicam, the longest of the reversible NSAIDs (nonsteroidal anti-inflammatory drugs). Aspirin's irreversible acetylation lasts the life of the platelet, 7-10 days.", MECH],
   ["Until the next dose is due", "That is how a short-acting reversible drug behaves, not aspirin. Aspirin irreversibly acetylates cyclooxygenase, so its antiplatelet effect lasts the life of the platelet, 7-10 days.", LAY]], [15, 19]),

Q("Aspirin's mechanism", IO_MOA, "mechanism",
  "Which cyclooxygenase enzyme, blocked in platelets, gives aspirin its antiplatelet effect?",
  [["Cyclooxygenase-1, cutting thromboxane A2", "Correct. In platelets aspirin blocks cyclooxygenase-1 and so inhibits thromboxane A2 for the life of the platelet. Thromboxane A2 normally stimulates platelet activation, so losing it is the antiplatelet effect."],
   ["Cyclooxygenase-2, cutting prostacyclin", "Cyclooxygenase-2 in endothelial cells makes prostacyclin, which inhibits platelets; aspirin inhibits it only partially. The antiplatelet effect comes from blocking cyclooxygenase-1 and thromboxane A2 in platelets.", REV],
   ["Cyclooxygenase-1, cutting prostacyclin", "Prostacyclin in humans comes from cyclooxygenase-2 in endothelial cells, not cyclooxygenase-1, and it opposes clotting. Aspirin's antiplatelet effect is the loss of thromboxane A2 made by cyclooxygenase-1.", ADJ],
   ["Cyclooxygenase-2, cutting thromboxane A2", "Thromboxane A2 is made through cyclooxygenase-1 in platelets; cyclooxygenase-2 inhibitors block prostacyclin and not thromboxane A2. Aspirin's antiplatelet action is cyclooxygenase-1 blockade.", MECH]], [15, 18]),

Q("Aspirin and other NSAIDs", IO_PROT, "drug choice",
  "Why are higher aspirin doses NOT more effective as antiplatelet therapy?",
  [["They also inhibit prostacyclin", "Correct. Cyclooxygenase is maximally inhibited at a low dose; higher doses also inhibit prostacyclin (prostaglandin I2) in the endothelium, which limits the antiplatelet activity, because prostacyclin itself inhibits platelet activation."],
   ["They stop acetylating the enzyme", "Aspirin's acetylation of cyclooxygenase does not stop at higher doses. The problem is extra inhibition of endothelial prostacyclin (prostaglandin I2), which removes a natural brake on platelets.", REV],
   ["They raise thromboxane A2 levels", "Aspirin lowers thromboxane A2 at every dose by blocking platelet cyclooxygenase-1. Higher doses limit the benefit because they also inhibit prostacyclin (prostaglandin I2) in the endothelium.", REV],
   ["They shorten the effect to 24 hours", "The effect of aspirin lasts the life of the platelet, 7-10 days, whatever the dose, because the binding is irreversible. Higher doses are limited by inhibition of endothelial prostacyclin (prostaglandin I2).", ADJ]], 15),

Q("Prostaglandins", IO_MOA, "physiology",
  "Which enzyme frees arachidonic acid from membrane phospholipids so that cyclooxygenase can act on it?",
  [["Phospholipase A", "Correct. Phospholipase A releases arachidonic acid from membrane phospholipids; cyclooxygenase then turns it into prostaglandins G2 and H2, the precursors of thromboxane A2, prostacyclin and prostaglandins E2 and F2-alpha."],
   ["Cyclooxygenase", "Cyclooxygenase works one step later: it converts arachidonic acid into prostaglandins G2 and H2. The enzyme that frees arachidonic acid from membrane phospholipids is phospholipase A.", STAGE],
   ["Thromboxane synthase", "Thromboxane A2 comes at the end of the pathway, as a downstream product of prostaglandins G2 and H2, so the step that makes it cannot supply cyclooxygenase. The first step, freeing arachidonic acid from membrane phospholipids, is done by phospholipase A.", STAGE],
   ["Plasmin", "Plasmin digests fibrin and inactivates factors V, VIII and XII during fibrinolysis; it has no role in prostaglandin synthesis. Arachidonic acid is released from membrane phospholipids by phospholipase A.", ADJ]], [17, 8]),

Q("Reversible or irreversible", IO_CLASS, "class",
  "How do nonaspirin NSAIDs (nonsteroidal anti-inflammatory drugs) differ from aspirin in their effect on platelets?",
  [["Reversible, with little platelet effect", "Correct. Ibuprofen, naproxen, diclofenac, indomethacin and piroxicam inhibit cyclooxygenase reversibly, so they have very little platelet inhibitory activity and the effect lasts 24-72 hours, against 7-10 days for aspirin."],
   ["Irreversible, with a stronger effect", "Irreversible inhibition is what sets aspirin apart; it acetylates cyclooxygenase for the life of the platelet. The other NSAIDs (nonsteroidal anti-inflammatory drugs) are reversible inhibitors with very little antiplatelet activity.", REV],
   ["They block P2Y12 receptors instead", "P2Y12 blockade is the mechanism of clopidogrel, prasugrel and ticagrelor. NSAIDs (nonsteroidal anti-inflammatory drugs) inhibit cyclooxygenase like aspirin, but reversibly, with little effect on platelets.", MECH],
   ["They act on platelets for 7-10 days", "Seven to 10 days is aspirin's duration, set by irreversible acetylation and the platelet's life span. The other NSAIDs (nonsteroidal anti-inflammatory drugs) are reversible and last 24-72 hours.", ADJ]], 19),

Q("Aspirin and other NSAIDs", IO_PROT, "drug choice",
  "Which of these reversible NSAIDs (nonsteroidal anti-inflammatory drugs) has the LONGEST-lasting effect on platelet cyclooxygenase?",
  [["Piroxicam", "Correct. Among the reversible inhibitors, piroxicam's platelet effect lasts the longest, about 72 hours, against 48 hours for naproxen, diclofenac and indomethacin and 24 hours for ibuprofen. All of these still have very little antiplatelet activity."],
   ["Ibuprofen", "Ibuprofen's platelet effect is among the shortest, about 24 hours, because it is a reversible inhibitor. Piroxicam lasts longest of the reversible NSAIDs (nonsteroidal anti-inflammatory drugs), about 72 hours.", REV],
   ["Naproxen", "Naproxen's effect lasts about 48 hours, in the middle group with diclofenac and indomethacin. Piroxicam outlasts it at about 72 hours among the reversible NSAIDs (nonsteroidal anti-inflammatory drugs).", ADJ],
   ["Indomethacin", "Indomethacin lasts about 48 hours, grouped with naproxen and diclofenac. The longest-acting reversible NSAID (nonsteroidal anti-inflammatory drug) on the list is piroxicam, about 72 hours.", ADJ]], 19),

Q("Aspirin and other NSAIDs", IO_PROT, "drug choice",
  "Which of these NSAIDs (nonsteroidal anti-inflammatory drugs) has the SHORTEST effect on platelet cyclooxygenase?",
  [["Ibuprofen", "Correct. Ibuprofen (like diflunisal) affects platelet cyclooxygenase for about 24 hours because it is a reversible inhibitor. Naproxen, diclofenac and indomethacin last about 48 hours, piroxicam about 72 hours and aspirin 7-10 days."],
   ["Aspirin", "Aspirin has the LONGEST effect, 7-10 days, because it irreversibly acetylates cyclooxygenase for the life of the platelet. Among the drugs offered, ibuprofen is shortest at about 24 hours.", REV],
   ["Diclofenac", "Diclofenac's platelet effect lasts about 48 hours, which groups it with naproxen and indomethacin in the middle of the reversible NSAIDs. Ibuprofen, a reversible inhibitor whose effect lasts about 24 hours, is the shortest of these choices.", ADJ],
   ["Piroxicam", "Piroxicam sits at the opposite end: it lasts the longest of the reversible NSAIDs (nonsteroidal anti-inflammatory drugs), about 72 hours. The shortest effect among these choices is ibuprofen's, about 24 hours, because it binds cyclooxygenase reversibly.", REV]], 19),

Q("Aspirin and other NSAIDs", IO_AE, "adverse effect",
  "Which gastrointestinal adverse effect is listed for the NSAIDs (nonsteroidal anti-inflammatory drugs)?",
  [["Peptic ulcer disease", "Correct. NSAIDs (nonsteroidal anti-inflammatory drugs) cause gastrointestinal side effects, dyspepsia, gastroesophageal reflux symptoms and peptic ulcer disease, along with gastrointestinal bleeding and bruising."],
   ["Vascular access thrombosis", "Vascular access thrombosis is an adverse effect of the erythropoiesis stimulating agents used in chronic kidney disease, and it is not gastrointestinal. The NSAID (nonsteroidal anti-inflammatory drug) list is dyspepsia, reflux, peptic ulcer disease and bleeding.", ADJ],
   ["Increased uric acid", "Increased uric acid is a listed adverse effect of ticagrelor, an ADP (adenosine diphosphate) receptor blocker, not of the NSAIDs (nonsteroidal anti-inflammatory drugs). Their gastrointestinal effects are dyspepsia, reflux, peptic ulcer disease and bleeding.", ADJ],
   ["Hypokalemia", "Hypokalemia is listed among the adverse reactions of idarucizumab, the dabigatran reversal antibody, and it is not a gastrointestinal effect. NSAIDs (nonsteroidal anti-inflammatory drugs) cause dyspepsia, reflux, peptic ulcer disease and bleeding.", ADJ]], 20),

Q("Aspirin and other NSAIDs", IO_EDU, "education",
  "A patient starting regular naproxen for joint pain asks what to watch for. Which warning fits this drug class?",
  [["Bruising and gastrointestinal bleeding", "Correct. Bleeding is a listed NSAID (nonsteroidal anti-inflammatory drug) side effect, mainly gastrointestinal, and bruising is common. Dyspepsia, reflux and peptic ulcer disease are the other gastrointestinal effects to report."],
   ["Skin necrosis", "Skin necrosis is listed as a toxicity of warfarin in patients with protein C or S deficiency, not of the NSAIDs (nonsteroidal anti-inflammatory drugs). For naproxen, warn about bruising and gastrointestinal bleeding.", ADJ],
   ["Dyspnea starting with the first doses", "Dyspnea is a listed adverse effect of ticagrelor, an ADP receptor blocker. NSAIDs (nonsteroidal anti-inflammatory drugs) such as naproxen call for a warning about bruising and gastrointestinal bleeding.", ADJ],
   ["Hyperuricemia and gout attacks", "Increased uric acid is listed for ticagrelor, not for the NSAIDs (nonsteroidal anti-inflammatory drugs). The warning for naproxen is bruising and gastrointestinal bleeding, plus dyspepsia and ulcers.", ADJ]], 20),

Q("Reversible or irreversible", IO_CLASS, "class",
  "Which drug inhibits cyclooxygenase IRREVERSIBLY?",
  [["Aspirin", "Correct. Aspirin irreversibly acetylates cyclooxygenase, so its effect on platelet thromboxane A2 lasts 7-10 days. Ibuprofen, naproxen, diclofenac, indomethacin and piroxicam are reversible inhibitors with very little antiplatelet activity."],
   ["Naproxen", "Naproxen is a reversible cyclooxygenase inhibitor whose platelet effect lasts about 48 hours, with very little antiplatelet activity. Irreversible acetylation of cyclooxygenase is unique to aspirin here.", MECH],
   ["Diflunisal", "Diflunisal is a reversible inhibitor whose platelet effect lasts about 24 hours, like ibuprofen. The irreversible cyclooxygenase inhibitor, effective for the platelet's whole life, is aspirin.", MECH],
   ["Piroxicam", "Piroxicam is a reversible cyclooxygenase inhibitor, though its platelet effect is the longest of that group at about 72 hours. Aspirin alone acetylates cyclooxygenase irreversibly, so its effect lasts 7-10 days, the life span of the platelet.", MECH]], [15, 19]),
Q("Aspirin and other NSAIDs", IO_CONTRA, "contraindication",
  "A patient with active peptic ulcer disease needs a pain reliever. Why should a regular NSAID (nonsteroidal anti-inflammatory drug) be avoided?",
  [["They injure the gut and bleed", "Correct. The listed NSAID (nonsteroidal anti-inflammatory drug) side effects are gastrointestinal, dyspepsia, reflux and peptic ulcer disease, plus bleeding that is mainly gastrointestinal. An active ulcer is the setting where those effects do the most harm."],
   ["They block platelets for a week", "Irreversible platelet blockade for 7-10 days is aspirin's property; the other NSAIDs (nonsteroidal anti-inflammatory drugs) are reversible, with very little antiplatelet activity. The concern in an ulcer is their gastrointestinal injury and bleeding.", MECH],
   ["They raise thromboxane A2", "NSAIDs (nonsteroidal anti-inflammatory drugs) inhibit cyclooxygenase, so they lower rather than raise its products. The reason to avoid them with an active ulcer is that they cause peptic ulcer disease and gastrointestinal bleeding.", REV],
   ["They block vitamin K recycling", "Inhibiting vitamin K epoxide reductase is warfarin's mechanism, not that of the NSAIDs (nonsteroidal anti-inflammatory drugs). They are avoided in an active ulcer because they cause peptic ulcers and gastrointestinal bleeding.", MECH]], 20),

Q("Aspirin and other NSAIDs", IO_AE, "adverse effect",
  "Two weeks after starting daily ibuprofen, a patient reports upper abdominal discomfort and heartburn. What is the most likely explanation?",
  [["A gastrointestinal drug effect", "Correct. Dyspepsia and gastroesophageal reflux symptoms are listed gastrointestinal side effects of the NSAIDs (nonsteroidal anti-inflammatory drugs), alongside peptic ulcer disease and gastrointestinal bleeding, so new heartburn on ibuprofen fits the drug."],
   ["Irreversible platelet inhibition", "Ibuprofen is a reversible cyclooxygenase inhibitor with very little antiplatelet activity, and platelet inhibition would cause bruising or bleeding, not heartburn. Dyspepsia and reflux are its gastrointestinal side effects.", MECH],
   ["Heparin-induced thrombocytopenia", "Heparin-induced thrombocytopenia follows 5-10 days of heparin and causes a falling platelet count with clotting, not heartburn. Upper abdominal discomfort on ibuprofen is a gastrointestinal NSAID (nonsteroidal anti-inflammatory drug) effect.", COMP],
   ["A thromboxane A2 excess", "NSAIDs (nonsteroidal anti-inflammatory drugs) lower cyclooxygenase products such as thromboxane A2 rather than raising them. The heartburn is a listed gastrointestinal side effect: dyspepsia and reflux.", REV]], 20),

Q("Aspirin and other NSAIDs", IO_IND, "drug choice",
  "A clinician wants an antiplatelet effect from a cyclooxygenase inhibitor that persists between doses for about a week. Which drug fits?",
  [["Aspirin", "Correct. Aspirin irreversibly acetylates cyclooxygenase-1 and inhibits thromboxane A2 for the life of the platelet, 7-10 days. The other NSAIDs (nonsteroidal anti-inflammatory drugs) are reversible inhibitors with very little platelet inhibitory activity."],
   ["Ibuprofen", "Ibuprofen is a reversible cyclooxygenase inhibitor whose platelet effect lasts about 24 hours, with very little antiplatelet activity. A lasting antiplatelet effect from cyclooxygenase blockade comes from aspirin's irreversible acetylation.", MECH],
   ["Naproxen", "Naproxen inhibits cyclooxygenase reversibly for about 48 hours and has very little platelet inhibitory activity. The cyclooxygenase inhibitor whose antiplatelet effect lasts the platelet's life is aspirin.", MECH],
   ["Diclofenac", "Diclofenac is a reversible cyclooxygenase inhibitor whose effect fades in about 48 hours, with very little platelet inhibitory activity. Aspirin is the cyclooxygenase inhibitor that blocks platelets for 7-10 days, so its effect persists between doses.", MECH]], [15, 19]),

Q("Aspirin and other NSAIDs", IO_AE, "adverse effect",
  "Why can a selective cyclooxygenase-2 inhibitor raise the risk of clots rather than lower it?",
  [["It removes prostacyclin but leaves thromboxane A2", "Correct. Prostacyclin in humans comes from cyclooxygenase-2 in endothelial cells and inhibits platelet activation, while thromboxane A2 from platelet cyclooxygenase-1 stimulates it. A cyclooxygenase-2 inhibitor blocks prostacyclin and not thromboxane A2."],
   ["It irreversibly blocks platelet cyclooxygenase-1", "Irreversible blockade of platelet cyclooxygenase-1 is aspirin's action, which lowers thromboxane A2 and prevents clots. A cyclooxygenase-2 inhibitor raises clot risk by blocking prostacyclin while sparing thromboxane A2.", MECH],
   ["It increases fibrinogen binding to platelets", "Fibrinogen binding to glycoprotein IIb/IIIa follows activation by ADP and thromboxane A2; a cyclooxygenase-2 inhibitor does not act on it. The problem is lost prostacyclin with thromboxane A2 left untouched.", MECH],
   ["It inactivates factors V and VIII", "Inactivating factors V and VIII is the work of activated protein C, which lowers clot risk. A cyclooxygenase-2 inhibitor raises clot risk because it blocks prostacyclin but not thromboxane A2.", REV]], 18),
Q("Aspirin and other NSAIDs", IO_EDU, "education",
  "A patient who takes ibuprofen for back pain asks whether it also protects against heart attacks the way daily aspirin does. What is the best answer?",
  [["No: its platelet effect is weak", "Correct. Ibuprofen is a reversible cyclooxygenase inhibitor with very little platelet inhibitory activity, lasting about 24 hours. Aspirin irreversibly acetylates cyclooxygenase and blocks thromboxane A2 for the life of the platelet, 7-10 days."],
   ["Yes: it blocks platelets for a week", "A week-long platelet block is aspirin's effect, from irreversible acetylation of cyclooxygenase. Ibuprofen is reversible, lasting about 24 hours, with very little platelet inhibitory activity.", MECH],
   ["Yes: it blocks the P2Y12 receptor", "P2Y12 blockade belongs to clopidogrel, prasugrel and ticagrelor, not to ibuprofen. Ibuprofen is a reversible cyclooxygenase inhibitor with very little antiplatelet activity, so it is not a substitute for aspirin.", MECH],
   ["No: it raises thromboxane A2", "Ibuprofen inhibits cyclooxygenase, so it does not raise thromboxane A2. The real reason it is no substitute for aspirin is that its inhibition is reversible and brief, with little effect on platelets.", REV]], 19),

Q("Aspirin and other NSAIDs", IO_AE, "adverse effect",
  "A patient on a long-term NSAID (nonsteroidal anti-inflammatory drug) notices new bruises on the forearms. How should this finding be read?",
  [["Bruising is a common NSAID side effect", "Correct. Bleeding, mainly gastrointestinal, is a listed NSAID (nonsteroidal anti-inflammatory drug) side effect, and bruising is common, reported in up to a large share of patients. It belongs with dyspepsia, reflux and peptic ulcer disease on the side-effect list."],
   ["It signals heparin-induced thrombocytopenia", "Heparin-induced thrombocytopenia needs heparin exposure for 5-10 days and causes clotting as platelets fall. Bruising on a long-term NSAID (nonsteroidal anti-inflammatory drug) is a common listed side effect of the drug itself.", COMP],
   ["It means the NSAID irreversibly blocks platelets", "Irreversible platelet blockade is aspirin's property; the other NSAIDs (nonsteroidal anti-inflammatory drugs) are reversible. Bruising is nonetheless a common listed side effect of the class.", MECH],
   ["It points to warfarin skin necrosis", "Warfarin skin necrosis occurs in patients with protein C or S deficiency who take warfarin, not with an NSAID (nonsteroidal anti-inflammatory drug). Bruising on an NSAID is a common listed side effect.", COMP]], 20),
]

# Held after review (2026-11-27): still flagged by the audit after its repair, so held, not padded.
HELD_AFTER_REVIEW = [
 "How does aspirin inhibit cyclooxygenase?",
 "Which enzyme frees arachidonic acid from membrane phospholipids so that cyclooxygenase can act on it?"
]
_n = len(QUESTIONS)
QUESTIONS = [x for x in QUESTIONS if x["q"] not in HELD_AFTER_REVIEW]
assert len(QUESTIONS) == _n - len(HELD_AFTER_REVIEW), "a held stem no longer matches"
