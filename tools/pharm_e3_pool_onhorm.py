# -*- coding: utf-8 -*-
"""Pharmacology I Exam 3 -- Oncology Drugs (Lecture 13), topic: hormonal therapies.

KEYS ARE WRITTEN SHORT ON PURPOSE -- detail lives in the explanation. The key is authored FIRST (c == 0);
pharm_e3_partition.py rotates it.

SOURCE. Oncology Jax Pharmacology.pptx (no speaker notes): hormonal therapies and corticosteroids (slides 51-53),
tamoxifen (54-55), raloxifene (56), fulvestrant (57), anastrozole and letrozole (58), exemestane (59), the
anti-androgens flutamide, nilutamide and bicalutamide (60), leuprolide and goserelin (61). Pictures on 54-61 are
chemical structures only (viewed; no content used).

WRITER.md v1 + EXPLAIN_DEEP.md: every distractor carries its misconception (mis); slides only; slides win on conflict.
Shared keying decisions: scratchpad L12_L13_KEYING.md. Hormonal therapy's TARGET TISSUE is keyed (anti-androgens for
prostate cancer, raloxifene mainly for osteoporosis, aromatase inhibitors in postmenopausal women): it follows from the
mechanism and is the class-level indication the keying notes allow.

LEFT OUT ON PURPOSE:
  * routes and schedules as keys (Dr. Wood, 31:19: routes are not quizzed except the vinca alkaloid warning):
    fulvestrant's monthly intramuscular injection, leuprolide's daily subcutaneous or monthly depot dosing, the oral
    aromatase inhibitors. They may appear inside explanations only;
  * exemestane's "about 90 percent" estrogen reduction as a key (a bare percentage);
  * the brand names as keys;
  * a stem choosing between an aromatase inhibitor and tamoxifen for a postmenopausal woman: the slide says the
    aromatase inhibitors are "replacing tamoxifen", but tamoxifen remains a defensible choice, so two answers fit;
  * the hormone-tissue lists for anti-estrogens (breast, uterine, cervix, ovaries) as a list key;
  * Dr. Wood's spoken examples (masculinizing effects, voice change, aromatase converting testosterone to estradiol):
    not printed, so not keyed.
"""

D = "Oncology Jax Pharmacology.pptx"
IO_CLASS = "Identify drug classes used in the treatment of cancer in the following categories: Traditional chemotherapy"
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


T_GEN = "Hormonal therapy and corticosteroids"
T_TAM = "Tamoxifen and raloxifene"
T_AI = "Fulvestrant and the aromatase inhibitors"
T_AND = "Anti-androgens and gonadotropin-releasing hormone analogs"

