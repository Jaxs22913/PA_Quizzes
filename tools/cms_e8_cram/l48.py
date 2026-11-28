# -*- coding: utf-8 -*-
"""Lecture 48 (Disorders of Hemostasis and Thrombosis) cram topics, condensed from the slides.

The deck file is named for Prof. Shah; slide 1 says "Lecture reviewed by Luis Feliciano, MS, MPAS, PA-C"; the calendar
lists Mr. Feliciano as guest lecturer (Monday 16 November 2026). THERE IS NO RECORDING, so nothing here is "said in the
lecture": the gold card lists only what the SLIDES emphasize (red, bold, capitals, underline, warning words).

CRITERIA: one table per criteria set, score, cut-off or classification on the slides (memory cram_criteria_tables), each
with a labeled memory aid. Cells are the slide wording; slide conflicts are note rows (tools/cms_e8l48_scope.py: s40 vs
s41 timing, s41 typo cell, s59 factor IX phrase, s70 hemophilia C inheritance, s19 vs s23 platelet-raising drug class,
s13 upper platelet limit not keyed). The picture table (s41, 4 T's) was read from the 1920 px render.
Slide typos corrected: ADAMTS13 (s34), thrombomodulin (s11), microangiopathic (s29), Bernard-Soulier (s65), women (s60).
"""
L48C = "#46491c"

