# -*- coding: utf-8 -*-
"""Arcade decks for Pharmacology I Exam 3, Lecture 12 (Hematologic Medications.pptx), drafted 2026-11-27.

Imported by add_pharm_e3_arcade.py next to the Lecture 9 to 11 modules. Six decks, one per topic of the build
(hemostasis, aspirin and the anti-inflammatories; ADP receptor and glycoprotein IIb/IIIa blockers; heparins,
fondaparinux and direct thrombin inhibitors; warfarin; the oral anticoagulants and their reversal agents; anemia
drugs). Atomic question -> short answer cards per [[arcade_content_policy]], slide facts only (the deck has no speaker
notes; picture-slide text read by eye is in tools/pharm_e3/ocr.json under "L12"), no doses, US spelling, abbreviations
written out (aPTT, PT and INR are spelled out at first use in each deck's cards).

Same contract as Lectures 9 to 11: every card is written with C(deck, question, answer, slide(s), verify...) and the
adder PROVES each verify substring is on the cited Lecture 12 slide (pharm_e3_lib.slide_text("L12", n)). No recording
quotes are carried (tf stays empty; no Whisper transcript of Lecture 12 exists yet).

KEYED AS SAID ALOUD: the target INR is 2 to 3 for most patients (slide 50 prints 2-3.5; the card says both), and
ticagrelor is not asked about "hepatic activation" (struck out live). Deliberately NOT carried: every dose (the aspirin
figure, the edoxaban dose cut), prodrug status as an answer, bare percentages and half-lives as answers, abciximab
humanized against chimeric, the whole cascade flowchart, the sulfamethoxazole/trimethoprim aside (not on a slide).

NOT YET IN arcade.js until the integrator runs `python3 tools/add_pharm_e3_arcade.py` (and adds A12.DECKS to DECKS).
"""
REG = []     # (deck id, question, [(slide, [verify])], [quotes])


def C(deck, q, a, slide, verify=(), tf=()):
    pairs = [(slide, list(verify))] if isinstance(slide, int) else [(s, list(v)) for s, v in slide]
    REG.append((deck, q, pairs, list(tf)))
    return (q, a)


BLOOD_ICON = '<path d="M12 3s6 7 6 11a6 6 0 0 1-12 0c0-4 6-11 6-11z"/><path d="M9 14h6M12 11v6"/>'

PLT, ADP, HEP = "pharm-hm-plt", "pharm-hm-adp", "pharm-hm-hep"
WARF, DOAC, ANEM = "pharm-hm-warf", "pharm-hm-doac", "pharm-hm-anem"