QUESTIONS = [

# ---- hormonal therapy in general, corticosteroids (slides 51-53) --------------------------------------------------
Q(T_GEN, IO_MOA, "mechanism",
  "In which two ways do hormonal therapies treat hormone-sensitive cancers?",
  [["They block the receptor or stop hormone production",
    "Correct. For hormone-sensitive cancers such as prostate, breast and endometrial cancer, therapies aim to antagonize the hormone receptors or to prevent production of the sex hormones. Receptor blockers include tamoxifen and the anti-androgens; production blockers include the aromatase inhibitors and leuprolide."],
   ["They cross-link DNA or block topoisomerase",
    "Cross-linking DNA is the alkylating agent mechanism and blocking topoisomerase is that of the anthracyclines, etoposide and the camptothecins. Hormonal therapy works upstream of DNA damage: it antagonizes the hormone receptor or prevents the hormone being made.", MECH],
   ["They stabilize or disrupt microtubules",
    "Stabilizing microtubules (taxanes) and disrupting their formation (vinca alkaloids) stop mitosis. Hormonal therapies instead starve hormone-sensitive tumors, either by antagonizing the receptor or by preventing production of the sex hormone.", MECH],
   ["They boost natural killer cells or macrophages",
    "Boosting natural killer cell cytotoxicity and macrophage activity is what interferon alfa does as an immunotherapy. Hormonal therapy for prostate, breast and endometrial cancer antagonizes hormone receptors or prevents sex hormone production.", MECH]], 51),

Q(T_GEN, IO_MOA, "physiology",
  "How do steroid hormones drive the growth of a hormone-sensitive tumor?",
  [["They bind a steroid response element on DNA",
    "Correct. Steroid hormones bind a steroid responsive element on DNA, and the binding activates or promotes gene expression, usually of growth factors. Because the hormone-response elements remain in the tumor, oncogenes can drive growth whenever the hormone is present."],
   ["They activate a receptor tyrosine kinase",
    "Receptor tyrosine kinases, such as the epidermal growth factor receptor, signal from the cell surface and are the target of drugs such as gefitinib. Steroid hormones act on DNA directly, binding a steroid responsive element that promotes growth factor genes.", MECH],
   ["They bind CD20 on the cell surface",
    "CD20 is a B-lymphocyte surface antigen, the target of the antibody rituximab, and it regulates a step in cell-cycle activation. Steroid hormones drive hormone-sensitive tumors by binding a steroid responsive element on DNA that promotes growth factor genes.", MECH],
   ["They block contact inhibition at the surface",
    "Loss of contact inhibition is a feature of cancer cells themselves, not something steroid hormones do. A steroid hormone drives a sensitive tumor by binding a steroid responsive element on DNA and promoting gene expression, usually of growth factors.", ADJ]], 52),

Q(T_GEN, IO_MOA, "mechanism",
  "Why are glucocorticoids used in leukemias such as acute lymphoblastic leukemia?",
  [["They suppress white blood cells",
    "Correct. Corticosteroids are used for their lymphotoxic effects: glucocorticoids suppress white blood cells, and in acute lymphoblastic leukemia they lower the number of leukemic cells. Prednisone and dexamethasone are examples, and they also treat chemotherapy-induced nausea and vomiting."],
   ["They stimulate marrow recovery",
    "Stimulating the marrow is the job of colony stimulating factors in supportive care, used to correct myelosuppression. Glucocorticoids do the opposite in leukemia: they are lymphotoxic and suppress white blood cells, which lowers the leukemic cell count.", REV],
   ["They block the androgen receptor",
    "Blocking the androgen receptor is how flutamide, nilutamide and bicalutamide treat prostate cancer. Glucocorticoids such as prednisone and dexamethasone work in leukemia by suppressing white blood cells, a lymphotoxic effect.", MECH],
   ["They inhibit aromatase",
    "Aromatase inhibition (anastrozole, letrozole, exemestane) lowers estrogen for estrogen-sensitive breast cancer. Glucocorticoids are used in leukemias because they suppress white blood cells, reducing the leukemic cells.", MECH]], 53, 51),

Q(T_GEN, IO_MON, "indication",
  "Besides their lymphotoxic effect, what else are corticosteroids used for during chemotherapy?",
  [["Chemotherapy-induced nausea and vomiting",
    "Correct. Corticosteroids such as prednisone and dexamethasone are used for their lymphotoxic effects in leukemias and can also be used to treat chemotherapy-induced nausea and vomiting, one of the adjuvant uses meant to treat or minimize toxic effects."],
   ["Hemorrhagic cystitis from cyclophosphamide",
    "Hemorrhagic cystitis from cyclophosphamide is prevented with mesna, which binds and inactivates acrolein, plus vigorous hydration. The supportive use listed for corticosteroids is treating chemotherapy-induced nausea and vomiting.", ADJ],
   ["Anthracycline cardiomyopathy",
    "Anthracycline cardiomyopathy is limited by the lifetime maximum dose and by dexrazoxane, which chelates iron to prevent free radicals. Corticosteroids' listed supportive use is chemotherapy-induced nausea and vomiting.", ADJ],
   ["Methotrexate kidney injury",
    "Methotrexate kidney injury is handled with sodium bicarbonate to alkalinize the urine and, for renal failure or very high levels, glucarpidase. The supportive use listed for corticosteroids is chemotherapy-induced nausea and vomiting.", ADJ]], 51),

# ---- tamoxifen and raloxifene (slides 54-56) ----------------------------------------------------------------------
Q(T_TAM, IO_CLASS, "class",
  "Tamoxifen is best classed as which kind of drug?",
  [["A selective estrogen receptor modulator",
    "Correct. Tamoxifen is an estrogen partial agonist, a selective estrogen receptor modulator (SERM) that competes with estrogen for receptor binding. It is an antagonist on breast tissue and an agonist in the endometrium, bone and liver, which explains both its benefits and its risks."],
   ["A selective estrogen receptor down regulator",
    "A selective estrogen receptor down regulator (SERD) is fulvestrant, a pure anti-estrogen with no agonist effects. Tamoxifen is a modulator instead: a partial agonist that blocks estrogen in the breast but acts like estrogen in the endometrium, bone and liver.", MECH],
   ["A competitive aromatase inhibitor",
    "Competitive aromatase inhibitors (anastrozole, letrozole) lower estrogen production. Tamoxifen does not stop estrogen being made; it is a selective estrogen receptor modulator that competes with estrogen at the receptor.", MECH],
   ["A gonadotropin-releasing hormone analog",
    "Gonadotropin-releasing hormone (GnRH) analogs are leuprolide and goserelin, which desensitize the pituitary and cut follicle-stimulating and luteinizing hormone. Tamoxifen acts at the estrogen receptor as a selective estrogen receptor modulator.", MECH]], 54),

Q(T_TAM, IO_MOA, "mechanism",
  "In which tissues does tamoxifen act as an estrogen agonist?",
  [["Endometrium, bone and liver",
    "Correct. Tamoxifen is an antagonist on breast tissue but an agonist in the endometrium, bone and liver. Agonism in the endometrium links it to endometrial cancer, while agonism in bone and on cholesterol gives it positive estrogenic effects."],
   ["Breast, bone and liver",
    "The breast is where tamoxifen is an ANTAGONIST, which is why it treats estrogen-dependent breast tumors. Its agonist tissues are the endometrium, bone and liver.", REV],
   ["Breast and uterine tissue",
    "Breast and uterine tissue are where raloxifene is an antagonist. Tamoxifen differs: it blocks estrogen in the breast but is an agonist in the endometrium, bone and liver, which is why it carries an endometrial cancer risk.", ADJ],
   ["Breast, endometrium and liver",
    "The breast does not belong on this list: tamoxifen is an antagonist on breast tissue, which is how it treats estrogen-sensitive breast cancer. Its agonist effects are in the endometrium, bone and liver, the source of both its benefits and its risks.", REV]], 54),

Q(T_TAM, IO_AE, "adverse effect",
  "Which cancer risk is linked to tamoxifen?",
  [["Endometrial cancer",
    "Correct. Tamoxifen is linked to endometrial cancer because it is an estrogen agonist in the endometrium even while it is an antagonist on breast tissue. Its other listed toxicities include hot flashes, nausea, vomiting, deep vein thrombosis and pulmonary embolism."],
   ["Breast cancer",
    "Tamoxifen is an antagonist on breast tissue: it treats estrogen-dependent breast tumors and has been used to reduce breast tumor risk in women with a strong family history. The cancer it is linked to is endometrial, from its agonist action in the endometrium.", REV],
   ["Bone cancer",
    "Tamoxifen's agonism in bone is listed as a positive estrogenic effect, protective rather than harmful. The cancer linked to tamoxifen is endometrial cancer, where its estrogen-like action is the problem.", REV],
   ["Ovarian cancer",
    "Ovarian cancer is not the risk listed for tamoxifen. Its estrogen agonism in the endometrium is the problem, and the linked cancer is endometrial cancer, which is why the uterus matters when choosing it.", ADJ]], 55, 54),

Q(T_TAM, IO_AE, "adverse effect",
  "Which serious adverse effects are listed for tamoxifen?",
  [["Deep vein thrombosis and pulmonary embolism",
    "Correct. Tamoxifen's listed toxicities include hot flashes, nausea, vomiting, myelosuppression, deep vein thrombosis and pulmonary embolism, and it is linked to endometrial cancer. Its positive estrogenic effects are on bone and cholesterol."],
   ["Hemorrhagic cystitis and encephalopathy",
    "Hemorrhagic cystitis and encephalopathy belong to the nitrogen mustards cyclophosphamide and ifosfamide, through acrolein and central nervous system toxicity. Tamoxifen's serious listed effects are deep vein thrombosis and pulmonary embolism.", ADJ],
   ["Capillary leak syndrome and hypotension",
    "Capillary leak syndrome with hypotension needing pressors is the signature of aldesleukin (interleukin-2). Tamoxifen's serious listed effects are clots: deep vein thrombosis and pulmonary embolism.", ADJ],
   ["Cardiomyopathy and heart failure",
    "Cardiomyopathy and heart failure are the anthracycline toxicity, from free radicals the heart cannot detoxify. Tamoxifen's serious listed adverse effects are deep vein thrombosis and pulmonary embolism.", ADJ]], 55),

Q(T_TAM, IO_EDU, "education",
  "Which favorable effect comes from tamoxifen's estrogen-like actions?",
  [["Benefits to bone and cholesterol",
    "Correct. Tamoxifen has positive estrogenic effects on bone and cholesterol; it is listed as an agonist in the endometrium, bone and liver and an antagonist on breast tissue. Its listed downsides are endometrial cancer, deep vein thrombosis and pulmonary embolism."],
   ["Protection of the endometrium",
    "The endometrium is where tamoxifen's agonism causes harm, not protection: it is linked to endometrial cancer. Its favorable estrogenic effects are on bone and cholesterol.", REV],
   ["A lower risk of blood clots",
    "Tamoxifen raises clot risk rather than lowering it: deep vein thrombosis and pulmonary embolism are listed toxicities. Its favorable estrogen-like effects are on bone and cholesterol, from its agonist action in bone and liver.", REV],
   ["Fewer hot flashes",
    "Hot flashes are a listed tamoxifen toxicity, not something it relieves. Its favorable estrogenic effects are on bone and cholesterol, from agonism in bone and liver.", REV]], 55),

Q(T_TAM, IO_CLASS, "indication",
  "Besides treating estrogen-dependent breast tumors, what has tamoxifen been used for?",
  [["Lowering risk with a strong family history",
    "Correct. Tamoxifen has been used to reduce the risk of developing breast tumors in women with a strong family history, as well as to treat estrogen-dependent breast tumors. Both uses rest on its antagonist action on breast tissue."],
   ["Treating osteoporosis as its main use",
    "Osteoporosis is the main use of raloxifene, a selective estrogen receptor modulator with estrogen effects in bone that is an antagonist in breast and uterine tissue. Tamoxifen's second listed use is lowering breast tumor risk in women with a strong family history.", ADJ],
   ["Treating hormone-sensitive prostate cancer",
    "Prostate cancer is treated with the anti-androgens (flutamide, nilutamide, bicalutamide), usually with leuprolide or goserelin. Tamoxifen acts at the estrogen receptor; its second use is lowering breast tumor risk with a strong family history.", MECH],
   ["Tumors no longer sensitive to anti-estrogens",
    "Patients no longer sensitive to tamoxifen are the ones given exemestane, the irreversible aromatase inhibitor. Tamoxifen's own additional use is lowering breast tumor risk in women with a strong family history.", ADJ]], 54),

Q(T_TAM, IO_CLASS, "indication",
  "What is raloxifene used for mainly?",
  [["Osteoporosis",
    "Correct. Raloxifene is a selective estrogen receptor modulator with estrogen effects in bone and the cardiovascular system and antagonist effects in breast and uterine tissue. It is used mainly in osteoporosis."],
   ["Metastatic hormone-sensitive breast cancer",
    "Hormone-sensitive metastatic breast cancer is the listed indication for fulvestrant, the pure anti-estrogen (selective estrogen receptor down regulator). Raloxifene, with estrogen effects in bone, is used mainly in osteoporosis.", ADJ],
   ["Prostate cancer",
    "Prostate cancer is treated with the anti-androgens and the gonadotropin-releasing hormone analogs, which reduce testosterone stimulation. Raloxifene acts at the estrogen receptor and is used mainly in osteoporosis.", MECH],
   ["Chemotherapy-induced nausea",
    "Chemotherapy-induced nausea and vomiting can be treated with corticosteroids such as dexamethasone. Raloxifene, a selective estrogen receptor modulator with estrogen effects in bone, is used mainly in osteoporosis.", ADJ]], 56),

Q(T_TAM, IO_MOA, "mechanism",
  "How does raloxifene differ from tamoxifen in uterine tissue?",
  [["It is an antagonist there",
    "Correct. Raloxifene is an antagonist in breast AND uterine tissue, with estrogen effects in bone and the cardiovascular system. Tamoxifen, by contrast, is an agonist in the endometrium, which is why tamoxifen, not raloxifene, is linked to endometrial cancer."],
   ["It is a full agonist there",
    "A full agonist in the uterus would carry tamoxifen's problem further, not avoid it. Raloxifene is an antagonist in breast and uterine tissue, while tamoxifen is an agonist in the endometrium.", REV],
   ["It lowers estrogen production there",
    "Lowering estrogen production is what the aromatase inhibitors do (anastrozole, letrozole, exemestane). Raloxifene works at the receptor: it is an antagonist in breast and uterine tissue, unlike tamoxifen's endometrial agonism.", MECH],
   ["It down-regulates estrogen receptors there",
    "Down-regulating the estrogen receptor is fulvestrant, the selective estrogen receptor down regulator and pure anti-estrogen. Raloxifene is a modulator that is an antagonist in breast and uterine tissue.", MECH]], 56, 54),

# ---- fulvestrant and the aromatase inhibitors (slides 57-59) ------------------------------------------------------
Q(T_AI, IO_CLASS, "class",
  "Which drug is a pure anti-estrogen that down-regulates the estrogen receptor?",
  [["Fulvestrant",
    "Correct. Fulvestrant is a selective estrogen receptor down regulator (SERD), a pure anti-estrogen, indicated for hormone-sensitive metastatic breast cancer. Its listed toxicities are nausea, pain, vasodilatation and headache."],
   ["Tamoxifen",
    "Tamoxifen is not a pure anti-estrogen: it is a selective estrogen receptor modulator, an antagonist in the breast but an agonist in the endometrium, bone and liver. The pure anti-estrogen that down-regulates the receptor is fulvestrant.", MECH],
   ["Raloxifene",
    "Raloxifene is a selective estrogen receptor modulator with estrogen effects in bone and the cardiovascular system, used mainly in osteoporosis. It is not a pure anti-estrogen; fulvestrant is.", MECH],
   ["Exemestane",
    "Exemestane is an irreversible aromatase inhibitor: it lowers estrogen production rather than acting on the receptor. The receptor down regulator and pure anti-estrogen is fulvestrant.", MECH]], 57),

Q(T_AI, IO_MOA, "mechanism",
  "How do anastrozole and letrozole lower estrogen?",
  [["They competitively inhibit aromatase",
    "Correct. Anastrozole and letrozole are competitive aromatase inhibitors that decrease estrogen. They are given orally in postmenopausal estrogen-sensitive breast cancer and are replacing tamoxifen; exemestane is the irreversible member of the group."],
   ["They irreversibly inhibit aromatase",
    "Irreversible aromatase inhibition describes exemestane, which lowers estrogen by about 90 percent and is used in women no longer sensitive to tamoxifen. Anastrozole and letrozole inhibit aromatase competitively.", ADJ],
   ["They down-regulate the estrogen receptor",
    "Down-regulating the estrogen receptor is fulvestrant, the pure anti-estrogen. Anastrozole and letrozole do not act at the receptor; they competitively inhibit aromatase so less estrogen is made.", MECH],
   ["They desensitize pituitary receptors",
    "Desensitizing pituitary receptors by continuous occupation is how the gonadotropin-releasing hormone analogs leuprolide and goserelin cut hormone release. Anastrozole and letrozole competitively inhibit aromatase.", MECH]], 58),

Q(T_AI, IO_CLASS, "indication",
  "In which patients are anastrozole and letrozole indicated for estrogen-sensitive breast cancer?",
  [["Postmenopausal women",
    "Correct. Anastrozole and letrozole, competitive aromatase inhibitors, are indicated by oral administration in postmenopausal estrogen-sensitive breast cancer and are replacing tamoxifen. Their toxicities include nausea, hot flashes, hair thinning and muscle pain."],
   ["Premenopausal women",
    "The listed indication is the opposite group: anastrozole and letrozole are for postmenopausal women with estrogen-sensitive breast cancer. They work by competitively inhibiting aromatase to decrease estrogen.", REV],
   ["Women with a strong family history",
    "Reducing breast tumor risk in women with a strong family history is a use listed for tamoxifen. Anastrozole and letrozole are indicated in postmenopausal women with estrogen-sensitive breast cancer.", ADJ],
   ["Men with prostate cancer",
    "Men with prostate cancer receive the anti-androgens with leuprolide or goserelin. Anastrozole and letrozole are aromatase inhibitors indicated in postmenopausal women with estrogen-sensitive breast cancer.", MECH]], 58),

Q(T_AI, IO_CLASS, "class",
  "Which aromatase inhibitor binds the enzyme irreversibly?",
  [["Exemestane",
    "Correct. Exemestane is an irreversible aromatase inhibitor that lowers estrogen levels by about 90 percent and is used in women no longer sensitive to tamoxifen. Anastrozole and letrozole are the competitive, reversible members of the group."],
   ["Anastrozole",
    "Anastrozole is a competitive aromatase inhibitor, given orally in postmenopausal estrogen-sensitive breast cancer. The irreversible aromatase inhibitor is exemestane.", ADJ],
   ["Letrozole",
    "Letrozole is a competitive (reversible) aromatase inhibitor, paired with anastrozole for the same use in postmenopausal women. The aromatase inhibitor that binds the enzyme irreversibly is exemestane, which inactivates it for good.", ADJ],
   ["Fulvestrant",
    "Fulvestrant is not an aromatase inhibitor at all: it is a selective estrogen receptor down regulator, a pure anti-estrogen. The irreversible aromatase inhibitor is exemestane.", MECH]], 59, 58),

Q(T_AI, IO_CLASS, "indication",
  "Exemestane is used in which women?",
  [["Those no longer sensitive to tamoxifen",
    "Correct. Exemestane, an irreversible aromatase inhibitor that lowers estrogen by about 90 percent, is used in women no longer sensitive to tamoxifen. Its toxicities include nausea, hot flashes, edema and fatigue, with more visual disturbances and bone fractures."],
   ["Those with osteoporosis",
    "Osteoporosis is the main use of raloxifene, which has estrogen effects in bone. Exemestane lowers estrogen and lists bone fractures as a more common toxicity, so it is not a bone drug; it is used when tamoxifen no longer works.", REV],
   ["Those with a strong family history",
    "Women with a strong family history are the group in whom tamoxifen has been used to reduce breast tumor risk. Exemestane is used in women no longer sensitive to tamoxifen.", ADJ],
   ["Those needing an injectable agent",
    "The injectable anti-estrogen is fulvestrant, given intramuscularly for hormone-sensitive metastatic breast cancer. Exemestane is the irreversible aromatase inhibitor used when a woman is no longer sensitive to tamoxifen.", ADJ]], 59),

Q(T_AI, IO_AE, "adverse effect",
  "Which adverse effects are more common with exemestane?",
  [["Visual disturbances and bone fractures",
    "Correct. Exemestane's toxicities are nausea, hot flashes, edema and fatigue, with less frequent gynecological symptoms and more common visual disturbances and bone fractures. It is an irreversible aromatase inhibitor that lowers estrogen levels by about 90 percent."],
   ["Gynecological symptoms",
    "Gynecological symptoms are listed as LESS frequent with exemestane, the reverse of the question. Its more common adverse effects are visual disturbances and bone fractures.", REV],
   ["Endometrial cancer and blood clots",
    "Endometrial cancer, deep vein thrombosis and pulmonary embolism are tamoxifen's listed risks, from its estrogen agonism. Exemestane lowers estrogen, and its more common adverse effects are visual disturbances and bone fractures.", ADJ],
   ["Gynecomastia and impotence",
    "Gynecomastia and impotence follow lowered testosterone with leuprolide and goserelin, and gynecomastia with the anti-androgens. Exemestane's more common adverse effects are visual disturbances and bone fractures.", ADJ]], 59),

Q(T_AI, IO_AE, "adverse effect",
  "Which adverse effects are listed for anastrozole and letrozole?",
  [["Hot flashes and muscle pain",
    "Correct. Anastrozole and letrozole, competitive aromatase inhibitors that decrease estrogen, list nausea, hot flashes, hair thinning and muscle pain. They are given orally to postmenopausal women and are replacing tamoxifen."],
   ["Gynecomastia and impotence",
    "Gynecomastia and impotence go with the gonadotropin-releasing hormone analogs leuprolide and goserelin, and gynecomastia with the anti-androgens. Anastrozole and letrozole list hot flashes, hair thinning and muscle pain.", ADJ],
   ["Red urine and cardiomyopathy",
    "Red urine and cardiomyopathy belong to the anthracyclines such as doxorubicin. Anastrozole and letrozole list nausea, hot flashes, hair thinning and muscle pain.", ADJ],
   ["Capillary leak and hypotension",
    "Capillary leak syndrome with hypotension is the aldesleukin (interleukin-2) signature. Anastrozole and letrozole list nausea, hot flashes, hair thinning and muscle pain.", ADJ]], 58),

# ---- anti-androgens and GnRH analogs (slides 60-61) ---------------------------------------------------------------
Q(T_AND, IO_MOA, "mechanism",
  "How do flutamide, nilutamide and bicalutamide work?",
  [["They block the androgen receptor",
    "Correct. Flutamide, nilutamide and bicalutamide are synthetic anti-androgens for prostate cancer: they bind the androgen receptor and block testosterone's stimulation of the cancer cells. They are usually given with leuprolide or goserelin."],
   ["They inhibit aromatase",
    "Aromatase inhibition (anastrozole, letrozole, exemestane) lowers estrogen in postmenopausal breast cancer. The anti-androgens act on the androgen receptor itself, blocking testosterone's stimulation of prostate cancer cells.", MECH],
   ["They desensitize the pituitary",
    "Desensitizing the pituitary is how leuprolide and goserelin reduce testosterone, by occupying the gonadotropin-releasing hormone receptor continuously. The anti-androgens bind and block the androgen receptor on the cancer cells.", ADJ],
   ["They block the estrogen receptor",
    "Blocking the estrogen receptor is the job of tamoxifen in the breast and of fulvestrant. Flutamide, nilutamide and bicalutamide block the androgen receptor, stopping testosterone from stimulating prostate cancer cells.", MECH]], 60),

Q(T_AND, IO_CLASS, "indication",
  "Which cancer are the synthetic anti-androgens used for?",
  [["Prostate cancer",
    "Correct. Flutamide, nilutamide and bicalutamide are synthetic anti-androgens for prostate cancer: they bind the androgen receptor and block testosterone's stimulation of the cancer cells, usually together with leuprolide or goserelin."],
   ["Breast cancer",
    "Breast cancer is treated with estrogen-directed drugs: tamoxifen, fulvestrant and the aromatase inhibitors. The anti-androgens block the androgen receptor and are used for prostate cancer.", MECH],
   ["Endometrial cancer",
    "Endometrial cancer appears here as a tamoxifen risk, from its estrogen agonism in the endometrium. The anti-androgens block testosterone's effect at the androgen receptor and are used for prostate cancer.", ADJ],
   ["Brain cancer",
    "Brain cancers are treated with the nitrosoureas carmustine and lomustine because they are lipophilic. The anti-androgens are used for prostate cancer, where they block the androgen receptor.", ADJ]], 60),

Q(T_AND, IO_MON, "drug choice",
  "Which drug are the anti-androgens usually given with?",
  [["Leuprolide",
    "Correct. Flutamide, nilutamide and bicalutamide are usually given with leuprolide or goserelin. The anti-androgens block the androgen receptor, while leuprolide desensitizes the pituitary so less follicle-stimulating and luteinizing hormone drives testosterone release."],
   ["Anastrozole",
    "Anastrozole is a competitive aromatase inhibitor that lowers estrogen in postmenopausal breast cancer. The anti-androgens are usually combined with leuprolide or goserelin, which cut testosterone production.", MECH],
   ["Tamoxifen",
    "Tamoxifen is a selective estrogen receptor modulator for estrogen-dependent breast tumors. The partner usually given with the anti-androgens is leuprolide or goserelin, which lower testosterone.", MECH],
   ["Raloxifene",
    "Raloxifene is a selective estrogen receptor modulator used mainly in osteoporosis. The anti-androgens are usually given with leuprolide or goserelin, the gonadotropin-releasing hormone analogs.", MECH]], 60),

Q(T_AND, IO_AE, "adverse effect",
  "Which adverse effects are listed for flutamide, nilutamide and bicalutamide?",
  [["Gynecomastia and stomach upset",
    "Correct. The synthetic anti-androgens list gynecomastia and gastrointestinal distress. They bind the androgen receptor to block testosterone stimulation of cancer cells and are usually given with leuprolide or goserelin."],
   ["Endometrial cancer and blood clots",
    "Endometrial cancer, deep vein thrombosis and pulmonary embolism are tamoxifen's risks, from its estrogen agonism in the uterus and liver. The anti-androgens block testosterone instead and list gynecomastia and gastrointestinal distress.", ADJ],
   ["Visual disturbances and fractures",
    "More common visual disturbances and bone fractures are listed for exemestane, the irreversible aromatase inhibitor. The anti-androgens list gynecomastia and gastrointestinal distress.", ADJ],
   ["Hair thinning and muscle pain",
    "Hair thinning and muscle pain are listed for anastrozole and letrozole, the aromatase inhibitors that lower estrogen. Flutamide, nilutamide and bicalutamide block the androgen receptor and list gynecomastia and gastrointestinal distress.", ADJ]], 60),

Q(T_AND, IO_MOA, "mechanism",
  "Why does continuous leuprolide or goserelin lower testosterone?",
  [["It desensitizes pituitary receptors",
    "Correct. Leuprolide and goserelin are analogs of gonadotropin-releasing hormone that occupy the luteinizing hormone-releasing hormone receptor in the pituitary continuously. The receptor desensitizes, release of follicle-stimulating hormone (FSH) and luteinizing hormone (LH) falls, and these drive testosterone release."],
   ["It blocks androgen receptors on the tumor",
    "Blocking the androgen receptor on cancer cells is how flutamide, nilutamide and bicalutamide work, and they are usually given with leuprolide or goserelin. The analogs act higher up, desensitizing the pituitary so less follicle-stimulating and luteinizing hormone is released.", MECH],
   ["It inhibits aromatase in the testes",
    "Aromatase inhibition is the anastrozole, letrozole and exemestane mechanism and lowers estrogen. Leuprolide and goserelin are gonadotropin-releasing hormone analogs that desensitize the pituitary, cutting follicle-stimulating and luteinizing hormone.", MECH],
   ["It keeps stimulating pituitary hormone release",
    "Continuous occupation does the reverse of stimulation: the pituitary receptor desensitizes and release of follicle-stimulating hormone (FSH) and luteinizing hormone (LH) is inhibited, so testosterone falls.", REV]], 61),

Q(T_AND, IO_EDU, "education",
  "Which adverse effects should a man starting goserelin be warned about?",
  [["Impotence, hot flashes and gynecomastia",
    "Correct. Leuprolide and goserelin list impotence, hot flashes, gynecomastia, nausea and vomiting. They lower testosterone by desensitizing the pituitary and inhibiting follicle-stimulating and luteinizing hormone release."],
   ["Hemorrhagic cystitis and hair loss",
    "Hemorrhagic cystitis and alopecia are nitrogen mustard toxicities (cyclophosphamide, ifosfamide), the cystitis from acrolein. Goserelin's listed effects are impotence, hot flashes, gynecomastia, nausea and vomiting.", ADJ],
   ["Endometrial cancer and blood clots",
    "Endometrial cancer and deep vein thrombosis or pulmonary embolism are tamoxifen's risks, from estrogen agonism. Goserelin lowers testosterone and lists impotence, hot flashes and gynecomastia.", ADJ],
   ["Flu-like symptoms and depression",
    "Flu-like symptoms with depression and confusion are interferon alfa's listed adverse effects. Goserelin's are impotence, hot flashes, gynecomastia, nausea and vomiting.", ADJ]], 61),
]
