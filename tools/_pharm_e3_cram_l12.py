# -*- coding: utf-8 -*-
"""Cram-sheet topics for Pharmacology I Exam 3, Lecture 12 (Hematologic Medications; added 2026-11-27).

Imported by build_pharm_e3_cram.py, which verifies this module's REG against the Lecture 12 deck
(Hematologic Medications.pptx). Same rules as Lectures 9 to 11: SLIDES WIN on conflict unless Dr. Wood corrected the
slide aloud (two such corrections here: the target INR on slide 50 and ticagrelor's "Hepatic activation" on slide 25;
both are keyed as he said them and the closing topic says so). The deck has no speaker notes; picture-slide text read
by eye is in tools/pharm_e3/ocr.json under "L12". No milligram doses (the aspirin figure on slide 15 and the edoxaban
dose cut on slide 58 are left out).

STARS AND TRANSCRIPT QUOTES. Stars mark what he emphasized in the 2026-11-17 live stream. No Whisper transcript of
Lecture 12 exists yet (only the YouTube caption track), so NO row carries `quotes`: the stars and the times in the text
come from the caption track. When the Whisper transcript lands, quotes can be added and checked by the builder.

VERIFICATION. Each row is R(label, html, slide(s), verify); every `verify` substring must appear on the cited slide
(pharm_e3_lib.slide_text("L12", n)).

CRITERIA TABLES ([[cram_criteria_tables]]). Three two-column `cols` topics with a memory aid each: lab per drug,
reversal per drug, and the anemia-of-kidney-disease hemoglobin thresholds. Two columns on purpose: the builder's
dose/spelling loop unpacks every row as (label, html), so a three-column or note row would break it.
"""
REG = []   # (label, [(slide, [verify])], [quotes])


def R(label, html, slide=None, verify=(), quotes=()):
    if slide is None:
        pairs = []
    elif isinstance(slide, int):
        pairs = [(slide, list(verify))]
    else:
        pairs = [(s, list(v)) for s, v in slide]
    REG.append((label, pairs, list(quotes)))
    return [label, html]


T = []


def topic(tid, label, color, rows, **extra):
    d = {"id": tid, "label": label, "color": color, "rows": rows}
    d.update(extra)
    T.append(d)


