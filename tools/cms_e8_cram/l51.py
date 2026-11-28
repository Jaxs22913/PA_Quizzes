# -*- coding: utf-8 -*-
"""Lecture 51 (Transfusion Therapy, Dr. Matt Ward) cram topics, condensed from the slides.

Deck cited: "Transfusion_Therapy_110_Minutes_With_Speaker_Notes.pptx" (52 slides, the lecture as delivered);
slides 1-49 are the same slides in the plain "Transfusion_Therapy.pptx", slide 50 (septic transfusion reaction) is
only in the narrated deck (tools/cms_e8l51_scope.py lists every difference).

CRITERIA: one table per threshold, definition, classification or clue table on the slides (memory
cram_criteria_tables), each with a labeled memory aid. Cells are the slide wording. Product doses and numeric
contents (slides 20, 25, 31) are left out (class no-dosing rule); slide 25's plasma effect number is half hidden by the
presenter thumbnail, so only "raises most coagulation factor levels" is kept; slide 22's upper limit of normal
(400,000) is not a cell because Lecture 48 gives 450,000; slide 10's question-marked lines are not used.

The gold card leads with what the narration stressed (recording flags file
cms-l51-transfusion-therapy-ward-narrated.flags.md): the narrated deck is a scripted video with a webcam strip; it
gives no "this is on the exam" line, so the card lists what it repeated or told students to keep together.
"""
L51C = "#46491c"

