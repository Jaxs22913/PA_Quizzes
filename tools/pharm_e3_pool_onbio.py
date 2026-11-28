# -*- coding: utf-8 -*-
"""Pharmacology I Exam 3 -- Oncology Drugs (Lecture 13), topic: targeted therapy, monoclonal antibodies and
immunotherapy (biological response modifiers).

KEYS ARE WRITTEN SHORT ON PURPOSE -- detail lives in the explanation. The key is authored FIRST (c == 0);
pharm_e3_partition.py rotates it.

SOURCE. Oncology Jax Pharmacology.pptx (no speaker notes): targeted therapy and biologics (slide 21), protein kinases
(63; the receptor tyrosine kinase figures on 64-65 were viewed and add no fact used), imatinib and gefitinib (66),
antibody naming (67), rituximab (68-69), alemtuzumab (70), bevacizumab (71), immunotherapy (72), interferon alfa
(73-75), aldesleukin (76-78); slide 79 for organ monitoring and slide 81's hematopoiesis figure for the names of the
other growth factors offered as distractors.

WRITER.md v1 + EXPLAIN_DEEP.md: every distractor carries its misconception (mis); slides only; slides win on conflict.
Shared keying decisions: scratchpad L12_L13_KEYING.md.

LEFT OUT ON PURPOSE:
  * the mutation names behind imatinib (BCR-ABL, EVT6-PDGFR) and the cancers imatinib, gefitinib, alemtuzumab and
    bevacizumab treat (Dr. Wood: "Do I expect you to memorize those? No"; "I'm not going to quiz you on which
    specific cancer types"). Rituximab's link to non-Hodgkin lymphoma is asked only as the consequence of its target
    (90 percent of those cells carry CD20);
  * interferon alfa's indication list (slide 74), its lysine/arginine forms (73), "made in E. coli";
  * schedules: rituximab's four weekly infusions, interferon "SubQ multiple times weekly up to 12 months";
  * every bare percentage as a key (capillary leak 87 percent, pressors 70 percent, central nervous system edema 73
    percent; 550 kinases, 130 phosphatases; 17 interleukins);
  * Dr. Wood's spoken pretreatment for rituximab (acetaminophen, an antihistamine, dexamethasone) and interferon's
    boxed warning: said aloud, not printed;
  * abciximab's naming (the hematology deck calls it humanized; the -ximab rule on slide 67 says chimeric).
"""

D = "Oncology Jax Pharmacology.pptx"
IO_SMI = "Identify drug classes used in the treatment of cancer in the following categories: Small molecule inhibitors"
IO_MAB = "Identify drug classes used in the treatment of cancer in the following categories: Monoclonal antibodies"
IO_IMM = "Identify drug classes used in the treatment of cancer in the following categories: Immunotherapies"
IO_MOA = "Describe the molecular mechanisms of action for different classes of cancer medications"
IO_AE = "Identify unique and common adverse events of drug classes used in the treatment of cancer"
IO_MON = "Describe clinical monitoring and clinical interventions for common side effects of drug classes used in the treatment of cancer"
IO_EDU = "Discuss appropriate patient education related to commonly used oncology drug classes"

MECH, ADJ, REV, LAY, STAGE, RULED, COMP = ("confused mechanism or drug class", "adjacent fact", "reversed direction or value",
                                           "common lay belief", "wrong stage or severity", "ruled out by a stated finding",
                                           "competing diagnosis")


def Q(topic, io, slot, q, opts, slide, *more):
    cite = "%s, Slide %d" % (D, slide) if not more else "%s, Slides %s" % (D, ", ".join(str(s) for s in (slide,) + more))
    return {"topic": topic, "io": io, "slot": slot, "q": q, "opts": opts, "c": 0, "cite": cite}


T_TK = "Tyrosine kinases and their inhibitors"
T_AB = "Monoclonal antibodies"
T_IF = "Interferon alfa"
T_IL = "Aldesleukin and immunotherapy"