# ---------------------------------------------------------------------------------------------- what he stressed
topic("hm-rules", "Hematologic &middot; what he stressed", "#8c1d12", [
 R("&#9733;&#9733; Which lab goes with which drug (&ldquo;very likely to be on the test&rdquo;)",
   "<b>Unfractionated heparin &rarr; aPTT</b> (activated partial thromboplastin time). <b>Low molecular weight heparin &rarr; anti-factor Xa</b>, and only in renal failure or at extremes of weight. "
   "<b>Warfarin &rarr; PT/INR.</b> Fondaparinux and the oral anticoagulants: no routine monitoring. He promised no trick here (52:20). Table below.",
   [(36, ["aPTT (activated Partial Thromboplastin Time)"]), (41, ["Anti-factor Xa assay in renal failure and extremes of weight"]),
    (50, ["PT (prothrombin time) and INR"])]),
 R("&#9733;&#9733; Target INR: 2 to 3 (&ldquo;star this, underline it&rdquo;, 1:12:11)",
   "<b>2 to 3 for most patients</b>; <b>2.5 to 3.5 for higher-risk patients</b> (mechanical heart valves, warfarin resistance). The slide prints &ldquo;Target INR 2-3.5&rdquo;; his spoken numbers are keyed.",
   [(50, ["Target INR 2-3.5"]), (51, ["Higher levels in high risk patients", "Mechanical heart valves"])]),
 R("&#9733;&#9733; Every antidote (&ldquo;I&rsquo;m a toxicologist&rdquo;, 41:33)",
   "Heparin &rarr; <b>protamine sulfate</b>. Warfarin &rarr; <b>vitamin K1 (phytonadione)</b>; serious bleeding &rarr; <b>fresh frozen plasma + vitamin K</b>. "
   "Dabigatran &rarr; <b>idarucizumab</b>. Factor Xa inhibitors &rarr; <b>prothrombin complex concentrate</b> or <b>andexanet alfa</b>. Table below.",
   [(37, ["Reversed with protamine sulfate"]), (52, ["give Vitamin K1 (Phytonadione)", "fresh frozen plasma + Vitamin K"]),
    (54, ["Idarucizumab (Praxbind)"]), (59, ["Designed to reverse bleeding due to apixaban and rivaroxaban"])]),
 R("&#9733;&#9733; Synergy = two DIFFERENT mechanisms",
   "An ADP (P2Y12) receptor blocker <b>+ aspirin</b>: synergy. A glycoprotein IIb/IIIa blocker <b>+ aspirin</b>: synergy. "
   "<b>Two drugs of one class</b> (clopidogrel + ticagrelor; tirofiban + eptifibatide): <b>no</b> synergy (21:10, 30:15).",
   [(22, ["Synergistic with ASA"]), (26, ["Angioplasty with ASA and heparin"])]),
 R("&#9733; Factors X and II: &ldquo;10 and two&rdquo; on the steering wheel (33:57)",
   "The two factors to know in the whole cascade: <b>X (Xa)</b> and <b>II (thrombin)</b>. Block either and fibrin cannot form.",
   31, ["Xa", "(Prothrombin) II to IIa (Thrombin)"]),
 R("&#9733; Heparin-induced thrombocytopenia",
   "<b>5 to 10 days</b> in; antibodies to heparin + <b>platelet factor 4</b> activate platelets: platelets fall while the patient clots. "
   "<b>Stop heparin; give lepirudin, argatroban or danaparoid; no low molecular weight heparin or warfarin until the thrombosis resolves.</b>",
   37, ["5-10 days after initiation of therapy", "platelet factor 4", "Discontinue immediately", "Give Lepirudin, Argatroban, Danaparoid", "Avoid LMW heparin and warfarin until thrombosis resolves"]),
 R("&#9733; The heparin bridge",
   "Warfarin first depletes <b>protein C</b> (half-life 4 to 6 hours): <b>hypercoagulable for 24 to 48 hours</b>. <b>Cover with heparin</b> in high-risk patients until warfarin is therapeutic.",
   47, ["Protein C t1/2 = 4-6 hrs", "Initial hyper-coagulable state for first 24 -48 hrs due to depletion of protein C, cover with heparin in high risk patients"]),
 R("&#9733; Pick a direct thrombin inhibitor by the organ",
   "<b>Argatroban: hepatic</b> (poor kidneys). <b>Lepirudin, bivalirudin: renal</b> (poor liver).",
   43, ["Argatroban (Acova®) Used in HIT", "hepatic excretion", "renal excretion"]),
 R("&#9733; One fact per oral anticoagulant",
   "<b>Apixaban</b>: the interactions one (P-glycoprotein substrate, CYP3A4). <b>Edoxaban</b>: not in atrial fibrillation with <b>creatinine clearance over 95 mL/min</b> (stroke). "
   "<b>Andexanet alfa</b>: boxed warning for thrombosis.",
   [(57, ["P-glycoprotein substrate", "Metabolized by CYP3A4"]), (58, ["CrCl > 95 mL/min", "Increased risk of stroke"]), (59, ["Black box warning"])]),
 R("&#9733; Erythropoiesis stimulating agents: never push hemoglobin to normal",
   "<b>Hemoglobin kept above 13 g/dL raises mortality (boxed warning).</b> Oral iron <b>blackens stools</b>: warn the patient it is not a bleed.",
   [(61, ["Increased mortality when Hb is kept above 13 g/dL", "Black box warning"]), (65, ["Blackened discoloration of stools"])]),
 R("Not tested",
   "The whole clotting flowchart (4:22: know where the drugs act); <b>which drug is a prodrug</b> (26:30); percentages and half-lives as numbers; doses."),
])