CRITERIA = [
{"id": "crit-l51-rbc-threshold", "label": "Red Cell Transfusion: Hemoglobin Thresholds", "color": L51C,
 "tag": "Thresholds &middot; Lecture 51 &middot; slides 8&ndash;9",
 "cols": ["Setting", "Consider packed red blood cells when hemoglobin is"], "widths": ["58%", "42%"], "rows": [
  ("<b>Stable hospitalized adult</b> (restrictive strategy)", "<b>&lt; 7 g/dL</b>"),
  ("<b>Cardiac surgery</b>", "<b>7.5 g/dL</b> may be used"),
  ("<b>Orthopedic surgery</b> or <b>preexisting cardiovascular disease</b>", "<b>8 g/dL</b> may be used"),
  ("Effect of one unit in a stable adult", "Raises <b>hematocrit by 3%</b> and <b>hemoglobin by about 1 g/dL</b> (volume 250&ndash;350 ml)"),
  {"note": "&ldquo;The number is not an automatic mandate&rdquo;: assess symptoms, oxygen delivery, active bleeding and alternatives; hemorrhagic shock or organ ischemia needs individualized, urgent decision-making; reassess clinical status and hemoglobin after transfusion (slide 9). During acute hemorrhage hematocrit and hemoglobin lag behind the clinical picture (slide 11)."},
 ], "mnemonic": {"hook": "Seven is the default; the heart and the bones raise the bar: 7 stable, 7.5 cardiac surgery, 8 orthopedic surgery or cardiovascular disease.",
  "key": [["7", "stable hospitalized adult: below 7 g/dL (restrictive)"], ["7.5", "cardiac surgery"], ["8", "orthopedic surgery or preexisting cardiovascular disease"],
          ["1 and 3", "one unit: hemoglobin up about 1 g/dL, hematocrit up 3%"]],
  "breaks": "A threshold only tells you when to consider a transfusion; symptoms, bleeding and shock override the number."}},

{"id": "crit-l51-platelet", "label": "Platelet Transfusion: Count Thresholds", "color": L51C,
 "tag": "Thresholds &middot; Lecture 51 &middot; slides 22&ndash;23",
 "cols": ["Platelet count", "Situation on the slide"], "widths": ["30%", "70%"], "rows": [
  ("<b>&lt; 10,000</b>", "Asymptomatic patients"),
  ("<b>&lt; 20,000</b>", "With risk factors"),
  ("<b>&lt; 50,000</b>", "With an invasive surgical procedure"),
  ("<b>&lt; 100,000</b>", "With neurologic or cardiac surgery"),
  ("Contraindications", "Disorders of platelet activation: <b>thrombotic thrombocytopenic purpura</b> and <b>heparin-induced thrombocytopenia</b>; transfusion may worsen thrombosis"),
  {"note": "One unit raises the platelet count by up to 50,000 (slide 20). Slide 33: avoid routine use in heparin-induced thrombocytopenia or thrombotic thrombocytopenic purpura unless there is life-threatening bleeding."},
 ], "mnemonic": {"hook": "10-20-50-100: Ten if you feel fine, Twenty with risk factors, Fifty for the Knife (invasive procedure), a Hundred for the Head or Heart (neurologic or cardiac surgery).",
  "key": [["10", "asymptomatic"], ["20", "with risk factors"], ["50", "invasive surgical procedure"], ["100", "neurologic or cardiac surgery"],
          ["TTP and HIT", "disorders of platelet activation: transfusion may worsen thrombosis (avoid unless life-threatening bleeding)"]],
  "breaks": "The slide&rsquo;s normal range (150,000 to 400,000) differs from Lecture 48 (150,000 to 450,000): do not lean on the upper limit."}},

{"id": "crit-l51-products", "label": "Blood Products: Shelf Life, Volume and Effect", "color": L51C,
 "tag": "Product facts &middot; Lecture 51 &middot; slides 8, 20, 25, 31",
 "cols": ["Product", "Shelf life", "Volume", "Effect of one unit"], "widths": ["26%", "24%", "16%", "34%"], "min_width": "520px", "rows": [
  ("<b>Packed red cells</b>", "Not on the slides", "250&ndash;350 ml", "Hematocrit up 3%, hemoglobin up about 1 g/dL"),
  ("<b>Platelets</b>", "<b>5 days</b>", "250&ndash;300 ml", "Raises the platelet count by up to 50,000; suspended in plasma"),
  ("<b>Fresh frozen plasma</b>", "<b>1 year frozen, 24 h thawed</b>", "200&ndash;250 ml", "Raises most coagulation factor levels (each factor and fibrinogen are in it)"),
  ("<b>Cryoprecipitate</b>", "<b>1 year frozen, 4 h thawed</b>", "Not on the slides", "Raises fibrinogen 75 mg/dL (factor VIII, fibrinogen, von Willebrand factor)"),
  {"note": "Cryoprecipitate is the cold insoluble fraction of fresh frozen plasma, made by freezing and repeatedly thawing it; its primary role is replacing fibrinogen or von Willebrand factor (slides 29, 31). Doses are on the slides but are not learned."},
 ], "mnemonic": {"hook": "Platelets last Five days; plasma thaws for a day (24 h); cryo thaws for only 4 hours; both frozen products keep a year.",
  "key": [["5 days", "platelets"], ["1 year + 24 h", "fresh frozen plasma: frozen, then thawed"], ["1 year + 4 h", "cryoprecipitate: frozen, then thawed"],
          ["75 mg/dL", "fibrinogen rise from cryoprecipitate"], ["+50,000", "platelet count rise from a platelet unit (up to)"]],
  "breaks": "Red cell shelf life and cryoprecipitate volume are not on the slides."}},

{"id": "crit-l51-indications", "label": "Blood Products: Indications, Cautions and Complications", "color": L51C,
 "tag": "Classification &middot; Lecture 51 &middot; slide 33",
 "cols": ["Product", "Indications", "Avoid / use caution", "Key complications"], "widths": ["16%", "28%", "30%", "26%"], "min_width": "560px", "rows": [
  ("<b>Whole blood</b>", "Life-threatening hemorrhage needing RBCs and hemostatic components", "Not for isolated anemia; ensure compatible units", "Hemolysis, TACO, TRALI"),
  ("<b>Packed RBCs</b>", "Symptomatic anemia or blood loss with inadequate oxygen delivery", "Not for volume expansion alone", "TACO, hemolytic reaction"),
  ("<b>Platelets</b>", "Thrombocytopenic bleeding; selected procedures", "Avoid routine use in HIT/TTP unless life-threatening bleeding", "Bacterial contamination, febrile reaction, alloimmunization"),
  ("<b>FFP</b>", "Bleeding with multiple factor deficiencies; MTP", "Not for volume expansion or mild INR elevation without bleeding", "TACO, TRALI, allergic reaction"),
  ("<b>Cryoprecipitate</b>", "Bleeding with low fibrinogen", "Not for volume expansion; use factor concentrates if indicated/available", "Allergic reactions, infection"),
  {"note": "Slide footer: avoid/caution items are generally clinical-use restrictions, not universal absolute contraindications. RBC = red blood cell; TACO = transfusion-associated circulatory overload; TRALI = transfusion-related acute lung injury; HIT = heparin-induced thrombocytopenia; TTP = thrombotic thrombocytopenic purpura; FFP = fresh frozen plasma; MTP = massive transfusion protocol; INR = international normalized ratio."},
 ], "mnemonic": {"hook": "Volume is never the reason: red cells, plasma and cryo are not for volume expansion. Then match the leak: red cells for oxygen, platelets for platelet bleeding, plasma for many factors, cryo for fibrinogen, whole blood when everything is gone.",
  "key": [["Whole blood", "everything lost at once; not isolated anemia"], ["Red cells", "oxygen delivery; TACO, hemolysis"], ["Platelets", "thrombocytopenic bleeding; not HIT/TTP; bacteria"],
          ["Plasma", "many factors or MTP; not mild INR; TACO, TRALI, allergy"], ["Cryo", "low fibrinogen; allergy, infection"]],
  "breaks": "Platelets are the one with bacterial contamination; cryoprecipitate and plasma carry the allergic reactions."}},

{"id": "crit-l51-modified-rbc", "label": "Modified Red Cells: What Each Is For", "color": L51C,
 "tag": "Classification &middot; Lecture 51 &middot; slides 12&ndash;13",
 "cols": ["Alteration", "Purpose on the slide"], "widths": ["26%", "74%"], "rows": [
  ("<b>Leukocyte-reduced</b>", "Avoids <b>febrile reactions due to antibodies against donor leukocytes</b>; prevents <b>sensitization</b> in patients who may be eligible for bone marrow transplantation; reduces <b>CMV</b> (cytomegalovirus) transmission"),
  ("<b>Irradiated</b>", "Eliminates the capacity of <b>T-lymphocytes to proliferate</b>, causing <b>graft versus host disease</b>; for transplant patients, neonates, immunocompromised; avoid related donors"),
  ("<b>Washed</b>", "<b>Removes donor plasma</b>; reduces <b>allergic reactions</b> (hypersensitivity to plasma, <b>IgA deficiency</b>)"),
  ("<b>Frozen</b>", "<b>Rare blood types</b>: freezing saves them for up to <b>10 years</b>"),
 ], "mnemonic": {"hook": "Name the unwanted guest, then remove it: Leukocytes (fever, CMV) get reduced; T cells (graft versus host) get irradiated; Plasma (allergy, IgA) gets washed away; Rare types get frozen.",
  "key": [["Leukocytes", "reduced: fever, sensitization, CMV"], ["T cells", "irradiated: graft versus host disease"], ["Plasma", "washed: allergy, IgA deficiency"], ["Rare", "frozen: up to 10 years"]]}},

{"id": "crit-l51-abo", "label": "Blood Types: Who Can Receive Each Type", "color": L51C,
 "tag": "Classification &middot; Lecture 51 &middot; slide 16",
 "cols": ["Donor type", "% of this type", "Who can receive this type"], "widths": ["22%", "22%", "56%"], "rows": [
  ("<b>O+</b>", "37%", "O+, A+, B+, AB+"),
  ("<b>O&minus;</b>", "6%", "<b>All blood types</b>"),
  ("<b>A+</b>", "34%", "A+, AB+"),
  ("<b>A&minus;</b>", "6%", "A+, A&minus;, AB+, AB&minus;"),
  ("<b>B+</b>", "10%", "B+, AB+"),
  ("<b>B&minus;</b>", "2%", "B+, B&minus;, AB+, AB&minus;"),
  ("<b>AB+</b>", "4%", "AB+"),
  ("<b>AB&minus;</b>", "1%", "AB+, AB&minus;"),
 ], "mnemonic": {"hook": "Read it donor to recipient. Positive donors only give to positives; negative donors give to both signs of the groups they can reach; O negative gives to everyone; AB positive gives only to itself.",
  "key": [["O&minus;", "gives to all blood types"], ["Any +", "gives only to + recipients"], ["Any &minus;", "gives to the matching + and &minus; recipients"], ["AB+", "gives only to AB+"]],
  "breaks": "Compatibility is not chosen by how common a type is; the slide&rsquo;s table is about donors and recipients of each type."}},

{"id": "crit-l51-massive", "label": "Massive Transfusion: Definitions and Complications", "color": L51C,
 "tag": "Definition &middot; Lecture 51 &middot; slides 35&ndash;38",
 "cols": ["Definition (slide 35)", "Cut-off"], "widths": ["46%", "54%"], "rows": [
  ("<b>Units</b>", "Replacement by transfusion of <b>&ge; 10 units of whole blood or RBCs in 24 hours</b>"),
  ("Blood volume, 24 hours", "Replacement of <b>&gt; 1 blood volume in 24 hours</b>"),
  ("Blood volume, 4 hours", "<b>&gt; 50% of blood volume in 4 hours</b> (adult blood volume about 70 mL/kg)"),
  ("<b>Children</b>", "Transfusion of <b>&gt; 40 mL/kg</b> (blood volume over 1 month old about 80 mL/kg)"),
  ("Protocol ratio (slide 38)", "Early balanced <b>1:1:1 plasma : platelets : RBCs</b>; adapt to local protocol; PROPPR (2015): improved hemostasis, reduced exsanguination, <b>not</b> overall 24- or 30-day mortality versus 1:1:2"),
  {"note": "Complications (slides 36&ndash;37): volume overload (careful in congestive heart failure), over-transfusion, hypothermia, dilutional coagulopathy, TRALI (consider filters, leukodepletion), excessive citrate causing metabolic alkalosis and hypocalcemia, hyperkalemia (younger blood), disease transmission."},
 ], "mnemonic": {"hook": "Ten in a Day: 10 units in 24 hours; or a whole volume in a day; or half (50%) in 4 hours; kids 40 mL/kg. Run the protocol 1:1:1, plasma then platelets then red cells.",
  "key": [["10 / 24", "ten or more units in 24 hours"], ["1 volume / 24", "more than 1 blood volume in 24 hours"], ["50% / 4", "more than half the blood volume in 4 hours"],
          ["Kids 40", "more than 40 mL/kg"], ["1:1:1", "plasma : platelets : RBCs"]],
  "breaks": "The 1:1:1 order on the slide is plasma, platelets, red cells."}},

{"id": "crit-l51-reactions", "label": "Transfusion Reactions: Clues, Response and Prognosis", "color": L51C,
 "tag": "Classification &middot; Lecture 51 &middot; slides 40&ndash;51",
 "cols": ["Reaction", "Presentation / useful testing", "Response and prevention", "Prognosis"], "widths": ["15%", "29%", "29%", "27%"], "min_width": "600px", "rows": [
  ("<b>Acute hemolytic</b>", "Fever, flank pain, hypotension, dark urine; DAT, hemolysis panel, repeat typing", "Stop; stabilize; notify blood bank; strict identity checks", "May cause shock, renal injury or DIC; can be fatal"),
  ("<b>Febrile nonhemolytic</b>", "Fever/chills without hemolysis; exclude hemolysis and sepsis", "Stop and evaluate; symptomatic care; leukoreduction reduces risk", "Usually resolves without lasting harm after serious causes are excluded"),
  ("<b>Allergic / anaphylaxis</b>", "Hives versus bronchospasm/shock; assess ABCs", "Antihistamine if mild; IM epinephrine if anaphylaxis; selected washed products", "Usually mild; anaphylaxis may be fatal without immediate treatment"),
  ("<b>TRALI</b>", "Acute hypoxemia and bilateral edema; assess for lack of overload", "Oxygen/ventilatory support; notify blood bank", "May require ventilatory support; severe cases may be fatal"),
  ("<b>TACO</b>", "Dyspnea, hypertension, fluid overload; BNP and volume assessment", "Oxygen/diuresis; slow transfusion in at-risk patients", "Often improves with prompt care; severe cases may be fatal"),
  ("<b>Delayed hemolytic</b>", "Days later: Hb fall, jaundice; antibody screen/DAT (5&ndash;15 days, low-grade fever)", "Blood-bank workup; antigen-negative RBCs for future transfusions", "Often mild, but important hemolysis can occur"),
  {"note": "For ANY suspected reaction: stop the transfusion, maintain IV access, assess ABCs and notify the blood bank; educate patients to report new fever, dyspnea, rash or dark urine (slide 48). The septic reaction (slide 50, narrated deck only): fever, marked rigors, hypotension; blood cultures, keep the bag and tubing; broad-spectrum antibiotics. DAT = direct antiglobulin test; DIC = disseminated intravascular coagulation; BNP = B-type natriuretic peptide; ABCs = airway, breathing, circulation."},
 ], "mnemonic": {"hook": "Match the clue: Dark urine and back pain = hemolysis (stop, check the labels); Hives = allergy; Hypoxia with bilateral edema and NO overload = TRALI, with overload and high blood pressure = TACO; Fever alone = febrile; Days later with jaundice = delayed.",
  "key": [["Dark urine + flank pain", "acute hemolytic: ABO error; stop, notify blood bank"], ["Fever/chills only", "febrile nonhemolytic: first exclude hemolysis and sepsis"], ["Hives", "allergic; bronchospasm/shock = anaphylaxis: IM epinephrine"],
          ["Edema, no overload", "TRALI: oxygen, corticosteroids don&rsquo;t help"], ["Edema + overload", "TACO: oxygen, diuresis, slow transfusion"], ["Days later, jaundice", "delayed hemolytic: antigen-negative units next time"]],
  "breaks": "Slide 40 puts &ldquo;fever or urticarial reaction&rdquo; under allergic; slide 45 puts fever with chills under febrile nonhemolytic: learn allergic = hives."}},
]

