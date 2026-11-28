# -*- coding: utf-8 -*-
"""Cram-sheet topics for Pharmacology I Exam 3, Lecture 13 (Oncology Drugs; added 2026-11-27).

Imported by build_pharm_e3_cram.py, which verifies this module's REG against the Lecture 13 deck
("Oncology Jax Pharmacology.pptx"). Same rules as Lectures 9 to 11: SLIDES WIN on conflict (only what is visible on a
slide; this deck has no speaker notes; picture-slide text read by eye is in tools/pharm_e3/ocr.json under "L13").
No doses (slides 20 and 83 print doses and are never used). Scope, in Dr. Wood's words in the 2026-11-19 recording: no
cancer-type indications for traditional chemotherapy, no routes except the fatal intrathecal vinca alkaloids, and
myelosuppression / nausea and vomiting never tell drugs apart.

QUOTES. The Whisper transcript of the Lecture 13 recording did not exist when this module was written, so no row
carries `quotes` (the builder checks quotes against the Whisper transcript only). Stars mark emphasis taken from the
YouTube caption track; a star only sets weight and adds no fact the slides lack. Add `quotes=` once the transcript lands.

VERIFICATION. Each row is R(label, html, slide(s), verify); every `verify` substring must appear on the cited slide
(pharm_e3_lib.slide_text("L13", n)).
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


def topic(tid, label, color, rows):
    T.append({"id": tid, "label": label, "color": color, "rows": rows})


# ----------------------------------------------------------------------------------------------
topic("on-principles", "Oncology &middot; principles of chemotherapy", "#2f4f6b", [
 R("Gompertzian growth",
   "Each tumor takes a <b>constant time to double</b>, but the <b>growth fraction falls as the tumor grows</b>: rapid at first, then flat as it outgrows its nutrient supply.",
   8, ["Each tumor takes a constant time to double its size", "Growth fraction decreases as tumor size increases", "Tumor outgrows nutrient supply"]),
 R("Toxicity follows growth rate",
   "Chemotherapy kills <b>rapidly dividing cells</b>: tumor (wanted), <b>bone marrow</b> (myelo- and immune suppression, infection), <b>GI tract</b> (ulceration, stomatitis), <b>hair</b> (alopecia), <b>reproductive cells</b>.",
   23, ["Kill rapidly dividing cells", "Bone marrow - myelo and immune suppression", "GI tract - oral/intestinal ulceration - stomatitis", "Hair - alopecia", "reproductive cells"]),
 R("Cell cycle facts",
   "<b>Most non-malignant cells are in G0</b>. Tumor cells <b>don&rsquo;t necessarily proliferate faster</b>, and anticancer drugs are <b>not selective</b> for tumor cells. S = DNA synthesis; M = mitosis.",
   16, ["Most non-malignant cells are in G0", "Tumor cells don’t necessarily proliferate faster than normal cells", "Anticancer agents are not selective for tumor cells", "S: DNA synthesis"]),
 R("Cell-cycle specific against nonspecific",
   "<b>Specific</b>: hits cells only in one phase, so <b>continuous infusions or multiple doses close together</b>. <b>Nonspecific</b>: <b>dose dependent</b>, not schedule dependent, any time.",
   19, ["Only targets cell as they are in a particular phase", "Given as continuous infusions or as multiple doses in a close timeframe", "Not schedule dependent (dose dependent) and can be given anytime"]),
 R("Why cycles and combinations",
   "<b>Cycles</b>: a repeating schedule that <b>allows recovery from toxicity</b>. <b>High-dose intermittent</b> dosing lets blood cells recover. <b>Combination therapy minimizes resistance and toxic effects</b>.",
   [(19, ["Allows for recovery from toxicity"]), (14, ["High dose - intermittent schedule", "Allow for recovery of blood cells"]), (18, ["Minimizes resistance", "Minimizes toxic effects"])]),
 R("Resistance mechanisms",
   "Less uptake; less prodrug activation; more drug metabolism; <b>more DNA repair enzymes</b>; more target-enzyme transcription; more free radical scavengers; <b>mutated target</b>.",
   24, ["Decreased uptake of drug", "Decreased metabolism of prodrug", "Increased DNA repair enzymes", "Increased free radical scavengers", "Mutation of target enzyme"]),
 R("Phase-nonspecific drugs",
   "<b>Alkylating agents, anthracyclines, nitrosoureas</b> are cell-cycle phase-nonspecific; antimetabolites act in <b>S</b>; vinca alkaloids and taxanes in <b>M</b>.",
   [(15, ["Cell-cycle phase-nonspecific agents", "Classic alkylating agents", "Anthracycline antibiotics"]), (44, ["Cell cycle non-specific"])]),
])

# ----------------------------------------------------------------------------------------------
topic("on-antimet", "Oncology &middot; antimetabolites", "#1f6f5c", [
 R("Cytarabine",
   "<b>Cytidine analog</b>: inhibits <b>DNA polymerase</b>, acts as a <b>chain terminator</b>. <b>Cerebellar syndrome</b> at large doses (with renal dysfunction); conjunctivitis: steroid or saline eye drops.",
   29, ["Cytidine analog", "inhibits DNA polymerase", "acts as a chain terminator", "Cerebellar syndrome (large doses) – dysarthria, nystagmus, and ataxia", "Steroid eye drops or saline eye drops"]),
 R("Gemcitabine",
   "Fluorine-substituted deoxycytidine analog; also <b>inhibits ribonucleotide reductase</b>. <b>Flu-like symptoms: acetaminophen</b>.",
   30, ["Fluorine substituted deoxycytidine analog", "Inhibits ribonucleotide reductase", "Flu like symptoms – can be treated with acetaminophen"]),
 R("Fluorouracil and capecitabine",
   "<b>False pyrimidine: inhibits thymidylate synthase</b>; capecitabine is converted to fluorouracil. Diarrhea, mucositis, cerebellar syndrome, <b>hand-foot syndrome</b>.",
   31, ["False pyrimidine – inhibits thymidylate synthase", "converted to 5-FU", "Dose limiting leukopenia, diarrhea, mucositis", "Hand-foot syndrome"]),
 R("Mercaptopurine and thioguanine",
   "<b>Purine analogs</b>: stop purine synthesis. <b>Hepatotoxicity</b>; <b>pharmacogenetic enzyme differences can worsen toxicity</b>.",
   32, ["Prevent purine synthesis (adenine, guanine)", "Hepatotoxicity and myelosuppression due to toxic metabolites", "Pharmacogenetic changes in enzyme expression can lead to worsened toxicity"]),
 R("Methotrexate",
   "<b>Inhibits dihydrofolate reductase</b>: less tetrahydrofolate, less thymidylate and purine. <b>Renal toxicity from precipitation in the tubules</b>; hepatotoxicity; albumin-bound, so <b>displacing drugs raise toxicity</b>.",
   [(33, ["Inhibits dihydrofolate reductase (DHFR)", "Reduces tetrahydrofolate stores"]), (34, ["Due to precipitation of MTX in the renal tubules", "Hepatotoxicity", "drugs displacing it may increase toxicity"])]),
])

# ----------------------------------------------------------------------------------------------
topic("on-mito", "Oncology &middot; microtubule and topoisomerase drugs", "#7a4a9c", [
 R("Taxanes: paclitaxel, docetaxel",
   "<b>Promote microtubule formation, prevent breakdown</b>: stable nonfunctional microtubules. <b>Docetaxel: fluid retention</b>. <b>Paclitaxel: neuropathy, hypersensitivity</b>. <b>Corticosteroid pretreatment</b> for both.",
   36, ["Promotes microtubule formation, prevents breakdown", "Docetaxel – fluid retention", "Paclitaxel – neurotoxicity (peripheral neuropathies) and hypersensitivity", "Both require pretreatment with corticosteroids"]),
 R("&#9733; Vinca alkaloids: vincristine, vinblastine, vinorelbine",
   "<b>Bind tubulin, block microtubule formation</b>. <b>FATAL IF GIVEN INTRATHECALLY.</b> Vinblastine and vinorelbine: myelosuppression. <b>Vincristine: neurotoxicity, paralytic ileus, constipation</b>. Vesicants.",
   37, ["Bind to tubulin and disrupts formation of microtubules", "Fatal if given intrathecally!", "VBL and vinorelbine – dose limiting myelosuppression", "paralytic ileus/constipation", "Vesicants"]),
 R("Etoposide, teniposide",
   "Epipodophyllotoxins: <b>inhibit topoisomerase II</b> (DNA strand breaks). Myelosuppression, nausea, alopecia; nothing unique listed.",
   40, ["Cause DNA strand breakage by inhibiting topoisomerase II", "Dose limiting myelosuppression"]),
 R("Anthracyclines: doxorubicin, daunorubicin, mitoxantrone",
   "<b>Topoisomerase II inhibition, DNA intercalation, free radicals</b>.",
   41, ["Inhibit topoisomerase II", "Intercalate into DNA", "Free radical production"]),
 R("&#9733; Anthracycline toxicity",
   "<b>Cardiomyopathy and heart failure</b> (the heart cannot detoxify free radicals): <b>lifetime maximum dose</b>, <b>baseline echocardiogram</b>. <b>Red urine and sweat</b>. Strong vesicants.",
   42, ["Cardiomyopathy and CHF", "Lifetime max dose a patient can receive", "Should have baseline echo performed", "Red discoloration of urine, sweat, etc.", "Strong vesicants"]),
 R("&#9733; Camptothecins: topotecan, irinotecan",
   "<b>Inhibit topoisomerase I</b>. <b>Diarrhea, irinotecan far more</b>, from <b>decreased cholinesterase activity</b> (more acetylcholine, more gut motility).",
   43, ["Inhibit topoisomerase I", "Diarrhea (Irinotecan >> Topotecan)", "Cholinesterase activity (Irinotecan)"]),
])

# ----------------------------------------------------------------------------------------------
topic("on-alk", "Oncology &middot; alkylating agents", "#8c2f3a", [
 R("The class",
   "Developed after <b>mustard gas</b> caused myelosuppression in World War I. <b>Covalently bind DNA, cross-link strands</b>; <b>cell-cycle nonspecific</b>. Carcinogenic, teratogenic; <b>pulmonary fibrosis</b>.",
   44, ["exposure to mustard gas in WWI", "Covalently bind to alkyl groups in proteins and DNA", "May cross link between strands", "Cell cycle non-specific", "Pulmonary fibrosis"]),
 R("&#9733; Cyclophosphamide, ifosfamide",
   "<b>Acrolein &rarr; hemorrhagic cystitis</b>; encephalopathy (<b>more with ifosfamide</b>); renal toxicity. <b>Mesna</b> + vigorous hydration.",
   45, ["Acrolein causes a hemorrhagic cystitis", "encephalopathy (more with ifosfamide)", "Antidote – Mesna"]),
 R("Carmustine, lomustine",
   "Nitrosoureas: <b>lipophilic, so brain cancers</b>. Myelosuppression, possibly fatal, with a <b>nadir delayed 4 to 6 weeks</b>.",
   46, ["Used to treat brain cancers due to lipophilicity", "Myelosuppression (possibly fatal)", "Nadir may be delayed 4-6 weeks"]),
 R("Cisplatin, carboplatin, oxaliplatin",
   "<b>Bind and distort DNA</b>. <b>Nephrotoxicity (vigorous hydration), ototoxicity, peripheral neuropathy</b>, hypersensitivity, severe nausea.",
   47, ["Bind to and distort DNA structure", "Nephrotoxicity – managed with vigorous hydration", "Ototoxicity", "Peripheral neuropathy"]),
 R("Dacarbazine, temozolomide",
   "Metabolized to <b>MTIC, which methylates guanine</b>. Vomiting, alopecia, myelosuppression.",
   48, ["Metabolized to MTIC that methylates guanine", "Vomiting, alopecia, myelosuppression"]),
 R("&#9733; Busulfan",
   "Acts like the nitrogen mustards. <b>Pulmonary fibrosis (&ldquo;busulfan lung&rdquo;)</b>, <b>seizures</b>, hepatotoxicity.",
   49, ["Acts similar to nitrogen mustards", "Pulmonary fibrosis", "Seizures", "Hepatotoxicity"]),
])

# ----------------------------------------------------------------------------------------------
topic("on-horm", "Oncology &middot; hormonal therapy: agonist or antagonist", "#b8862f", [
 R("Why hormones",
   "For <b>hormone-sensitive cancers</b> (prostate, breast, endometrial): <b>block the receptors or stop hormone production</b>. Corticosteroids: <b>lymphotoxic</b>, and treat chemotherapy nausea.",
   51, ["Effective for hormone sensitive cancers", "Therapies aim to antagonize receptors or prevent production of sex hormones", "Used for lymphotoxic effects", "chemo induced nausea and vomiting"]),
 R("Tamoxifen",
   "Selective estrogen receptor modulator: <b>ANTAGONIST in breast; AGONIST in endometrium, bone, liver</b>.",
   54, ["Estrogen partial agonist (SERM)", "Antagonist on breast tissue", "Agonist in endometrium, bone, liver"]),
 R("Tamoxifen toxicity",
   "Hot flashes, <b>deep vein thrombosis, pulmonary embolism</b>, <b>endometrial cancer</b>; good for bone and cholesterol.",
   55, ["deep vein thrombosis, pulmonary embolism", "Linked to endometrial cancer", "Positive estrogenic effects on bone and cholesterol"]),
 R("Raloxifene",
   "Estrogen effects in bone; <b>ANTAGONIST in breast AND uterus</b>; mainly <b>osteoporosis</b>.",
   56, ["Estrogen effects in bone", "Antagonist in Breast and uterine tissue", "Used mainly in osteoporosis"]),
 R("Fulvestrant",
   "Selective estrogen receptor <b>down regulator</b>: a <b>pure anti-estrogen</b>.",
   57, ["Selective estrogen receptor down regulator", "Pure anti-estrogen"]),
 R("Aromatase inhibitors",
   "<b>Anastrozole, letrozole: competitive</b> (postmenopausal, replacing tamoxifen). <b>Exemestane: irreversible</b>; when no longer tamoxifen-sensitive; visual disturbances, bone fractures.",
   [(58, ["Competitive Aromatase inhibitors", "postmenopausal estrogen sensitive breast cancer", "Replacing tamoxifen"]),
    (59, ["Irreversible aromatase inhibitor", "Used in women no longer sensitive to Tamoxifen", "more common visual disturbances and bone fractures"])]),
 R("Anti-androgens: flutamide, nilutamide, bicalutamide",
   "<b>Androgen receptor ANTAGONISTS</b> (block testosterone stimulation); given <b>with leuprolide or goserelin</b>. <b>Gynecomastia</b>.",
   60, ["Binds androgen receptor to block testosterone stimulation of cancer cells", "Usually given with leuprolide or goserelin", "Gynecomastia, GI distress"]),
 R("Leuprolide, goserelin",
   "<b>Gonadotropin-releasing hormone AGONIST analogs</b>: continuous receptor occupation <b>desensitizes</b> the pituitary, so less follicle-stimulating and luteinizing hormone, less testosterone. Impotence, gynecomastia.",
   61, ["Analogs of GnRH", "occupy LHRH receptor in pituitary continuously, desensitize and inhibit release of FSH and LH", "Impotence, hot flashes, gynecomastia"]),
])

# ----------------------------------------------------------------------------------------------
topic("on-bio", "Oncology &middot; targeted therapy, antibodies, immunotherapy", "#4a7fa5", [
 R("Imatinib, gefitinib",
   "Tyrosine kinase inhibitors. <b>Imatinib</b> (oral, myeloid kinases): nausea, <b>edema</b>. <b>Gefitinib</b> (epidermal growth factor receptor): diarrhea, <b>rash, dry skin</b>.",
   66, ["Myeloid Tyrosine Kinase Inhibitors", "Imatinib (Gleevec) Oral", "Nausea, vomiting, edema", "Epidermal growth factor Tyrosine kinase inhibitor", "Diarrhea, rash, Nausea, vomiting, dry skin"]),
 R("Antibody names",
   "<b>-ximab = chimeric</b>; <b>-umab = humanized</b>.",
   67, ["ximab-chimeric", "umab–humanized"]),
 R("Rituximab",
   "Chimeric antibody to <b>CD20 on B lymphocytes</b>. <b>Infusion-related flu-like syndrome</b>, urticaria, bronchospasm, mild myelosuppression.",
   [(68, ["Chimeric human-murine antibody to CD20 antigen on b-lymphocytes"]), (69, ["infusion related flu like syndrome", "Bronchospasm", "mild myelosuppression"])]),
 R("Alemtuzumab",
   "Binds <b>CD52</b>. Infusion reaction, <b>fewer T cells, opportunistic infections</b>.",
   70, ["Binds CD 52 antigen", "Infusion reaction, decreased T-cells, opportunistic infections"]),
 R("Bevacizumab",
   "Antibody to <b>vascular endothelial growth factor</b> (angiogenesis). <b>Severe hypertension, proteinuria</b>, heart failure.",
   71, ["Antibody to vascular-endothelial growth factor (VEGF) – angiogenesis", "Severe hypertension,  proteinuria, CHF"]),
 R("Interferon alfa",
   "Boosts natural killer cells and macrophages. <b>Flu-like symptoms that fade with daily use</b>; <b>depression</b>, confusion. <b>Contraindicated in pregnancy</b>.",
   [(73, ["Increases cytotoxicity of natural killer cells", "Increases phagocytic ability of macrophages"]),
    (75, ["diminish with time with daily administration", "depression", "Contraindicated in pregnancy"])]),
 R("Aldesleukin (interleukin 2)",
   "T-cell growth factor. <b>Capillary leak syndrome</b> with hypotension (pressors); arrhythmias; pulmonary edema; seizures. Extreme caution in organ disease; <b>serious effects at normal doses</b>.",
   [(76, ["IL-2, T- cell growth factor"]), (77, ["Capillary leak syndrome", "require pressor therapy", "Pulmonary edema, failure"]),
    (78, ["Use extreme caution in patients with cardiac, pulmonary, renal or hepatic disease or seizure disorders", "Patients should understand serious adverse effects with normal therapeutic doses"])]),
])

# ----------------------------------------------------------------------------------------------
topic("on-antidote", "Oncology &middot; antidotes and protective drugs", "#3d6b52", [
 R("&#9733; Leucovorin (folinic acid) &rarr; methotrexate",
   "&ldquo;Leucovorin rescue&rdquo;: a <b>reduced folate that bypasses the dihydrofolate reductase block</b>; dosed by methotrexate levels.",
   34, ["Folinic acid (Leucovorin) – “leucovorin rescue”", "Reduced folate and bypasses DHFR block", "Dosing and duration determined by MTX levels"]),
 R("&#9733; Sodium bicarbonate &rarr; methotrexate",
   "<b>Alkalinizes the urine</b> to stop precipitation and speed elimination.",
   34, ["Alkalinizes urine to prevent precipitation and enhance elimination"]),
 R("&#9733; Glucarpidase &rarr; methotrexate",
   "<b>Directly metabolizes methotrexate</b>; expensive; for <b>renal failure or very high levels</b>.",
   34, ["Directly metabolizes methotrexate", "Good for patients with renal failure or very high levels"]),
 R("&#9733; Dexrazoxane &rarr; anthracyclines",
   "<b>Chelates iron</b>, so no free radicals: <b>cardioprotective</b>. &ldquo;Keep your D&rsquo;s together&rdquo;: daunorubicin, doxorubicin, dexrazoxane.",
   42, ["Antidote – Dexrazoxane", "Chelates iron to prevent free radical generation - cardioprotective"]),
 R("&#9733; Mesna &rarr; cyclophosphamide, ifosfamide",
   "<b>Binds and inactivates acrolein</b> (prevents hemorrhagic cystitis); give with <b>vigorous hydration</b>.",
   45, ["Binds to and inactivates acrolein", "Should be administered with vigorous hydration"]),
 R("Hydration &rarr; platinum",
   "<b>Vigorous hydration</b> manages platinum nephrotoxicity.",
   47, ["Nephrotoxicity – managed with vigorous hydration"]),
 R("Corticosteroids &rarr; taxanes",
   "<b>Pretreatment</b> with corticosteroids limits taxane side effects.",
   36, ["Both require pretreatment with corticosteroids to limit side effects"]),
 R("Acetaminophen &rarr; gemcitabine; eye drops &rarr; cytarabine, fluorouracil",
   "Acetaminophen for gemcitabine&rsquo;s flu-like symptoms; steroid or saline eye drops for conjunctivitis.",
   [(30, ["can be treated with acetaminophen"]), (29, ["Steroid eye drops or saline eye drops"]), (31, ["Steroid eye drops or saline eye drops"])]),
 R("Hyaluronidase &rarr; extravasation",
   "Anthracyclines, vinca alkaloids, taxanes: <b>severe tissue damage</b>. Cold or hot compresses by drug; <b>hyaluronidase</b> breaks down subdermal tissue to aid absorption.",
   84, ["Anthracyclines, vinca alkaloids, taxanes", "Most can be managed with cold/hot compresses depending on drug", "can break down subdermal tissue to aid absorption"]),
])

# ----------------------------------------------------------------------------------------------
topic("on-unique", "Oncology &middot; which drug causes it (unique toxicities)", "#6b3524", [
 R("Cerebellar syndrome", "<b>Cytarabine, fluorouracil</b> (pyrimidine analogs), large doses, renal dysfunction.",
   [(29, ["Cerebellar syndrome"]), (31, ["Cerebellar syndrome"])]),
 R("Hand-foot syndrome", "<b>Fluorouracil, capecitabine</b>.", 31, ["Hand-foot syndrome"]),
 R("Flu-like symptoms", "<b>Gemcitabine</b> (acetaminophen); <b>rituximab</b> infusions; <b>interferon alfa</b> (fades with time).",
   [(30, ["Flu like symptoms"]), (69, ["infusion related flu like syndrome"]), (75, ["Flu-like symptoms"])]),
 R("Heart", "<b>Anthracyclines</b>: cardiomyopathy, heart failure. <b>Bevacizumab</b>: heart failure, severe hypertension. <b>Aldesleukin</b>: arrhythmias, myocardial infarction.",
   [(42, ["Cardiomyopathy and CHF"]), (71, ["Severe hypertension"]), (77, ["Arrhythmias, MI, heart failure"])]),
 R("Lungs", "<b>Busulfan</b> and the alkylating class: pulmonary fibrosis. <b>Aldesleukin</b>: pulmonary edema.",
   [(49, ["Pulmonary fibrosis"]), (44, ["Pulmonary fibrosis"]), (77, ["Pulmonary edema"])]),
 R("Bladder and kidney", "<b>Cyclophosphamide, ifosfamide</b>: hemorrhagic cystitis. <b>Platinum</b>: nephrotoxicity. <b>Methotrexate</b>: tubular precipitation.",
   [(45, ["hemorrhagic cystitis"]), (47, ["Nephrotoxicity"]), (34, ["precipitation of MTX in the renal tubules"])]),
 R("Nerves and ears", "<b>Paclitaxel, vincristine, platinum</b>: neuropathy or neurotoxicity. <b>Platinum</b>: ototoxicity. <b>Ifosfamide</b>: encephalopathy.",
   [(36, ["peripheral neuropathies"]), (37, ["dose limiting neurotoxicity"]), (47, ["Ototoxicity"]), (45, ["more with ifosfamide"])]),
 R("Gut", "<b>Irinotecan</b>: diarrhea (cholinesterase). <b>Vincristine</b>: paralytic ileus, constipation.",
   [(43, ["Diarrhea (Irinotecan >> Topotecan)"]), (37, ["paralytic ileus/constipation"])]),
 R("Liver", "<b>Mercaptopurine, thioguanine, methotrexate, busulfan</b>, aldesleukin.",
   [(32, ["Hepatotoxicity"]), (34, ["Hepatotoxicity"]), (49, ["Hepatotoxicity"]), (77, ["Hepatotoxicity"])]),
 R("Fluid", "<b>Docetaxel</b>: fluid retention. <b>Imatinib</b>: edema. <b>Aldesleukin</b>: capillary leak.",
   [(36, ["Docetaxel – fluid retention"]), (66, ["Nausea, vomiting, edema"]), (77, ["Capillary leak syndrome"])]),
 R("Clots, uterus", "<b>Tamoxifen</b>: deep vein thrombosis, pulmonary embolism, endometrial cancer.",
   55, ["deep vein thrombosis, pulmonary embolism", "Linked to endometrial cancer"]),
 R("Gynecomastia", "<b>Anti-androgens; leuprolide, goserelin</b>.", [(60, ["Gynecomastia"]), (61, ["gynecomastia"])]),
 R("Infections, mood, skin", "<b>Alemtuzumab</b>: opportunistic infections. <b>Interferon</b>: depression. <b>Gefitinib</b>: rash, dry skin. <b>Nitrosoureas</b>: delayed nadir.",
   [(70, ["opportunistic infections"]), (75, ["depression"]), (66, ["rash"]), (46, ["Nadir may be delayed 4-6 weeks"])]),
])

# ----------------------------------------------------------------------------------------------
topic("on-supp", "Oncology &middot; monitoring, handling, supportive care", "#a8562f", [
 R("Monitoring",
   "Regimens are <b>count dependent</b>: <b>platelets and absolute neutrophil count</b>; renal function, urinalysis, hepatic function.",
   79, ["Many regiments are count dependent", "Monitor platelets, absolute neutrophil count (ANC)", "Renal function", "Hepatic function"]),
 R("Safe handling",
   "<b>Gloves, gowns, shoe covers</b>; mask and eye protection if aerosols. <b>Patient excreta are hazardous</b> for a time.",
   80, ["Gloves/gowns/shoe covers", "Mask/eye protection if risk for Aerosolization", "Patient excreta should be considered hazardous"]),
 R("Count timing",
   "Myelosuppression is the <b>most common dose-limiting</b> effect. <b>White cells fall before platelets</b>; <b>anemia months later</b> (120-day red cell).",
   81, ["Myelosuppression is most common dose-limiting side effect", "White blood cells deplete faster than platelets", "Anemia can occur months after chemo (120 day lifespan)"]),
 R("&#9733; Neutropenic precautions",
   "<b>No rectal administration</b> (friable tissue, gut bacteria). <b>No fresh flowers or unpeeled fruit.</b> Correct counts with time, replacement, <b>colony stimulating factors</b>.",
   81, ["Avoid rectal administration in neutropenic patients", "Avoid fresh flowers or fruits that don’t need to be peeled", "colony stimulating factors"]),
 R("Mouth and hair",
   "<b>Mucositis</b>: oral hygiene, <b>salt rinses, chlorhexidine</b>. <b>Alopecia</b>: no good pharmacotherapy.",
   [(82, ["Mucositis", "Salt rinses", "Chlorhexidine"]), (84, ["no good pharmacotherapy for this"])]),
])

# ----------------------------------------------------------------------------------------------
topic("on-rules", "Oncology &middot; what he stressed", "#8c1d12", [
 R("&#9733; Unique, not shared, toxicities",
   "Every traditional chemotherapy drug causes myelosuppression and nausea; those never tell drugs apart. Learn what is <b>unique</b> (cerebellar syndrome, cardiomyopathy, hemorrhagic cystitis, pulmonary fibrosis...).",
   [(23, ["Kill rapidly dividing cells"]), (29, ["Cerebellar syndrome"])]),
 R("&#9733; Every antidote: drug AND action",
   "Leucovorin, bicarbonate, glucarpidase (methotrexate); dexrazoxane (anthracyclines); mesna (acrolein). Be able to say what each <b>does</b>.",
   [(34, ["Reduced folate and bypasses DHFR block"]), (42, ["Chelates iron"]), (45, ["Binds to and inactivates acrolein"])]),
 R("&#9733; The one route asked",
   "<b>Vinca alkaloids are fatal intrathecally.</b>",
   37, ["Fatal if given intrathecally!"]),
 R("&#9733; Anthracyclines, irinotecan, neutropenia",
   "Lifetime maximum dose + echocardiogram; irinotecan diarrhea from cholinesterase inhibition; no rectal anything in neutropenia.",
   [(42, ["Lifetime max dose"]), (43, ["Cholinesterase activity (Irinotecan)"]), (81, ["Avoid rectal administration"])]),
 R("Not tested",
   "Which cancers each chemotherapy drug treats; routes (except vinca); the carcinogen list (slide 5); the protocol sheet (slide 20); drug abbreviations; microtubule binding sites (slide 38); "
   "topoisomerase I-against-II strand difference; imatinib mutation names (slide 66); doses. Star rows rest on the caption track (Whisper transcript pending)."),
 R("Slide quirks (not asked)",
   "Slide 31 copies cytarabine&rsquo;s &ldquo;many types of leukemia&rdquo; onto fluorouracil; slide 40 also says etoposide binds tubulin; slide 37 lists hand-foot syndrome under vincristine (keyed here to fluorouracil and capecitabine)."),
])
_rules = T.pop()
T.insert(0, _rules)

assert len({t["id"] for t in T}) == len(T), "duplicate topic id"