# ---------------------------------------------------------------------------------------------- criteria tables
topic("crit-hm-labs", "Which lab goes with which drug", "#1f5c3a", [
 R("Unfractionated heparin", "<b>aPTT</b>; therapeutic ratio <b>1.5 to 2.5</b> (patient aPTT / normal control)", 36, ["aPTT ratio = patients aPTT / normal aPTT control", "Therapeutic ratio 1.5 – 2.5"]),
 R("Low molecular weight heparin", "<b>None routinely</b>; <b>anti-factor Xa</b> in renal failure and extremes of weight; <b>no effect on aPTT</b>", 41, ["Monitoring not done routinely", "Anti-factor Xa assay in renal failure and extremes of weight", "No effect on aPTT"]),
 R("Fondaparinux", "<b>None</b> (selective factor Xa inhibitor)", 42, ["Selective Xa inhibitor, no monitoring"]),
 R("Lepirudin, argatroban", "<b>aPTT</b> (1.5 to 2.5 and 1.5 to 3 times normal)", 43, ["aPTT 1.5-2.5 X normal", "aPTT 1.5-3 X normal"]),
 R("Warfarin", "<b>PT and INR</b>; INR normalizes the PT across laboratories; <b>target 2 to 3</b> (printed 2-3.5)", 50, ["PT (prothrombin time) and INR", "PT varies from lab to lab", "Target INR 2-3.5"]),
 R("Dabigatran, rivaroxaban, apixaban, edoxaban", "<b>No routine monitoring</b>",
   [(54, ["No routine monitoring"]), (56, ["No routine monitoring needed"]), (57, ["No routine monitoring needed"]), (58, ["No routine monitoring needed"])]),
 R("Epoetin alfa, darbepoetin alfa", "<b>Hemoglobin</b> (at least every 3 months; monthly on renal replacement therapy) + <b>iron status</b> every 3 months",
   [(60, ["Use hemoglobin for monitoring"]), (66, ["Iron status monitored every 3 months while on ESA therapy", "Hb measured at least q3 months, monthly in RRT patients"])]),
], cols=["Drug", "Lab"], widths=["34%", "66%"], min_width="0",
   tag="Criteria &middot; Lecture 12 &middot; slides 36, 41&ndash;43, 50, 54&ndash;58, 60, 66", toc_label="Criteria &amp; Thresholds",
   mnemonic={"hook": "&ldquo;Heparin plays PTT-tennis, the Low one counts X&rsquo;s, Warfarin flies INteRnational.&rdquo;",
             "key": [["PTT-tennis", "unfractionated heparin &rarr; aPTT (lepirudin and argatroban too)"],
                     ["Low counts X&rsquo;s", "low molecular weight heparin &rarr; anti-factor Xa, only when needed"],
                     ["INteRnational", "warfarin &rarr; INR (the International Normalized Ratio)"],
                     ["no gauge", "fondaparinux and the four oral anticoagulants"],
                     ["Hb", "the erythropoiesis stimulating agents &rarr; hemoglobin"]],
             "breaks": "It does not carry the numbers: aPTT ratio 1.5 to 2.5, target INR 2 to 3."})

topic("crit-hm-reversal", "Antidotes and reversal", "#1f5c3a", [
 R("Unfractionated heparin", "<b>Protamine sulfate</b> (binds heparin)", 37, ["Reversed with protamine sulfate (binds heparin)"]),
 R("Warfarin, INR over 5", "<b>Vitamin K1 (phytonadione)</b>, by mouth, intravenously or subcutaneously", 52, ["INR > 5: give Vitamin K1 (Phytonadione) PO, IV, or SubQ"]),
 R("Warfarin, serious bleeding at any INR", "<b>Fresh frozen plasma + vitamin K</b>", 52, ["Serious bleeding at any INR: fresh frozen plasma + Vitamin K"]),
 R("Dabigatran", "<b>Idarucizumab (Praxbind)</b>: monoclonal antibody; emergency surgery or uncontrolled bleeding; anaphylaxis",
   [(54, ["Bleeding: Idarucizumab (Praxbind)"]), (55, ["Monoclonal antibody targeted against dabigatran", "Emergency surgery", "Uncontrolled bleeding", "anaphylaxis"])]),
 R("Rivaroxaban, apixaban, edoxaban", "<b>Prothrombin complex concentrate</b>; <b>andexanet alfa</b> for apixaban and rivaroxaban (edoxaban theoretically): boxed warning for thrombosis",
   [(56, ["reversed with prothrombin complex concentrate (PCC)"]), (57, ["reversed with prothrombin complex concentrate (PCC)"]), (58, ["reversed with prothrombin complex concentrate (PCC)"]),
    (59, ["Modified version of Factor Xa", "Theoretically will work for edoxaban", "Risk for secondary thrombosis", "Black box warning"])]),
], cols=["Drug", "Reverse with"], widths=["34%", "66%"], min_width="0",
   tag="Criteria &middot; Lecture 12 &middot; slides 37, 52, 54&ndash;59",
   mnemonic={"hook": "Each drug has its own brake: &ldquo;Pro-Hep, K-Warf, Ida-Dabi, PCC/Andexanet for the X&rsquo;s.&rdquo;",
             "key": [["Pro-Hep", "protamine &rarr; heparin"], ["K-Warf", "vitamin K1 &rarr; warfarin (INR over 5)"],
                     ["+ plasma", "serious warfarin bleed &rarr; fresh frozen plasma + vitamin K"],
                     ["Ida-Dabi", "idarucizumab &rarr; dabigatran (an antibody made against it)"],
                     ["X&rsquo;s", "rivaroxaban, apixaban, edoxaban (all &ldquo;-xaban&rdquo;: factor Xa) &rarr; prothrombin complex concentrate or andexanet (a decoy factor Xa)"]],
             "breaks": "Andexanet is only theoretical for edoxaban, and it carries a thrombosis boxed warning."})