CRITERIA = [
{"id": "crit-l48-4ts", "label": "Heparin-Induced Thrombocytopenia: the 4 T&rsquo;s Score", "color": L48C,
 "tag": "Score &middot; Lecture 48 &middot; slide 41",
 "cols": ["The 4 T&rsquo;s", "2 points", "1 point", "0 points"], "widths": ["19%", "27%", "30%", "24%"], "rows": [
  ("<b>T</b>hrombocytopenia", "&gt;50% fall <b>and</b> platelet nadir &ge;20", "30&ndash;50% fall <b>or</b> platelet nadir 10&ndash;19", "&lt;30% fall <b>or</b> platelet nadir &lt;10"),
  ("<b>T</b>iming of fall in platelet count or other events", "Clear onset between <b>days 5 and 10</b>; <b>or</b> &lt;1 day if previous heparin exposure in last <b>30 days</b>",
   "Consistent with immunisation [sic] but not clear (e.g. missing counts); <b>or</b> onset <b>after day 10</b>; <b>or</b> &lt;1 day if previous heparin exposure in last <b>30&ndash;100 days</b>", "Onset &lt;4 days from start of heparin (and no recent exposure)"),
  ("<b>T</b>hrombosis or other events (e.g. skin)", "<b>New</b> thrombosis", "Progressive or recurrent thrombosis; <b>or</b> thrombosis suspected but not yet proven", "None"),
  ("o<b>T</b>her cause for thrombocytopenia", "<b>No</b> other cause", "<b>Possible</b> other cause", "<b>Definite</b> other cause present"),
  ("<b>Pre-test probability score</b>", "<b>6&ndash;8 = High</b>", "<b>4&ndash;5 = Intermediate</b>", "<b>0&ndash;3 = Low</b>"),
  {"note": "Slide 40 says onset is &ldquo;typically days 5&ndash;14&rdquo; and that the fall comes <b>before day 5</b> after heparin in the last 100 days; the table scores days 5&ndash;10 and uses 30 and 30&ndash;100 days. For the score use the table. The 1-point timing cell on the slide reads &ldquo;immunisation&rdquo; (a typo, read as &ldquo;a fall at days 5&ndash;10 but not clear&rdquo;). Platelet units are thousands per microliter."},
 ], "mnemonic": {"hook": "Four rows, each 0, 1 or 2, so the top score is 8. Think &ldquo;how bad, how soon, any clot, any other cause?&rdquo; and add up. 6&ndash;8 High, 4&ndash;5 Intermediate, 0&ndash;3 Low.",
  "key": [["Thrombocytopenia", "&gt;50% fall = 2; 30&ndash;50% = 1; &lt;30% = 0"], ["Timing", "days 5&ndash;10 = 2; after day 10 or unclear = 1; &lt;4 days with no recent heparin = 0"],
          ["Thrombosis", "new = 2; progressive, recurrent or suspected = 1; none = 0"], ["oTher cause", "none = 2; possible = 1; definite = 0"],
          ["Total", "6&ndash;8 high, 4&ndash;5 intermediate, 0&ndash;3 low"]],
  "breaks": "The 2-point answer for the last T is &ldquo;no other cause&rdquo; (the more other causes, the fewer points). Recent heparin (last 30 days) lets a fall in under 1 day score 2; exposure 30&ndash;100 days ago scores only 1."}},

{"id": "crit-l48-platelets", "label": "Platelet Count and Bleeding Risk", "color": L48C,
 "tag": "Cut-offs &middot; Lecture 48 &middot; slides 14, 18, 23",
 "cols": ["Platelet count", "What the slide says (it underlines &ldquo;may&rdquo;)"], "widths": ["26%", "74%"], "rows": [
  ("<b>&lt; 150,000</b>", "Thrombocytopenia is defined (slide 14); generally <b>asymptomatic until below 50,000/uL</b>"),
  ("<b>&lt; 50,000/uL</b>", "May <b>bleed excessively with mild or moderate trauma</b> and with <b>surgery involving mucous membranes</b>; <b>bruises easily</b>; may have <b>petechiae/purpura</b> (slide 18)"),
  ("<b>&lt; 20,000/uL</b>", "May have <b>spontaneous bleeding</b>; has petechiae/purpura (slide 18)"),
  ("<b>&lt; 10,000/uL</b>", "At risk for <b>spontaneous intracranial bleeding</b> and serious hemorrhage (slide 18)"),
  ("<b>&lt; 25,000&ndash;30,000</b> (immune thrombocytopenia)", "<b>Treat</b> (or if significant bleeding); the remainder may be monitored serially, a patient-specific decision (slide 23)"),
  {"note": "Slide 13 gives the normal range as 150,000&ndash;450,000; learn only &ldquo;below 150,000&rdquo; and do not lean on the upper limit. Counts can normally be higher in females, young patients and non-Hispanic Black patients (slide 14)."},
 ], "mnemonic": {"hook": "Count down the thousands: 50 &rarr; 20 &rarr; 10. At 50 trauma and surgery bleed; at 20 it bleeds on its own; at 10 the brain is at risk.",
  "key": [["150", "thrombocytopenia starts; usually no symptoms yet"], ["50", "bleeds with a challenge; bruises"], ["20", "spontaneous bleeding"], ["10", "spontaneous intracranial bleeding"], ["25&ndash;30", "treat immune thrombocytopenia"]],
  "breaks": "Below 50 is when symptoms start, not below 150. The treatment line for immune thrombocytopenia (25,000&ndash;30,000) is its own number."}},

{"id": "crit-l48-dic", "label": "DIC: Slow Evolving vs Severe, Rapidly Evolving", "color": L48C,
 "tag": "Classification &middot; Lecture 48 &middot; slides 52&ndash;57",
 "cols": ["Feature", "Slow evolving", "Severe, rapidly evolving"], "widths": ["22%", "39%", "39%"], "rows": [
  ("Clinical picture (slide 54)", "Symptoms of <b>venous thromboembolism or pulmonary embolism</b> may be present", "<b>Puncture site bleeds persistently</b> (IV or arterial); <b>ecchymosis at injection sites</b>; <b>serious GI bleeding</b>"),
  ("Platelets (slide 56)", "<b>Mild</b> thrombocytopenia", "<b>Severe</b> thrombocytopenia"),
  ("PT / aPTT (slide 56)", "<b>Normal to minimally prolonged PT</b> (aPTT not given)", "<b>More prolonged PT and aPTT</b>"),
  ("Fibrinogen (slide 56)", "<b>Normal or moderately reduced</b> (an acute-phase reactant: <b>a decline on 2 consecutive measurements</b> helps)", "<b>Rapidly declining</b>"),
  ("D-dimer (slide 56)", "<b>Increased</b>", "<b>High</b>"),
  ("Management (slide 57)", "<b>Heparin</b> for slowly evolving DIC", "<b>Often fatal, especially if not caught early</b>"),
  {"note": "Both: supportive care and <b>treat the underlying cause</b>; <b>if bleeding, transfuse platelets and fresh frozen plasma or cryoprecipitate</b> (slide 57, not tied to one form). Overall labs (slide 55): schistocytes, hemoglobin and platelets down, PT/PTT up, fibrinogen down, D-dimer up. Mortality 30% to over 80% (slide 53). Common causes (slide 51): bacterial sepsis, trauma, obstetric complications (abruptio placentae, amniotic fluid embolism), malignancy (mucin-producing adenocarcinomas, acute promyelocytic leukemia)."},
 ], "mnemonic": {"hook": "Slow = Small (small lab changes, and clots). Rapid = Ruined (everything out of range, bleeding from every puncture).",
  "key": [["Slow", "mild platelet drop, PT nearly normal, fibrinogen normal or a little low, D-dimer up; clots (venous thromboembolism); heparin"],
          ["Rapid", "severe platelet drop, PT and aPTT longer, fibrinogen falling fast, D-dimer high; bleeding at punctures and GI; often fatal"]],
  "breaks": "Heparin is the treatment named for the slow form only; the slide gives no aPTT for the slow form."}},

{"id": "crit-l48-vwd", "label": "von Willebrand Disease: Types and Labs", "color": L48C,
 "tag": "Classification &middot; Lecture 48 &middot; slides 60, 62",
 "cols": ["Type", "What is wrong", "Antigen", "Function", "Factor VIII"], "widths": ["11%", "29%", "20%", "20%", "20%"], "rows": [
  ("<b>1</b>", "<b>Quantitative</b> reduction in vWF (function and quantity)", "Total plasma vWF antigen <b>low, especially in type 1</b>", "Not given for type 1 alone", "Not markedly low"),
  ("<b>2</b>", "<b>Dysfunctional</b> vWF", "Not given for type 2 alone", "<b>Low, especially in type 2</b> (but can be normal)", "Not markedly low"),
  ("<b>3</b>", "<b>Absence</b> of vWF (rare)", "Not given for type 3 alone", "Not given for type 3 alone", "<b>Markedly diminished only in type 3</b>"),
  {"note": "All types (slide 62): <b>platelet function analyzer (PFA-100) prolonged</b>; <b>PT and PTT normal</b>, but PTT can be longer when factor VIII is low. vWD is the <b>&ldquo;MOST COMMON INHERITED BLEEDING DISORDERS&rdquo;</b> (slide capitals), in about 10&ndash;30% of women with menorrhagia (slide 60). Slide 59&rsquo;s phrase that vWF also binds factor IX is not relied on; the factor VIII link is. Treatment (slide 63): oral contraceptives for menorrhagia, desmopressin around surgery or acute bleeding, factor VIII and vWF; only for active bleeding or surgery; avoid aspirin and NSAIDs."},
 ], "mnemonic": {"hook": "Type 1 = less, type 2 = faulty, type 3 = three zeros (none at all). Only the worst, type 3, drags factor VIII down.",
  "key": [["1 = less", "quantity down (antigen low)"], ["2 = faulty", "function low, though it can test normal"], ["3 = none", "absent; factor VIII markedly low"], ["All", "platelet function analyzer prolonged, PT normal"]],
  "breaks": "Type 3 is rare. &ldquo;Factor VIII markedly diminished&rdquo; belongs to type 3 only."}},

{"id": "crit-l48-hemophilia", "label": "Hemophilia Types", "color": L48C,
 "tag": "Classification &middot; Lecture 48 &middot; slides 70, 74&ndash;75",
 "cols": ["Type", "Factor low", "Inheritance", "How common"], "widths": ["22%", "20%", "30%", "28%"], "rows": [
  ("<b>Hemophilia A</b> (&ldquo;classic&rdquo;)", "<b>Factor VIII</b> (F8 gene)", "<b>X-linked recessive</b>", "1 in 5,000 live male births"),
  ("<b>Hemophilia B</b> (&ldquo;Christmas disease&rdquo;)", "<b>Factor IX</b> (F9 gene)", "<b>X-linked recessive</b>", "1 in 30,000 live male births"),
  ("<b>Hemophilia C</b>", "<b>Factor XI</b> (F11 gene)", "<b>Autosomal</b> (the slide says dominant or recessive); males and females", "Rare: 1 in 100,000 live male and female births"),
  ("Acquired hemophilia", "A clotting factor, typically VIII (an autoantibody)", "Not given", "1.5 cases per million per year"),
  {"note": "All inherited types (slides 74&ndash;75): <b>PTT prolonged (may be normal, especially in B), PT normal, platelets normal</b>; clinically impossible to tell the types apart (slide 71); 30% have no family history (de novo). If the aPTT is abnormal a <b>mixing study</b> is done; no correction means an <b>inhibitor</b> (antibody). Slide 70&rsquo;s &ldquo;dominant or recessive&rdquo; for C is not relied on."},
 ], "mnemonic": {"hook": "A is the classic (VIII), B is Christmas (IX), C is the odd one out (XI) and is not X-linked, so it also affects girls.",
  "key": [["A", "factor VIII, X-linked, 1 in 5,000"], ["B", "factor IX, X-linked, 1 in 30,000"], ["C", "factor XI, autosomal, rare"]],
  "breaks": "The slide says the PTT may be normal, especially in hemophilia B; the PT is the normal one."}},

{"id": "crit-l48-labs", "label": "Hemostasis Lab Pattern by Disorder", "color": L48C,
 "tag": "Lab pattern &middot; Lecture 48 &middot; slides 22, 30&ndash;32, 56, 62, 65, 67, 74&ndash;75, 82, 89",
 "cols": ["Disorder", "Platelets", "PT", "PTT", "Bleeding time", "Other"], "widths": ["19%", "15%", "12%", "12%", "13%", "29%"], "rows": [
  ("<b>ITP</b>", "<b>Severe low</b> (may be &lt;10,000)", "Normal", "Normal", "Not on the slides", "Rest of blood count and marrow normal"),
  ("<b>TTP</b>", "Low", "Normal (&ldquo;normal coagulation profile&rdquo;)", "Normal (same line)", "Not on the slides", "Schistocytes, LDH up, haptoglobin down, direct antiglobulin test negative, <b>ADAMTS13 &lt;10%</b>"),
  ("<b>HUS</b>", "Low", "Not on the slides", "Not on the slides", "Not on the slides", "Same hemolysis labs; ADAMTS13 generally not involved"),
  ("<b>HIT</b>", "Moderate fall (typically &gt;20,000); not associated with bleeding", "Not on the slides", "Not on the slides", "Not on the slides", "Anti-PF4/heparin antibodies; serotonin release assay"),
  ("<b>DIC, slow</b>", "Mild low", "Normal to minimally prolonged", "Not on the slides", "Not on the slides", "Fibrinogen normal or a little low; D-dimer up"),
  ("<b>DIC, rapid</b>", "Severe low", "More prolonged", "More prolonged", "Not on the slides", "Fibrinogen falling fast; D-dimer high; schistocytes"),
  ("<b>von Willebrand disease</b>", "Normal", "Normal", "Normal, or longer if factor VIII is low", "Not on the slides (platelet function analyzer prolonged)", "vWF antigen or function low; factor VIII low only in type 3"),
  ("<b>Qualitative platelet disorders</b>", "<b>Normal</b>", "Normal", "Normal", "<b>Prolonged</b>", "Platelet aggregation studies"),
  ("<b>Hemophilia A, B, C</b>", "Normal", "Normal", "<b>Prolonged</b> (may be normal in B)", "Not on the slides", "Factor VIII, IX or XI low; mixing study"),
  ("<b>Vitamin K deficiency</b>", "Not on the slides", "<b>Prolonged first</b>", "Prolonged later", "Not on the slides", "Normal factor V, low factor VII"),
  ("<b>Factor V Leiden</b>", "Not on the slides", "Normal", "Normal", "Not on the slides", "DNA test or activated protein C resistance test"),
  {"note": "&ldquo;Not on the slides&rdquo; = the lecture gives no value. Protein C and S, antithrombin and prothrombin G20210A are tested by assays or a gene test (slides 95, 99, 104), with no PT or PTT given. PT = prothrombin time, PTT = activated partial thromboplastin time, LDH = lactate dehydrogenase, ITP = immune thrombocytopenia, TTP = thrombotic thrombocytopenic purpura, HUS = hemolytic uremic syndrome, HIT = heparin-induced thrombocytopenia, DIC = disseminated intravascular coagulation, PF4 = platelet factor 4."},
 ], "mnemonic": {"hook": "Normal platelets but bleeding means platelet FUNCTION (qualitative disorders, von Willebrand disease). Long PTT alone is hemophilia; PT first is vitamin K (factor VII); everything long with platelets and fibrinogen falling is DIC; low platelets with normal clotting times are ITP and TTP (no clotting values are given for HUS).",
  "key": [["Function", "platelets normal, bleeding time prolonged"], ["PTT alone", "hemophilia"], ["PT first", "vitamin K deficiency"], ["All long, fibrinogen down", "DIC"], ["Platelets low, times normal", "ITP and TTP; schistocytes separate TTP and HUS from ITP"]],
  "breaks": "A mild normal-looking PTT does not exclude hemophilia B, and the PTT can lengthen in von Willebrand disease when factor VIII is low."}},
]