QUESTIONS = [

# ---- targeted therapy, kinases, imatinib, gefitinib (slides 21, 63, 66) ---------------------------------------------
Q(T_TK, IO_SMI, "class",
  "What does targeted small-molecule therapy aim at?",
  [["Specific receptors that drive tumor growth",
    "Correct. Targeted therapy uses small molecules that target specific extracellular receptors, unlike traditional chemotherapy, which hits all rapidly dividing cells. Biologics are the other group: growth factors, vaccines, monoclonal antibodies and cytokines that boost the host immune system."],
   ["Every rapidly dividing cell in the body",
    "Hitting all rapidly dividing cells is traditional chemotherapy, which is why marrow, gut, hair and reproductive cells suffer. Targeted small-molecule therapy aims at specific receptors on the cancer's growth pathways instead.", REV],
   ["The patient's own immune response",
    "Boosting the host immune system is the aim of the biologics (growth factors, vaccines, monoclonal antibodies, cytokines) and immunotherapies such as interferon alfa. Targeted small molecules act on specific receptors driving tumor growth.", ADJ],
   ["The hormone the tumor depends on",
    "Starving a tumor of its hormone is hormonal therapy, which antagonizes receptors or stops sex hormone production. Targeted small molecules act on specific receptors, such as tyrosine kinases, that drive tumor growth.", ADJ]], 21),

Q(T_TK, IO_MOA, "physiology",
  "Which of these is a receptor tyrosine kinase?",
  [["The epidermal growth factor receptor",
    "Correct. Receptor tyrosine kinases include the insulin receptor and the receptors for epidermal, platelet-derived, fibroblast and vascular endothelial growth factors; they are a critical part of signal transduction. Gefitinib inhibits the epidermal growth factor receptor's tyrosine kinase."],
   ["RAS, inside the cell",
    "RAS is listed among the enzymatic tyrosine kinases (with MAP and MEEK), the intracellular group, not among the receptor tyrosine kinases. The epidermal growth factor receptor is a receptor tyrosine kinase.", ADJ],
   ["CD20 on B lymphocytes",
    "CD20 is a surface antigen on B lymphocytes, the target of rituximab, and it regulates a step in cell-cycle activation; it is not a kinase. The epidermal growth factor receptor is a receptor tyrosine kinase.", MECH],
   ["MAP kinase, inside the cell",
    "MAP kinase is listed with RAS and MEEK as an enzymatic tyrosine kinase, inside the cell. The receptor tyrosine kinases are surface receptors such as the epidermal growth factor receptor.", ADJ]], 63),

Q(T_TK, IO_MOA, "mechanism",
  "How does imatinib act?",
  [["It inhibits myeloid tyrosine kinases",
    "Correct. Imatinib is an oral myeloid tyrosine kinase inhibitor: it decreases the myeloid tyrosine kinases responsible for cell proliferation. Its listed effects are nausea, vomiting and edema, while gefitinib lists diarrhea, rash and dry skin."],
   ["It binds CD20 on B lymphocytes",
    "Binding CD20 on B lymphocytes is rituximab, a chimeric monoclonal antibody that kills by complement-mediated lysis, apoptosis and antibody-mediated cytotoxicity. Imatinib is a small molecule that inhibits myeloid tyrosine kinases.", MECH],
   ["It blocks the epidermal growth factor receptor",
    "Blocking the epidermal growth factor receptor tyrosine kinase is gefitinib, which causes diarrhea, rash and dry skin. Imatinib inhibits the myeloid tyrosine kinases that drive cell proliferation.", ADJ],
   ["It neutralizes a growth factor in the blood",
    "Neutralizing a circulating growth factor is bevacizumab, an antibody to vascular endothelial growth factor that blocks angiogenesis. Imatinib is a small molecule inhibiting myeloid tyrosine kinases inside the cell.", MECH]], 66),

Q(T_TK, IO_AE, "adverse effect",
  "Which adverse effect is listed for imatinib?",
  [["Edema",
    "Correct. Imatinib, an oral myeloid tyrosine kinase inhibitor, lists nausea, vomiting and edema. It decreases the myeloid tyrosine kinases responsible for cell proliferation; gefitinib, the epidermal growth factor receptor inhibitor, lists diarrhea, rash and dry skin instead."],
   ["Capillary leak",
    "Capillary leak syndrome, with hypotension that often needs pressors, is aldesleukin's (interleukin-2's) signature toxicity. Imatinib lists nausea, vomiting and edema.", ADJ],
   ["Proteinuria",
    "Proteinuria, with severe hypertension and heart failure, is listed for bevacizumab, the antibody to vascular endothelial growth factor. Imatinib lists nausea, vomiting and edema.", ADJ],
   ["Dry skin",
    "Dry skin, with diarrhea and rash, is listed for gefitinib, the epidermal growth factor receptor tyrosine kinase inhibitor. Imatinib lists nausea, vomiting and edema.", ADJ]], 66),

Q(T_TK, IO_SMI, "class",
  "Gefitinib inhibits the tyrosine kinase of which receptor?",
  [["Epidermal growth factor receptor",
    "Correct. Gefitinib is an epidermal growth factor tyrosine kinase inhibitor (the receptor is also called ErbB1 or human epidermal growth factor receptor 1). Its listed adverse effects are diarrhea, rash, nausea, vomiting and dry skin."],
   ["Vascular endothelial growth factor",
    "Vascular endothelial growth factor is blocked by the antibody bevacizumab, which stops angiogenesis and causes severe hypertension, proteinuria and heart failure. Gefitinib inhibits the epidermal growth factor receptor's tyrosine kinase.", ADJ],
   ["The myeloid tyrosine kinases",
    "The myeloid tyrosine kinases are imatinib's target, decreasing the kinases responsible for proliferation, with nausea, vomiting and edema. Gefitinib targets the epidermal growth factor receptor.", ADJ],
   ["The insulin receptor",
    "The insulin receptor is listed as a receptor tyrosine kinase, but no drug here targets it. Gefitinib inhibits the epidermal growth factor receptor tyrosine kinase.", ADJ]], 66, 63),

Q(T_TK, IO_AE, "adverse effect",
  "Which adverse effects are listed for gefitinib?",
  [["Diarrhea, rash and dry skin",
    "Correct. Gefitinib, the epidermal growth factor receptor tyrosine kinase inhibitor, lists diarrhea, rash, nausea, vomiting and dry skin. The skin and gut effects distinguish it from imatinib, whose listed effects are nausea, vomiting and edema."],
   ["Edema with nausea",
    "Edema with nausea and vomiting is imatinib's listed profile, the myeloid tyrosine kinase inhibitor. Gefitinib lists diarrhea, rash and dry skin as well as nausea and vomiting.", ADJ],
   ["Severe hypertension",
    "Severe hypertension, with proteinuria and heart failure, is bevacizumab's listed profile, from blocking vascular endothelial growth factor. Gefitinib, an oral tyrosine kinase inhibitor, lists diarrhea, rash, dry skin, nausea and vomiting.", ADJ],
   ["Opportunistic infections",
    "Opportunistic infections from decreased T cells are listed for alemtuzumab, which binds CD52. Gefitinib's listed effects are diarrhea, rash, dry skin, nausea and vomiting.", ADJ]], 66),

# ---- monoclonal antibodies (slides 67-71) --------------------------------------------------------------------------
Q(T_AB, IO_MAB, "class",
  "What does the ending -ximab, as in rituximab, mean?",
  [["A chimeric antibody",
    "Correct. Antibody names ending in -ximab are chimeric and those ending in -umab are humanized. Rituximab is a chimeric human-murine antibody to CD20 on B lymphocytes, which fits its -ximab name; the 'xi' is the tell for a mouse-human mix."],
   ["A humanized antibody",
    "Humanized antibodies end in -umab, as in alemtuzumab and bevacizumab. The -ximab ending marks a chimeric antibody, such as rituximab, a human-murine antibody to CD20.", ADJ],
   ["A tyrosine kinase inhibitor",
    "Tyrosine kinase inhibitors such as imatinib and gefitinib are small molecules, not antibodies. The -ximab ending marks a chimeric monoclonal antibody, such as rituximab.", MECH],
   ["A recombinant cytokine",
    "Recombinant cytokines are immunotherapies such as interferon alfa and aldesleukin (interleukin-2), and their names carry no antibody ending. The -ximab ending marks a chimeric monoclonal antibody, as in rituximab.", MECH]], 67, 68),

Q(T_AB, IO_MAB, "class",
  "What does the ending -umab, as in bevacizumab, mean?",
  [["A humanized antibody",
    "Correct. Antibody names ending in -umab are humanized and those ending in -ximab are chimeric. Alemtuzumab and bevacizumab are -umab antibodies; rituximab is the chimeric example. Bevacizumab's -umab ending is the tell that it is humanized."],
   ["A chimeric antibody",
    "Chimeric antibodies end in -ximab, such as rituximab, a human-murine antibody to CD20 on B lymphocytes. The -umab ending, as in bevacizumab and alemtuzumab, marks a humanized antibody instead.", ADJ],
   ["An aromatase inhibitor",
    "Aromatase inhibitors are small hormonal drugs (anastrozole, letrozole, exemestane) that lower estrogen, and their names end in -ozole or -stane. The -umab ending marks a humanized monoclonal antibody.", MECH],
   ["A growth factor analog",
    "Growth factors are a group of biologics, but no -umab name denotes one. The -umab ending marks a humanized monoclonal antibody, as with bevacizumab and alemtuzumab.", MECH]], 67),

Q(T_AB, IO_MOA, "mechanism",
  "Which antigen does rituximab target?",
  [["CD20 on B lymphocytes",
    "Correct. Rituximab is a chimeric human-murine antibody to the CD20 antigen on B lymphocytes. CD20 regulates a step in cell-cycle activation, and blocking it leads to complement-mediated lysis, apoptosis and antibody-mediated cytotoxicity."],
   ["CD52 on T and B cells",
    "CD52 on T and B cells is alemtuzumab's target, which induces cellular cytotoxicity and lowers T cells, opening the door to opportunistic infections. Rituximab targets CD20 on B lymphocytes.", ADJ],
   ["Vascular endothelial growth factor",
    "Vascular endothelial growth factor is bevacizumab's target; blocking it stops angiogenesis and causes hypertension and proteinuria. Rituximab targets the CD20 antigen on B lymphocytes, killing them by complement lysis and apoptosis.", ADJ],
   ["The epidermal growth factor receptor",
    "The epidermal growth factor receptor's tyrosine kinase is inhibited by the small molecule gefitinib, which works inside the cell. Rituximab is an antibody to CD20 on the surface of B lymphocytes.", MECH]], 68),

Q(T_AB, IO_MOA, "mechanism",
  "How does blocking CD20 with rituximab kill the cell?",
  [["Complement lysis and apoptosis",
    "Correct. Blocking CD20 leads to complement-mediated lysis, apoptosis and antibody-mediated cytotoxicity. CD20 sits on B lymphocytes and regulates a step in cell-cycle activation, which is why rituximab removes B cells."],
   ["It blocks new blood vessel growth",
    "Blocking angiogenesis is bevacizumab's effect, through its antibody to vascular endothelial growth factor. Rituximab kills CD20-bearing cells by complement-mediated lysis, apoptosis and antibody-mediated cytotoxicity.", MECH],
   ["It cross-links the cell's DNA",
    "Cross-linking DNA is the alkylating agent mechanism. Rituximab is an antibody that works at the cell surface: blocking CD20 brings complement-mediated lysis, apoptosis and antibody-mediated cytotoxicity.", MECH],
   ["It stops the cell's kinase signals",
    "Stopping kinase signaling is what tyrosine kinase inhibitors such as imatinib and gefitinib do. Rituximab blocks CD20, which leads to complement-mediated lysis, apoptosis and antibody-mediated cytotoxicity.", MECH]], 68),

Q(T_AB, IO_MAB, "indication",
  "Why does rituximab work against non-Hodgkin lymphoma?",
  [["Most of its cells express CD20",
    "Correct. About 90 percent of non-Hodgkin lymphoma cells express the CD20 antigen, the target of rituximab. Blocking CD20 triggers complement-mediated lysis, apoptosis and antibody-mediated cytotoxicity of those cells."],
   ["Most of its cells express CD52",
    "CD52 is alemtuzumab's target, found on both T and B cells, which is why alemtuzumab lowers T cells. Rituximab is effective in non-Hodgkin lymphoma because about 90 percent of those cells express CD20.", ADJ],
   ["Its cells depend on new blood vessels",
    "Dependence on new blood vessels is the rationale for bevacizumab, the antibody to vascular endothelial growth factor. Rituximab works in non-Hodgkin lymphoma because most of the cells express CD20.", MECH],
   ["Its cells are driven by estrogen",
    "Estrogen dependence is the rationale for tamoxifen and the aromatase inhibitors in breast cancer. Rituximab works because about 90 percent of non-Hodgkin lymphoma cells express CD20.", MECH]], 68),

Q(T_AB, IO_AE, "adverse effect",
  "Which toxicity is characteristic of rituximab infusions?",
  [["Infusion flu-like syndrome",
    "Correct. Rituximab's toxicities are an infusion-related flu-like syndrome, nausea and vomiting, urticaria, bronchospasm and mild myelosuppression. The reaction comes with the infusion, so patients are watched while it runs."],
   ["Capillary leak syndrome",
    "Capillary leak syndrome with hypotension needing pressors is aldesleukin's signature. Rituximab's listed toxicity is an infusion-related flu-like syndrome, with urticaria and bronchospasm.", ADJ],
   ["Severe hypertension",
    "Severe hypertension with proteinuria and heart failure is bevacizumab's profile, from blocking angiogenesis. Rituximab's listed toxicity is an infusion-related flu-like syndrome, with urticaria, bronchospasm and nausea.", ADJ],
   ["Cardiomyopathy",
    "Cardiomyopathy is the anthracycline toxicity, from free radicals the heart cannot detoxify. Rituximab's listed toxicity is an infusion-related flu-like syndrome, with urticaria and bronchospasm.", ADJ]], 69),

Q(T_AB, IO_MON, "monitoring",
  "While rituximab is infusing, which reactions should the team watch for?",
  [["Urticaria and bronchospasm",
    "Correct. Rituximab's listed toxicities include an infusion-related flu-like syndrome, nausea and vomiting, urticaria, bronchospasm and mild myelosuppression. Hives and airway narrowing are the reactions to watch during the infusion."],
   ["Hearing loss and tinnitus",
    "Hearing damage (ototoxicity) is a platinum analog toxicity, with nephrotoxicity and neuropathy. During rituximab the listed reactions are the infusion-related flu-like syndrome, urticaria and bronchospasm.", ADJ],
   ["Bloody urine",
    "Bloody urine is the hemorrhagic cystitis of cyclophosphamide and ifosfamide, from acrolein. During rituximab the reactions to watch are urticaria and bronchospasm within an infusion-related flu-like syndrome.", ADJ],
   ["Slurred speech and nystagmus",
    "Slurred speech and nystagmus are the cerebellar syndrome of the pyrimidine analogs cytarabine and fluorouracil. During rituximab the listed infusion reactions are urticaria and bronchospasm.", ADJ]], 69),

Q(T_AB, IO_MOA, "mechanism",
  "Which antigen does alemtuzumab bind?",
  [["CD52 on T and B cells",
    "Correct. Alemtuzumab binds the CD52 antigen on T and B lymphoma cells and induces cellular cytotoxicity. Because it removes T cells, its toxicities include decreased T cells and opportunistic infections, plus infusion reactions."],
   ["CD20 on B cells",
    "CD20 on B lymphocytes is rituximab's target. Alemtuzumab binds CD52, found on both T and B cells, which is why it lowers T cells and invites opportunistic infections.", ADJ],
   ["Vascular endothelial growth factor",
    "Vascular endothelial growth factor is bevacizumab's target, and blocking it stops angiogenesis. Alemtuzumab binds CD52 on T and B cells and induces cellular cytotoxicity, which explains its loss of T cells.", ADJ],
   ["Myeloid tyrosine kinases",
    "Myeloid tyrosine kinases are inhibited by imatinib, a small molecule taken orally that acts inside the cell. Alemtuzumab is an antibody that binds CD52 on the surface of T and B cells.", MECH]], 70),

Q(T_AB, IO_AE, "adverse effect",
  "Why are opportunistic infections a risk with alemtuzumab?",
  [["It lowers T cells",
    "Correct. Alemtuzumab binds CD52 on T and B cells and induces cellular cytotoxicity, so its listed toxicities are infusion reactions, decreased T cells and opportunistic infections. Losing T cells removes a key defense against such infections."],
   ["It lowers platelets",
    "Platelet loss raises bleeding risk rather than opportunistic infection, and it is not alemtuzumab's listed effect. Alemtuzumab binds CD52 on T and B cells and decreases T cells, which opens the door to opportunistic infections.", ADJ],
   ["It blocks new blood vessels",
    "Blocking angiogenesis is bevacizumab, whose toxicities are severe hypertension, proteinuria and heart failure. Alemtuzumab's infection risk comes from decreased T cells after it binds CD52.", MECH],
   ["It causes capillary leak",
    "Capillary leak syndrome belongs to aldesleukin (interleukin-2) and causes hypotension and edema, not infection. Alemtuzumab raises opportunistic infection risk because it lowers T cells.", ADJ]], 70),

Q(T_AB, IO_MOA, "mechanism",
  "How does bevacizumab act?",
  [["It blocks vascular endothelial growth factor",
    "Correct. Bevacizumab is an antibody to vascular endothelial growth factor (VEGF), the signal for angiogenesis, so it blocks the new blood vessels a tumor needs. Its listed toxicities are severe hypertension, proteinuria and heart failure."],
   ["It binds CD20 on B lymphocytes",
    "Binding CD20 on B lymphocytes is rituximab, the chimeric antibody. Bevacizumab is an antibody to vascular endothelial growth factor, which blocks angiogenesis; its hypertension and proteinuria follow from that.", ADJ],
   ["It inhibits the epidermal growth factor receptor",
    "Inhibiting the epidermal growth factor receptor tyrosine kinase is gefitinib, a small molecule. Bevacizumab is an antibody to vascular endothelial growth factor that blocks angiogenesis.", MECH],
   ["It activates natural killer cells",
    "Raising natural killer cell cytotoxicity is an action of interferon alfa, an immunotherapy. Bevacizumab blocks vascular endothelial growth factor and with it angiogenesis.", MECH]], 71),

Q(T_AB, IO_AE, "adverse effect",
  "Which toxicities are listed for bevacizumab?",
  [["Hypertension and proteinuria",
    "Correct. Bevacizumab, the antibody to vascular endothelial growth factor that blocks angiogenesis, lists severe hypertension, proteinuria and congestive heart failure. Blood pressure and urine protein are therefore the things to follow."],
   ["Diarrhea, rash and dry skin",
    "Diarrhea, rash and dry skin are gefitinib's listed effects, the epidermal growth factor receptor tyrosine kinase inhibitor. Bevacizumab lists severe hypertension, proteinuria and heart failure.", ADJ],
   ["Flu-like syndrome and urticaria",
    "An infusion-related flu-like syndrome with urticaria and bronchospasm is rituximab's profile. Bevacizumab lists severe hypertension, proteinuria and heart failure.", ADJ],
   ["Depression, confusion, aggression",
    "Depression, confusion and aggressive behavior are interferon alfa's neuropsychiatric effects. Bevacizumab lists severe hypertension, proteinuria and heart failure.", ADJ]], 71),

Q(T_AB, IO_MON, "monitoring",
  "Which monitoring targets the listed toxicities of bevacizumab?",
  [["Blood pressure and urine protein",
    "Correct. Bevacizumab, the antibody to vascular endothelial growth factor, lists severe hypertension, proteinuria and congestive heart failure. Checking blood pressure and urine protein (urinalysis is part of organ monitoring) follows those toxicities directly."],
   ["Hearing tests and nerve checks",
    "Hearing and nerve checks fit the platinum analogs, which cause ototoxicity and peripheral neuropathy. Bevacizumab's listed toxicities call for blood pressure and urine protein monitoring.", ADJ],
   ["Urine checks for blood",
    "Checking the urine for blood fits cyclophosphamide and ifosfamide, whose acrolein causes hemorrhagic cystitis. Bevacizumab calls for blood pressure and urine protein monitoring.", ADJ],
   ["Pulmonary function testing",
    "Lung checks fit the alkylating agents, which can cause pulmonary fibrosis (busulfan especially). Bevacizumab's listed toxicities point to blood pressure and urine protein instead.", ADJ]], 71, 79),

# ---- interferon alfa (slides 72-75) --------------------------------------------------------------------------------
Q(T_IF, IO_MOA, "mechanism",
  "Which is one of interferon alfa's actions?",
  [["It boosts natural killer cell cytotoxicity",
    "Correct. Interferon alfa increases the cytotoxicity of natural killer cells, increases the phagocytic ability of macrophages and increases the ability of macrophages to present processed antigen to T-helper cells. It is an immunotherapy that strengthens the host's attack on tumor cells."],
   ["It blocks vascular endothelial growth factor",
    "Blocking vascular endothelial growth factor, and so angiogenesis, is bevacizumab's action. Interferon alfa works on immune cells: it raises natural killer cell cytotoxicity and macrophage activity.", MECH],
   ["It binds CD52 on lymphocytes",
    "Binding CD52 on T and B cells is alemtuzumab, which lowers T cells. Interferon alfa does the reverse kind of thing: it boosts natural killer cells and macrophages.", MECH],
   ["It inhibits myeloid tyrosine kinases",
    "Inhibiting myeloid tyrosine kinases is imatinib, a small molecule. Interferon alfa is an immunotherapy that raises natural killer cell cytotoxicity and macrophage phagocytosis.", MECH]], 73),

Q(T_IF, IO_EDU, "education",
  "What should a patient starting interferon alfa be told about its flu-like symptoms?",
  [["They lessen with time on daily dosing",
    "Correct. Interferon alfa's flu-like symptoms (fever, chills, myalgia, headache) and hair loss diminish with time with daily administration. Knowing this helps the patient continue therapy while staying alert to its neuropsychiatric effects."],
   ["They mean the drug must be stopped",
    "Flu-like symptoms are expected with interferon alfa and diminish with time on daily administration, so they are not by themselves a reason to stop. The neuropsychiatric effects (depression, confusion, aggressive behavior) are the ones to report.", STAGE],
   ["They worsen steadily with each dose",
    "The reverse is listed: interferon alfa's flu-like symptoms (fever, chills, myalgia, headache) diminish with time with daily administration. Teaching that they will worsen would discourage a patient who should expect them to ease.", REV],
   ["They signal an infection to treat",
    "The fever, chills and myalgia are a known adverse effect of interferon alfa and diminish with time on daily dosing; they are not by themselves a sign of infection.", COMP]], 75),

Q(T_IF, IO_AE, "adverse effect",
  "Which adverse effects of interferon alfa involve mood and behavior?",
  [["Depression and confusion",
    "Correct. Interferon alfa's listed adverse effects include dizziness, confusion, depression, aggressive behavior, decreased mental status, visual problems and coma, beside the flu-like symptoms that diminish with time. Mood changes need watching throughout therapy."],
   ["Hot flashes and impotence",
    "Hot flashes and impotence come from lowering testosterone with leuprolide and goserelin. Interferon alfa's mood and behavior effects are depression, confusion and aggressive behavior.", ADJ],
   ["Seizures and pulmonary fibrosis",
    "Seizures with pulmonary fibrosis and hepatotoxicity are busulfan's listed toxicities. Interferon alfa's neuropsychiatric effects are depression, confusion and aggressive behavior.", ADJ],
   ["Ataxia, nystagmus, dysarthria",
    "Ataxia, nystagmus and dysarthria make up the cerebellar syndrome of the pyrimidine analogs. Interferon alfa's mood and behavior effects are depression, confusion and aggressive behavior.", ADJ]], 75),

Q(T_IF, IO_AE, "contraindication",
  "Which patient should not receive interferon alfa?",
  [["One who is pregnant",
    "Correct. Interferon alfa is contraindicated in pregnancy and should not be used while breastfeeding, because it passes to the fetus. Its other concerns are flu-like symptoms and neuropsychiatric effects such as depression and confusion."],
   ["One with osteoporosis",
    "Osteoporosis is not a listed contraindication to interferon alfa; it matters for exemestane, which causes more bone fractures, and raloxifene treats it. Interferon alfa is contraindicated in pregnancy.", ADJ],
   ["One with prostate cancer",
    "Prostate cancer is a treatment target for anti-androgens and leuprolide, not a listed contraindication to interferon alfa. Interferon alfa is contraindicated in pregnancy because it passes to the fetus.", ADJ],
   ["One with hot flashes",
    "Hot flashes are an adverse effect of tamoxifen, the aromatase inhibitors and leuprolide, not a contraindication to interferon alfa. Interferon alfa is contraindicated in pregnancy.", ADJ]], 75),

# ---- aldesleukin and immunotherapy (slides 72, 76-78) --------------------------------------------------------------
Q(T_IL, IO_IMM, "physiology",
  "Why do tumor cells provoke a weaker immune attack than foreign cells?",
  [["They are less antigenic",
    "Correct. Tumor cells express proteins on their surface, tumor-associated cell surface antigens, that the patient's immune system can attack, but tumor cells are less antigenic than foreign cells. Immunotherapy tries to strengthen that weaker response."],
   ["They carry no surface antigens",
    "Tumor cells do carry surface proteins, tumor-associated cell surface antigens, and these are susceptible to attack by the patient's immune system. The problem is that they are less antigenic than foreign cells.", REV],
   ["They divide too slowly to be seen",
    "Growth rate is not the reason given, and many tumors are not slow growing. Tumor cells provoke a weaker attack because they are less antigenic than foreign cells.", ADJ],
   ["They are hidden behind the blood-brain barrier",
    "The blood-brain barrier explains why some drugs (such as lipophilic nitrosoureas or intrathecal agents) are needed to reach the brain, not why the immune response is weak. Tumor cells are simply less antigenic than foreign cells.", ADJ]], 72),

Q(T_IL, IO_IMM, "class",
  "Aldesleukin is a recombinant form of which cytokine?",
  [["Interleukin-2",
    "Correct. Aldesleukin is interleukin-2 (IL-2), the T-cell growth factor. Interleukins serve as molecular messengers between leukocytes, and interleukin-2 regulates the proliferation, differentiation and recruitment of T cells, B cells and thymocytes."],
   ["Interferon alfa",
    "Interferon alfa is a separate immunotherapy that boosts natural killer cells and macrophages and causes flu-like and neuropsychiatric effects. Aldesleukin is interleukin-2, the T-cell growth factor.", ADJ],
   ["Erythropoietin",
    "Erythropoietin is the growth factor that drives red blood cell production in the hematopoiesis figure. Aldesleukin is recombinant interleukin-2, the T-cell growth factor, which is why it is grouped with the immunotherapies.", ADJ],
   ["Thrombopoietin",
    "Thrombopoietin is the growth factor shown driving platelet production from megakaryocytes. Aldesleukin is recombinant interleukin-2, the T-cell growth factor, which is why it is grouped with the immunotherapies.", ADJ]], 76, 81),

Q(T_IL, IO_AE, "adverse effect",
  "Which is the signature toxicity of aldesleukin?",
  [["Capillary leak syndrome",
    "Correct. Aldesleukin's listed adverse effects include capillary leak syndrome with hypotension (many patients need pressor therapy), arrhythmias, pulmonary edema, central nervous system edema with mental changes or seizures, hepatotoxicity and myelosuppression."],
   ["Hemorrhagic cystitis",
    "Hemorrhagic cystitis is caused by acrolein from cyclophosphamide and ifosfamide and is prevented by mesna. Aldesleukin's signature toxicity is capillary leak syndrome with hypotension.", ADJ],
   ["Hand-foot syndrome",
    "Hand-foot syndrome is listed for fluorouracil and capecitabine. Aldesleukin's signature toxicity is capillary leak syndrome with hypotension that may need pressors.", ADJ],
   ["Cerebellar syndrome",
    "Cerebellar syndrome is the pyrimidine analog toxicity (cytarabine, fluorouracil), with dysarthria, nystagmus and ataxia. Aldesleukin's signature toxicity is capillary leak syndrome with hypotension, often needing pressors.", ADJ]], 77),

Q(T_IL, IO_AE, "contraindication",
  "In which patient must aldesleukin be used with extreme caution?",
  [["One with heart or lung disease",
    "Correct. Aldesleukin is used with extreme caution in patients with cardiac, pulmonary, renal or hepatic disease or seizure disorders. Its capillary leak syndrome, arrhythmias, pulmonary edema and central nervous system effects explain why those organs matter."],
   ["One with osteoporosis",
    "Osteoporosis is not among aldesleukin's listed cautions; it matters for exemestane's bone fractures. Aldesleukin needs extreme caution in cardiac, pulmonary, renal or hepatic disease or seizure disorders.", ADJ],
   ["One with prior hair loss",
    "Prior hair loss is not a listed caution; alopecia follows many chemotherapies and has no good pharmacotherapy. Aldesleukin needs extreme caution in cardiac, pulmonary, renal or hepatic disease or seizure disorders.", ADJ],
   ["One taking tamoxifen",
    "Tamoxifen is not listed as a caution for aldesleukin. The listed cautions are cardiac, pulmonary, renal or hepatic disease and seizure disorders, because of capillary leak, arrhythmias and edema.", ADJ]], 78),

Q(T_IL, IO_EDU, "education",
  "What must a patient understand before starting aldesleukin?",
  [["Serious effects occur at normal doses",
    "Correct. Patients should understand that serious adverse effects occur with normal therapeutic doses of aldesleukin: capillary leak with hypotension, arrhythmias, pulmonary edema and central nervous system changes. Pregnancy and breastfeeding should also be avoided."],
   ["Serious effects need an overdose",
    "The opposite is stressed: serious adverse effects occur with NORMAL therapeutic doses of aldesleukin, such as capillary leak with hypotension, so patients should understand the risk before starting.", REV],
   ["Breastfeeding is safe during therapy",
    "Pregnancy and breastfeeding should be avoided with aldesleukin, so breastfeeding is not safe during therapy. Patients must also understand that serious adverse effects occur with normal therapeutic doses.", REV],
   ["Flu-like effects mean it is failing",
    "Fever, chills and myalgia are expected adverse effects of aldesleukin, not a sign of failure. What patients must understand is that serious adverse effects occur with normal therapeutic doses.", LAY]], 78),
]