topic("crit-hm-esa", "Anemia of chronic kidney disease: hemoglobin thresholds", "#1f5c3a", [
 R("9 to 10 g/dL", "<b>Consider an erythropoiesis stimulating agent</b> (every chronic kidney disease patient)", 61, ["ESAs should be considered in all CKD patients when Hb is between 9 and 10 g/dL"]),
 R("Above 10 (above 11 on renal replacement therapy)", "<b>Discontinue</b> the agent", 61, ["Should be discontinued when Hb is above 10 (above 11 in RRT patients)"]),
 R("Kept above 13 g/dL", "<b>Increased mortality: boxed warning</b>", 61, ["Increased mortality when Hb is kept above 13 g/dL", "Black box warning"]),
 R("Falling despite the agent", "<b>Iron not correctly supplemented</b>; check iron status", 61, ["Hb may still decrease if iron not correctly supplemented"]),
], cols=["Hemoglobin", "What to do"], widths=["34%", "66%"], min_width="0",
   tag="Criteria &middot; Lecture 12 &middot; slide 61",
   mnemonic={"hook": "&ldquo;Start at 9, stop past 10 (11 on renal replacement), 13 is unlucky.&rdquo;",
             "key": [["9", "9 to 10 g/dL: consider starting"], ["10 (11)", "above 10, or above 11 on renal replacement therapy: stop"],
                     ["13 unlucky", "kept above 13: mortality, boxed warning"], ["still falling", "fix the iron"]],
             "breaks": "The numbers are hemoglobin in g/dL; the start band is 9 to 10, not a single cutoff."})