TOPICS = [
{"id": "l51-emph", "label": "★ Emphasized — Transfusion Therapy", "color": "#b8860b", "rows": [
  ["What this card is", "What <b>Dr. Ward&rsquo;s narration</b> repeated, then the <b>slides&rsquo; own emphasis</b> (bold, underline). The narration is a scripted voice-over with no &ldquo;know this&rdquo; or &ldquo;on the exam&rdquo; line, and the speaker notes are empty, so these are repeated points, not tested-for-sure ones."],
  ["★ Said: stop first", "At every reaction: &ldquo;<b>Always stop the transfusion</b>. Number one step.&rdquo; Then assess airway, breathing and circulation, keep IV access, <b>notify the blood bank</b> (slides 41&ndash;47, 50; slide 42 &ldquo;First &ndash; STOP TRANSFUSION&rdquo;; slide 48 footer)."],
  ["★ Said: report symptoms", "<b>Teach patients to report new fever, dyspnea, rash or dark urine</b> during or after transfusion (slides 45, 48)."],
  ["★ Said: thresholds", "&ldquo;Keep those patient groups attached to those numbers&rdquo;: <b>7</b> stable, <b>7.5</b> cardiac surgery, <b>8</b> orthopedic surgery or cardiovascular disease (slide 9). The number is not a mandate in shock or ischemia."],
  ["★ Said: 1:1:1 order", "&ldquo;The order matters&rdquo;: <b>plasma : platelets : red cells</b>; an initial strategy, then tailor (slides 5, 38)."],
  ["★ Said: modifications", "&ldquo;Identify the unwanted effect first&rdquo;: <b>leukocyte-reduced</b> (fever, sensitization, CMV), <b>irradiated</b> (donor T cells, graft versus host), <b>washed</b> (plasma, IgA), <b>frozen</b> (rare types) (slides 12&ndash;13)."],
  ["★ Said: compatibility", "Start from the <b>donor</b> or the <b>recipient</b>? <b>O negative</b> is the broadest donor (slide 16)."],
  ["★ Said: platelets", "<b>TTP and HIT</b> are the important cautions: platelet activation, thrombosis (slide 23)."],
  ["★ Said: plasma and cryo", "<b>Don&rsquo;t continue plasma on the INR alone</b> (slide 27). Cryoprecipitate: &ldquo;the main protein to remember is <b>fibrinogen</b>&rdquo;; bleeding with fibrinogen <b>&lt; 100 mg/dL</b> (slides 31&ndash;32). Product mantra: red cells &ndash; oxygen; platelets &ndash; platelet bleeding; plasma &ndash; many factors; cryo &ndash; low fibrinogen (slide 33)."],
  ["★ Said: reactions", "<b>Fever is a diagnosis of exclusion</b>: exclude hemolysis and bacterial contamination first (slides 40, 45, 50). <b>Preventing identification errors</b> is key to preventing acute hemolysis (slides 41, 51). <b>TRALI vs TACO</b>: diuresis is for TACO; TRALI is supportive care and corticosteroids don&rsquo;t help (slides 47&ndash;48). <b>Septic</b>: treat now, culture in parallel, keep the bag and tubing (slide 50)."],
  ["Slides underline", "<b>Cold insoluble</b> protein fraction of FFP = cryoprecipitate (slide 31); <b>dilutional coagulopathy</b> (slide 36); <b>new draw</b> of recipient blood in a hemolytic reaction (slide 42)."],
  ["Slides bold", "Massive transfusion = <b>&ge; 10 units of whole blood or RBCs in 24 hours</b> (slide 35); the slide 48 footer (<b>stop transfusion, maintain IV access, assess ABCs, notify the blood bank; educate patients to report</b>); <b>fever during transfusion requires evaluation</b> (slide 50)."],
  ["Time spent (minutes)", "Red cells 11, platelets 11, massive transfusion ~12, acute hemolytic 9, plasma 8, cryoprecipitate 8, modifications 6.5, testing 6, tables 7, blood types 4, TRALI 4.4, delayed 3.4, febrile / allergic / septic ~3 each. Nothing was waved off."],
]},
{"id": "l51-products", "label": "Blood Products &amp; Components", "color": L51C, "rows": [
  ["Whole blood", "Fresh whole blood would be ideal for acute blood loss, but the components become fragile at different times in storage; blood is split into <b>components for targeted replacement</b> (slides 4&ndash;5). Indicated for life-threatening hemorrhage needing red cells and hemostatic components; <b>not for isolated anemia</b> (slide 33)."],
  ["Balanced resuscitation", "Severe hemorrhage: about <b>1:1:1 plasma : platelets : RBC</b> units, then tailor to bleeding, laboratory values and the local protocol (slide 5)."],
  ["Packed red cells", "Increase <b>oxygen-carrying capacity</b>; acute blood loss and profound anemia with impaired oxygen delivery; not for volume expansion alone (slides 8, 33). Other uses: hypertransfusion (thalassemia, sickle cell anemia) and exchange transfusion (hemolytic disease of the newborn, sickle cell crisis) (slide 10)."],
  ["Platelets", "<b>5 days</b>, 250&ndash;300 ml, suspended in plasma; apheresis single-donor today, pooled &ldquo;six pack&rdquo; rarely (more disease exposure) (slides 20&ndash;21). Avoid in TTP and HIT (slide 23). Complications: bacterial contamination, febrile reaction, alloimmunization (slide 33)."],
  ["Fresh frozen plasma", "<b>1 year frozen, 24 h thawed</b>; &ldquo;Not many, really&rdquo;: massive transfusion protocol; prior indications warfarin reversal, multiple coagulation deficiencies, factor-deficiency bleeding (slides 25&ndash;26). Monitor PT, INR, aPTT; a plasma unit&rsquo;s INR is 0.9&ndash;1.2 so it <b>will not lower the INR below about 1.2&ndash;1.3</b>: do not continue on INR alone (slide 27)."],
  ["Cryoprecipitate", "Made from fresh frozen plasma frozen and repeatedly thawed; <b>factor VIII, von Willebrand factor, fibrinogen</b>; <b>1 year frozen, 4 h thawed</b> (slides 29, 31). Indications: dysfibrinogenemia; bleeding with <b>fibrinogen &lt; 100 mg/dL</b>; some von Willebrand disease unresponsive to desmopressin when factor VIII concentrates are unavailable (slide 32)."],
]},
{"id": "l51-testing", "label": "Ordering &amp; Donor Testing", "color": "#2f5d6b", "rows": [
  ["Type and Rh", "Blood type (A, B, AB, O and Rh) (slide 14)."],
  ["Type and screen", "Adds the <b>antibody screen</b>: antibodies in the patient&rsquo;s blood against common red cell antigens; order if there is a moderate chance a transfusion will be needed (slide 14)."],
  ["Type and cross", "Antibody screen first, then recipient and donor blood are mixed to see if there is a reaction; the unit is <b>held</b> for the patient until given or released (slide 14)."],
  ["Required donor testing", "ABO and Rh(D), red cell antibody screen, syphilis (RPR), hepatitis B surface antigen and core antibody, hepatitis C antibody and nucleic acid, HIV-1 and 2 antibody, HIV-1 nucleic acid, West Nile virus nucleic acid, HTLV-I and II antibody (slide 17)."],
  ["Optional donor testing", "CMV antibody, <i>Trypanosoma cruzi</i> (Chagas), human leukocyte antigen antibodies, antibodies to other red cell antigens (slide 18)."],
]},
{"id": "l51-reactions", "label": "Transfusion Reactions: Eight-Point Summary", "color": "#7a3b2e", "rows": [
  ["Acute hemolytic", "ABO incompatibility (often a clerical error) or other red cell antigens. Shock, fever, chills, <b>lower back pain</b>, dyspnea, tachycardia, <b>hemoglobinuria</b>. <b>Stop first</b>; labs CBC, BMP, D-dimer, LDH, haptoglobin, smear; inspect plasma and urine; re-type recipient (new draw) and donor. IV hydration to keep diuresis (diuretic if needed), cardiorespiratory support, vasopressors; anticipate <b>hypotension, renal failure, DIC</b> (slides 41&ndash;43)."],
  ["Delayed hemolytic", "Prior transfusion or pregnancy made antibodies that fell below detection; re-exposure triggers a <b>memory (anamnestic) response</b>. <b>5&ndash;15 days</b> after, low-grade fever, may be asymptomatic. Stop further transfusions, hemolytic work-up, acetaminophen for fever; rarely unstable (slide 44)."],
  ["Febrile nonhemolytic", "Cytokines or recipient antibodies against donor leukocytes; <b>fever and chills without hemolysis</b>. Stop, evaluate, <b>exclude hemolysis and bacterial contamination</b> first; acetaminophen, diphenhydramine; prestorage leukoreduction reduces risk (slide 45)."],
  ["Allergic", "Mild: <b>urticaria and/or pruritus</b> (diphenhydramine; may restart if it resolves). Severe: dyspnea, bronchospasm, hypotension, tachycardia, shock: cardiorespiratory support, hemolytic work-up, <b>do not restart</b>; IM epinephrine for anaphylaxis (slides 46, 48)."],
  ["TRALI", "<b>Non-cardiogenic pulmonary edema</b>: neutrophils lodge in the pulmonary capillary bed and release inflammatory mediators; abnormal chest radiograph, hypoxia, respiratory distress, hypotension. <b>Oxygen and support; corticosteroids don&rsquo;t seem to help</b> (slides 40, 47, 49)."],
  ["TACO", "Dyspnea, hypertension, fluid overload; BNP and volume assessment; oxygen, diuresis, slow the transfusion; risk higher with cardiac or renal dysfunction, age, excessive infusion (slides 48, 51)."],
  ["Septic", "Bacterial contamination, <b>especially room-temperature platelets</b>; fever, marked rigors, hypotension; stop, notify blood bank, <b>blood cultures</b>, keep bag and tubing; broad-spectrum antibiotics and sepsis resuscitation; can be fatal (slide 50, narrated deck only)."],
  ["Every reaction", "<b>Stop the transfusion, keep IV access, assess ABCs, notify the blood bank</b>; teach patients to report new fever, dyspnea, rash or dark urine (slide 48)."],
]},
]