DECKS = [
 (PLT, "Hemostasis, Aspirin &amp; the Anti-Inflammatories", "accent1", BLOOD_ICON, [
  C(PLT, "What are the four steps of hemostasis?", "Vasospasm, platelet plug, fibrin clot, fibrinolysis.", 5, ["1 Vasospasm", "2 Platelet plug formation", "3 Fibrin clot formation", "4 Fibrinolysis"]),
  C(PLT, "Which enzyme breaks down fibrin into split products?", "Plasmin.", [(5, ["Plasminogen to Plasmin", "Fibrin to Split products"]), (8, ["Plasmin – digests fibrin"])]),
  C(PLT, "What does thrombomodulin do?", "Binds thrombin; the complex activates protein C, which inactivates factors V and VIII.", 7, ["Thrombomodulin on surface of cells binds thrombin", "activates protein C inactivates factors V and VIII"]),
  C(PLT, "How much does heparin boost antithrombin III?", "100- to 1000-fold, to inactivate factors XII, XI, X and IX.", 7, ["activates 100-1000 fold to inactivate factors XII, XI, X and IX"]),
  C(PLT, "What does prostacyclin do to platelets?", "It inhibits platelet activation.", 8, ["Prostacyclin (PGI2) – inhibits platelet activation"]),
  C(PLT, "What does thromboxane A2 do to platelets?", "It stimulates platelet activation.", 8, ["Thromboxane A2 (TXA2) – stimulates platelet activation"]),
  C(PLT, "Which platelet glycoprotein binds von Willebrand factor?", "Glycoprotein Ib.", 11, ["Glycoprotein Ib (GP1b) binds Von Willebrand factor"]),
  C(PLT, "What exposes glycoprotein IIb/IIIa on the platelet?", "Adenosine diphosphate (ADP) and thromboxane A2, which change its shape.", 11, ["ADP, TXA2 cause conformational change exposing GPIIb/IIIa"]),
  C(PLT, "What binds glycoprotein IIb/IIIa to cross-link the platelet plug?", "Fibrinogen.", 12, ["Fibrinogen binds GPIIb/IIIa cross linking platelet plug"]),
  C(PLT, "Which receptors does ADP activate on platelets?", "P2Y1 and P2Y12.", 12, ["ADP activates P2Y1/P2Y12 receptors"]),
  C(PLT, "How does aspirin act on cyclooxygenase?", "It irreversibly acetylates the COX enzymes, both COX-1 and COX-2.", [(15, ["Aspirin irreversibly acetylates COX enzymes"]), (18, ["Acetylates both COX1 and COX2"])]),
  C(PLT, "How long does aspirin block thromboxane A2?", "For the life of the platelet, 7 to 10 days.", 15, ["Inhibits TXA2 for life of platelet (7-10 days)"]),
  C(PLT, "Why do higher aspirin doses limit its antiplatelet effect?", "They also inhibit prostacyclin.", 15, ["Higher doses inhibit PGI2 -limit activity"]),
  C(PLT, "What do COX-2 inhibitors block, and spare?", "They block prostacyclin and not thromboxane A2.", 18, ["COX 2 inhibitors block PGI2 and not TXA2"]),
  C(PLT, "How do the other anti-inflammatories differ from aspirin on platelets?", "Reversible inhibitors with very little platelet inhibitory activity.", 19, ["Reversible inhibitors - very little platelet inhibitory activity"]),
  C(PLT, "How long does ibuprofen inhibit cyclooxygenase?", "24 hours.", 19, ["Ibuprofen, Diflunisal – 24 hrs"]),
  C(PLT, "Which gastrointestinal effects do aspirin and the anti-inflammatories cause?", "Dyspepsia, reflux, peptic ulcer disease and gastrointestinal bleeding.", 20, ["Dyspepsia", "GERD", "PUD", "Bleeding - GI"]),
 ]),

 (ADP, "ADP Receptor &amp; Glycoprotein IIb/IIIa Blockers", "accent2", BLOOD_ICON, [
  C(ADP, "How do the ADP receptor blockers work?", "They inhibit adenosine diphosphate (ADP) binding to platelet receptors.", 21, ["Inhibit ADP binding to platelet receptors"]),
  C(ADP, "Why does blocking one ADP receptor type limit activation?", "Both P2Y1 and P2Y12 are needed for complete platelet activation.", 21, ["Activation of both receptors types needed for complete platelet activation"]),
  C(ADP, "Which drugs are the ADP receptor blockers?", "Clopidogrel, ticagrelor and prasugrel.", 22, ["Clopidogrel (Plavix®)", "Ticagrelor (Brilinta)", "Prasugrel (Effient)"]),
  C(ADP, "How long do ADP receptor blockers take to work?", "2 to 3 days for a clinical effect; maximal at 8 to 11 days.", 22, ["Delayed 2-3 days for clinical effect", "maximal effect 8-11 days"]),
  C(ADP, "Why is a loading dose given with clopidogrel?", "Its antiplatelet effect is otherwise delayed by days.", [(22, ["Delayed 2-3 days for clinical effect"]), (23, ["Loading dose"])]),
  C(ADP, "Which drug do ADP receptor blockers act synergistically with?", "Aspirin.", 22, ["Synergistic with ASA"]),
  C(ADP, "What are the indications for the ADP receptor blockers?", "Prevent stroke, myocardial infarction, peripheral artery disease events and angioplasty clots.", 22, ["Indications – prevent stroke, MI, peripheral artery disease, angioplasty"]),
  C(ADP, "Which rare blood disorder is listed for clopidogrel?", "Thrombotic thrombocytopenic purpura.", 23, ["Thrombotic thrombocytopenic purpura"]),
  C(ADP, "Why are prasugrel and ticagrelor recommended over clopidogrel?", "They inhibit platelets more.", [(24, ["Recommended over clopidogrel due to more platelet inhibition"]), (25, ["Recommended over clopidogrel due to more platelet inhibition"])]),
  C(ADP, "Which adverse effects are listed for prasugrel?", "Hypertension, headache, hyperlipidemia and bleeding risk.", 24, ["Hypertension", "Headache", "Hyperlipidemia", "Bleeding risk"]),
  C(ADP, "Which adverse effects are listed for ticagrelor?", "Increased uric acid, major bleeding and dyspnea.", 25, ["Increased uric acid", "Major bleeding", "Dyspnea"]),
  C(ADP, "Which glycoprotein IIb/IIIa blocker is a monoclonal antibody?", "Abciximab.", 26, ["Abciximab (ReoPro®)", "monoclonal antibody"]),
  C(ADP, "How long does abciximab stay bound after its infusion stops?", "18 to 24 hours.", 26, ["stays bound 18-24 hrs after infusion stopped"]),
  C(ADP, "Why is repeated abciximab use questionable?", "It is immunogenic: some patients develop antibodies.", 26, ["Immunogenic", "develop antibodies", "Repeated use ?"]),
  C(ADP, "What is eptifibatide?", "A peptide inhibitor of fibrinogen binding to glycoprotein IIb/IIIa, given by infusion.", 27, ["Peptide inhibitor of fibrinogen binding to PGIIb/IIIa"]),
  C(ADP, "When is eptifibatide used?", "Acute coronary events and angioplasty, with aspirin and heparin.", 27, ["Acute coronary events and angioplasty", "with ASA and heparin"]),
  C(ADP, "How is tirofiban eliminated?", "Renally.", 28, ["Non-peptide inhibitor, renal elimination"]),
  C(ADP, "Which heart-rate effect is listed for tirofiban?", "Bradycardia.", 28, ["Bradycardia"]),
  C(ADP, "Do two glycoprotein IIb/IIIa blockers together give synergy?", "No; synergy needs different mechanisms, such as one plus aspirin.", [(26, ["Angioplasty with ASA and heparin"]), (27, ["with ASA and heparin"])]),
 ]),

 (HEP, "Heparins, Fondaparinux &amp; Direct Thrombin Inhibitors", "accent3", BLOOD_ICON, [
  C(HEP, "Which test measures the intrinsic pathway?", "The activated partial thromboplastin time (aPTT).", 31, ["Intrinsic system", "(aPTT)"]),
  C(HEP, "Which test measures the extrinsic pathway?", "The prothrombin time (PT).", 31, ["Extrinsic system", "(PT)"]),
  C(HEP, "Which natural anticoagulant inactivates thrombin and factor Xa?", "Antithrombin III.", [(7, ["Antithrombin III - circulating", "Binds thrombin and inactivates"]), (31, ["Antithrombin III"])]),
  C(HEP, "How does unfractionated heparin work?", "A platform binding antithrombin and thrombin together, raising inhibition 1000-fold.", 33, ["Heparin provides platform for binding of thrombin to antithrombin", "Increases inhibitory activity 1000 fold"]),
  C(HEP, "Which factors does unfractionated heparin inactivate?", "Both factor Xa and thrombin (factor IIa).", 34, ["Activated factor Xa becomes Inactivated factor Xa", "Activated factor IIa (thrombin) becomes Inactivated factor IIa"]),
  C(HEP, "Is heparin absorbed orally?", "No; it is given intravenously or subcutaneously.", 35, ["Not absorbed, given IV or SubQ"]),
  C(HEP, "Does heparin cross the placenta?", "No; nor the blood-brain barrier, and it is not in breast milk.", 35, ["Doesn’t cross placenta or BBB, not in breast milk"]),
  C(HEP, "Which lab monitors unfractionated heparin?", "The activated partial thromboplastin time (aPTT); therapeutic ratio 1.5 to 2.5.", 36, ["aPTT (activated Partial Thromboplastin Time)", "Therapeutic ratio 1.5 – 2.5"]),
  C(HEP, "What reverses heparin?", "Protamine sulfate, which binds heparin.", 37, ["Reversed with protamine sulfate (binds heparin)"]),
  C(HEP, "When does heparin-induced thrombocytopenia appear?", "5 to 10 days after starting therapy.", 37, ["5-10 days after initiation of therapy"]),
  C(HEP, "What causes heparin-induced thrombocytopenia?", "Antibodies to heparin and platelet factor 4 that activate platelets.", 37, ["Antibodies to heparin and platelet factor 4, activate platelets"]),
  C(HEP, "Which drugs replace heparin in heparin-induced thrombocytopenia?", "Lepirudin, argatroban or danaparoid.", 37, ["Give Lepirudin, Argatroban, Danaparoid"]),
  C(HEP, "Which anticoagulants are avoided in heparin-induced thrombocytopenia until the clot resolves?", "Low molecular weight heparin and warfarin.", 37, ["Avoid LMW heparin and warfarin until thrombosis resolves"]),
  C(HEP, "Which factor do low molecular weight heparins mainly inhibit?", "Factor Xa; minimal effect on thrombin.", [(39, ["LMWH’s minimal effect on thrombin (IIa)", "Both inhibit factor Xa to same extent"])]),
  C(HEP, "Do low molecular weight heparins affect the aPTT?", "No.", 41, ["No effect on aPTT"]),
  C(HEP, "When is an anti-factor Xa level checked on low molecular weight heparin?", "In renal failure and at extremes of weight.", 41, ["Anti-factor Xa assay in renal failure and extremes of weight"]),
  C(HEP, "In whom is the low molecular weight heparin dose lowered?", "Renal failure and the elderly.", 41, ["↓ dose in renal failure and elderly"]),
  C(HEP, "Can low molecular weight heparin cause heparin-induced thrombocytopenia?", "Yes, although it causes less bleeding than heparin.", 41, ["Less bleeding than heparin", "May cause HIT"]),
  C(HEP, "What is fondaparinux?", "A synthetic pentasaccharide that selectively inhibits factor Xa, with no monitoring.", 42, ["Synthetic penta-saccharide", "Selective Xa inhibitor, no monitoring"]),
  C(HEP, "In which patients is fondaparinux not used?", "Patients in renal failure.", 42, ["Not used in renal failure"]),
  C(HEP, "Where do the direct thrombin inhibitors come from?", "Hirudin, from the salivary glands of the medicinal leech.", 43, ["Based on Hirudin, natural product from salivary glands of medicinal leech"]),
  C(HEP, "Which direct thrombin inhibitor is used in coronary angioplasty?", "Bivalirudin.", 43, ["Bivalirudin (Angiomax®) Coronary angioplasty"]),
  C(HEP, "Which direct thrombin inhibitor is cleared by the liver?", "Argatroban.", 43, ["Argatroban (Acova®) Used in HIT", "hepatic excretion"]),
 ]),

 (WARF, "Warfarin", "accent4", BLOOD_ICON, [
  C(WARF, "What is warfarin's mechanism?", "A vitamin K antagonist that inhibits vitamin K epoxide reductase.", 45, ["Vitamin K antagonist", "Warfarin inhibits Vitamin K epoxide reductase"]),
  C(WARF, "Which clotting proteins depend on reduced vitamin K?", "Factors II, VII, IX and X, and proteins C and S.", 45, ["Factors II, VII, IX, X, prot C and S synthesized in liver and require reduced vitamin K"]),
  C(WARF, "Why is warfarin's onset delayed?", "It has no effect on clotting factors already made.", 46, ["No effect on existing carboxylated factors", "Delay in onset"]),
  C(WARF, "How long until warfarin's antithrombotic effect?", "5 to 7 days.", 47, ["Antithrombotic effect 5-7 days"]),
  C(WARF, "Why is warfarin briefly hypercoagulable at the start?", "Protein C is depleted first, in the first 24 to 48 hours.", 47, ["Initial hyper-coagulable state for first 24 -48 hrs due to depletion of protein C"]),
  C(WARF, "How is the early hypercoagulable state covered in high-risk patients?", "With heparin.", 47, ["cover with heparin in high risk patients"]),
  C(WARF, "How much warfarin is protein bound?", "99 percent, to albumin.", 48, ["Highly protein bound (99%) to albumin"]),
  C(WARF, "Which enzyme metabolizes S-warfarin?", "CYP2C9.", 48, ["S- warfarin CYP2C9"]),
  C(WARF, "Can warfarin be used in pregnancy?", "No; it crosses the placenta and is contraindicated.", 48, ["Crosses placenta – CI in pregnancy"]),
  C(WARF, "Which foods reduce warfarin's effect?", "Vitamin K foods: green leafy vegetables such as kale and spinach.", 49, ["vitamin K (green leafy vegetables)", "Kale", "Spinach"]),
  C(WARF, "How do antibiotics raise warfarin's effect?", "They cut the vitamin K made by gut bacteria.", 49, ["Vitamin K, decrease due to antibiotics", "gut bacteria important source of Vitamin K"]),
  C(WARF, "Which enzyme's inhibitors raise warfarin's effect?", "CYP2C9; its inhibitors raise the bleeding risk.", 49, ["CYP2C9 inhibition"]),
  C(WARF, "Which lab monitors warfarin?", "The prothrombin time (PT) and the international normalized ratio (INR).", 50, ["PT (prothrombin time) and INR (International Normalized ratio)"]),
  C(WARF, "Why is the INR used instead of the raw prothrombin time?", "The prothrombin time varies from lab to lab; the INR normalizes it.", 50, ["PT varies from lab to lab", "INR calculated value that normalizes PT"]),
  C(WARF, "What is the target INR for most patients on warfarin?", "2 to 3 (printed as 2-3.5; corrected aloud).", 50, ["Target INR 2-3.5"]),
  C(WARF, "Which patients need a higher INR?", "High-risk patients such as those with mechanical heart valves.", 51, ["Higher levels in high risk patients", "Mechanical heart valves"]),
  C(WARF, "What causes warfarin sensitivity?", "CYP2C9 alleles with much less efficient metabolism.", 51, ["CYP2C9 alleles (much less efficient metabolism)"]),
  C(WARF, "What does an INR over 4 raise the risk of?", "Intracranial hemorrhage.", 52, ["INR > 4: increase cranial hemorrhage"]),
  C(WARF, "What is given for an INR over 5?", "Vitamin K1 (phytonadione).", 52, ["INR > 5: give Vitamin K1 (Phytonadione)"]),
  C(WARF, "What is given for serious bleeding on warfarin at any INR?", "Fresh frozen plasma plus vitamin K.", 52, ["Serious bleeding at any INR: fresh frozen plasma + Vitamin K"]),
  C(WARF, "Which skin reaction can warfarin cause?", "Skin necrosis in protein C or S deficiency.", 52, ["Skin necrosis in protein C or S deficiency"]),
 ]),

 (DOAC, "Oral Anticoagulants &amp; Reversal Agents", "accent5", BLOOD_ICON, [
  C(DOAC, "What are warfarin's drawbacks?", "Highly diet dependent, frequent monitoring and multiple drug interactions.", 53, ["Highly diet dependent", "Frequent monitoring", "Multiple drug interactions"]),
  C(DOAC, "What is warfarin's advantage over the newer oral anticoagulants?", "It is easily reversible.", 53, ["Easily reversible"]),
  C(DOAC, "Which class is dabigatran?", "An oral direct thrombin inhibitor.", 54, ["Oral direct thrombin inhibitor"]),
  C(DOAC, "What are the uses of the oral anticoagulants?", "Deep vein thrombosis, pulmonary embolism and atrial fibrillation.", [(54, ["Uses: DVT, PE, atrial fibrillation"]), (56, ["Uses: DVT, atrial fibrillation, PE"])]),
  C(DOAC, "Which gastrointestinal effects does dabigatran cause?", "Gastritis and dyspepsia.", 54, ["Gastritis, dyspepsia"]),
  C(DOAC, "How is dabigatran cleared?", "Renally; it is dialyzable and adjusted for creatinine clearance.", 54, ["Renally excreted", "Dialyzable, requires dose adjustment for CrCl"]),
  C(DOAC, "What reverses dabigatran?", "Idarucizumab (Praxbind), a monoclonal antibody against it.", [(54, ["Idarucizumab (Praxbind)"]), (55, ["Monoclonal antibody targeted against dabigatran"])]),
  C(DOAC, "When is idarucizumab given?", "Emergency surgery or uncontrolled bleeding.", 55, ["Emergency surgery", "Uncontrolled bleeding"]),
  C(DOAC, "Why consider another anticoagulant after idarucizumab?", "Clotting risk increases once it is given.", 55, ["Coagulation risks increases once given", "Consider alternative anticoagulation"]),
  C(DOAC, "Which serious adverse reaction is listed for idarucizumab?", "Anaphylaxis.", 55, ["anaphylaxis"]),
  C(DOAC, "Which class are rivaroxaban, apixaban and edoxaban?", "Oral factor Xa inhibitors.", [(56, ["Oral factor Xa inhibitor"]), (57, ["Oral factor Xa inhibitor"]), (58, ["Oral factor Xa inhibitor"])]),
  C(DOAC, "Do the oral anticoagulants need routine monitoring?", "No.", [(54, ["No routine monitoring"]), (56, ["No routine monitoring needed"])]),
  C(DOAC, "What reverses bleeding on rivaroxaban, apixaban or edoxaban?", "Prothrombin complex concentrate.", [(56, ["reversed with prothrombin complex concentrate (PCC)"]), (57, ["reversed with prothrombin complex concentrate (PCC)"])]),
  C(DOAC, "Which oral factor Xa inhibitor is a P-glycoprotein substrate metabolized by CYP3A4?", "Apixaban.", 57, ["P-glycoprotein substrate", "Metabolized by CYP3A4"]),
  C(DOAC, "Which oral anticoagulant is avoided in atrial fibrillation when creatinine clearance exceeds 95 mL/min?", "Edoxaban, because of an increased stroke risk.", 58, ["CrCl > 95 mL/min", "Increased risk of stroke"]),
  C(DOAC, "What is andexanet alfa?", "A modified factor Xa that reverses apixaban and rivaroxaban bleeding.", 59, ["Modified version of Factor Xa", "Designed to reverse bleeding due to apixaban and rivaroxaban"]),
  C(DOAC, "What is andexanet alfa's boxed warning?", "Secondary thrombosis: myocardial infarction, ischemic stroke, venous thromboembolism, death.", 59, ["Risk for secondary thrombosis", "MI, ischemic stroke, VTE, death", "Black box warning"]),
 ]),

 (ANEM, "Anemia: Erythropoiesis Stimulating Agents &amp; Iron", "accent1", BLOOD_ICON, [
  C(ANEM, "What are the goals of anemia treatment?", "More oxygen-carrying capacity, fewer symptoms and fewer transfusions.", 60, ["Increase oxygen carrying capacity", "Decrease signs/symptoms of anemia", "Decrease need for transfusions"]),
  C(ANEM, "Which lab monitors anemia treatment?", "Hemoglobin.", 60, ["Use hemoglobin for monitoring"]),
  C(ANEM, "At what hemoglobin is an erythropoiesis stimulating agent considered in kidney disease?", "Between 9 and 10 g/dL.", 61, ["when Hb is between 9 and 10 g/dL"]),
  C(ANEM, "When is the erythropoiesis stimulating agent stopped?", "Hemoglobin above 10, or above 11 on renal replacement therapy.", 61, ["Should be discontinued when Hb is above 10 (above 11 in RRT patients)"]),
  C(ANEM, "Above which hemoglobin does mortality rise on these agents?", "13 g/dL, a boxed warning.", 61, ["Increased mortality when Hb is kept above 13 g/dL", "Black box warning"]),
  C(ANEM, "Why may hemoglobin keep falling on an erythropoiesis stimulating agent?", "Iron is not correctly supplemented.", 61, ["Hb may still decrease if iron not correctly supplemented"]),
  C(ANEM, "Which drugs are the erythropoiesis stimulating agents?", "Epoetin alfa and darbepoetin alfa.", 62, ["Epoetin alfa (Epogen, Procrit)", "Darbepoetin alfa (Aranesp)"]),
  C(ANEM, "What are the erythropoiesis stimulating agents' boxed warnings?", "Death, myocardial infarction, stroke, venous thromboembolism, and some cancers.", 62, ["Increase risk of death, MI, stroke, VTE", "cancers"]),
  C(ANEM, "Which adverse effects do erythropoiesis stimulating agents cause?", "Hypertension and vascular access thrombosis.", 62, ["Hypertension", "Vascular access thrombosis"]),
  C(ANEM, "Why may oral iron alone fall short in kidney disease?", "Only about 10 percent is absorbed.", 63, ["Oral intake of iron alone may be insufficient for CKD patients", "only ~10% absorbed"]),
  C(ANEM, "Which nutrients should be kept up alongside iron?", "Vitamin B12 and folate.", 63, ["iron, B12, and folate"]),
  C(ANEM, "Name the oral iron preparations.", "Ferrous sulfate, ferrous gluconate and ferrous fumarate.", 64, ["Ferrous sulfate", "Ferrous gluconate", "Ferrous fumarate"]),
  C(ANEM, "Name the intravenous iron preparations.", "Iron dextran, sodium ferric gluconate, iron sucrose and ferumoxytol.", 64, ["Iron dextran (DexFerrum)", "Sodium ferric gluconate (Ferrlecit)", "Iron sucrose (Venofer)", "Ferumoxytol (Feraheme)"]),
  C(ANEM, "Which stool change does oral iron cause?", "Blackened discoloration of the stools.", 65, ["Blackened discoloration of stools"]),
  C(ANEM, "Which gastrointestinal effects does oral iron cause?", "Constipation, nausea and abdominal cramping.", 65, ["Constipation", "Nausea", "Abdominal cramping"]),
  C(ANEM, "What limits hypotension and dizziness with intravenous iron?", "Slower infusions.", 65, ["Hypotension, dizziness, headaches", "Limited by slower infusions"]),
  C(ANEM, "Which iron route is preferred when possible?", "Oral: fewer side effects and cheaper.", 66, ["Use oral therapy if possible", "Fewer side effects, cheaper"]),
  C(ANEM, "Which patients more often need intravenous iron?", "Patients on renal replacement therapy.", 66, ["More likely to need IV for RRT patients"]),
  C(ANEM, "How often is iron status checked on an erythropoiesis stimulating agent?", "Every 3 months; monthly when starting or titrating.", 66, ["Iron status monitored every 3 months while on ESA therapy", "Monthly when titrating dose of ESA or initiating therapy"]),
 ]),
]