# ---------------------------------------------------------------------------------------------- platelets
topic("hm-plt", "Hematologic &middot; hemostasis and antiplatelet drugs", "#7a1f2b", [
 R("Hemostasis: four steps",
   "<b>Vasospasm</b> (thromboxane A2) &rarr; <b>platelet plug</b> (collagen) &rarr; <b>fibrin clot</b> (prothrombin &rarr; thrombin; fibrinogen &rarr; fibrin) &rarr; <b>fibrinolysis</b> (plasmin).",
   5, ["1 Vasospasm", "2 Platelet plug formation", "3 Fibrin clot formation", "4 Fibrinolysis"]),
 R("What keeps blood fluid",
   "<b>Thrombomodulin</b> binds thrombin &rarr; activates <b>protein C</b> &rarr; inactivates V and VIII. <b>Antithrombin III</b> inactivates thrombin; <b>heparin</b> boosts it 100- to 1000-fold. "
   "<b>Prostacyclin inhibits</b> platelets; <b>thromboxane A2 stimulates</b>. <b>Plasmin</b> digests fibrin.",
   [(7, ["Thrombomodulin", "activates protein C inactivates factors V and VIII", "activates 100-1000 fold"]),
    (8, ["Prostacyclin (PGI2) – inhibits platelet activation", "Thromboxane A2 (TXA2) – stimulates platelet activation", "Plasmin – digests fibrin"])]),
 R("Platelet activation",
   "Collagen exposed; <b>glycoprotein Ib binds von Willebrand factor</b>; platelets release <b>thromboxane A2 + ADP</b>, which expose <b>glycoprotein IIb/IIIa</b>; <b>fibrinogen cross-links</b> the plug there. "
   "Thrombin acts at PAR1/PAR4; ADP at <b>P2Y1/P2Y12</b>.",
   [(11, ["Glycoprotein Ib (GP1b) binds Von Willebrand factor", "releases TXA2 and ADP", "exposing GPIIb/IIIa"]),
    (12, ["Fibrinogen binds GPIIb/IIIa cross linking platelet plug", "PAR1 and PAR4", "P2Y1/P2Y12"])]),
 R("Aspirin",
   "<b>Irreversibly acetylates COX-1 and COX-2.</b> Blocks thromboxane A2 for the <b>life of the platelet (7 to 10 days)</b>; partially blocks prostacyclin. <b>Higher doses block prostacyclin and limit the benefit.</b> "
   "COX-2 inhibitors block prostacyclin, not thromboxane A2.",
   [(15, ["irreversibly acetylates COX enzymes", "Inhibits TXA2 for life of platelet (7-10 days)", "Higher doses inhibit PGI2 -limit activity"]),
    (18, ["Acetylates both COX1 and COX2", "COX 2 inhibitors block PGI2 and not TXA2"])]),
 R("Other anti-inflammatories",
   "<b>Reversible</b>, very little platelet effect: ibuprofen and diflunisal 24 hours; naproxen, diclofenac, indomethacin 48; piroxicam 72. "
   "Side effects (aspirin and the others): <b>dyspepsia, reflux, peptic ulcer, gastrointestinal bleeding</b>; bruising.",
   [(19, ["Ibuprofen, Diflunisal – 24 hrs", "Piroxicam – 72 hrs", "Reversible inhibitors - very little platelet inhibitory activity"])]),
 R("ADP (P2Y12) receptor blockers",
   "<b>Clopidogrel, prasugrel, ticagrelor.</b> Block ADP at the platelet; blocking one receptor type limits activation. <b>2 to 3 days</b> to effect (maximal 8 to 11): <b>loading dose</b>. "
   "<b>Synergistic with aspirin.</b> Prevent <b>stroke, myocardial infarction, peripheral artery disease events, angioplasty clots</b>.",
   [(21, ["Inhibit ADP binding to platelet receptors", "blocking of just one limits platelet activation"]),
    (22, ["Delayed 2-3 days for clinical effect", "maximal effect 8-11 days", "Synergistic with ASA", "Indications – prevent stroke, MI, peripheral artery disease"]),
    (23, ["Loading dose"])]),
 R("Clopidogrel / prasugrel / ticagrelor: adverse effects",
   "<b>Clopidogrel:</b> hemorrhage, neutropenia, <b>thrombotic thrombocytopenic purpura</b> (rare), gastrointestinal upset, rash. "
   "<b>Prasugrel:</b> <b>hypertension</b>, headache, <b>hyperlipidemia</b>, bleeding. <b>Ticagrelor:</b> <b>increased uric acid</b>, major bleeding, <b>dyspnea</b>. "
   "Prasugrel and ticagrelor are <b>recommended over clopidogrel</b> (more platelet inhibition).",
   [(23, ["Hemorrhage", "Neutropenia", "Thrombotic thrombocytopenic purpura"]), (24, ["Hypertension", "Hyperlipidemia", "Recommended over clopidogrel due to more platelet inhibition"]),
    (25, ["Increased uric acid", "Major bleeding", "Dyspnea"])]),
 R("Glycoprotein IIb/IIIa blockers (intravenous)",
   "<b>Abciximab:</b> monoclonal antibody, immediate onset, bound <b>18 to 24 hours</b> after stopping; <b>immunogenic</b>; angioplasty with aspirin + heparin. "
   "<b>Eptifibatide:</b> peptide; acute coronary events, angioplasty; less immunogenic. <b>Tirofiban:</b> non-peptide, <b>renal</b>; <b>bradycardia</b>. All: <b>bleeding</b>, thrombocytopenia.",
   [(26, ["stays bound 18-24 hrs after infusion stopped", "Immunogenic", "Angioplasty with ASA and heparin"]),
    (27, ["Peptide inhibitor of fibrinogen binding", "Acute coronary events and angioplasty", "Less immunogenicity"]),
    (28, ["Non-peptide inhibitor, renal elimination", "Bradycardia"])]),
])

