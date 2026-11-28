# -*- coding: utf-8 -*-
"""Pharmacology I Exam 3 -- Hematologic Medications (Lecture 12), topic: direct thrombin inhibitors and warfarin.

KEYS ARE WRITTEN SHORT ON PURPOSE -- detail lives in the explanation. The key is authored FIRST (c == 0);
pharm_e3_partition.py rotates it (numeric option sets are sorted ascending instead, WRITER.md rule 8).

SOURCE. Hematologic Medications.pptx slides 43-52 (Adam Wood, Pharm.D.; no speaker notes): the direct thrombin
inhibitors (43; heparin-induced thrombocytopenia on 37), warfarin's history and enantiomers (44), mechanism and the
vitamin K cycle (45, the picture viewed), delay in onset (46), factor half-lives and the protein C problem (47),
absorption, binding and metabolism (48), interactions and the vitamin K food picture (49), PT and INR (50),
high-risk targets and CYP2C9 sensitivity (51), toxicity and reversal (52).

WRITER.md v1 + EXPLAIN_DEEP.md: every distractor carries its misconception (mis); slides only; slides win unless the
lecturer corrected the slide aloud. Shared keying decisions: scratchpad L12_L13_KEYING.md.

TARGET INR. Slide 50 prints "Target INR 2-3.5". The lecturer corrected it aloud and asked the class to star it
(recording 1:12:07): "the therapeutic INR for the majority of patients is two to three", two and a half to three and
a half for higher-risk patients (mechanical heart valves, warfarin resistance; slide 51 "Higher levels in high risk
patients"). The target item keys 2 to 3 and never offers 2-3.5 or 2.5-3.5 as a distractor.

LEFT OUT ON PURPOSE:
  * every dose; the aPTT multiples for lepirudin (1.5-2.5) and argatroban (1.5-3) as keys;
  * bare percentages and half-life numbers as keys (30-50% synthesis, factor half-lives, 36-hour half-life, 99%
    binding, 10% sensitivity, 10-20% / <5% allele frequencies, <5% bleeding); the ORDER of depletion is asked;
  * the history dates (1939, 1948, 1951) and the 2-5 times S/R potency ratio as keys;
  * sulfamethoxazole/trimethoprim by name (the lecturer's example of a CYP2C9 inhibitor; not on the slide);
  * "not present in breast milk" as an education key (the lecturer added that it is still not the best choice while
    breastfeeding);
  * the two-step vitamin K reduction ("inhibits first enzyme at much lower doses") as a key: it turns on dose.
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


T_DTI = "Direct thrombin inhibitors"
T_MOA = "Warfarin mechanism and onset"
T_PK = "Warfarin kinetics and interactions"
T_MON = "Warfarin monitoring"
T_TOX = "Warfarin toxicity and reversal"

QUESTIONS = [

# ---- direct thrombin inhibitors (slide 43; heparin-induced thrombocytopenia on slide 37) ----------------------
Q(T_DTI, IO_CLASS, "class",
  "The parenteral direct thrombin inhibitors are based on hirudin. Where does hirudin come from?",
  [["The medicinal leech",
    "Correct. Lepirudin, bivalirudin and argatroban are based on hirudin, a natural product from the salivary glands of the medicinal leech that inhibits thrombin directly. Nothing about them needs antithrombin, which is what separates them from heparin."],
   ["Pig intestinal mucosa",
    "Porcine intestinal mucosa (or bovine lung) is the source of unfractionated heparin, which works through antithrombin. Hirudin, the model for the direct thrombin inhibitors, comes from the salivary glands of the medicinal leech.", ADJ],
   ["Spoiled sweet clover",
    "Spoiled sweet clover silage held dicoumarol, the agent behind a hemorrhagic disorder in cattle that led to warfarin. Hirudin, the basis of the direct thrombin inhibitors, comes from the medicinal leech's salivary glands.", ADJ],
   ["Lung mast cells",
    "Mast cells are where heparin is found in the body, as a glycosaminoglycan. Hirudin comes from the salivary glands of the medicinal leech and blocks thrombin directly, without antithrombin.", ADJ]], 43),

Q(T_DTI, IO_MOA, "mechanism",
  "How do lepirudin, bivalirudin and argatroban produce their anticoagulant effect?",
  [["They inhibit thrombin directly",
    "Correct. These hirudin-based drugs inhibit thrombin (factor IIa) directly. Heparin, by contrast, only works by giving antithrombin III a platform to bind thrombin, so the direct inhibitors do not depend on antithrombin at all."],
   ["They activate antithrombin III",
    "Making antithrombin III bind thrombin and factor Xa is how unfractionated heparin works, about 1000-fold faster. The hirudin-based drugs skip antithrombin and inhibit thrombin directly, which is why they replace heparin in heparin-induced thrombocytopenia.", MECH],
   ["They block vitamin K epoxide reductase",
    "Blocking vitamin K epoxide reductase is warfarin's mechanism, which cuts the liver's production of factors II, VII, IX and X. The hirudin-based drugs act on thrombin itself, directly and immediately.", MECH],
   ["They block the platelet P2Y12 receptor",
    "Blocking the P2Y12 adenosine diphosphate receptor is how clopidogrel, prasugrel and ticagrelor stop platelet activation. Lepirudin, bivalirudin and argatroban are anticoagulants that inhibit thrombin directly.", MECH]], 43),

Q(T_DTI, IO_ADME, "drug choice",
  "A patient with heparin-induced thrombocytopenia also has poor kidney function. Which direct thrombin inhibitor suits this patient, because it is excreted by the liver?",
  [["Argatroban",
    "Correct. Argatroban is used in heparin-induced thrombocytopenia and undergoes hepatic excretion, so poor renal function does not let it accumulate. Lepirudin, the other one used in heparin-induced thrombocytopenia, depends on renal excretion."],
   ["Lepirudin",
    "Lepirudin is also used in heparin-induced thrombocytopenia, but it is renally excreted, so poor kidney function is the very situation that makes it the weaker choice. Argatroban is cleared by the liver instead.", RULED],
   ["Bivalirudin",
    "Bivalirudin is the direct thrombin inhibitor listed for coronary angioplasty, and it is renally excreted. For heparin-induced thrombocytopenia with poor kidney function, argatroban, which the liver excretes, fits.", ADJ],
   ["Enoxaparin",
    "Enoxaparin is a low molecular weight heparin: it can itself cause heparin-induced thrombocytopenia, which is why it is avoided until the thrombosis resolves, and its dose must be lowered in renal failure. Argatroban is the hepatic choice.", RULED]], 43, 37),

Q(T_DTI, IO_IND, "indication",
  "Which direct thrombin inhibitor is listed for use during coronary angioplasty?",
  [["Bivalirudin",
    "Correct. Bivalirudin is the intravenous, renally excreted direct thrombin inhibitor listed for coronary angioplasty. Lepirudin and argatroban are the two listed for heparin-induced thrombocytopenia instead."],
   ["Argatroban",
    "Argatroban is listed for heparin-induced thrombocytopenia and is cleared by the liver. The direct thrombin inhibitor listed for coronary angioplasty is bivalirudin.", ADJ],
   ["Lepirudin",
    "Lepirudin is listed for heparin-induced thrombocytopenia, monitored by the activated partial thromboplastin time and renally excreted. Bivalirudin is the one listed for coronary angioplasty.", ADJ],
   ["Dabigatran",
    "Dabigatran is a direct thrombin inhibitor too, but it is the oral one, used for deep vein thrombosis, pulmonary embolism and atrial fibrillation. Bivalirudin is the intravenous one listed for angioplasty.", ADJ]], 43, 54),

Q(T_DTI, IO_PROT, "monitoring",
  "Which laboratory test is used to adjust lepirudin and argatroban therapy?",
  [["Activated partial thromboplastin time",
    "Correct. Lepirudin and argatroban are both titrated to a multiple of the normal activated partial thromboplastin time (aPTT), the same test that follows unfractionated heparin. Warfarin is the drug followed with the international normalized ratio (INR)."],
   ["International normalized ratio",
    "The international normalized ratio, calculated from the prothrombin time, is how warfarin is monitored. Lepirudin and argatroban are adjusted to a multiple of the normal activated partial thromboplastin time.", ADJ],
   ["Anti-factor Xa assay",
    "The anti-factor Xa assay is used for low molecular weight heparin in renal failure and at extremes of weight. Lepirudin and argatroban, which act on thrombin, are followed with the activated partial thromboplastin time.", ADJ],
   ["Platelet count alone",
    "A falling platelet count is how heparin-induced thrombocytopenia shows itself, but it does not measure anticoagulation. Lepirudin and argatroban doses are set against the activated partial thromboplastin time.", ADJ]], 43),

Q(T_DTI, IO_IND, "drug choice",
  "Heparin-induced thrombocytopenia is diagnosed and heparin is stopped. Which drug is listed to give in its place?",
  [["Lepirudin",
    "Correct. When heparin-induced thrombocytopenia develops, heparin is discontinued immediately and lepirudin, argatroban or danaparoid is given. The antibodies to heparin and platelet factor 4 keep activating platelets, so the patient still needs anticoagulation."],
   ["Enoxaparin",
    "Enoxaparin is a low molecular weight heparin, which may itself cause heparin-induced thrombocytopenia; it is avoided until the thrombosis resolves. Lepirudin, argatroban or danaparoid replaces heparin.", RULED],
   ["Warfarin",
    "Warfarin is to be avoided until the thrombosis resolves in heparin-induced thrombocytopenia, and it takes days to work. A drug such as lepirudin, which blocks thrombin directly, is given instead.", RULED],
   ["Protamine sulfate",
    "Protamine sulfate binds heparin and reverses heparin bleeding; it does nothing for the platelet-activating antibodies of heparin-induced thrombocytopenia. The patient needs an alternative anticoagulant such as lepirudin.", MECH]], 37, 43),

# ---- warfarin mechanism and onset (slides 44-47) ---------------------------------------------------------------
Q(T_MOA, IO_MOA, "mechanism",
  "Which enzyme does warfarin inhibit?",
  [["Vitamin K epoxide reductase",
    "Correct. Warfarin is a vitamin K antagonist: it inhibits vitamin K epoxide reductase, so the liver runs short of the reduced vitamin K it needs to make factors II, VII, IX and X and proteins C and S. That is also why vitamin K1 (phytonadione) is its antidote."],
   ["Platelet cyclooxygenase-1",
    "Cyclooxygenase-1 (COX-1) is the platelet enzyme aspirin acetylates irreversibly to stop thromboxane A2. Warfarin acts in the liver on vitamin K epoxide reductase instead.", MECH],
   ["Thrombin (factor IIa)",
    "Thrombin is inhibited directly by the hirudin-based drugs, such as lepirudin, and by dabigatran, an oral direct thrombin inhibitor. Warfarin does not touch thrombin itself; it inhibits vitamin K epoxide reductase.", MECH],
   ["Activated factor X (Xa)",
    "Factor Xa is blocked directly by the oral factor Xa inhibitors, such as rivaroxaban. Warfarin instead lowers the production of factors II, VII, IX and X and proteins C and S by inhibiting vitamin K epoxide reductase.", MECH]], 45, 15, 43, 54, 56),

Q(T_MOA, IO_MOA, "physiology",
  "Which clotting factors need reduced vitamin K for their synthesis, and so fall on warfarin?",
  [["Factors II, VII, IX and X",
    "Correct. Factors II, VII, IX and X, along with proteins C and S, are made in the liver and require reduced vitamin K. Warfarin starves that step, which is why it lowers several factors at once. Because the prothrombin time reflects factors II, VII and X, it is the test used to follow warfarin."],
   ["Factors V, VIII, XI and XIII",
    "Factors V, VIII, XI and XIII are the ones dabigatran keeps thrombin from activating. The vitamin K-dependent group that warfarin lowers is factors II, VII, IX and X, with proteins C and S.", ADJ],
   ["Factors VIII, IX, XI and XII",
    "Factors VIII, IX, XI and XII belong to the intrinsic system of the cascade. Only some of them depend on vitamin K; the warfarin-sensitive group is factors II, VII, IX and X.", ADJ],
   ["Factors I, V, VIII and XIII",
    "Fibrinogen (factor I) and factors V, VIII and XIII do not need vitamin K. Warfarin lowers the vitamin K-dependent factors II, VII, IX and X and proteins C and S.", ADJ]], 45),

Q(T_MOA, IO_MOA, "mechanism",
  "Why does starting warfarin do nothing to a clot that is forming right now?",
  [["It has no effect on factors already made",
    "Correct. Warfarin lowers the synthesis of vitamin K-dependent factors but has no effect on existing carboxylated factors. Until those are used up its onset is delayed, so an active clot needs a drug that works immediately, such as heparin."],
   ["It is poorly absorbed from the gut",
    "Warfarin is given orally with 100 percent absorption, so absorption is not the problem. The delay comes from its having no effect on clotting factors that were already made.", REV],
   ["It needs activation by the kidneys",
    "Warfarin is metabolized in the liver and is not activated by the kidneys. Its slow start is because it only lowers the production of new factors and leaves the already carboxylated ones working.", MECH],
   ["It is cleared within a few hours",
    "Warfarin's half-life is long, about 36 hours, with steady state in 3 to 5 days, so it does not wear off quickly. Its delay is that factors already carboxylated keep working until they run out.", REV]], 46, 48),

Q(T_MOA, IO_TOX, "adverse effect",
  "Why can a patient be hypercoagulable during the first 24 to 48 hours of warfarin therapy?",
  [["Protein C is depleted first",
    "Correct. Protein C, a natural anticoagulant, has a short half-life (4-6 hours, like factor VII), so warfarin removes it before the longer-lived clotting factors such as factor II fall. That gap is the early hypercoagulable state."],
   ["Factor II is depleted first",
    "Factor II (prothrombin) has the longest half-life of the group, 60 hours or more, so it falls last, not first. The early problem is that protein C, an anticoagulant, runs out within hours.", REV],
   ["Warfarin activates platelets",
    "Activating platelets through antibodies to heparin and platelet factor 4 is heparin-induced thrombocytopenia, a heparin problem. Warfarin's early clotting risk is the rapid loss of protein C.", MECH],
   ["Vitamin K levels rise in reaction",
    "Warfarin works by blocking vitamin K recycling, and nothing makes vitamin K rise in response. The early hypercoagulable state comes from protein C, with its short half-life, being depleted first.", MECH]], 47),

Q(T_MOA, IO_PROT, "protocol",
  "A high-risk patient is started on warfarin after a pulmonary embolism. How is the early hypercoagulable period covered?",
  [["Keep the heparin running",
    "Correct. Because protein C is depleted in the first 24-48 hours and the antithrombotic effect takes 5-7 days, high-risk patients are covered with heparin while warfarin starts. Heparin works at once, so it bridges the gap."],
   ["Give vitamin K at the start",
    "Vitamin K (phytonadione) reverses warfarin; it is given when the international normalized ratio (INR) climbs above 5 or with serious bleeding. Giving it at the start would only blunt warfarin. Heparin covers the early period instead.", REV],
   ["Double the warfarin dose",
    "More warfarin does not speed the fall of the longer-lived clotting factors and would deepen the early protein C loss. The early period is covered by continuing heparin.", LAY],
   ["Add aspirin for two days",
    "Aspirin is an antiplatelet drug that inhibits thromboxane A2 for the platelet's life; it is not how the warfarin start is protected. High-risk patients are covered with heparin.", MECH]], 47),

Q(T_MOA, IO_PROT, "protocol",
  "After warfarin is started, about how long does it take for its antithrombotic effect to develop?",
  [["5-7 days",
    "Correct. An anticoagulant effect begins in the first 24 hours, but the antithrombotic effect takes 5 to 7 days, because the long-lived clotting factors (factor II especially) must be used up first. Heparin covers high-risk patients at the start because protein C falls first, causing a hypercoagulable state in the first 24-48 hours."],
   ["1 day",
    "Within about a day only the anticoagulant effect begins, as the short-lived factor VII and protein C fall. The antithrombotic effect needs 5 to 7 days, once factor II is depleted.", STAGE],
   ["2-3 days",
    "Two to three days is the delay before the adenosine diphosphate receptor blockers show a clinical effect. Warfarin's antithrombotic effect takes 5 to 7 days. Warfarin is slower because factor II, with a half-life of 60 hours or more, must be depleted before clots are prevented.", ADJ],
   ["10-14 days",
    "Ten to 14 days overshoots. Warfarin's antithrombotic effect develops in 5 to 7 days, and it reaches steady state in 3 to 5 days. The tell is the slowest factor: factor II lasts 60 hours or more, so about a week is enough for it to fall and the antithrombotic effect to appear.", REV]], 47, 22),

Q(T_MOA, IO_MOA, "physiology",
  "Which vitamin K-dependent clotting factor has the shortest half-life, and so falls first when warfarin is started?",
  [["Factor VII",
    "Correct. Factor VII has a half-life of 4 to 6 hours, so it falls first (protein C, an anticoagulant, falls just as fast). Factor IX, factor X and especially factor II last much longer, which is why the full effect takes days."],
   ["Factor II",
    "Factor II (prothrombin) has the longest half-life of the group, 60 hours or more, so it is the last to fall, which is why the antithrombotic effect takes 5 to 7 days. Factor VII falls first.", REV],
   ["Factor X",
    "Factor X lasts 27 to 48 hours, well over factor VII's 4 to 6 hours. Factor VII is the vitamin K-dependent clotting factor that falls first on warfarin. Protein C falls as fast as factor VII, which is why the first 24 to 48 hours of warfarin can be hypercoagulable.", ADJ],
   ["Factor IX",
    "Factor IX lasts 21 to 30 hours, so it falls after factor VII, whose half-life is only 4 to 6 hours. Factor VII is the first to go. Factor VII's short half-life is why an anticoagulant effect begins within the first 24 hours of warfarin while the antithrombotic effect takes 5 to 7 days.", ADJ]], 47),

# ---- warfarin kinetics and interactions (slides 48, 49, 51) ---------------------------------------------------
Q(T_PK, IO_ADME, "physiology",
  "Warfarin is a racemic mixture. Which enantiomer carries most of the anticoagulant activity, and which enzyme metabolizes it?",
  [["S-warfarin, by cytochrome P450 2C9",
    "Correct. The S-enantiomer has 2 to 5 times the anticoagulant activity of the R-enantiomer and is metabolized by cytochrome P450 2C9 (CYP2C9). That is why CYP2C9 inhibitors and CYP2C9 alleles change warfarin's effect so much."],
   ["R-warfarin, by cytochrome P450 2C9",
    "R-warfarin is the weaker enantiomer and is metabolized by cytochrome P450 1A2 and 3A4 (CYP1A2 and CYP3A4). The potent S-enantiomer is the one cleared by cytochrome P450 2C9 (CYP2C9).", REV],
   ["S-warfarin, by cytochrome P450 3A4",
    "Cytochrome P450 3A4 (CYP3A4) handles R-warfarin, together with cytochrome P450 1A2 (CYP1A2). The more potent S-warfarin goes through cytochrome P450 2C9 (CYP2C9).", ADJ],
   ["R-warfarin, by cytochrome P450 1A2",
    "R-warfarin is indeed handled by cytochrome P450 1A2 and 3A4, but it is the weaker enantiomer. S-warfarin, 2 to 5 times as active, is metabolized by cytochrome P450 2C9 (CYP2C9).", REV]], 44, 48),

Q(T_PK, IO_INTER, "interaction",
  "Warfarin is about 99 percent bound to albumin. What happens when a second, highly protein-bound drug is added?",
  [["More free warfarin and more bleeding risk",
    "Correct. Protein-binding interactions increase warfarin's action: a drug that competes for albumin frees more warfarin, and only free drug works. With warfarin so highly bound, a small shift is a large rise in active drug."],
   ["Less free warfarin and more clotting",
    "Competition for albumin pushes warfarin OFF the protein, so free warfarin rises, not falls. Protein-binding interactions are listed among those that increase warfarin's action.", REV],
   ["No change, because warfarin is cleared by the kidney",
    "Warfarin is metabolized in the liver, not cleared unchanged by the kidney, and binding matters a great deal. A displacing drug raises free warfarin and the bleeding risk.", MECH],
   ["Warfarin is pushed into breast milk",
    "Warfarin is not present in breast milk, and displacement does not change that. What displacement does is raise the free, active warfarin in the blood, increasing its effect.", ADJ]], 48, 49),

Q(T_PK, IO_INTER, "interaction",
  "A patient stable on warfarin starts a drug that inhibits cytochrome P450 2C9 (CYP2C9). What happens to the warfarin effect?",
  [["It increases",
    "Correct. S-warfarin, the more potent enantiomer, is metabolized by cytochrome P450 2C9 (CYP2C9). An inhibitor slows its clearance, so CYP2C9 inhibition is listed among the interactions that increase warfarin's action."],
   ["It decreases",
    "A decrease follows things that add vitamin K or speed warfarin's uptake and metabolism, such as green leafy vegetables. Blocking cytochrome P450 2C9 (CYP2C9) slows S-warfarin's metabolism, so the effect rises.", REV],
   ["It is unchanged",
    "cytochrome P450 2C9 (CYP2C9) is the main route for S-warfarin, the enantiomer carrying most of the activity, so inhibiting it cannot be neutral. The warfarin effect increases.", RULED],
   ["It reverses after two days",
    "Nothing in a cytochrome P450 2C9 (CYP2C9) inhibitor makes the effect flip after a set time. As long as the inhibitor is taken, S-warfarin builds up and the warfarin effect stays increased.", LAY]], 49, 48),

Q(T_PK, IO_INTER, "interaction",
  "Which dietary change would decrease warfarin's effect?",
  [["Eating much more spinach and kale",
    "Correct. Green leafy vegetables such as spinach, kale, broccoli and collard greens are rich in vitamin K, which works against warfarin, so a sudden increase lowers the warfarin effect and the international normalized ratio (INR)."],
   ["Eating more white rice and pasta",
    "Rice and pasta are not vitamin K sources and do not oppose warfarin. The foods that decrease its action are the vitamin K-rich green leafy vegetables, such as spinach and kale.", ADJ],
   ["Cutting out canola and soybean oil",
    "Canola and soybean oil are among the vitamin K sources, so cutting them out would, if anything, increase warfarin's effect. Adding green leafy vegetables decreases it.", REV],
   ["Eating more citrus fruit",
    "Citrus fruit is not a vitamin K source and is not among warfarin's food interactions. Green leafy vegetables are, because they supply vitamin K, and they decrease the warfarin effect.", LAY]], 49),

Q(T_PK, IO_INTER, "interaction",
  "Why can a course of antibiotics increase the effect of warfarin?",
  [["Less gut bacterial vitamin K",
    "Correct. Gut bacteria are an important source of vitamin K. Antibiotics reduce them, so less vitamin K is available to oppose warfarin, and its effect increases. Liver disease and old age are the other listed reasons warfarin's action increases."],
   ["More vitamin K absorbed from food",
    "More vitamin K would decrease warfarin's effect, not increase it. Antibiotics increase the effect because they cut the gut bacteria that supply vitamin K. Extra vitamin K from green leafy vegetables is listed among the things that DECREASE warfarin's action; antibiotics push the other way.", REV],
   ["Faster warfarin metabolism",
    "Faster metabolism would lower warfarin's effect. Antibiotics are listed among the interactions that increase it, through the loss of vitamin K-producing gut bacteria.", REV],
   ["More clotting factor made",
    "More clotting factor synthesis would oppose warfarin. Antibiotics increase warfarin's action because the gut bacteria that make vitamin K are reduced. Agents that raise clotting factor synthesis are listed among those that decrease warfarin's action, the opposite of what antibiotics do.", REV]], 49),

Q(T_PK, IO_ADME, "interaction",
  "Some patients carry cytochrome P450 2C9 (CYP2C9) alleles that metabolize warfarin much less efficiently. What does that mean for them?",
  [["They are more sensitive to warfarin",
    "Correct. cytochrome P450 2C9 (CYP2C9) alleles with much less efficient metabolism cause warfarin sensitivity: S-warfarin builds up, so these patients reach a given international normalized ratio (INR) on less drug and bleed more easily if that is missed."],
   ["They are resistant to warfarin",
    "Warfarin resistance is the opposite problem and is one reason a higher international normalized ratio (INR) target may be needed. Slow cytochrome P450 2C9 (CYP2C9) metabolism makes a patient more sensitive, not resistant.", REV],
   ["They cannot absorb oral warfarin",
    "Warfarin is absorbed completely when given by mouth; these alleles affect metabolism in the liver, not absorption. Slow metabolizers are more sensitive to warfarin.", MECH],
   ["They need heparin instead of warfarin",
    "Nothing rules warfarin out for these patients; it simply has a stronger effect in them because S-warfarin is cleared slowly. They are warfarin-sensitive. Heparin replaces warfarin in pregnancy or alongside it during the early bridge, not because of cytochrome P450 2C9 alleles.", LAY]], 51),

Q(T_PK, IO_CONTRA, "contraindication",
  "Why is warfarin contraindicated in pregnancy?",
  [["It crosses the placenta and causes birth defects",
    "Correct. Warfarin crosses the placenta, so it is contraindicated in pregnancy, and birth defects are listed among its toxicities. Heparin, by contrast, does not cross the placenta. Heparin is therefore the anticoagulant used when a pregnant patient needs one."],
   ["It is concentrated in breast milk",
    "Warfarin is not present in breast milk. Its problem in pregnancy is that it crosses the placenta and causes birth defects. Unfractionated heparin also stays out of breast milk and, unlike warfarin, does not cross the placenta, which is why heparin is used in pregnancy.", REV],
   ["It cannot be monitored in pregnancy",
    "The international normalized ratio can be measured in anyone. The reason to avoid warfarin in pregnancy is that it crosses the placenta and causes birth defects.", LAY],
   ["It causes heparin-induced thrombocytopenia",
    "Heparin-induced thrombocytopenia comes from antibodies to heparin and platelet factor 4; warfarin does not cause it. Warfarin is avoided in pregnancy because it crosses the placenta.", MECH]], 48, 52),

# ---- monitoring (slides 50, 51) --------------------------------------------------------------------------------
Q(T_MON, IO_PROT, "monitoring",
  "Which laboratory value is used to monitor warfarin therapy?",
  [["International normalized ratio",
    "Correct. Warfarin is monitored with the prothrombin time and the international normalized ratio (INR). The prothrombin time reflects factors II, VII and X, the vitamin K-dependent factors that warfarin lowers."],
   ["Activated partial thromboplastin time",
    "The activated partial thromboplastin time is the test for unfractionated heparin and for lepirudin and argatroban. Warfarin is followed with the prothrombin time and the international normalized ratio (INR).", ADJ],
   ["Anti-factor Xa assay",
    "The anti-factor Xa assay is for low molecular weight heparin in renal failure or at extremes of weight. Warfarin is followed with the international normalized ratio.", ADJ],
   ["Hemoglobin",
    "Hemoglobin is the value used to monitor erythropoiesis stimulating agent therapy for anemia. Warfarin's effect on clotting is followed with the international normalized ratio.", ADJ]], 50),

Q(T_MON, IO_PROT, "monitoring",
  "Why is warfarin followed with the international normalized ratio rather than the prothrombin time alone?",
  [["Prothrombin time varies from lab to lab",
    "Correct. The prothrombin time is a measured value that varies from lab to lab, depending on the reagent. The international normalized ratio (INR) is calculated from it and normalizes for each reagent's International Sensitivity Index, so results compare everywhere."],
   ["Prothrombin time misses factor VII",
    "The prothrombin time does measure factor VII, along with factors II and X. The international normalized ratio (INR) is used because the prothrombin time varies from lab to lab and needs normalizing.", REV],
   ["The ratio measures warfarin levels",
    "Warfarin levels are not measured; the international normalized ratio (INR) is calculated from the patient's prothrombin time against a reference. Its purpose is to correct the lab-to-lab variation in the prothrombin time.", MECH],
   ["The ratio needs no blood sample",
    "The international normalized ratio (INR) is calculated from a prothrombin time, which is a blood test. It is used because it normalizes the prothrombin time, which varies between labs.", LAY]], 50),

Q(T_MON, IO_PROT, "monitoring",
  "For most patients taking warfarin, what is the therapeutic international normalized ratio?",
  [["2-3",
    "Correct. For the vast majority of patients the therapeutic international normalized ratio (INR) is 2 to 3. Higher-risk patients, such as those with mechanical heart valves or warfarin resistance, may be kept at a higher target."],
   ["1-1.5",
    "An international normalized ratio (INR) of 1 to 1.5 is below the therapeutic range, so the patient is under-anticoagulated. The therapeutic range for most patients is 2 to 3, with a higher target only for high-risk patients.", STAGE],
   ["1.5-2",
    "An international normalized ratio (INR) of 1.5 to 2 is below the therapeutic range and leaves the patient under-anticoagulated. Most patients on warfarin aim for 2 to 3.", STAGE],
   ["4-5",
    "An international normalized ratio (INR) above 4 raises the risk of intracranial hemorrhage, and above 5 vitamin K1 (phytonadione) is given. Most patients are kept at 2 to 3, with a higher target only for high-risk patients such as those with mechanical heart valves.", REV]], 50, 51),

Q(T_MON, IO_IND, "indication",
  "Which patient may need warfarin titrated to a higher than usual international normalized ratio?",
  [["One with a mechanical heart valve",
    "Correct. Higher international normalized ratio (INR) levels are used in high-risk patients, such as those with mechanical heart valves or warfarin resistance. Most other patients stay at the usual target of 2 to 3."],
   ["One who is elderly",
    "Elderly patients are listed among those in whom warfarin's action is increased and bleeds are more likely, so they are not pushed higher. Mechanical heart valves are the high-risk example.", REV],
   ["One with cytochrome P450 2C9 slow alleles",
    "Slow cytochrome P450 2C9 (CYP2C9) alleles make a patient more sensitive to warfarin, so higher levels would be dangerous. Patients with mechanical heart valves are the ones kept higher.", REV],
   ["One with liver cirrhosis",
    "Poor liver function means fewer clotting factors are made, which increases warfarin's action. Such a patient is at higher bleeding risk, not in need of a higher target; mechanical valves are.", REV]], 51, 49),

# ---- toxicity and reversal (slide 52) --------------------------------------------------------------------------
Q(T_TOX, IO_IND, "drug choice",
  "A patient on warfarin has an international normalized ratio above 5 and no serious bleeding. What is given?",
  [["Phytonadione",
    "Correct. Above an international normalized ratio (INR) of 5, vitamin K1 (phytonadione) is given by mouth, intravenously or subcutaneously while warfarin is held. It is not an instant fix: it lets the liver make new clotting factors."],
   ["Protamine sulfate",
    "Protamine sulfate binds and reverses heparin; it has no effect on warfarin. An international normalized ratio (INR) above 5 on warfarin is treated with vitamin K1 (phytonadione).", MECH],
   ["Idarucizumab",
    "Idarucizumab is a monoclonal antibody against dabigatran, used for its reversal before emergency surgery or in uncontrolled bleeding. Warfarin's antidote is vitamin K1.", ADJ],
   ["Andexanet alfa",
    "Andexanet alfa is a modified factor Xa designed to reverse apixaban and rivaroxaban, with a boxed warning for thrombosis. Warfarin is reversed with vitamin K1 (phytonadione).", ADJ]], 52),

Q(T_TOX, IO_IND, "drug choice",
  "A patient on warfarin has serious bleeding. What is given?",
  [["Fresh frozen plasma and vitamin K",
    "Correct. Serious bleeding at any international normalized ratio (INR) is treated with fresh frozen plasma plus vitamin K. The plasma supplies ready-made clotting factors at once, while vitamin K lets the liver make new ones."],
   ["Vitamin K by itself, then recheck",
    "Vitamin K alone is the step for an international normalized ratio (INR) above 5 without serious bleeding; it acts slowly because new factors must be made. Serious bleeding needs fresh frozen plasma as well.", STAGE],
   ["Protamine sulfate and vitamin K",
    "Protamine sulfate binds heparin and reverses unfractionated heparin; it does nothing for warfarin, so pairing it with vitamin K leaves the bleeding unchecked. Serious warfarin bleeding is treated with fresh frozen plasma plus vitamin K.", MECH],
   ["Holding warfarin and waiting",
    "Holding warfarin is part of every reversal, but with warfarin's long half-life it does nothing quickly. Serious bleeding needs fresh frozen plasma plus vitamin K.", STAGE]], 52),

Q(T_TOX, IO_TOX, "adverse effect",
  "Which complication becomes more likely once the international normalized ratio rises above 4?",
  [["Intracranial hemorrhage",
    "Correct. Above an international normalized ratio (INR) of 4 the risk of intracranial hemorrhage increases, and above 5 vitamin K1 is given. Within the 2 to 3.5 range, bleeding occurs in fewer than 5 percent of patients."],
   ["Heparin-induced thrombocytopenia",
    "Heparin-induced thrombocytopenia is caused by antibodies to heparin and platelet factor 4, 5 to 10 days into heparin therapy. The danger of a high international normalized ratio (INR) on warfarin is intracranial hemorrhage.", MECH],
   ["Skin necrosis",
    "Warfarin skin necrosis is tied to protein C or protein S deficiency, not to a high international normalized ratio (INR). Above an INR of 4 the added risk is intracranial hemorrhage.", ADJ],
   ["Paradoxical clotting",
    "Clotting on warfarin is a problem of the first 24 to 48 hours, when protein C falls first. A high international normalized ratio (INR) means too much anticoagulation and a rising risk of intracranial hemorrhage.", REV]], 52),

Q(T_TOX, IO_CONTRA, "adverse effect",
  "In which patients can warfarin cause skin necrosis?",
  [["Those with protein C or S deficiency",
    "Correct. Skin necrosis is a warfarin toxicity in patients with protein C or protein S deficiency. Protein C already falls first on warfarin, and a patient with too little to begin with is hit hardest."],
   ["Those with renal failure",
    "Renal failure matters for low molecular weight heparin, fondaparinux, lepirudin and dabigatran. Warfarin skin necrosis is tied to protein C or protein S deficiency.", ADJ],
   ["Those with a mechanical heart valve",
    "A mechanical heart valve is a reason for a higher international normalized ratio (INR) target, not a skin necrosis risk. Warfarin skin necrosis occurs in protein C or S deficiency.", ADJ],
   ["Those who eat green leafy vegetables",
    "Green leafy vegetables supply vitamin K and decrease warfarin's effect; they do not cause necrosis. Skin necrosis occurs in patients with protein C or S deficiency.", ADJ]], 52),

Q(T_TOX, IO_EDU, "education",
  "What is the most important thing to teach a patient starting warfarin about its toxicity?",
  [["Recognize the signs of bleeding",
    "Correct. Bleeding is warfarin's main toxicity, and the patient should know its signs and symptoms. It occurs in fewer than 5 percent of patients in range, but the risk climbs sharply as the international normalized ratio (INR) rises."],
   ["Expect orange urine and tears",
    "Orange discoloration of tears, sweat and urine belongs to rifampin, not warfarin. The teaching point for warfarin is recognizing the signs and symptoms of bleeding.", ADJ],
   ["Stop the drug if the gums swell",
    "Gum swelling is not a listed warfarin effect, and stopping on one's own risks clots. What the patient must know are the signs and symptoms of bleeding. Bleeding occurs in fewer than 5 percent of patients in range but rises sharply above an international normalized ratio of 4, so recognizing it early matters most.", LAY],
   ["Avoid eating vegetables",
    "Vitamin K-rich vegetables lower warfarin's effect, but the point is a steady intake, not cutting vegetables out. The key safety teaching is to recognize bleeding.", LAY]], 52, 49),
]

# Held after review (2026-11-27): still flagged by the audit after its repair, so held, not padded.
HELD_AFTER_REVIEW = [
 "After warfarin is started, about how long does it take for its antithrombotic effect to develop?"
]
_n = len(QUESTIONS)
QUESTIONS = [x for x in QUESTIONS if x["q"] not in HELD_AFTER_REVIEW]
assert len(QUESTIONS) == _n - len(HELD_AFTER_REVIEW), "a held stem no longer matches"
