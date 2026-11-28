# -*- coding: utf-8 -*-
"""Rapid-drill bank: hematologic drugs (Lecture 12, "Hematologic Medications.pptx", deck key HM).

One fact, four names, no doses. One drug per choice; every wrong choice is another real drug from the same deck, and
never a second defensible answer: a fact the deck gives to more than one drug (the three ADP receptor blockers'
synergy with aspirin; lepirudin and argatroban in heparin-induced thrombocytopenia; rivaroxaban, apixaban and
edoxaban reversed with prothrombin complex concentrate; epoetin alfa and darbepoetin alfa sharing every listed fact;
ibuprofen and diflunisal both lasting 24 hours; the four intravenous irons) is either asked of one named member with the
others never offered beside it, or not asked.

Slides only (the deck has no speaker notes). Shared keying decisions: scratchpad L12_L13_KEYING.md.

Left out on purpose:
  * every dose (the aspirin dose on slide 15, edoxaban's 50% reduction on slide 58, the erythropoiesis stimulating
    agent dosing interval on slide 62);
  * which drug is a prodrug (Dr. Wood: "I don't really care");
  * every bare percentage and half-life number;
  * abciximab humanized against chimeric (the two decks conflict);
  * sulfamethoxazole/trimethoprim as the CYP2C9 inhibitor (named aloud only; not on the slides);
  * the brand names of the vitamin K1 products.
"""
ITEMS = [
# ---- aspirin and NSAIDs (slides 15-20) ----
dict(q="Which drug irreversibly acetylates cyclooxygenase, inhibiting thromboxane A2 for the life of the platelet?",
     ans="Aspirin", src=("HM", 15),
     why="Aspirin irreversibly acetylates the cyclooxygenase enzymes, so platelet thromboxane A2 (cyclooxygenase-1) stays inhibited for the life of the platelet, 7-10 days.",
     wrong=[("Ibuprofen", "Ibuprofen is a reversible cyclooxygenase inhibitor whose platelet effect lasts about 24 hours, with very little antiplatelet activity."),
            ("Naproxen", "Naproxen inhibits cyclooxygenase reversibly, about 48 hours, with very little platelet inhibitory activity; only aspirin's binding is irreversible."),
            ("Piroxicam", "Piroxicam is reversible, though its platelet effect is the longest of that group at about 72 hours; aspirin lasts 7-10 days.")]),

dict(q="Which reversible NSAID (nonsteroidal anti-inflammatory drug) has the longest effect on platelet cyclooxygenase, about 72 hours?",
     ans="Piroxicam", src=("HM", 19),
     why="Piroxicam lasts about 72 hours, the longest of the reversible inhibitors; naproxen, diclofenac and indomethacin last about 48 hours and ibuprofen about 24.",
     wrong=[("Ibuprofen", "Ibuprofen's platelet effect is the short one, about 24 hours, because it is a reversible cyclooxygenase inhibitor; piroxicam lasts about 72 hours."),
            ("Naproxen", "Naproxen lasts about 48 hours, in the middle group with diclofenac and indomethacin, so it is shorter than piroxicam's roughly 72 hours."),
            ("Indomethacin", "Indomethacin lasts about 48 hours, grouped with naproxen and diclofenac; the reversible NSAID that reaches about 72 hours is piroxicam.")]),

dict(q="Which NSAID (nonsteroidal anti-inflammatory drug) has the shortest effect on platelet cyclooxygenase, about 24 hours?",
     ans="Ibuprofen", src=("HM", 19),
     why="Ibuprofen is a reversible cyclooxygenase inhibitor whose platelet effect lasts about 24 hours, the shortest on the list, with very little antiplatelet activity.",
     wrong=[("Aspirin", "Aspirin lasts the longest of all, 7-10 days, because it irreversibly acetylates cyclooxygenase for the life of the platelet; ibuprofen lasts about 24 hours."),
            ("Diclofenac", "Diclofenac's platelet effect lasts about 48 hours, grouped with naproxen and indomethacin, twice as long as ibuprofen's roughly 24 hours."),
            ("Piroxicam", "Piroxicam is the longest-lasting reversible NSAID (nonsteroidal anti-inflammatory drug), about 72 hours, the opposite end from ibuprofen.")]),

# ---- ADP receptor blockers (slides 21-25) ----
dict(q="Which P2Y12 receptor blocker raises uric acid, a concern in a patient with gout?",
     ans="Ticagrelor", src=("HM", 25),
     why="Ticagrelor's listed adverse effects are increased uric acid, major bleeding and dyspnea; it is recommended over clopidogrel because it gives more platelet inhibition.",
     wrong=[("Clopidogrel", "Clopidogrel's listed adverse effects are hemorrhage, neutropenia, thrombotic thrombocytopenic purpura, gastrointestinal upset and rash."),
            ("Prasugrel", "Prasugrel is listed with hypertension, headache, hyperlipidemia and bleeding risk, not a uric acid rise; the P2Y12 blocker that raises uric acid is ticagrelor."),
            ("Abciximab", "Abciximab is an intravenous glycoprotein IIb/IIIa blocker listed with bleeding, thrombocytopenia and immunogenicity, and it is not a P2Y12 receptor blocker.")]),

dict(q="Which oral antiplatelet drug lists dyspnea among its adverse effects?",
     ans="Ticagrelor", src=("HM", 25),
     why="Dyspnea is one of ticagrelor's three listed adverse effects, together with increased uric acid and major bleeding. It is an oral P2Y12 receptor blocker, so new breathlessness on it points to the drug.",
     wrong=[("Clopidogrel", "Clopidogrel's list is hemorrhage, neutropenia, thrombotic thrombocytopenic purpura, nausea, vomiting, diarrhea and rash; no dyspnea."),
            ("Prasugrel", "Prasugrel's list is hypertension, headache, hyperlipidemia and bleeding risk; dyspnea belongs to ticagrelor, the other newer oral P2Y12 blocker."),
            ("Aspirin", "Aspirin's concerns are gastrointestinal effects and bleeding, as for the NSAIDs (nonsteroidal anti-inflammatory drugs); dyspnea is listed for ticagrelor.")]),

dict(q="Which ADP (adenosine diphosphate) receptor blocker lists thrombotic thrombocytopenic purpura as a rare adverse effect?",
     ans="Clopidogrel", src=("HM", 23),
     why="Clopidogrel's listed adverse effects include hemorrhage, neutropenia, thrombotic thrombocytopenic purpura (rare), nausea, vomiting, diarrhea and rash.",
     wrong=[("Prasugrel", "Prasugrel's listed adverse effects are hypertension, headache, hyperlipidemia and bleeding risk; thrombotic thrombocytopenic purpura is listed for clopidogrel."),
            ("Ticagrelor", "Ticagrelor's listed adverse effects are increased uric acid, major bleeding and dyspnea; the rare thrombotic thrombocytopenic purpura belongs to clopidogrel."),
            ("Eptifibatide", "Eptifibatide is an intravenous glycoprotein IIb/IIIa blocker listed with bleeding, thrombocytopenia and less immunogenicity.")]),

dict(q="Which ADP (adenosine diphosphate) receptor blocker is listed with hypertension, headache and hyperlipidemia?",
     ans="Prasugrel", src=("HM", 24),
     why="Prasugrel's listed adverse effects are hypertension, headache, hyperlipidemia and bleeding risk; like ticagrelor it is recommended over clopidogrel for more platelet inhibition.",
     wrong=[("Clopidogrel", "Clopidogrel is listed with hemorrhage, neutropenia, thrombotic thrombocytopenic purpura, gastrointestinal upset and rash."),
            ("Ticagrelor", "Ticagrelor is listed with increased uric acid, major bleeding and dyspnea, not with hypertension or hyperlipidemia, which belong to prasugrel."),
            ("Tirofiban", "Tirofiban is an intravenous glycoprotein IIb/IIIa blocker listed with bleeding, bradycardia and dizziness, not an oral ADP receptor blocker.")]),

# ---- glycoprotein IIb/IIIa blockers (slides 26-28) ----
dict(q="Which glycoprotein IIb/IIIa blocker is a monoclonal antibody that can trigger antibodies against itself?",
     ans="Abciximab", src=("HM", 26),
     why="Abciximab is a monoclonal antibody given by infusion; it is immunogenic, so some patients develop antibodies to it, which raises a question about repeated use.",
     wrong=[("Eptifibatide", "Eptifibatide is a peptide inhibitor of fibrinogen binding and is listed with LESS immunogenicity; the antibody that triggers antibodies is abciximab."),
            ("Tirofiban", "Tirofiban is a non-peptide inhibitor with renal elimination, listed with bleeding, bradycardia and dizziness, so it is not a monoclonal antibody."),
            ("Clopidogrel", "Clopidogrel is an oral P2Y12 receptor blocker, not a glycoprotein IIb/IIIa antibody; its rare listed effects include thrombotic thrombocytopenic purpura.")]),

dict(q="Which glycoprotein IIb/IIIa blocker stays bound to platelets for 18-24 hours after its infusion is stopped?",
     ans="Abciximab", src=("HM", 26),
     why="Abciximab has an immediate onset and stays bound 18-24 hours after the infusion is stopped; it is expensive and used in angioplasty with aspirin and heparin.",
     wrong=[("Eptifibatide", "Eptifibatide is a peptide inhibitor given as infusions for up to 96 hours; staying bound 18-24 hours after stopping describes abciximab."),
            ("Tirofiban", "Tirofiban is a non-peptide inhibitor cleared by the kidneys; the prolonged binding for 18-24 hours after the infusion is abciximab's, a monoclonal antibody."),
            ("Prasugrel", "Prasugrel is an oral P2Y12 receptor blocker that needs a loading dose for a fast effect, not a glycoprotein IIb/IIIa infusion that stays bound.")]),

dict(q="Which glycoprotein IIb/IIIa blocker is a peptide inhibitor listed with less immunogenicity?",
     ans="Eptifibatide", src=("HM", 27),
     why="Eptifibatide is a peptide inhibitor of fibrinogen binding to glycoprotein IIb/IIIa, infused with aspirin and heparin for acute coronary events and angioplasty, with less immunogenicity.",
     wrong=[("Abciximab", "Abciximab is a monoclonal antibody and is immunogenic, so some patients develop antibodies to it; eptifibatide is the peptide with less immunogenicity."),
            ("Tirofiban", "Tirofiban is the NON-peptide glycoprotein IIb/IIIa inhibitor, renally eliminated and listed with bradycardia; the peptide inhibitor is eptifibatide."),
            ("Ticagrelor", "Ticagrelor is an oral P2Y12 receptor blocker, not a glycoprotein IIb/IIIa peptide, and it is listed with dyspnea and increased uric acid.")]),

dict(q="Which glycoprotein IIb/IIIa blocker is a non-peptide inhibitor with renal elimination that can cause bradycardia?",
     ans="Tirofiban", src=("HM", 28),
     why="Tirofiban is a non-peptide inhibitor with renal elimination, infused with heparin; its listed adverse effects are bleeding, bradycardia and dizziness.",
     wrong=[("Eptifibatide", "Eptifibatide is a PEPTIDE inhibitor listed with bleeding, thrombocytopenia and less immunogenicity; bradycardia belongs to tirofiban, the non-peptide."),
            ("Abciximab", "Abciximab is a monoclonal antibody that stays bound 18-24 hours and is immunogenic, not a non-peptide drug; bradycardia is listed for tirofiban."),
            ("Clopidogrel", "Clopidogrel is an oral P2Y12 receptor blocker listed with hemorrhage, neutropenia and rash, not an infusion that slows the heart rate.")]),

# ---- heparins and fondaparinux (slides 33-42) ----
dict(q="Which drug reverses bleeding from unfractionated heparin by binding heparin?",
     ans="Protamine sulfate", src=("HM", 37, 52, 59),
     why="Bleeding is the first toxicity listed for unfractionated heparin (major in 1 to 5% given intravenously), and it is reversed with protamine sulfate, which binds heparin.",
     wrong=[("Phytonadione", "Phytonadione (vitamin K1) is given to warfarin-treated patients with an international normalized ratio above 5; it is not the heparin reversal agent."),
            ("Idarucizumab", "Idarucizumab is not listed as the heparin reversal agent; bleeding from unfractionated heparin is reversed with protamine sulfate, which binds heparin."),
            ("Andexanet alfa", "Andexanet alfa is a modified factor Xa designed to reverse apixaban and rivaroxaban bleeding; heparin bleeding is reversed with protamine sulfate.")]),

dict(q="Which anticoagulant is monitored with the activated partial thromboplastin time ratio, target 1.5-2.5?",
     ans="Heparin", src=("HM", 36),
     why="Unfractionated heparin is followed with the activated partial thromboplastin time (aPTT) ratio, the patient's value over the normal control, with a therapeutic ratio of 1.5-2.5.",
     wrong=[("Enoxaparin", "Enoxaparin, a low molecular weight heparin, has no effect on the aPTT (activated partial thromboplastin time); an anti-factor Xa assay is used when needed."),
            ("Warfarin", "Warfarin is followed with the prothrombin time and international normalized ratio, not the aPTT (activated partial thromboplastin time) ratio."),
            ("Fondaparinux", "Fondaparinux is a selective factor Xa inhibitor given subcutaneously once daily that needs no monitoring, so no aPTT (activated partial thromboplastin time) target applies.")]),

dict(q="Which anticoagulant has no effect on the activated partial thromboplastin time and is checked with an anti-factor Xa assay in renal failure?",
     ans="Enoxaparin", src=("HM", 41),
     why="Enoxaparin, a low molecular weight heparin, has no effect on the aPTT (activated partial thromboplastin time); routine monitoring is not done, but an anti-factor Xa assay is used in renal failure and extremes of weight.",
     wrong=[("Heparin", "Unfractionated heparin IS followed with the aPTT (activated partial thromboplastin time), ratio 1.5-2.5, so it does affect that test."),
            ("Argatroban", "Argatroban, a direct thrombin inhibitor, is used in heparin-induced thrombocytopenia with an aPTT (activated partial thromboplastin time) target."),
            ("Warfarin", "Warfarin is followed with the prothrombin time and the international normalized ratio, not an anti-factor Xa assay in renal failure.")]),

dict(q="Which drug is a low molecular weight heparin?",
     ans="Dalteparin", src=("HM", 38),
     why="Enoxaparin, dalteparin and tinzaparin are the low molecular weight heparins, fragments about one third the size of unfractionated heparin; the preparations are not equivalent.",
     wrong=[("Fondaparinux", "Fondaparinux is a synthetic pentasaccharide, a selective factor Xa inhibitor, not a heparin fragment; dalteparin is the low molecular weight heparin."),
            ("Argatroban", "Argatroban is a direct thrombin inhibitor cleared by the liver, used in heparin-induced thrombocytopenia, and it is not a heparin at all."),
            ("Bivalirudin", "Bivalirudin is a hirudin-based direct thrombin inhibitor used in coronary angioplasty, not a low molecular weight heparin like dalteparin.")]),

dict(q="Which anticoagulant is a synthetic pentasaccharide that selectively inhibits factor Xa?",
     ans="Fondaparinux", src=("HM", 42),
     why="Fondaparinux is a synthetic pentasaccharide based on heparin's antithrombin-binding region; it selectively inhibits factor Xa, is given subcutaneously once daily and needs no monitoring.",
     wrong=[("Enoxaparin", "Enoxaparin is a low molecular weight heparin, a derived heparin fragment, not a synthetic pentasaccharide; that description fits fondaparinux."),
            ("Heparin", "Unfractionated heparin is a natural glycosaminoglycan that inhibits thrombin and factor Xa through antithrombin III."),
            ("Rivaroxaban", "Rivaroxaban is an ORAL factor Xa inhibitor, not a subcutaneous synthetic pentasaccharide; the injectable pentasaccharide is fondaparinux.")]),

dict(q="Which injectable anticoagulant is not used in renal failure and has a low incidence of heparin-induced thrombocytopenia?",
     ans="Fondaparinux", src=("HM", 42, 37, 38),
     why="Fondaparinux is not used in renal failure and has a low incidence of heparin-induced thrombocytopenia; it is used for knee and hip replacement, pulmonary embolism and venous thrombosis.",
     wrong=[("Enoxaparin", "Enoxaparin, a low molecular weight heparin, may cause heparin-induced thrombocytopenia; its dose is reduced in renal failure."),
            ("Heparin", "Unfractionated heparin is the cause of heparin-induced thrombocytopenia, appearing 5-10 days after starting, and it is not listed with a low incidence."),
            ("Dalteparin", "Dalteparin is a low molecular weight heparin, a group that may cause heparin-induced thrombocytopenia; the low incidence is fondaparinux's.")]),

dict(q="Which anticoagulant does not cross the placenta and has an immediate onset when given intravenously?",
     ans="Heparin", src=("HM", 35),
     why="Unfractionated heparin is not absorbed orally; given intravenously it acts immediately (subcutaneously after a 1-2 hour delay), and it does not cross the placenta or the blood-brain barrier.",
     wrong=[("Warfarin", "Warfarin crosses the placenta and is contraindicated in pregnancy, and its effect is delayed for days; heparin does not cross and acts at once intravenously."),
            ("Dabigatran", "Dabigatran is an oral direct thrombin inhibitor, so it is not the intravenous drug with immediate onset that spares the placenta, which is heparin."),
            ("Apixaban", "Apixaban is an oral factor Xa inhibitor, not an intravenous drug with immediate onset; heparin is the one that does not cross the placenta.")]),

# ---- direct thrombin inhibitors (slide 43) ----
dict(q="Which direct thrombin inhibitor used in heparin-induced thrombocytopenia is cleared by the liver, suiting a patient with poor renal function?",
     ans="Argatroban", src=("HM", 43, 53),
     why="Argatroban is used in heparin-induced thrombocytopenia with an aPTT (activated partial thromboplastin time) target and has hepatic excretion, so it suits poor renal function.",
     wrong=[("Lepirudin", "Lepirudin is also used in heparin-induced thrombocytopenia but is excreted by the kidneys, so it suits poor renal function less than argatroban."),
            ("Bivalirudin", "Bivalirudin is an intravenous direct thrombin inhibitor for coronary angioplasty, excreted by the kidneys, not the liver-cleared drug."),
            ("Dabigatran", "Dabigatran is listed only as an oral alternative to warfarin, not as the liver-cleared direct thrombin inhibitor for heparin-induced thrombocytopenia; argatroban is.")]),

dict(q="Which hirudin-based direct thrombin inhibitor is used in coronary angioplasty?",
     ans="Bivalirudin", src=("HM", 43, 53),
     why="Bivalirudin is an intravenous, hirudin-based direct thrombin inhibitor used in coronary angioplasty and excreted by the kidneys.",
     wrong=[("Lepirudin", "Lepirudin is listed for heparin-induced thrombocytopenia, not coronary angioplasty; the direct thrombin inhibitor listed for angioplasty is bivalirudin."),
            ("Argatroban", "Argatroban is used in heparin-induced thrombocytopenia and cleared by the liver; bivalirudin is the angioplasty drug."),
            ("Dabigatran", "Dabigatran is not among the hirudin-based direct thrombin inhibitors listed; it is an oral alternative to warfarin, and bivalirudin is the angioplasty drug.")]),

dict(q="Which direct thrombin inhibitor used in heparin-induced thrombocytopenia is excreted by the kidneys?",
     ans="Lepirudin", src=("HM", 43),
     why="Lepirudin, based on hirudin from the medicinal leech, is used in heparin-induced thrombocytopenia, given intravenously and excreted by the kidneys. Argatroban, the other choice there, is cleared by the liver.",
     wrong=[("Argatroban", "Argatroban is also used in heparin-induced thrombocytopenia but is excreted by the liver, which makes it the choice when the kidneys are failing."),
            ("Fondaparinux", "Fondaparinux is a selective factor Xa inhibitor, not a direct thrombin inhibitor, and it is not used in renal failure at any point."),
            ("Enoxaparin", "Enoxaparin is a low molecular weight heparin, which is avoided in heparin-induced thrombocytopenia until the thrombosis resolves.")]),

# ---- warfarin (slides 44-52) ----
dict(q="Which anticoagulant inhibits vitamin K epoxide reductase?",
     ans="Warfarin", src=("HM", 45),
     why="Warfarin is a vitamin K antagonist: it inhibits vitamin K epoxide reductase, so the liver cannot make active factors II, VII, IX and X and proteins C and S.",
     wrong=[("Dabigatran", "Dabigatran is an oral direct thrombin inhibitor; it does not act on vitamin K and needs no international normalized ratio monitoring."),
            ("Rivaroxaban", "Rivaroxaban is an oral factor Xa inhibitor; it does not act on vitamin K, so vitamin K epoxide reductase is warfarin's target alone."),
            ("Heparin", "Unfractionated heparin accelerates antithrombin III against thrombin and factor Xa; it does not block vitamin K epoxide reductase.")]),

dict(q="Which anticoagulant is monitored with the international normalized ratio?",
     ans="Warfarin", src=("HM", 50),
     why="Warfarin is followed with the prothrombin time and the international normalized ratio (INR), which normalizes the prothrombin time for the reagent's sensitivity index.",
     wrong=[("Heparin", "Unfractionated heparin is followed with the activated partial thromboplastin time ratio, target 1.5-2.5, not the international normalized ratio."),
            ("Enoxaparin", "Enoxaparin needs no routine monitoring; an anti-factor Xa assay is used in renal failure and extremes of weight."),
            ("Apixaban", "Apixaban, an oral factor Xa inhibitor, needs no routine monitoring, so no laboratory ratio is used to follow it; the ratio follows warfarin.")]),

dict(q="Which anticoagulant crosses the placenta and is contraindicated in pregnancy?",
     ans="Warfarin", src=("HM", 48),
     why="Warfarin crosses the placenta and is contraindicated in pregnancy; birth defects are among its listed toxicities. It is not present in breast milk, and heparin is used in pregnancy instead.",
     wrong=[("Heparin", "Unfractionated heparin does not cross the placenta or the blood-brain barrier and is not in breast milk, which is why it is used in pregnancy."),
            ("Enoxaparin", "Enoxaparin is a subcutaneous low molecular weight heparin; placental passage is listed for warfarin, not for it."),
            ("Fondaparinux", "Fondaparinux is a subcutaneous selective factor Xa inhibitor; the placenta warning and pregnancy contraindication belong to warfarin.")]),

dict(q="Which anticoagulant can cause skin necrosis in patients with protein C or protein S deficiency?",
     ans="Warfarin", src=("HM", 52),
     why="Warfarin's listed toxicities are bleeding, birth defects and skin necrosis in protein C or S deficiency; protein C is depleted early, which also makes the first 24-48 hours hypercoagulable.",
     wrong=[("Heparin", "Unfractionated heparin's toxicities are bleeding and heparin-induced thrombocytopenia; skin necrosis with protein C or S deficiency is warfarin's."),
            ("Dabigatran", "Dabigatran's listed adverse reactions are bleeding, gastritis and dyspepsia; skin necrosis in protein C or S deficiency is listed for warfarin."),
            ("Edoxaban", "Edoxaban's listed adverse effects are bleeding and gastrointestinal upset; skin necrosis in protein C or S deficiency is listed for warfarin.")]),

dict(q="Which anticoagulant is 99% bound to albumin, so a drug that displaces it can raise its effect?",
     ans="Warfarin", src=("HM", 48),
     why="Warfarin is given orally with 100% absorption, is highly (99%) bound to albumin and is metabolized in the liver; protein-binding interactions increase its action.",
     wrong=[("Dabigatran", "Dabigatran is a renally excreted oral direct thrombin inhibitor; the 99% albumin binding and displacement interaction is listed for warfarin."),
            ("Rivaroxaban", "Rivaroxaban is a renally excreted oral factor Xa inhibitor with no specific dosage adjustment; the albumin interaction belongs to warfarin."),
            ("Enoxaparin", "Enoxaparin is a subcutaneous low molecular weight heparin; the albumin-binding interaction belongs to warfarin.")]),

dict(q="Which drug is given for an international normalized ratio above 5 in a warfarin-treated patient without serious bleeding?",
     ans="Phytonadione", src=("HM", 52, 37, 59),
     why="For an INR (international normalized ratio) above 5, vitamin K1, phytonadione, is given by mouth, intravenously or subcutaneously; serious bleeding at any INR needs fresh frozen plasma plus vitamin K.",
     wrong=[("Protamine sulfate", "Protamine sulfate reverses heparin by binding it; it does not reverse warfarin, which is treated with phytonadione (vitamin K1)."),
            ("Idarucizumab", "Idarucizumab is not the warfarin reversal agent; for an international normalized ratio above 5, the drug given is vitamin K1 (phytonadione)."),
            ("Andexanet alfa", "Andexanet alfa is a modified factor Xa that reverses apixaban and rivaroxaban; a high warfarin ratio is treated with phytonadione.")]),

# ---- oral anticoagulants and reversal (slides 53-59) ----
dict(q="Which oral anticoagulant is a direct thrombin inhibitor?",
     ans="Dabigatran", src=("HM", 54),
     why="Dabigatran etexilate is an oral direct thrombin inhibitor: it prevents fibrinogen becoming fibrin and the activation of factors V, VIII, XI and XIII. It is reversed with idarucizumab.",
     wrong=[("Rivaroxaban", "Rivaroxaban is an oral factor Xa inhibitor, not a thrombin inhibitor, and its bleeding is reversed with prothrombin complex concentrate."),
            ("Apixaban", "Apixaban is an oral factor Xa inhibitor, a P-glycoprotein substrate metabolized by CYP3A4, so it does not inhibit thrombin directly."),
            ("Edoxaban", "Edoxaban is an oral factor Xa inhibitor that should not be used in atrial fibrillation when creatinine clearance is above 95 mL/min.")]),

dict(q="Which oral anticoagulant is reversed with idarucizumab?",
     ans="Dabigatran", src=("HM", 54),
     why="Bleeding on dabigatran is reversed with idarucizumab, a monoclonal antibody targeted against dabigatran; dabigatran is also renally excreted and dialyzable.",
     wrong=[("Rivaroxaban", "Rivaroxaban bleeding can be reversed with prothrombin complex concentrate or andexanet alfa; idarucizumab is the antibody for dabigatran."),
            ("Apixaban", "Apixaban bleeding can be reversed with prothrombin complex concentrate or andexanet alfa; idarucizumab targets dabigatran instead."),
            ("Warfarin", "Warfarin is reversed with vitamin K1 (phytonadione), plus fresh frozen plasma for serious bleeding, not with idarucizumab.")]),

dict(q="Which oral anticoagulant is listed with gastritis and dyspepsia and is dialyzable?",
     ans="Dabigatran", src=("HM", 54),
     why="Dabigatran's adverse reactions are bleeding (reversed with idarucizumab), gastritis and dyspepsia; it is renally excreted, dialyzable and needs dose adjustment for creatinine clearance.",
     wrong=[("Apixaban", "Apixaban's listed adverse effects are bleeding and gastrointestinal upset; it is a P-glycoprotein and CYP3A4 substrate, not described as dialyzable."),
            ("Rivaroxaban", "Rivaroxaban is renally excreted but needs no specific dosage adjustment; it is not described as dialyzable or listed with gastritis."),
            ("Warfarin", "Warfarin is 99% albumin bound and metabolized in the liver; its toxicities are bleeding, birth defects and skin necrosis.")]),

dict(q="Which drug is a monoclonal antibody targeted against dabigatran?",
     ans="Idarucizumab", src=("HM", 55),
     why="Idarucizumab is a monoclonal antibody against dabigatran, used for rapid reversal before emergency surgery or in uncontrolled bleeding; anaphylaxis, hypokalemia, delirium and constipation are listed.",
     wrong=[("Andexanet alfa", "Andexanet alfa is a modified factor Xa that reverses apixaban and rivaroxaban, not an antibody to dabigatran; that antibody is idarucizumab."),
            ("Abciximab", "Abciximab is a monoclonal antibody against platelet glycoprotein IIb/IIIa, an antiplatelet drug, and it does not bind dabigatran."),
            ("Protamine sulfate", "Protamine sulfate reverses heparin by binding it; it is not an antibody and does not act on dabigatran, which idarucizumab reverses.")]),

dict(q="Which oral factor Xa inhibitor is listed as a P-glycoprotein substrate mainly metabolized by cytochrome P450 3A4 (CYP3A4)?",
     ans="Apixaban", src=("HM", 57),
     why="Apixaban is an oral factor Xa inhibitor that is a P-glycoprotein substrate metabolized mainly by CYP3A4, so drug interactions matter; bleeding can be reversed with prothrombin complex concentrate.",
     wrong=[("Rivaroxaban", "Rivaroxaban is listed as renally excreted with no specific dosage adjustment, not as a P-glycoprotein and CYP3A4 substrate."),
            ("Edoxaban", "Edoxaban's listed point is that it should not be used in atrial fibrillation when creatinine clearance is above 95 mL/min."),
            ("Dabigatran", "Dabigatran is an oral DIRECT THROMBIN inhibitor, renally excreted and dialyzable, so it is not in the oral factor Xa inhibitor group.")]),

dict(q="Which oral factor Xa inhibitor should not be used in atrial fibrillation when creatinine clearance is above 95 mL/min, because stroke risk rises?",
     ans="Edoxaban", src=("HM", 58, 57, 53),
     why="Edoxaban should not be used in atrial fibrillation in patients whose creatinine clearance is above 95 mL/min, because of an increased risk of stroke; its dose is reduced at lower clearance.",
     wrong=[("Rivaroxaban", "The atrial fibrillation warning for creatinine clearance above 95 mL/min is listed for edoxaban, not rivaroxaban."),
            ("Apixaban", "Apixaban's distinguishing point is P-glycoprotein and CYP3A4 metabolism, not a high-clearance warning; that warning belongs to edoxaban."),
            ("Dabigatran", "Dabigatran is listed as a warfarin alternative, not as the factor Xa inhibitor with the high-clearance stroke warning; edoxaban is.")]),

dict(q="Which oral factor Xa inhibitor is renally excreted but needs no specific dosage adjustment?",
     ans="Rivaroxaban", src=("HM", 56),
     why="Rivaroxaban is an oral factor Xa inhibitor for deep vein thrombosis, atrial fibrillation and pulmonary embolism; it is renally excreted but has no specific dosage adjustment.",
     wrong=[("Edoxaban", "Edoxaban has a renal rule: not for atrial fibrillation with creatinine clearance above 95 mL/min, and a dose reduction at lower clearance."),
            ("Apixaban", "Apixaban is listed as a P-glycoprotein substrate metabolized mainly by CYP3A4, not as the renally excreted drug with no dose adjustment."),
            ("Dabigatran", "Dabigatran is a direct thrombin inhibitor that requires dose adjustment for creatinine clearance, so it is not a factor Xa inhibitor.")]),

dict(q="Which reversal agent is a modified version of factor Xa carrying a boxed warning for secondary thrombosis?",
     ans="Andexanet alfa", src=("HM", 59, 37, 52),
     why="Andexanet alfa is a modified factor Xa designed to reverse apixaban and rivaroxaban bleeding; it carries a black box warning for secondary thrombosis: myocardial infarction, ischemic stroke, venous thromboembolism and death.",
     wrong=[("Idarucizumab", "Idarucizumab is not the modified version of factor Xa; that is andexanet alfa, which carries the secondary thrombosis black box warning."),
            ("Protamine sulfate", "Protamine sulfate reverses unfractionated heparin by binding it; it is not a modified clotting factor with a thrombosis warning."),
            ("Phytonadione", "Phytonadione (vitamin K1) is the warfarin reversal agent, given for an international normalized ratio above 5; it is not a modified factor Xa.")]),

dict(q="Bleeding from which anticoagulant is andexanet alfa designed to reverse?",
     ans="Apixaban", src=("HM", 59),
     why="Andexanet alfa, a modified factor Xa, is designed to reverse bleeding due to apixaban and rivaroxaban, and theoretically edoxaban; it carries a black box warning for secondary thrombosis.",
     wrong=[("Dabigatran", "Dabigatran, a direct thrombin inhibitor, is reversed with idarucizumab, a monoclonal antibody, not with andexanet alfa, a modified factor Xa."),
            ("Warfarin", "Warfarin is reversed with vitamin K1 (phytonadione) and, for serious bleeding, fresh frozen plasma; andexanet alfa targets apixaban."),
            ("Heparin", "Unfractionated heparin is reversed with protamine sulfate, which binds it; andexanet alfa targets the oral factor Xa inhibitors.")]),

# ---- anemia: erythropoiesis stimulating agents and iron (slides 60-66) ----
dict(q="Which drug is an erythropoiesis stimulating agent?",
     ans="Darbepoetin alfa", src=("HM", 62),
     why="Epoetin alfa and darbepoetin alfa are the erythropoiesis stimulating agents; their black box warnings are increased risk of death, myocardial infarction, stroke and venous thromboembolism, and of some cancers.",
     wrong=[("Ferumoxytol", "Ferumoxytol is an intravenous iron preparation, given alongside an erythropoiesis stimulating agent but not one itself; darbepoetin alfa is."),
            ("Iron sucrose", "Iron sucrose is an intravenous iron preparation used when oral iron is not enough; it supplies iron rather than stimulating red cell production."),
            ("Fondaparinux", "Fondaparinux is a selective factor Xa inhibitor anticoagulant, not an anemia drug; darbepoetin alfa stimulates red cell production.")]),

dict(q="Which drug's listed adverse effects include hypertension and vascular access thrombosis?",
     ans="Epoetin alfa", src=("HM", 62),
     why="Epoetin alfa, an erythropoiesis stimulating agent, is listed with hypertension and vascular access thrombosis, under black box warnings for death, myocardial infarction, stroke and venous thromboembolism.",
     wrong=[("Iron dextran", "Iron dextran is an intravenous iron; its listed effects are allergic reactions, hypotension, dizziness, headache and arthralgia."),
            ("Ferrous sulfate", "Ferrous sulfate is an oral iron; its effects are constipation, nausea, cramping and black stools, not hypertension or access thrombosis."),
            ("Apixaban", "Apixaban is an oral factor Xa inhibitor listed with bleeding and gastrointestinal upset, not with hypertension or access thrombosis.")]),

dict(q="Which iron preparation is taken by mouth?",
     ans="Ferrous sulfate", src=("HM", 64),
     why="The oral irons are ferrous sulfate, ferrous gluconate and ferrous fumarate; oral therapy is used if possible because it has fewer side effects and is cheaper.",
     wrong=[("Iron dextran", "Iron dextran is one of the intravenous preparations, with infusion-related allergic reactions and hypotension; ferrous sulfate is the oral one here."),
            ("Iron sucrose", "Iron sucrose is an intravenous preparation, more likely needed in patients on renal replacement therapy; the oral choice is ferrous sulfate."),
            ("Ferumoxytol", "Ferumoxytol is an intravenous preparation; oral iron (ferrous sulfate, gluconate or fumarate) is used first when possible.")]),

dict(q="Which iron preparation is given intravenously?",
     ans="Iron sucrose", src=("HM", 64),
     why="The intravenous irons are iron dextran, sodium ferric gluconate, iron sucrose and ferumoxytol; intravenous iron is more likely to be needed in patients on renal replacement therapy.",
     wrong=[("Ferrous sulfate", "Ferrous sulfate is an oral iron, the usual first choice because oral therapy has fewer side effects and is cheaper; iron sucrose is the intravenous one here."),
            ("Ferrous gluconate", "Ferrous gluconate is an oral iron, with constipation, nausea, cramping and black stools; the intravenous choice here is iron sucrose."),
            ("Ferrous fumarate", "Ferrous fumarate is an oral iron; intravenous iron such as iron sucrose is more likely needed in renal replacement therapy.")]),

dict(q="A patient should be warned that which drug commonly turns the stools black?",
     ans="Ferrous sulfate", src=("HM", 65),
     why="Oral iron such as ferrous sulfate causes gastrointestinal effects in more than half of patients, constipation, nausea and cramping, plus blackened discoloration of the stools.",
     wrong=[("Iron sucrose", "Iron sucrose is intravenous; its listed effects are allergic reactions, hypotension, dizziness, headache and arthralgia."),
            ("Epoetin alfa", "Epoetin alfa is listed with hypertension and vascular access thrombosis; black stools belong to oral iron such as ferrous sulfate."),
            ("Warfarin", "Warfarin's listed toxicities are bleeding, birth defects and skin necrosis in protein C or S deficiency, not black stools from iron.")]),

dict(q="Which iron preparation can cause hypotension and allergic reactions that are limited by a slower infusion?",
     ans="Iron dextran", src=("HM", 65),
     why="Intravenous iron formulations such as iron dextran can cause allergic reactions and hypotension, dizziness and headaches, limited by slower infusions, and arthralgia afterward.",
     wrong=[("Ferrous sulfate", "Ferrous sulfate is oral; its effects are constipation, nausea, cramping and black stools, not infusion reactions slowed by rate."),
            ("Ferrous gluconate", "Ferrous gluconate is oral iron with gastrointestinal effects, not infusion reactions; hypotension and allergy belong to iron dextran."),
            ("Epoetin alfa", "Epoetin alfa is an erythropoiesis stimulating agent listed with hypertension and vascular access thrombosis, not infusion hypotension.")]),
]

# Held after review (2026-11-27): still flagged by the audit after its repair, so held, not padded.
HELD_AFTER_REVIEW = ["Which direct thrombin inhibitor used in heparin-induced thrombocytopenia is cleared by the liver, suiting a patient with poor renal function?"]
_n = len(ITEMS)
ITEMS = [x for x in ITEMS if x["q"] not in HELD_AFTER_REVIEW]
assert len(ITEMS) == _n - 1