# ---------------------------------------------------------------------------------------------- heparins
topic("hm-hep", "Hematologic &middot; heparins, fondaparinux, direct thrombin inhibitors", "#7a1f2b", [
 R("The cascade in one line",
   "Intrinsic (XII, XI, IX, VIII) = <b>aPTT</b>; extrinsic (tissue factor, VII) = <b>PT</b>; both &rarr; <b>Xa &rarr; thrombin (IIa) &rarr; fibrin</b>. "
   "Brakes: antithrombin III, tissue factor pathway inhibitor, proteins C and S, thrombomodulin.",
   31, ["Intrinsic system", "(aPTT)", "Extrinsic system", "(PT)", "Antithrombin III", "TFPI", "Thrombomodulin"]),
 R("Unfractionated heparin: mechanism",
   "A platform joining <b>antithrombin III and thrombin</b>: inhibition up <b>1000-fold</b>; inactivates <b>IIa and Xa</b> (IIa &gt; Xa &gt; IXa &gt; XIa &gt; XIIa); then released to act again.",
   [(33, ["Heparin provides platform for binding of thrombin to antithrombin", "Increases inhibitory activity 1000 fold", "IIa >Xa >IXa >XIa >XIIa", "heparin is released"])]),
 R("Unfractionated heparin: kinetics and uses",
   "<b>Not absorbed orally: intravenous or subcutaneous.</b> <b>No placenta, blood-brain barrier or breast milk.</b> Half-life rises in cirrhosis and renal failure. "
   "Uses: <b>venous thrombosis, pulmonary embolism, myocardial infarction, coronary angioplasty</b>. Bleeding &rarr; <b>protamine</b>.",
   [(35, ["Not absorbed, given IV or SubQ", "Doesn’t cross placenta or BBB, not in breast milk", "may ↑ in cirrhosis and renal failure"]),
    (36, ["Venous thrombosis, pulmonary embolism, MI, coronary angioplasty"]), (37, ["Reversed with protamine sulfate"])]),
 R("Low molecular weight heparins",
   "<b>Enoxaparin</b>, dalteparin, tinzaparin (not equivalent); one third the size. <b>Mostly anti-Xa</b> (Xa:IIa 2-4:1 against 1:1). "
   "<b>Subcutaneous</b>; <b>lower the dose in renal failure and the elderly</b>; <b>less bleeding</b> than heparin; <b>can still cause HIT</b>.",
   [(38, ["Enoxaparin (Lovenox®)", "Fragments 1/3 size of UFH", "(not equivalent)"]), (39, ["UFH 1 : 1", "LMWH 2-4 : 1"]),
    (41, ["↓ dose in renal failure and elderly", "Less bleeding than heparin", "May cause HIT"])]),
 R("Fondaparinux",
   "<b>Synthetic pentasaccharide</b>; <b>selective factor Xa</b> inhibitor; subcutaneous once daily; <b>not in renal failure</b>; <b>low incidence of HIT</b>. Knee and hip replacement, pulmonary embolism, venous thrombosis.",
   42, ["Synthetic penta-saccharide", "Selective Xa inhibitor, no monitoring", "Not used in renal failure", "Low incidence of HIT", "Knee, hip replacement"]),
 R("Direct thrombin inhibitors",
   "From <b>hirudin</b> (medicinal leech). <b>Lepirudin</b> (HIT; intravenous; renal), <b>bivalirudin</b> (coronary angioplasty; renal), <b>argatroban</b> (HIT; hepatic).",
   43, ["Based on Hirudin", "medicinal leech", "Lepirudin (Refludan®) Used in HIT", "Bivalirudin (Angiomax®) Coronary angioplasty", "hepatic excretion"]),
])

