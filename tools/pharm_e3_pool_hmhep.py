# -*- coding: utf-8 -*-
"""Pharmacology I Exam 3 -- Hematologic Medications (Lecture 12), topic: the coagulation cascade, unfractionated heparin,
heparin-induced thrombocytopenia, low molecular weight heparin and fondaparinux.

KEYS ARE WRITTEN SHORT ON PURPOSE -- detail lives in the explanation. The key is authored FIRST (c == 0);
pharm_e3_partition.py rotates it (numeric option sets are sorted ascending instead, WRITER.md rule 8).

SOURCE. "Hematologic Medications.pptx" slides 29-42 (Adam Wood, Pharm.D., DABAT; no speaker notes): the coagulation
cascade (30, and 31 with the natural anticoagulants: both embedded drawings rendered with tools/emf_render.py and read
by eye: aPTT on the intrinsic side, PT on the extrinsic side), heparin (32), unfractionated heparin mechanism (33),
the heparin-antithrombin figure (34, viewed: "aPTT measures anti-factor IIa activity"), source and kinetics (35),
monitoring and indications (36), toxicity and heparin-induced thrombocytopenia (37), low molecular weight heparin
(38-41, the figure on 40 viewed: "minimal anti-factor IIa activity"), fondaparinux (42).
Recording: Dr. Wood, 32:40 "you need to know which labs go with which drugs ... very likely to be on the test";
51:57 "for testing purposes, know that PTT only applies to [unfractionated heparin] and anti-factor 10a is going to be
applying to low molecular weight heparins"; 41:34 the antidotes. Shared keying decisions: scratchpad L12_L13_KEYING.md.
WRITER.md v1 + EXPLAIN_DEEP.md.

LEFT OUT ON PURPOSE:
  * every dose and dosing interval (unit concentrations named aloud, "fixed or weight adjusted dose once or twice
    daily"); the SubQ ROUTE of the low molecular weight heparins and fondaparinux is kept;
  * the molecular weights, chain lengths and saccharide counts (slides 32, 33, 38) as keys;
  * half-life numbers (3-6 hours, 17-21 hours) and the HIT percentage (0.5%) as keys;
  * "anti-factor Xa for unfractionated heparin" (Dr. Wood: some hospitals do it, "I'm not going to trick you");
  * which low molecular weight heparin brand is which (dalteparin, tinzaparin are named only as members);
  * the exact ratio "2-4 : 1" as a key (asked as "more anti-Xa than anti-thrombin activity").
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

# ---- unfractionated heparin: mechanism (slides 33-34) ---------------------------------------------
Q("Heparin's mechanism", IO_MOA, "mechanism",
  "How does unfractionated heparin produce its anticoagulant effect?",
  [["It accelerates antithrombin III", "Correct. Heparin provides a platform that binds antithrombin III and thrombin together, increasing antithrombin's inhibitory activity about 1000-fold; the activated factors are inactivated and heparin is then released to act again."],
   ["It blocks vitamin K epoxide reductase", "Blocking vitamin K epoxide reductase is warfarin's mechanism, which lowers production of new clotting factors. Heparin instead works through antithrombin III, accelerating its inactivation of thrombin and factor Xa.", MECH],
   ["It binds thrombin directly, without a cofactor", "Direct binding of thrombin without antithrombin describes the direct thrombin inhibitors such as argatroban and dabigatran. Unfractionated heparin needs antithrombin III, whose activity it increases about 1000-fold.", MECH],
   ["It blocks the platelet P2Y12 receptor", "P2Y12 blockade is the antiplatelet mechanism of clopidogrel, prasugrel and ticagrelor. Heparin is an anticoagulant that accelerates antithrombin III against activated clotting factors.", MECH]], 33),

Q("Heparin's mechanism", IO_MOA, "mechanism",
  "Antithrombin III, accelerated by unfractionated heparin, inactivates which activated factors most strongly?",
  [["Thrombin and factor Xa", "Correct. Antithrombin III is a suicide substrate of activated factors in the order IIa > Xa > IXa > XIa > XIIa, so thrombin and factor Xa are inhibited most. Unfractionated heparin's ratio of factor Xa to thrombin (IIa) activity is 1 : 1."],
   ["Factors V and VIII", "Factors V and VIII are inactivated by activated protein C (and by plasmin), not chiefly by antithrombin. Heparin-accelerated antithrombin III acts most strongly on thrombin (IIa) and then factor Xa.", ADJ],
   ["Factors VII and IX", "Factor VII is not on antithrombin's list of targets, and factor IX sits third on it, behind thrombin and factor Xa. Antithrombin III, accelerated by heparin, inhibits thrombin (IIa) and factor Xa most strongly, so those two anchor heparin's effect.", ADJ],
   ["Factors XII and XI", "Factors XIIa and XIa are at the bottom of antithrombin's order of inhibition (IIa > Xa > IXa > XIa > XIIa), so they are the weakest targets. The most strongly inhibited factors are at the top of that order: thrombin (IIa) and factor Xa.", REV]], [33, 39, 7, 8]),

Q("Heparin's mechanism", IO_MOA, "mechanism",
  "Why does low molecular weight heparin have minimal effect on thrombin compared with unfractionated heparin?",
  [["It cannot bridge antithrombin to thrombin", "Correct. Low molecular weight heparin lacks the longer sequence needed to bind antithrombin III and thrombin together, so its effect on thrombin (IIa) is minimal, while it inhibits factor Xa to the same extent as unfractionated heparin."],
   ["It binds thrombin too tightly", "Low molecular weight heparin does not bind thrombin tightly; its problem is the reverse. Its short chains lack the sequence that holds antithrombin III and thrombin together, so anti-thrombin activity is minimal.", REV],
   ["It does not bind antithrombin", "Low molecular weight heparin still binds antithrombin III and inhibits factor Xa as well as unfractionated heparin does. What it lacks is the longer sequence that bridges antithrombin to thrombin.", ADJ],
   ["It blocks vitamin K-dependent synthesis", "Blocking vitamin K-dependent factor synthesis is warfarin's action. Low molecular weight heparin works through antithrombin III but is too short to bridge antithrombin and thrombin.", MECH]], 39),

Q("Heparin's mechanism", IO_CLASS, "class",
  "Compared with unfractionated heparin, low molecular weight heparin shows which profile of activity?",
  [["More anti-Xa than anti-thrombin activity", "Correct. Both heparins inhibit factor Xa to the same extent, but low molecular weight heparin has minimal effect on thrombin (IIa), so its Xa to IIa activity ratio is 2-4 : 1 against 1 : 1 for unfractionated heparin."],
   ["Equal anti-Xa and anti-thrombin activity", "An equal, 1 : 1 Xa to IIa ratio describes unfractionated heparin, which inhibits thrombin and factor Xa about equally. Low molecular weight heparin has minimal anti-thrombin activity, so its ratio favors factor Xa, 2-4 : 1.", ADJ],
   ["More anti-thrombin than anti-Xa activity", "That reverses the profile. Low molecular weight heparin has a minimal effect on thrombin (IIa) while keeping full anti-Xa activity, giving a Xa to IIa ratio of 2-4 : 1, compared with 1 : 1 for unfractionated heparin.", REV],
   ["Anti-thrombin activity without anti-Xa", "Low molecular weight heparin inhibits factor Xa to the same extent as unfractionated heparin, so it does not lack anti-Xa activity. The anti-thrombin activity is what becomes minimal, giving a Xa to IIa ratio of 2-4 : 1.", REV]], 39),

# ---- unfractionated heparin: kinetics, monitoring, indications (slides 35-36) ----------------------
Q("Unfractionated heparin in practice", IO_EDU, "education",
  "A patient asks why heparin cannot be sent home as a tablet. What is the reason?",
  [["It is not absorbed orally", "Correct. Unfractionated heparin is not absorbed from the gut, so it is given intravenously (immediate onset) or subcutaneously (1-2 hour delay). The oral anticoagulants are a different group of drugs."],
   ["It crosses the placenta", "Heparin does not cross the placenta or the blood-brain barrier and is not in breast milk; warfarin is the one that crosses the placenta. Heparin cannot be a tablet because it is not absorbed orally.", REV],
   ["It needs hepatic activation", "Hepatic activation is described for clopidogrel and prasugrel, not heparin. Heparin cannot be given by mouth because it is not absorbed; it is given intravenously or subcutaneously.", ADJ],
   ["It causes stomach ulcers", "Peptic ulcer disease and dyspepsia are listed side effects of the NSAIDs (nonsteroidal anti-inflammatory drugs), not the reason heparin is injected. Heparin is not absorbed orally, so it is given intravenously or subcutaneously.", ADJ]], 35),

Q("Unfractionated heparin in practice", IO_PROT, "drug choice",
  "A pregnant patient develops a deep vein thrombosis. Why is heparin chosen over warfarin?",
  [["Heparin does not cross the placenta", "Correct. Unfractionated heparin does not cross the placenta or the blood-brain barrier and is not found in breast milk. Warfarin crosses the placenta, is contraindicated in pregnancy and causes birth defects."],
   ["Heparin is absorbed better orally", "Heparin is not absorbed orally; it is given intravenously or subcutaneously, so oral absorption cannot be the reason. It is chosen in pregnancy because it does not cross the placenta, unlike warfarin, which does cross and can reach the fetus.", REV],
   ["Warfarin works faster in pregnancy", "Warfarin's antithrombotic effect takes 5-7 days in any patient, so it is not faster, and it crosses the placenta. Heparin is chosen in pregnancy because it does not cross the placenta, so the fetus is spared exposure to the anticoagulant.", REV],
   ["Heparin needs no monitoring", "Unfractionated heparin is monitored with the activated partial thromboplastin time (aPTT). The pregnancy advantage is that heparin does not cross the placenta, while warfarin does.", ADJ]], [35, 48]),

Q("Unfractionated heparin in practice", IO_ADME, "monitoring",
  "In which patients may the half-life of unfractionated heparin be prolonged?",
  [["Patients with cirrhosis or renal failure", "Correct. Unfractionated heparin has a dose-dependent half-life that may be increased in cirrhosis and renal failure. It is plasma protein bound and given intravenously or subcutaneously, so these patients need closer attention."],
   ["Patients who eat green leafy vegetables", "Green leafy vegetables supply vitamin K and decrease warfarin's action, but they do not change heparin, which works through antithrombin III. Heparin's dose-dependent half-life may be increased in cirrhosis and in renal failure.", ADJ],
   ["Patients with CYP2C9 variants", "CYP2C9 variants slow warfarin metabolism and cause warfarin sensitivity, a liver enzyme issue that does not apply to heparin. Heparin's dose-dependent half-life may rise in patients with cirrhosis or with renal failure.", ADJ],
   ["Patients taking aspirin", "Aspirin adds an antiplatelet effect on top of the anticoagulant, but it is not listed as prolonging heparin's half-life. Heparin's dose-dependent half-life may be increased in patients with cirrhosis and in renal failure.", ADJ]], 35),

Q("Monitoring", IO_PROT, "monitoring",
  "Which laboratory test is used to monitor an unfractionated heparin infusion?",
  [["Activated partial thromboplastin time", "Correct. Unfractionated heparin is monitored with the activated partial thromboplastin time (aPTT), expressed as a ratio of the patient's value to the normal control, with a therapeutic ratio of 1.5-2.5. The aPTT measures anti-factor IIa activity."],
   ["International normalized ratio", "The international normalized ratio (INR), calculated from the prothrombin time, is the test for warfarin. Unfractionated heparin is followed with the activated partial thromboplastin time (aPTT).", ADJ],
   ["Anti-factor Xa assay", "The anti-factor Xa assay is used for low molecular weight heparin in renal failure and at extremes of weight. Unfractionated heparin is followed with the activated partial thromboplastin time (aPTT).", ADJ],
   ["Hemoglobin every 3 months", "Hemoglobin every 3 months is the monitoring for erythropoiesis stimulating agents in anemia. An unfractionated heparin infusion is followed with the activated partial thromboplastin time (aPTT).", ADJ]], [36, 34, 41]),

Q("Monitoring", IO_PROT, "monitoring",
  "What is the therapeutic activated partial thromboplastin time (aPTT) ratio for unfractionated heparin?",
  [["1.5-2.5", "Correct. The activated partial thromboplastin time (aPTT) ratio is the patient's aPTT divided by the normal control, and the therapeutic ratio is 1.5-2.5. The test depends on the reagent and instrument used."],
   ["1.0", "A ratio of 1.0 means the patient's aPTT equals the normal control, that is, no anticoagulant effect. The therapeutic aPTT (activated partial thromboplastin time) ratio for heparin is 1.5-2.5.", REV],
   ["3.0-4.0", "A ratio of 3.0-4.0 is above the heparin target and implies excess anticoagulation with added bleeding risk. The therapeutic aPTT (activated partial thromboplastin time) ratio for unfractionated heparin is 1.5-2.5 times the control value.", REV],
   ["5.0", "Five is the international normalized ratio (INR) above which vitamin K1 is given for warfarin, not an aPTT (activated partial thromboplastin time) target. The heparin target ratio is 1.5-2.5.", ADJ]], 36),

Q("Monitoring", IO_PROT, "monitoring",
  "Why is the activated partial thromboplastin time (aPTT) NOT used to follow enoxaparin?",
  [["Enoxaparin has no effect on the aPTT", "Correct. Low molecular weight heparins such as enoxaparin have no effect on the activated partial thromboplastin time (aPTT), and monitoring is not done routinely; an anti-factor Xa assay is used in renal failure and at extremes of weight."],
   ["Enoxaparin is monitored with the INR", "The international normalized ratio (INR) is the warfarin test. Enoxaparin needs no routine monitoring, and when needed the anti-factor Xa assay is used, because it has no effect on the aPTT (activated partial thromboplastin time).", ADJ],
   ["Enoxaparin raises the aPTT too much", "That reverses the problem: enoxaparin has no effect on the aPTT (activated partial thromboplastin time), which is why the test cannot follow it. The anti-factor Xa assay is used when monitoring is needed.", REV],
   ["Enoxaparin is given by mouth", "Enoxaparin, a low molecular weight heparin, is given subcutaneously, not orally. It is not followed with the aPTT (activated partial thromboplastin time) because it has no effect on that test.", ADJ]], 41),

Q("Monitoring", IO_PROT, "monitoring",
  "A patient on enoxaparin has renal failure. Which test, if any, is used to check the anticoagulant effect?",
  [["Anti-factor Xa assay", "Correct. Monitoring of low molecular weight heparin is not done routinely, but an anti-factor Xa assay is used in renal failure and at extremes of weight. The dose is also reduced in renal failure and in the elderly."],
   ["Activated partial thromboplastin time", "Low molecular weight heparin has no effect on the activated partial thromboplastin time, which follows unfractionated heparin. In renal failure the enoxaparin effect is checked with an anti-factor Xa assay.", ADJ],
   ["International normalized ratio", "The international normalized ratio, calculated from the prothrombin time, follows warfarin rather than enoxaparin. For enoxaparin in renal failure or at extremes of weight, an anti-factor Xa assay is the test used to check the effect.", ADJ],
   ["No test, ever", "Monitoring of low molecular weight heparin is not routine, but it is done in specific cases, renal failure and extremes of weight among them. In those patients the effect is checked with an anti-factor Xa assay rather than the aPTT.", RULED]], 41),

Q("Unfractionated heparin in practice", IO_IND, "indication",
  "Which is a listed indication for unfractionated heparin?",
  [["Pulmonary embolism", "Correct. Unfractionated heparin is indicated for venous thrombosis, pulmonary embolism, myocardial infarction and coronary angioplasty, with monitoring by the activated partial thromboplastin time ratio, target 1.5-2.5."],
   ["Kidney disease anemia", "Anemia of chronic kidney disease is treated with erythropoiesis stimulating agents and iron. Unfractionated heparin is indicated for venous thrombosis, pulmonary embolism, myocardial infarction and coronary angioplasty.", ADJ],
   ["Dabigatran reversal", "Dabigatran bleeding is reversed with idarucizumab. Unfractionated heparin is an anticoagulant indicated for venous thrombosis, pulmonary embolism, myocardial infarction and coronary angioplasty.", ADJ],
   ["Heparin-induced thrombocytopenia", "Heparin-induced thrombocytopenia is caused BY heparin, which must be stopped immediately. Heparin's indications are venous thrombosis, pulmonary embolism, myocardial infarction and coronary angioplasty.", REV]], 36),

# ---- reversal and heparin-induced thrombocytopenia (slide 37) ---------------------------------------
Q("Reversal and heparin-induced thrombocytopenia", IO_PROT, "drug choice",
  "A patient on a heparin infusion develops major bleeding. Which drug reverses heparin?",
  [["Protamine sulfate", "Correct. Bleeding is the main toxicity of unfractionated heparin (major bleeding 1-5% intravenously), and it is reversed with protamine sulfate, which binds heparin. Stopping the infusion is also part of management."],
   ["Vitamin K1 (phytonadione)", "Vitamin K1 (phytonadione) reverses warfarin by giving the liver the substrate to make new clotting factors, which does nothing for heparin. Heparin is reversed with protamine sulfate, which binds the heparin molecule directly.", ADJ],
   ["Idarucizumab", "Idarucizumab is a monoclonal antibody against dabigatran, used for rapid reversal in dabigatran-treated patients who are bleeding. It has no action on heparin, which is reversed with protamine sulfate binding the drug.", ADJ],
   ["Andexanet alfa", "Andexanet alfa is a modified factor Xa designed to reverse bleeding from apixaban and rivaroxaban, the oral factor Xa inhibitors. Bleeding on a heparin infusion is reversed with protamine sulfate, which binds heparin.", ADJ]], 37),

Q("Reversal and heparin-induced thrombocytopenia", IO_MOA, "mechanism",
  "How does protamine sulfate reverse heparin?",
  [["It binds and neutralizes the drug", "Correct. Protamine sulfate reverses heparin bleeding by binding heparin, so heparin can no longer accelerate antithrombin III against thrombin and factor Xa. It is the antidote for unfractionated heparin when major bleeding occurs."],
   ["It supplies vitamin K", "Supplying vitamin K so the liver can make new clotting factors is how phytonadione reverses warfarin. Protamine sulfate works on heparin itself, binding it so that heparin can no longer accelerate antithrombin III.", MECH],
   ["It replaces clotting factors", "Replacing clotting factors describes fresh frozen plasma and prothrombin complex concentrate. Protamine sulfate supplies no factors; it works by binding heparin, so heparin can no longer accelerate antithrombin III.", MECH],
   ["It is an antibody to the drug", "An antibody targeted against the drug describes idarucizumab, the monoclonal antibody that reverses dabigatran. Protamine sulfate is not an antibody; it binds heparin directly so heparin can no longer accelerate antithrombin III.", MECH]], 37),

Q("Reversal and heparin-induced thrombocytopenia", IO_AE, "adverse effect",
  "On day 7 of a heparin infusion for pulmonary embolism, the platelet count drops sharply and a new thrombosis appears. What is the most likely cause?",
  [["Heparin-induced thrombocytopenia", "Correct. Heparin-induced thrombocytopenia appears 5-10 days after heparin is started: antibodies to heparin and platelet factor 4 activate platelets, so the count falls while new clots form. Heparin must be stopped immediately."],
   ["Expected heparin bleeding", "Bleeding is heparin's main toxicity, but it does not produce new thrombosis with a falling platelet count. A drop in platelets with clotting on day 7 is heparin-induced thrombocytopenia.", COMP],
   ["Warfarin skin necrosis", "Warfarin skin necrosis occurs in protein C or S deficiency during warfarin therapy, not on heparin alone. A platelet drop with new thrombosis 5-10 days into heparin is heparin-induced thrombocytopenia.", COMP],
   ["Thrombotic thrombocytopenic purpura", "Thrombotic thrombocytopenic purpura is a rare adverse effect listed for clopidogrel. On day 7 of heparin, a falling platelet count with new clots points to heparin-induced thrombocytopenia.", COMP]], 37),

Q("Reversal and heparin-induced thrombocytopenia", IO_TOX, "adverse effect",
  "What causes heparin-induced thrombocytopenia?",
  [["Antibodies to heparin and platelet factor 4", "Correct. In heparin-induced thrombocytopenia, antibodies form against heparin and platelet factor 4 and activate platelets, typically 5-10 days after therapy starts. The platelets are consumed in clots, which is why thrombosis accompanies the low count."],
   ["Irreversible acetylation of platelet enzymes", "Irreversible acetylation of cyclooxygenase is aspirin's mechanism and lowers platelet function rather than the count. Heparin-induced thrombocytopenia is caused by antibodies to heparin and platelet factor 4 that activate platelets.", MECH],
   ["Depletion of protein C", "Early depletion of protein C causes the initial hypercoagulable state of warfarin. Heparin-induced thrombocytopenia is antibody driven: antibodies to heparin and platelet factor 4 activate platelets.", ADJ],
   ["Direct marrow suppression by heparin", "Heparin is not described as suppressing the bone marrow. The thrombocytopenia comes from antibodies against heparin and platelet factor 4 that activate platelets, so the count falls while thrombosis can still occur.", MECH]], 37),

Q("Reversal and heparin-induced thrombocytopenia", IO_PROT, "drug choice",
  "Heparin-induced thrombocytopenia is diagnosed and heparin is stopped. Which anticoagulant is listed to give next?",
  [["Argatroban", "Correct. After heparin is discontinued, heparin-induced thrombocytopenia is treated with lepirudin, argatroban or danaparoid. Low molecular weight heparin and warfarin are avoided until the thrombosis resolves."],
   ["Enoxaparin", "Enoxaparin is a low molecular weight heparin, which may also cause heparin-induced thrombocytopenia and is to be avoided until the thrombosis resolves. Argatroban, lepirudin or danaparoid is given instead.", RULED],
   ["Warfarin", "Warfarin is to be avoided until the thrombosis of heparin-induced thrombocytopenia resolves, so it is not the drug given next. The listed choices once heparin is stopped are lepirudin, argatroban or danaparoid.", RULED],
   ["Protamine sulfate", "Protamine sulfate reverses heparin bleeding by binding heparin; it is not an anticoagulant and does not treat the clots of heparin-induced thrombocytopenia. Argatroban, lepirudin or danaparoid is given instead.", ADJ]], 37),

Q("Reversal and heparin-induced thrombocytopenia", IO_CONTRA, "contraindication",
  "In a patient with heparin-induced thrombocytopenia, which drugs should be avoided until the thrombosis resolves?",
  [["Enoxaparin and warfarin", "Correct. Heparin is stopped immediately and lepirudin, argatroban or danaparoid is given; low molecular weight heparin (such as enoxaparin) and warfarin are avoided until the thrombosis resolves. Low molecular weight heparin can itself cause heparin-induced thrombocytopenia."],
   ["Lepirudin and argatroban", "Lepirudin and argatroban are the treatment, not the drugs to avoid: both are direct thrombin inhibitors used in heparin-induced thrombocytopenia. Low molecular weight heparin and warfarin are avoided.", REV],
   ["Danaparoid and lepirudin", "Danaparoid and lepirudin are on the list of drugs given for heparin-induced thrombocytopenia. The drugs to avoid until the thrombosis resolves are low molecular weight heparin and warfarin.", REV],
   ["Argatroban and danaparoid", "Argatroban and danaparoid are the drugs given after heparin is stopped, so they are not the ones to avoid. Avoid low molecular weight heparin, such as enoxaparin, and warfarin until the thrombosis of heparin-induced thrombocytopenia resolves.", REV]], [37, 38]),

# ---- low molecular weight heparin (slides 38-41) -----------------------------------------------------
Q("Low molecular weight heparin", IO_CLASS, "class",
  "Which drug is a low molecular weight heparin?",
  [["Enoxaparin", "Correct. Enoxaparin, dalteparin and tinzaparin are the low molecular weight heparins: chemically or enzymatically derived fragments about one third the size of unfractionated heparin, and the preparations are not equivalent."],
   ["Fondaparinux", "Fondaparinux is a synthetic pentasaccharide based on heparin's antithrombin-binding region, a selective factor Xa inhibitor, not a low molecular weight heparin. Enoxaparin is one.", MECH],
   ["Argatroban", "Argatroban is a direct thrombin inhibitor used in heparin-induced thrombocytopenia and cleared by the liver. Enoxaparin, dalteparin and tinzaparin are the low molecular weight heparins.", MECH],
   ["Bivalirudin", "Bivalirudin is an intravenous direct thrombin inhibitor based on hirudin, used in coronary angioplasty. The low molecular weight heparins are enoxaparin, dalteparin and tinzaparin.", MECH]], 38),

Q("Low molecular weight heparin", IO_CONTRA, "contraindication",
  "In which patients should the low molecular weight heparin dose be reduced?",
  [["Renal failure and the elderly", "Correct. Low molecular weight heparin is given subcutaneously and the dose is reduced in renal failure and in the elderly; in renal failure and extremes of weight an anti-factor Xa assay can check the effect."],
   ["Patients with high vitamin K intake", "Vitamin K intake changes warfarin's effect, because warfarin blocks the vitamin K-dependent clotting factors; it does not alter low molecular weight heparin. Its dose is reduced in renal failure and in the elderly.", ADJ],
   ["Patients with CYP2C9 variants", "CYP2C9 variants affect warfarin's liver metabolism and cause warfarin sensitivity, which has no bearing on low molecular weight heparin. Its dose is reduced in renal failure and in the elderly instead.", ADJ],
   ["Patients with gout", "Gout matters for ticagrelor, which raises uric acid, and has no listed bearing on low molecular weight heparin dosing. The low molecular weight heparin dose is reduced in renal failure and in the elderly.", ADJ]], 41),

Q("Low molecular weight heparin", IO_AE, "adverse effect",
  "How does the toxicity of low molecular weight heparin compare with that of unfractionated heparin, including heparin-induced thrombocytopenia (HIT)?",
  [["Less bleeding, but it may cause HIT", "Correct. Low molecular weight heparin causes less bleeding than unfractionated heparin but may still cause heparin-induced thrombocytopenia (HIT), which is why it is avoided once HIT has occurred and the thrombosis has not resolved."],
   ["More bleeding, and no HIT", "Both halves are reversed: low molecular weight heparin causes LESS bleeding than unfractionated heparin, and it may still cause heparin-induced thrombocytopenia (HIT), so it is avoided after HIT until the thrombosis resolves.", REV],
   ["The same bleeding, with no HIT", "Low molecular weight heparin is listed with less bleeding than heparin, and it may cause heparin-induced thrombocytopenia (HIT); fondaparinux is the one with a low incidence of HIT.", ADJ],
   ["More bleeding, but it may cause HIT", "Only the heparin-induced thrombocytopenia (HIT) half is right: low molecular weight heparin may cause HIT and is avoided after HIT until the thrombosis resolves. The bleeding half is reversed, because it is listed with LESS bleeding than unfractionated heparin.", REV]], [41, 37]),

Q("Low molecular weight heparin", IO_EDU, "education",
  "A patient going home on enoxaparin after hip surgery asks how it is given. What is the correct teaching?",
  [["A subcutaneous injection", "Correct. Low molecular weight heparin such as enoxaparin is given subcutaneously as a fixed or weight-adjusted dose, and routine monitoring is not needed, which makes it practical outside the hospital."],
   ["A tablet taken with food", "Enoxaparin is not an oral drug; the oral anticoagulants are warfarin, dabigatran, rivaroxaban, apixaban and edoxaban. Enoxaparin is given as a subcutaneous injection, without routine laboratory monitoring.", ADJ],
   ["A continuous intravenous drip", "A continuous intravenous infusion, adjusted by the activated partial thromboplastin time, describes unfractionated heparin in the hospital. Enoxaparin is given as a subcutaneous injection and needs no routine monitoring.", ADJ],
   ["An intramuscular injection", "Intramuscular injection is not a route for low molecular weight heparin. Enoxaparin is given as a subcutaneous injection, and outside renal failure or extremes of weight it needs no routine monitoring.", ADJ]], 41),

# ---- fondaparinux (slide 42) --------------------------------------------------------------------------
Q("Fondaparinux", IO_MOA, "mechanism",
  "What is fondaparinux?",
  [["A synthetic selective factor Xa inhibitor", "Correct. Fondaparinux is a synthetic pentasaccharide based on the antithrombin-binding region of heparin; it is a selective factor Xa inhibitor given subcutaneously once daily, with no monitoring needed."],
   ["A low molecular weight heparin fragment", "Low molecular weight heparins are chemically or enzymatically derived heparin fragments, such as enoxaparin. Fondaparinux is synthetic, a pentasaccharide that selectively inhibits factor Xa.", MECH],
   ["An oral direct thrombin inhibitor", "The oral direct thrombin inhibitor is dabigatran, reversed by idarucizumab. Fondaparinux is not oral and does not target thrombin; it is a subcutaneous, synthetic selective factor Xa inhibitor.", MECH],
   ["A modified version of factor Xa", "A modified factor Xa is andexanet alfa, the reversal agent for apixaban and rivaroxaban bleeding. Fondaparinux is the opposite kind of drug: a synthetic pentasaccharide that selectively inhibits factor Xa.", MECH]], 42),

Q("Fondaparinux", IO_CONTRA, "contraindication",
  "Fondaparinux is being considered for venous thrombosis prophylaxis. Which patient feature rules it out?",
  [["Renal failure", "Correct. Fondaparinux, the synthetic selective factor Xa inhibitor, is not used in renal failure. It is given subcutaneously once daily, needs no monitoring and has a low incidence of heparin-induced thrombocytopenia."],
   ["A history of heparin-induced thrombocytopenia", "Fondaparinux has a LOW incidence of heparin-induced thrombocytopenia, so that history does not rule it out. The feature that does is renal failure: fondaparinux is not used in patients whose kidneys are failing.", REV],
   ["Recent knee replacement", "Knee and hip replacement are listed indications for fondaparinux prophylaxis, so recent knee surgery is a reason to use it, not to avoid it. The patient feature that rules it out is renal failure.", REV],
   ["Pulmonary embolism", "Pulmonary embolism is a listed indication for fondaparinux, along with hip and knee replacement prophylaxis. The patient feature that rules it out is renal failure, in which fondaparinux is not used.", REV]], 42),

Q("Fondaparinux", IO_IND, "indication",
  "Which use is a listed indication for fondaparinux?",
  [["Knee or hip replacement", "Correct. Fondaparinux is used for knee and hip replacement, pulmonary embolism and venous thrombosis. It is a once-daily subcutaneous selective factor Xa inhibitor with no monitoring and a low incidence of heparin-induced thrombocytopenia."],
   ["Coronary angioplasty with heparin", "Coronary angioplasty is a use of bivalirudin, unfractionated heparin and the glycoprotein IIb/IIIa blockers. Fondaparinux is listed for knee and hip replacement, pulmonary embolism and venous thrombosis.", ADJ],
   ["Reversal of factor Xa inhibitors", "Reversing factor Xa inhibitors is the job of prothrombin complex concentrate and andexanet alfa; fondaparinux is itself a factor Xa inhibitor. It is used for knee or hip replacement.", REV],
   ["Anemia of chronic kidney disease", "Anemia of chronic kidney disease is treated with erythropoiesis stimulating agents and iron. Fondaparinux is listed for knee and hip replacement, pulmonary embolism and venous thrombosis.", ADJ]], 42),

Q("Fondaparinux", IO_PROT, "drug choice",
  "Which injectable anticoagulant is listed with a LOW incidence of heparin-induced thrombocytopenia?",
  [["Fondaparinux", "Correct. Fondaparinux, a synthetic pentasaccharide that selectively inhibits factor Xa, has a low incidence of heparin-induced thrombocytopenia; unfractionated heparin causes it and low molecular weight heparin may cause it."],
   ["Enoxaparin", "Enoxaparin is a low molecular weight heparin, which may cause heparin-induced thrombocytopenia and is avoided once it occurs. The injectable listed with a low incidence is fondaparinux.", RULED],
   ["Unfractionated heparin", "Unfractionated heparin is the classic cause of heparin-induced thrombocytopenia, which appears 5-10 days after it is started. Fondaparinux, a synthetic factor Xa inhibitor, is the one listed with a low incidence.", REV],
   ["Dalteparin", "Dalteparin is a low molecular weight heparin, a group that may still cause heparin-induced thrombocytopenia and is avoided once it occurs. Fondaparinux, a synthetic factor Xa inhibitor, has the low incidence.", RULED]], [42, 41]),

# ---- the cascade and the tests (slides 30-31, 34) --------------------------------------------------------
Q("The cascade and the tests", IO_PROT, "monitoring",
  "On the coagulation cascade, which pathway does the activated partial thromboplastin time (aPTT) reflect?",
  [["The intrinsic pathway", "Correct. On the coagulation cascade the activated partial thromboplastin time (aPTT) sits on the intrinsic side (factors XII, XI, IX, VIII) and the prothrombin time (PT) on the extrinsic side (tissue factor and factor VII), both feeding the common pathway."],
   ["The extrinsic pathway", "The extrinsic pathway, started by tissue factor and factor VII, is reflected by the prothrombin time (PT), the basis of the warfarin INR (international normalized ratio). The aPTT (activated partial thromboplastin time) reflects the intrinsic pathway.", ADJ],
   ["Fibrinolysis by plasmin", "Fibrinolysis is clot breakdown by plasmin, which follows clot formation and is not what the aPTT (activated partial thromboplastin time) measures. The aPTT reflects the intrinsic pathway, the side heparin monitoring follows.", STAGE],
   ["Platelet aggregation", "Platelet aggregation through glycoprotein IIb/IIIa is the target of antiplatelet drugs and is not measured by the aPTT (activated partial thromboplastin time), which reflects the intrinsic clotting pathway.", MECH]], [30, 31, 50, 36]),
]

# Held after review (2026-11-27): still flagged by the audit after its repair, so held, not padded.
HELD_AFTER_REVIEW = [
 "On the coagulation cascade, which pathway does the activated partial thromboplastin time (aPTT) reflect?",
 "Which laboratory test is used to monitor an unfractionated heparin infusion?"
]
_n = len(QUESTIONS)
QUESTIONS = [x for x in QUESTIONS if x["q"] not in HELD_AFTER_REVIEW]
assert len(QUESTIONS) == _n - len(HELD_AFTER_REVIEW), "a held stem no longer matches"