TOPICS = [
{"id": "l48-emph", "label": "★ Emphasized — Disorders of Hemostasis and Thrombosis", "color": "#b8860b", "rows": [
  ["What this card is", "<b>There is no recording of Lecture 48</b>, so nothing below is &ldquo;said in the lecture&rdquo;. This is what the <b>slides themselves</b> emphasize (red, bold, capitals, underline, warning words). The deck file is named for Prof. Shah; slide 1 says &ldquo;reviewed by Luis Feliciano&rdquo;; Mr. Feliciano is the calendar&rsquo;s guest lecturer."],
  ["★ Slide: TTP", "<b>**Medical emergency**</b> (red bold, slides 26, 34); mainstay <b>therapeutic plasma exchange</b>; <b>ADAMTS13 &lt;10%</b> diagnostic; untreated TTP is fatal, &gt;85% recover with exchange (slides 32, 34)."],
  ["★ Slide: HIT", "<b>&ldquo;** GOLD Standard **&rdquo;</b> = serotonin release assay (slide 42); <b>not associated with bleeding</b> is the differentiating factor (slide 38); &ldquo;Bad!&rdquo; (slide 39); <b>never give heparin again</b>; <b>do not transfuse platelets</b> (slide 43)."],
  ["★ Slide: causes", "<b>Drugs</b> (thiazides, phenytoin, alcohol) are marked <b>&ldquo;most often the responsible cause&rdquo;</b> of decreased platelet production (slide 15)."],
  ["★ Slide: thresholds", "Bold counts, &ldquo;may&rdquo; underlined: <b>&lt;50,000</b> bleeds with trauma, <b>&lt;20,000</b> spontaneous bleeding, <b>&lt;10,000</b> intracranial bleeding (slide 18)."],
  ["★ Slide: capitals", "<b>&ldquo;MOST COMMON INHERITED BLEEDING DISORDERS&rdquo;</b> = von Willebrand disease (slide 60); <b>&ldquo;STOP THE DRUG!&rdquo;</b> for a drug-caused platelet function problem (slide 68)."],
  ["★ Slide: bold", "<b>Hemarthroses</b> in hemophilia (slide 71); <b>heterozygous, homozygous, acquired</b> for protein C and S (slides 93&ndash;94); <b>direct oral anticoagulants probably but not certainly</b> replace warfarin in antithrombin deficiency (slide 99)."],
  ["★ Slide: warning words", "Schistocytes <b>&ldquo;important to differentiate from ITP&rdquo;</b> (slide 30); <b>antithrombin is the target of heparin</b> (slide 11); <b>rapidly evolving DIC is often fatal</b> (slide 57)."],
  ["Slide tennis aid", "<b>PT</b> = &ldquo;playing tennis&rdquo; outdoors = <b>extrinsic</b>; <b>PTT</b> = &ldquo;table tennis&rdquo; indoors = <b>intrinsic</b> (slide 10)."],
 ]},
{"id": "l48-hemostasis", "label": "Hemostasis &amp; the Clotting Tests", "color": L48C, "rows": [
  ["Primary", "<b>Platelet plug</b>: activated platelets stick mainly through <b>von Willebrand factor</b>, release <b>ADP</b> and <b>thromboxane A2</b>, which activate nearby platelets (slides 5&ndash;6)."],
  ["Secondary", "<b>Fibrin clot</b> from the cascade: <b>fibrinogen &rarr; fibrin</b> mesh stabilizes the plug (slide 7). <b>Intrinsic</b> (inside the blood) and <b>extrinsic</b> (tissue factor, outside) <b>meet at factor X</b> in the common pathway (slides 8&ndash;9)."],
  ["Tests", "<b>PT = extrinsic</b>; <b>aPTT (PTT) = intrinsic</b> (slide 10)."],
  ["Brakes", "<b>Thrombomodulin</b> binds thrombin &rarr; activates <b>protein C</b> &rarr; inactivates <b>factors V and VIII</b>; <b>antithrombin III</b> binds excess thrombin (and is heparin&rsquo;s target) (slide 11)."],
  ["Fibrinolysis", "Tissue plasminogen activator turns plasminogen into <b>plasmin</b>, which digests fibrin (slide 12)."],
]},
{"id": "l48-tcp", "label": "Thrombocytopenia &amp; Immune Thrombocytopenia (ITP)", "color": "#2f5d6b", "rows": [
  ["Definition", "Platelets <b>&lt;150,000</b>; asymptomatic until <b>&lt;50,000</b> (slides 13&ndash;14)."],
  ["Decreased production", "Folate/B12 lack, radiation, chemotherapy, <b>drugs (most often)</b>, aplastic anemia, cancer in the marrow, recent immunization (slide 15)."],
  ["Increased destruction", "Antibodies (<b>ITP</b>), <b>heparin</b>, consumption (<b>DIC</b>), trauma to platelets (prostheses), drugs (slide 16)."],
  ["Sequestration", "Enlarged spleen holds more than the usual <b>25&ndash;33%</b>: lymphoma, cirrhosis, infection, other malignancies (slide 17)."],
  ["Management", "Treat the cause: stop the drug; <b>avoid aspirin and antiplatelet drugs</b>; steroids, immunosuppressants, intravenous immunoglobulin, rituximab, receptor agonists; splenectomy (slide 19)."],
  ["ITP", "<b>Antibodies bind platelets</b>; primary = most adults; <b>acute</b> = children after a viral illness, resolves in &lt;6 months; <b>chronic</b> = adults, especially <b>women 20&ndash;40</b> (slides 21&ndash;22)."],
  ["ITP labs", "Platelets may be <b>&lt;10,000</b>; <b>rest of blood count, PT, PTT and marrow normal</b> (slide 22); schistocytes separate it from TTP and HUS (slide 30)."],
  ["ITP treatment", "Treat if <b>&lt;25,000&ndash;30,000</b> or significant bleeding. Names only: prednisone or dexamethasone &plusmn; intravenous immunoglobulin or anti-D; then rituximab or thrombopoietin receptor agonists, fostamatinib, splenectomy (slide 23)."],
]},
{"id": "l48-tma", "label": "TTP &amp; HUS (Thrombotic Microangiopathy)", "color": "#7a3b2e", "rows": [
  ["Both", "<b>Thrombocytopenia + fragmented red cells</b> (microangiopathic hemolytic anemia): LDH up, <b>unconjugated bilirubin up</b>, <b>haptoglobin down</b> (slide 25)."],
  ["TTP", "<b>ADAMTS13 deficiency or antibodies</b> &rarr; ultra-large vWF multimers aggregate platelets. <b>Pentad:</b> hemolytic anemia, thrombocytopenia, renal failure, neurologic symptoms, fever. More common in <b>women</b> (slide 26)."],
  ["TTP labs", "Schistocytes (helmet, triangular), <b>direct antiglobulin test negative</b>, <b>normal coagulation</b>, <b>ADAMTS13 &lt;10%</b> diagnostic (slides 30, 32)."],
  ["TTP treatment", "<b>Plasma exchange</b> until platelets normal and no hemolysis for &ge;2 days; adjuncts: steroids, <b>rituximab</b> (fewer relapses), <b>caplacizumab</b> (anti-vWF nanobody); untreated fatal, &gt;85% recover; relapse 25&ndash;45% (slides 34&ndash;35)."],
  ["HUS", "<b>Renal failure + hemolytic anemia + thrombocytopenia</b> after (often bloody) <b>diarrhea</b>; <b>Shiga toxin</b> (<i>Shigella</i>, <i>E. coli</i> O157:H7); <b>children</b>; ADAMTS13 generally not involved (slides 28&ndash;29)."],
  ["HUS treatment", "<b>Supportive</b>; ~40% of children with diarrhea need dialysis; mortality &lt;5% with diarrhea, ~26% without; <b>eculizumab</b> (anti-C5) for atypical HUS (slide 36)."],
  ["TTP vs HUS", "Signs are indistinguishable except <b>neurologic symptoms are less common in HUS</b> (slide 27)."],
]},
{"id": "l48-hit", "label": "Heparin-Induced Thrombocytopenia (HIT)", "color": "#5a3a5e", "rows": [
  ["What", "<b>Antibodies to platelet factor 4 + heparin</b> activate platelets &rarr; aggregation, <b>venous and arterial thrombosis</b>; platelets moderately low (&gt;20,000) and <b>no bleeding</b>; more common with <b>unfractionated</b> heparin; thrombosis risk for <b>1 month</b> (slides 38&ndash;39)."],
  ["Timing", "Typically <b>days 5&ndash;14</b>; <b>before day 5</b> if heparin in the last 100 days (slide 40)."],
  ["Tests", "<b>4 T&rsquo;s</b> (above); ELISA = low specificity; IgG ELISA = more specific, less sensitive; <b>serotonin release assay = gold standard</b> (lower sensitivity, higher specificity than ELISA) (slide 42)."],
  ["Management", "Duplex Doppler of the legs; <b>switch heparin; never give it again</b>; anticoagulate 3&ndash;6 months if thrombosis; <b>warfarin alone may precipitate thrombosis (venous gangrene)</b>; <b>do not transfuse platelets</b> (slide 43)."],
  ["Drugs", "<b>Argatroban</b> (FDA approved for HIT); <b>bivalirudin</b> (effective, not approved); <b>fondaparinux</b> (effective, not approved); direct oral anticoagulants (not approved) (slide 44)."],
]},
{"id": "l48-dic", "label": "Disseminated Intravascular Coagulation (DIC)", "color": "#4a5a2a", "rows": [
  ["Definition", "<b>Acquired</b> syndrome of intravascular activation of coagulation with loss of localization (slide 47)."],
  ["Mechanism", "Procoagulant released (tissue factor, lipopolysaccharide); <b>uncontrolled thrombin</b>, lost natural anticoagulants, abnormal fibrinolysis; clots plug small vessels, <b>use up platelets and factors</b>; fibrin degradation products then block clotting: <b>prothrombotic &rarr; antithrombotic</b> (slides 48&ndash;50)."],
  ["Causes", "<b>Bacterial sepsis, trauma, obstetric</b> (abruptio placentae, amniotic fluid embolism), <b>malignancy</b> (mucin-producing adenocarcinomas, acute promyelocytic leukemia) (slide 51)."],
  ["Signs", "Petechiae, ecchymoses, bleeding, shock; organs: kidneys, liver, lungs, brain; <b>mortality 30% to &gt;80%</b> (slides 49, 53)."],
  ["Labs", "Schistocytes; hemoglobin and platelets down; <b>PT/PTT up; fibrinogen down; D-dimer up</b> (slide 55)."],
  ["Treat", "Supportive; <b>treat the cause</b>; <b>heparin for slow</b>; platelets plus fresh frozen plasma or cryoprecipitate if bleeding; rapid is often fatal (slide 57)."],
]},
{"id": "l48-vwd-qpd", "label": "von Willebrand Disease &amp; Qualitative Platelet Disorders", "color": "#5e4123", "rows": [
  ["vWD", "Hereditary <b>von Willebrand factor</b> deficiency; vWF binds <b>glycoprotein Ib</b> on platelets and keeps <b>factor VIII</b> normal (slide 59); most common inherited bleeding disorder; <b>menorrhagia</b>, bruising, bleeding gums, epistaxis (slides 60&ndash;61)."],
  ["vWD labs / treatment", "<b>Platelet function analyzer prolonged</b>; PT, PTT normal (PTT may lengthen); <b>oral contraceptives</b>, <b>desmopressin</b>, factor VIII + vWF; only for bleeding or surgery; <b>avoid aspirin and NSAIDs</b>, no contact sports (slides 62&ndash;63)."],
  ["Qualitative", "Platelet <b>count normal, function abnormal</b>. Inherited: <b>Bernard-Soulier</b> (giant platelets), <b>von Willebrand</b>, <b>thrombasthenia</b>. Acquired (more common): <b>aspirin/NSAIDs</b>, <b>renal failure</b>, leukemia (slide 65)."],
  ["Diagnosis", "<b>Prolonged bleeding time</b>, normal platelet count, normal PT/aPTT; <b>platelet aggregation studies</b> (slide 67)."],
  ["Treat", "<b>STOP THE DRUG</b>; transfuse normal platelets; for von Willebrand disease, aspirin overdose or cirrhosis: <b>desmopressin or cryoprecipitate</b> (slide 68)."],
]},
{"id": "l48-hemophilia", "label": "Hemophilia", "color": "#2f5d6b", "rows": [
  ["Signs", "Prolonged bleeding after injury, surgery, tooth extraction; menorrhagia, hematochezia, melena; <b>hemarthroses</b>; severe = spontaneous bleeding; infants in the first 18 months; severe found at circumcision; adults/adolescents: <b>muscles and joints</b>; 30% no family history (slides 71, 73)."],
  ["Labs", "<b>Long PTT, normal PT, normal platelets</b> (PTT may be normal, esp. B); factor assays; <b>mixing study</b> &rarr; inhibitor if no correction; genetic testing mainly for counseling female first-degree relatives (slides 74&ndash;75)."],
  ["Treat", "<b>Recombinant factor VIII or IX</b> in emergencies; <b>avoid antiplatelet drugs</b>; <b>hepatitis B vaccine</b>; fresh frozen plasma + antifibrinolytic; prophylaxis (slide 76)."],
  ["Hemophilia A only", "<b>Desmopressin</b> (releases factor VIII and vWF): <b>not for severe</b>; <b>tachyphylaxis</b>, factor VIII after 3 doses; test dose first. <b>Emicizumab</b> for severe A (slide 77)."],
  ["Prognosis", "<b>Hepatitis C and HIV</b> in almost 50% (2nd leading cause of death); severe: life expectancy ~10 years less; mild to moderate near normal (slide 78)."],
]},
{"id": "l48-vitk", "label": "Vitamin K Deficiency &amp; Cirrhosis", "color": "#7a3b2e", "rows": [
  ["Vitamin K", "Fat-soluble; food + intestinal bacteria; stored in the liver; needed for <b>factors II, VII, IX, X</b> and <b>proteins C and S</b> (slide 80)."],
  ["Signs", "Mucosal/GI bleeding, ecchymoses, menorrhagia, hematuria, surgical bleeding (slide 81)."],
  ["Labs", "<b>PT/INR prolonged first</b> (factor VII has the shortest half-life); aPTT later; <b>normal factor V with low factor VII</b> (slide 82)."],
  ["Treat", "<b>Parenteral vitamin K</b>; <b>fresh frozen plasma</b> for severe hemorrhage; correct the cause (slide 83)."],
  ["Cirrhosis", "<b>Thrombocytopenia</b> is the most common hematologic abnormality, mainly from <b>portal hypertension with congestive splenomegaly</b> (slide 85)."],
]},
{"id": "l48-thrombophilia", "label": "Thrombophilias: Factor V Leiden, Protein C and S, Antithrombin, Prothrombin G20210A", "color": "#5a3a5e", "rows": [
  ["Factor V Leiden", "<b>Most common inherited thrombophilia</b>; activated protein C cannot inactivate factor V; <b>PT/aPTT normal</b>; DNA or activated-protein-C-resistance test; most carriers never clot (~5% heterozygotes) (slides 87&ndash;89)."],
  ["Test when", "VTE <b>&lt;50 years</b>, atypical sites (ovarian, renal vein), unexplained arterial clot, family history, clot despite prophylaxis, recurrent; not after a first provoked episode or over 50 (slide 90)."],
  ["Treat (FVL, C, S)", "Same as the general population; prophylaxis for heterozygotes having surgery; <b>indefinite</b> anticoagulation for unprovoked life-threatening, unusual-site or recurrent VTE (slides 91, 96)."],
  ["Protein C", "Heterozygous 0.2&ndash;0.5%; ~75% get VTE; homozygous = <b>neonatal purpura fulminans</b> (first day of life); acquired in liver disease, vitamin K deficiency, DIC, <b>warfarin</b> (slide 93)."],
  ["Protein S", "<b>Cofactor for activated protein C</b>; like protein C; homozygous = neonatal purpura fulminans; acquired in DIC and warfarin (slide 94). Diagnosis: antigenic assays; protein C also functional (slide 95)."],
  ["Antithrombin", "Inhibits <b>thrombin and factor Xa</b>; heterozygous 0.2&ndash;0.4%, ~50% get venous clots; <b>homozygous lethal in utero</b>; acquired in DIC, liver disease, nephrotic syndrome, <b>heparin</b> (slide 98). Activity assay first; <b>warfarin; avoid heparin</b> (slide 99)."],
  ["Prothrombin G20210A", "<b>2nd most common</b> inherited thrombophilia; factor II mutation, <b>autosomal dominant</b>; VTE risk <b>3&ndash;4x</b>; mostly Caucasian; <b>genetic test</b> (PCR), the prothrombin level cannot screen; anticoagulant, likely indefinite (slides 101&ndash;104)."],
]},
{"id": "l48-aps", "label": "Antiphospholipid Syndrome", "color": L48C, "rows": [
  ["What", "<b>Autoimmune</b>: antibodies against phospholipids (<b>beta-2 glycoprotein I</b>); venous or arterial thrombosis or <b>pregnancy morbidity</b> plus persistent antibodies; primary or secondary to <b>lupus</b> (slides 106&ndash;107)."],
  ["Types", "<b>Thrombotic</b>; <b>obstetric</b> (recurrent loss, premature birth, preeclampsia); <b>catastrophic</b> (rare, rapid multi-organ clots) (slide 106)."],
  ["Diagnosis", "History/exam, blood count, PT/aPTT, creatinine, urinalysis, lupus testing, <b>antibody testing; confirm at least 12 weeks later</b> (slide 108)."],
  ["Treat", "<b>Aspirin</b> (esp. obstetric); avoid <b>smoking and oral contraceptives</b>; <b>warfarin better than direct oral anticoagulants</b> (esp. arterial); treat the autoimmune disease (slide 109)."],
]},
{"id": "l48-ages", "label": "Ages &amp; Populations (Lecture 48)", "color": L48C, "rows": [
  ["Children", "Acute ITP after a viral illness (&lt;6 months); <b>HUS</b> after diarrhea (~40% need dialysis); hemophilia in the first 18 months; neonatal purpura fulminans (protein C or S) (slides 22, 29, 36, 73, 93&ndash;94)."],
  ["Adults", "Chronic ITP in women 20&ndash;40; TTP more in women; von Willebrand disease in 10&ndash;30% of women with menorrhagia; factor V Leiden testing for VTE under 50 (slides 22, 26, 60, 90)."],
  ["Elderly", "Not taught as a population; only: factor V Leiden testing usually not after a first episode over 50 (slide 90)."],
]},
]