# ---------------------------------------------------------------------------------------------- warfarin
topic("hm-warf", "Hematologic &middot; warfarin", "#7a1f2b", [
 R("Mechanism",
   "<b>Vitamin K antagonist</b>: inhibits <b>vitamin K epoxide reductase</b>, so <b>II, VII, IX, X and proteins C and S</b> are made without function. <b>No effect on factors already made: delayed onset.</b>",
   [(45, ["Vitamin K antagonist", "Factors II, VII, IX, X, prot C and S", "Warfarin inhibits Vitamin K epoxide reductase"]),
    (46, ["No effect on existing carboxylated factors", "Delay in onset"])]),
 R("Onset",
   "Anticoagulant effect within 24 hours; <b>antithrombotic effect 5 to 7 days</b>. Factor VII and protein C go first (4 to 6 hours): early <b>hypercoagulable</b> window &rarr; heparin cover.",
   47, ["Anticoagulant begins in first 24 hrs", "Antithrombotic effect 5-7 days", "Factor VII t1/2 = 4 - 6 hrs"]),
 R("Kinetics",
   "Oral, <b>100% absorbed</b>; <b>99% albumin bound</b>; liver: <b>S-warfarin by CYP2C9</b>, R by CYP1A2 and 3A4. <b>Crosses the placenta: contraindicated in pregnancy.</b> Not in breast milk.",
   48, ["100% absorption", "Highly protein bound (99%) to albumin", "S- warfarin CYP2C9", "Crosses placenta – CI in pregnancy", "Not present in breast milk"]),
 R("Interactions",
   "<b>Less effect:</b> vitamin K intake (<b>green leafy vegetables</b>: broccoli, kale, spinach&hellip;), agents altering clotting-factor synthesis or clearance. "
   "<b>More effect (bleeding):</b> <b>CYP2C9 inhibition</b>, <b>protein-binding displacement</b>, <b>antibiotics</b> (less gut-bacteria vitamin K), liver disease, old age. "
   "His CYP2C9 example: sulfamethoxazole/trimethoprim (1:09:43).",
   [(49, ["vitamin K (green leafy vegetables)", "CYP2C9 inhibition", "Protein binding interactions", "decrease due to antibiotics", "Elderly", "Broccoli", "Spinach"])]),
 R("Monitoring and sensitivity",
   "PT (factors II, VII, X) normalized as the <b>INR</b>. Target <b>2 to 3</b> (higher for <b>mechanical valves</b>). <b>Sensitivity</b>: CYP2C9 alleles that metabolize it poorly.",
   [(50, ["PT measured value (factors II, VII and X)", "INR calculated value that normalizes PT"]), (51, ["Mechanical heart valves", "CYP2C9 alleles (much less efficient metabolism)"])]),
 R("Toxicity",
   "<b>Bleeding</b> (know the signs); <b>INR over 4: intracranial hemorrhage risk</b>; <b>birth defects</b>; <b>skin necrosis in protein C or S deficiency</b>.",
   52, ["Bleeding – know signs and symptoms", "INR > 4: increase cranial hemorrhage", "Birth defects", "Skin necrosis in protein C or S deficiency"]),
])

# ---------------------------------------------------------------------------------------------- oral anticoagulants
topic("hm-doac", "Hematologic &middot; oral anticoagulants", "#7a1f2b", [
 R("Why not warfarin",
   "Warfarin is <b>diet dependent</b>, needs <b>frequent monitoring</b>, has <b>many interactions</b>, but is <b>easily reversible</b>.",
   53, ["Highly diet dependent", "Frequent monitoring", "Multiple drug interactions", "Easily reversible"]),
 R("Dabigatran (Pradaxa)",
   "<b>Oral direct thrombin inhibitor.</b> Deep vein thrombosis, pulmonary embolism, atrial fibrillation. No routine monitoring. <b>Gastritis, dyspepsia.</b> <b>Renal, dialyzable</b>; adjust for creatinine clearance. Reverse: <b>idarucizumab</b>.",
   54, ["Oral direct thrombin inhibitor", "Uses: DVT, PE, atrial fibrillation", "Gastritis, dyspepsia", "Dialyzable, requires dose adjustment for CrCl"]),
 R("Rivaroxaban, apixaban, edoxaban",
   "<b>Oral factor Xa inhibitors</b>; same uses; no routine monitoring; gastrointestinal upset; reverse with <b>prothrombin complex concentrate</b>. "
   "Rivaroxaban: renal, no specific adjustment. <b>Apixaban: P-glycoprotein, CYP3A4.</b> <b>Edoxaban: not with creatinine clearance over 95 mL/min in atrial fibrillation.</b>",
   [(56, ["Oral factor Xa inhibitor", "Renally excreted, but no specific dosage adjustment"]), (57, ["P-glycoprotein substrate"]),
    (58, ["Shouldn’t be used in A. Fib in patient’s with CrCl > 95 mL/min"])]),
 R("Reversal agents",
   "<b>Idarucizumab:</b> antibody to dabigatran; emergency surgery, uncontrolled bleeding; clotting risk rises, so consider another anticoagulant; <b>anaphylaxis</b>. "
   "<b>Andexanet alfa:</b> modified factor Xa; apixaban, rivaroxaban (edoxaban theoretically); <b>boxed warning: secondary thrombosis</b> (myocardial infarction, stroke, venous thromboembolism, death).",
   [(55, ["Coagulation risks increases once given", "Consider alternative anticoagulation (heparin, etc.)", "anaphylaxis"]),
    (59, ["Modified version of Factor Xa", "Risk for secondary thrombosis", "MI, ischemic stroke, VTE, death"])]),
])

# ---------------------------------------------------------------------------------------------- anemia
topic("hm-anem", "Hematologic &middot; anemia drugs", "#7a1f2b", [
 R("Goals",
   "Raise oxygen-carrying capacity, ease symptoms, <b>fewer transfusions</b>: an <b>erythropoiesis stimulating agent + iron</b>; monitor <b>hemoglobin</b>.",
   60, ["Increase oxygen carrying capacity", "Decrease need for transfusions", "Use hemoglobin for monitoring"]),
 R("Epoetin alfa, darbepoetin alfa",
   "<b>Boxed warnings: death, myocardial infarction, stroke, venous thromboembolism</b>; some cancers (breast, non-small cell lung, lymphoid). Adverse: <b>hypertension</b>, <b>vascular access thrombosis</b>. "
   "Given from 3 times a week to every 4 weeks.",
   62, ["Epoetin alfa (Epogen, Procrit)", "Darbepoetin alfa (Aranesp)", "Increase risk of death, MI, stroke, VTE", "Hypertension", "Vascular access thrombosis"]),
 R("Iron: need and products",
   "Needed by most chronic kidney disease patients on an agent; keep up <b>iron, B12, folate</b> (renal replacement therapy depletes them); oral iron alone may fall short (about 10% absorbed). "
   "<b>Oral:</b> ferrous sulfate, gluconate, fumarate. <b>Intravenous:</b> iron dextran, sodium ferric gluconate, iron sucrose, ferumoxytol.",
   [(63, ["Required by most CKD patients receiving an ESA", "iron, B12, and folate", "only ~10% absorbed"]),
    (64, ["Ferrous sulfate", "Ferrous fumarate", "Iron dextran (DexFerrum)", "Ferumoxytol (Feraheme)"])]),
 R("Iron: adverse effects and choice",
   "<b>Oral:</b> constipation, nausea, cramping (over half), <b>black stools</b>. <b>Intravenous:</b> <b>allergic reactions</b>; hypotension, dizziness, headache (<b>slower infusion</b> limits them). "
   "<b>Oral if possible</b> (fewer side effects, cheaper); intravenous more likely on renal replacement therapy.",
   [(65, ["Constipation", "Blackened discoloration of stools", "Allergic reactions", "Limited by slower infusions"]),
    (66, ["Use oral therapy if possible", "Fewer side effects, cheaper", "More likely to need IV for RRT patients"])]),
])

# ---------------------------------------------------------------------------------------------- flags
topic("hm-flags", "Hematologic &middot; corrections and conflicts", "#5a4a3a", [
 R("FLAG: target INR",
   "Slide 50 prints <b>2-3.5</b>. He said <b>2 to 3 for most patients</b>, 2.5 to 3.5 for higher-risk patients, and starred it. <b>2 to 3 is keyed.</b>",
   50, ["Target INR 2-3.5"]),
 R("FLAG: ticagrelor &ldquo;hepatic activation&rdquo;",
   "Slide 25 lists &ldquo;Hepatic activation&rdquo; under ticagrelor. He struck it out (26:16): <b>not a prodrug</b> (active metabolite); the <b>loading dose stays</b>. Not asked as hepatic activation.",
   25, ["Not a prodrug, but has active metabolite", "Hepatic activation –Loading dose"]),
 R("FLAG: abciximab &ldquo;humanized&rdquo;",
   "Slide 26 says humanized; the oncology lecture teaches that a <i>-ximab</i> name is chimeric. Nothing asks which.",
   26, ["Humanized monoclonal antibody"]),
])
_rules = T[0]
assert _rules["id"] == "hm-rules"

assert len({t["id"] for t in T}) == len(T), "duplicate topic id"
