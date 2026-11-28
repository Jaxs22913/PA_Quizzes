# -*- coding: utf-8 -*-
"""Rapid-drill bank: oncology drugs (Lecture 13, Oncology Jax Pharmacology.pptx, deck key ON).

One fact, four names, no doses. One drug per choice; every wrong choice is another real drug (or antidote) from the
same deck, and never a second defensible answer: a fact the deck gives to two or more drugs (cytarabine and
fluorouracil's cerebellar syndrome; fluorouracil and capecitabine's hand-foot syndrome; mercaptopurine and
thioguanine; the three vinca alkaloids' intrathecal fatality; the anthracyclines' red urine and cardiomyopathy;
cyclophosphamide and ifosfamide's acrolein; carmustine and lomustine; the platinum analogs; dacarbazine and
temozolomide; anastrozole and letrozole; the three anti-androgens; leuprolide and goserelin; prednisone and
dexamethasone) is either asked of one member with the others never offered beside it, or not asked.

Slides only (the deck has no speaker notes). Dr. Wood's scope (captions): no "which cancer does it treat" (31:32), no
route except the vinca alkaloids' intrathecal fatality (31:19), never myelosuppression or nausea and vomiting as the
discriminator (33:53), no topoisomerase strand-break difference (55:18), no mutation names (1:20:51), antidotes and
what they do are in (42:36).

Left out on purpose: every dose and schedule (slides 20 and 83 are dose tables; rituximab's weekly infusions,
fulvestrant's monthly injection, interferon's schedule), brand names as the thing asked, the carcinogen table (slide 5).
"""
ITEMS = [
# ---- antimetabolites (slides 28-34) ----
dict(q="Which cytidine analog inhibits DNA polymerase and is incorporated into DNA as a chain terminator?",
     ans="Cytarabine", src=("ON", 29),
     why="Cytarabine is a cytidine analog that becomes phosphorylated, inhibits DNA polymerase and acts as a chain terminator once incorporated into DNA.",
     wrong=[("Fluorouracil", "Fluorouracil is a false pyrimidine that inhibits thymidylate synthase and is incorporated into RNA, not a cytidine chain terminator."),
            ("Methotrexate", "Methotrexate is a folate antagonist that inhibits dihydrofolate reductase, lowering tetrahydrofolate stores."),
            ("Thioguanine", "Thioguanine is a purine analog that prevents adenine and guanine synthesis, not a cytidine analog.")]),

dict(q="Which fluorine-substituted deoxycytidine analog also inhibits ribonucleotide reductase?",
     ans="Gemcitabine", src=("ON", 30),
     why="Gemcitabine, structurally related to cytarabine, inhibits DNA polymerase once incorporated and also inhibits ribonucleotide reductase, preventing deoxyribonucleotide production.",
     wrong=[("Cytarabine", "Cytarabine is a cytidine analog that inhibits DNA polymerase; ribonucleotide reductase inhibition is gemcitabine's added target."),
            ("Capecitabine", "Capecitabine is converted to fluorouracil, which inhibits thymidylate synthase."),
            ("Mercaptopurine", "Mercaptopurine is a purine analog that prevents purine synthesis.")]),

dict(q="Which antimetabolite causes flu-like symptoms that can be treated with acetaminophen?",
     ans="Gemcitabine", src=("ON", 30),
     why="Beyond the toxicities it shares with other agents, gemcitabine causes flu-like symptoms that can be treated with acetaminophen.",
     wrong=[("Cytarabine", "Cytarabine's distinctive toxicities are the cerebellar syndrome at large doses and conjunctivitis or keratitis."),
            ("Methotrexate", "Methotrexate's listed toxicities include hepatotoxicity and renal toxicity from precipitation in the tubules."),
            ("Mercaptopurine", "Mercaptopurine's listed toxicity is hepatotoxicity from toxic metabolites, worsened by pharmacogenetic changes.")]),

dict(q="Which false pyrimidine inhibits thymidylate synthase and thymidine formation?",
     ans="Fluorouracil", src=("ON", 31),
     why="Fluorouracil (5-FU) is a false pyrimidine that inhibits thymidylate synthase, blocking thymidine formation, and is incorporated into RNA.",
     wrong=[("Gemcitabine", "Gemcitabine inhibits DNA polymerase and ribonucleotide reductase, not thymidylate synthase."),
            ("Methotrexate", "Methotrexate inhibits dihydrofolate reductase, one step upstream in the folate cycle."),
            ("Mercaptopurine", "Mercaptopurine prevents purine synthesis; it is not a pyrimidine.")]),

dict(q="Which drug is converted in the body to fluorouracil?",
     ans="Capecitabine", src=("ON", 31),
     why="Capecitabine is converted to fluorouracil (5-FU), so it shares 5-FU's thymidylate synthase inhibition and its toxicities.",
     wrong=[("Cytarabine", "Cytarabine is itself an active cytidine analog, not a source of fluorouracil."),
            ("Gemcitabine", "Gemcitabine is a fluorinated deoxycytidine analog related to cytarabine, not converted to fluorouracil."),
            ("Thioguanine", "Thioguanine is a purine analog, not a fluorouracil prodrug.")]),

dict(q="Which antimetabolite is listed with hand-foot syndrome?",
     ans="Capecitabine", src=("ON", 31),
     why="Hand-foot syndrome is listed for fluorouracil and capecitabine, which is converted to fluorouracil.",
     wrong=[("Cytarabine", "Cytarabine's distinctive toxicities are the cerebellar syndrome and conjunctivitis or keratitis, not hand-foot syndrome."),
            ("Gemcitabine", "Gemcitabine's added toxicity is flu-like symptoms treated with acetaminophen."),
            ("Methotrexate", "Methotrexate is known for hepatotoxicity and renal precipitation, not hand-foot syndrome.")]),

dict(q="Which purine analog causes hepatotoxicity from toxic metabolites, worsened by pharmacogenetic changes in enzyme expression?",
     ans="Mercaptopurine", src=("ON", 32),
     why="Mercaptopurine (6-MP), like thioguanine, causes hepatotoxicity and myelosuppression from toxic metabolites, and inherited enzyme differences can worsen it.",
     wrong=[("Cytarabine", "Cytarabine is a pyrimidine (cytidine) analog, not a purine analog."),
            ("Fluorouracil", "Fluorouracil is a false pyrimidine that inhibits thymidylate synthase."),
            ("Gemcitabine", "Gemcitabine is a fluorinated deoxycytidine analog, a pyrimidine, not a purine.")]),

dict(q="Which antimetabolite inhibits dihydrofolate reductase?",
     ans="Methotrexate", src=("ON", 33),
     why="Methotrexate inhibits dihydrofolate reductase, reducing tetrahydrofolate stores and so thymidylate and purine synthesis.",
     wrong=[("Fluorouracil", "Fluorouracil inhibits thymidylate synthase, downstream of dihydrofolate reductase."),
            ("Cytarabine", "Cytarabine inhibits DNA polymerase and is a chain terminator."),
            ("Thioguanine", "Thioguanine is a purine analog that prevents purine synthesis directly.")]),

dict(q="Which antimetabolite causes renal toxicity by precipitating in the renal tubules?",
     ans="Methotrexate", src=("ON", 34),
     why="Methotrexate's renal toxicity is due to precipitation in the renal tubules, which sodium bicarbonate prevents by alkalinizing the urine.",
     wrong=[("Cytarabine", "Cytarabine is tied to renal dysfunction only as a risk for its cerebellar syndrome; it does not precipitate in the tubules."),
            ("Gemcitabine", "Gemcitabine's added toxicity is flu-like symptoms, not tubular precipitation."),
            ("Mercaptopurine", "Mercaptopurine's listed organ toxicity is hepatotoxicity.")]),

dict(q="Which antimetabolite is also used in rheumatologic conditions?",
     ans="Methotrexate", src=("ON", 33),
     why="Methotrexate is used in some cancers and also in rheumatologic conditions.",
     wrong=[("Mercaptopurine", "Mercaptopurine is a purine analog; a rheumatologic use is not listed for it."),
            ("Cytarabine", "Cytarabine is a cytidine analog; a rheumatologic use is not listed for it."),
            ("Capecitabine", "Capecitabine is converted to fluorouracil; a rheumatologic use is not listed for it.")]),

# ---- antidotes and supportive drugs ----
dict(q="Which antidote is a reduced folate that bypasses the dihydrofolate reductase block of methotrexate?",
     ans="Leucovorin", src=("ON", 34),
     why="Leucovorin (folinic acid) is a reduced folate that bypasses the block (leucovorin rescue); its dose and duration are set by methotrexate levels.",
     wrong=[("Glucarpidase", "Glucarpidase directly metabolizes methotrexate; it is not a folate."),
            ("Mesna", "Mesna binds and inactivates acrolein from cyclophosphamide and ifosfamide."),
            ("Dexrazoxane", "Dexrazoxane chelates iron to prevent anthracycline free radicals.")]),

dict(q="Which antidote directly metabolizes methotrexate and is reserved for renal failure or very high levels?",
     ans="Glucarpidase", src=("ON", 34),
     why="Glucarpidase directly metabolizes methotrexate; it is expensive and used for renal failure or very high levels.",
     wrong=[("Leucovorin", "Leucovorin supplies a reduced folate past the dihydrofolate reductase block; it does not break methotrexate down."),
            ("Sodium bicarbonate", "Sodium bicarbonate alkalinizes the urine to prevent precipitation; it does not metabolize methotrexate."),
            ("Mesna", "Mesna inactivates acrolein, unrelated to methotrexate.")]),

dict(q="Which antidote alkalinizes the urine to prevent methotrexate precipitation and enhance its elimination?",
     ans="Sodium bicarbonate", src=("ON", 34),
     why="Sodium bicarbonate alkalinizes the urine, preventing methotrexate from precipitating in the renal tubules and enhancing elimination.",
     wrong=[("Leucovorin", "Leucovorin is a reduced folate that rescues healthy cells; it does not change urine pH."),
            ("Glucarpidase", "Glucarpidase directly metabolizes methotrexate; it does not alkalinize the urine."),
            ("Mesna", "Mesna is not among the listed methotrexate antidotes; the antidote that alkalinizes the urine is sodium bicarbonate.")]),

dict(q="Which antidote binds and inactivates acrolein to prevent hemorrhagic cystitis?",
     ans="Mesna", src=("ON", 45),
     why="Mesna binds to and inactivates acrolein, the toxic metabolite of cyclophosphamide and ifosfamide, and is given with vigorous hydration.",
     wrong=[("Dexrazoxane", "Dexrazoxane chelates iron to protect the heart from anthracyclines."),
            ("Leucovorin", "Leucovorin is the reduced folate that rescues cells from methotrexate."),
            ("Glucarpidase", "Glucarpidase directly metabolizes methotrexate.")]),

dict(q="Which drug chelates iron to prevent free radical generation and protect the heart during doxorubicin therapy?",
     ans="Dexrazoxane", src=("ON", 42),
     why="Dexrazoxane is the listed anthracycline antidote: it chelates iron to prevent free radical generation and is cardioprotective.",
     wrong=[("Mesna", "Mesna inactivates acrolein to protect the bladder from cyclophosphamide and ifosfamide."),
            ("Leucovorin", "Leucovorin rescues healthy cells from methotrexate's folate block."),
            ("Hyaluronidase", "Hyaluronidase breaks down subdermal tissue to aid absorption after extravasation.")]),

dict(q="Which drug breaks down subdermal tissue to aid absorption after chemotherapy extravasation?",
     ans="Hyaluronidase", src=("ON", 84),
     why="Hyaluronidase can break down subdermal tissue to aid absorption of an extravasated drug, alongside cold or hot compresses.",
     wrong=[("Dexrazoxane", "Dexrazoxane chelates iron to protect the heart from anthracyclines."),
            ("Mesna", "Mesna inactivates acrolein in the bladder."),
            ("Chlorhexidine", "Chlorhexidine is an oral rinse used for mucositis care.")]),

dict(q="Which oral rinse is listed with salt rinses and good oral hygiene for chemotherapy mucositis?",
     ans="Chlorhexidine", src=("ON", 82),
     why="Mucositis care is good oral hygiene, salt rinses and chlorhexidine (Peridex).",
     wrong=[("Hyaluronidase", "Hyaluronidase is used after extravasation, not as an oral rinse."),
            ("Leucovorin", "Leucovorin is the methotrexate rescue folate."),
            ("Mesna", "Mesna protects the bladder from acrolein.")]),

# ---- microtubule drugs (slides 35-37) ----
dict(q="Which taxane is listed with fluid retention?",
     ans="Docetaxel", src=("ON", 36),
     why="Docetaxel causes fluid retention; paclitaxel causes neurotoxicity and hypersensitivity. Both need corticosteroid pretreatment.",
     wrong=[("Paclitaxel", "Paclitaxel's listed toxicities are peripheral neuropathy and hypersensitivity, not fluid retention."),
            ("Vincristine", "Vincristine is a vinca alkaloid limited by neurotoxicity with paralytic ileus."),
            ("Vinblastine", "Vinblastine is a vinca alkaloid, not a taxane.")]),

dict(q="Which taxane is listed with peripheral neuropathy and hypersensitivity?",
     ans="Paclitaxel", src=("ON", 36),
     why="Paclitaxel causes neurotoxicity (peripheral neuropathies) and hypersensitivity; docetaxel causes fluid retention.",
     wrong=[("Docetaxel", "Docetaxel's distinguishing toxicity is fluid retention."),
            ("Vinblastine", "Vinblastine is a vinca alkaloid limited by myelosuppression."),
            ("Etoposide", "Etoposide is an epipodophyllotoxin that inhibits topoisomerase II.")]),

dict(q="Which vinca alkaloid has neurotoxicity, including paralytic ileus and constipation, as its dose-limiting toxicity?",
     ans="Vincristine", src=("ON", 37),
     why="Vincristine is limited by neurotoxicity with paralytic ileus and constipation; vinblastine and vinorelbine are limited by myelosuppression.",
     wrong=[("Vinblastine", "Vinblastine's dose-limiting toxicity is myelosuppression."),
            ("Vinorelbine", "Vinorelbine's dose-limiting toxicity is myelosuppression."),
            ("Docetaxel", "Docetaxel is a taxane known for fluid retention.")]),

dict(q="Which drug promotes microtubule formation and prevents breakdown, leaving stable nonfunctional microtubules?",
     ans="Paclitaxel", src=("ON", 36),
     why="The taxanes (paclitaxel, docetaxel) promote microtubule formation and prevent breakdown.",
     wrong=[("Vincristine", "Vincristine binds tubulin and disrupts microtubule formation, the opposite action."),
            ("Vinorelbine", "Vinorelbine is a vinca alkaloid that blocks microtubule formation."),
            ("Etoposide", "Etoposide is grouped with the topoisomerase II inhibitors; it does not promote microtubule formation the way the taxanes do.")]),

dict(q="Which drug binds tubulin and disrupts microtubule formation so cells cannot complete mitosis?",
     ans="Vinblastine", src=("ON", 37),
     why="The vinca alkaloids (vincristine, vinblastine, vinorelbine) bind tubulin and disrupt microtubule formation.",
     wrong=[("Paclitaxel", "Paclitaxel, a taxane, promotes microtubule formation and prevents breakdown."),
            ("Docetaxel", "Docetaxel, a taxane, stabilizes microtubules rather than blocking their formation."),
            ("Irinotecan", "Irinotecan is a camptothecin that inhibits topoisomerase I.")]),

dict(q="Which drug is fatal if given intrathecally?",
     ans="Vincristine", src=("ON", 37),
     why="The vinca alkaloids are fatal if given intrathecally.",
     wrong=[("Methotrexate", "Methotrexate can be given intrathecally; it is not the drug that is fatal by that route."),
            ("Cytarabine", "Cytarabine can be given intrathecally; it is not fatal by that route."),
            ("Paclitaxel", "Paclitaxel is a taxane; the intrathecal fatality warning belongs to the vinca alkaloids.")]),

# ---- topoisomerase inhibitors (slides 39-43) ----
dict(q="Which epipodophyllotoxin causes DNA strand breakage by inhibiting topoisomerase II?",
     ans="Etoposide", src=("ON", 40),
     why="Etoposide (and teniposide) cause DNA strand breakage by inhibiting topoisomerase II.",
     wrong=[("Topotecan", "Topotecan is a camptothecin that inhibits topoisomerase I."),
            ("Irinotecan", "Irinotecan is a camptothecin that inhibits topoisomerase I."),
            ("Paclitaxel", "Paclitaxel is a taxane that stabilizes microtubules.")]),

dict(q="Which topoisomerase I inhibitor causes far more diarrhea than its partner and decreases cholinesterase activity?",
     ans="Irinotecan", src=("ON", 43),
     why="Diarrhea is irinotecan much greater than topotecan, and irinotecan decreases cholinesterase activity.",
     wrong=[("Topotecan", "Topotecan is the camptothecin with much less diarrhea."),
            ("Etoposide", "Etoposide inhibits topoisomerase II, not I."),
            ("Doxorubicin", "Doxorubicin is an anthracycline that inhibits topoisomerase II and causes cardiomyopathy.")]),

dict(q="Which drug carries a lifetime maximum dose because of cardiomyopathy and heart failure?",
     ans="Doxorubicin", src=("ON", 42),
     why="Anthracyclines such as doxorubicin cause cardiomyopathy and heart failure, so there is a lifetime maximum dose and a baseline echocardiogram.",
     wrong=[("Etoposide", "Etoposide is a topoisomerase II inhibitor without the anthracycline cardiotoxicity."),
            ("Topotecan", "Topotecan is a camptothecin; cardiomyopathy is not listed for it."),
            ("Paclitaxel", "Paclitaxel is a taxane known for neuropathy and hypersensitivity.")]),

dict(q="Which drug can turn the urine and sweat red?",
     ans="Daunorubicin", src=("ON", 42),
     why="The anthracyclines (doxorubicin, daunorubicin, mitoxantrone) can cause red discoloration of urine, sweat and other fluids.",
     wrong=[("Etoposide", "Etoposide is an epipodophyllotoxin; red discoloration is not listed for it."),
            ("Irinotecan", "Irinotecan is known for diarrhea, not red discoloration."),
            ("Vinblastine", "Vinblastine is a vinca alkaloid; red discoloration is an anthracycline effect.")]),

dict(q="Which drug is grouped with doxorubicin and daunorubicin as an anthracycline?",
     ans="Mitoxantrone", src=("ON", 41),
     why="The anthracyclines are doxorubicin, daunorubicin and mitoxantrone: topoisomerase II inhibition, DNA intercalation and free radicals.",
     wrong=[("Teniposide", "Teniposide is an epipodophyllotoxin with etoposide."),
            ("Topotecan", "Topotecan is a camptothecin (topoisomerase I)."),
            ("Irinotecan", "Irinotecan is a camptothecin (topoisomerase I).")]),

# ---- alkylating agents (slides 44-49) ----
dict(q="Which nitrogen mustard causes more encephalopathy than its partner?",
     ans="Ifosfamide", src=("ON", 45),
     why="Cyclophosphamide and ifosfamide both form acrolein, but central nervous system toxicity (encephalopathy) is greater with ifosfamide.",
     wrong=[("Cyclophosphamide", "Cyclophosphamide is the nitrogen mustard with less encephalopathy than ifosfamide."),
            ("Busulfan", "Busulfan acts like the nitrogen mustards but is listed with seizures and pulmonary fibrosis."),
            ("Carmustine", "Carmustine is a nitrosourea, not a nitrogen mustard.")]),

dict(q="Which drug forms the toxic metabolite acrolein, causing hemorrhagic cystitis?",
     ans="Cyclophosphamide", src=("ON", 45),
     why="Cyclophosphamide (and ifosfamide) form acrolein, which causes hemorrhagic cystitis; mesna binds and inactivates it.",
     wrong=[("Busulfan", "Busulfan's listed toxicities are pulmonary fibrosis, seizures and hepatotoxicity."),
            ("Cisplatin", "Cisplatin is a platinum analog known for nephrotoxicity and ototoxicity."),
            ("Lomustine", "Lomustine is a nitrosourea known for delayed myelosuppression.")]),

dict(q="Which nitrosourea is available as a wafer placed after a brain tumor is removed?",
     ans="Carmustine", src=("ON", 46),
     why="Carmustine (Gliadel) is a lipophilic nitrosourea used for brain cancers and comes as a wafer implant.",
     wrong=[("Busulfan", "Busulfan is an alkylator listed with pulmonary fibrosis and seizures, not a wafer."),
            ("Dacarbazine", "Dacarbazine is metabolized to a compound that methylates guanine."),
            ("Cisplatin", "Cisplatin is a platinum analog that distorts DNA.")]),

dict(q="Which alkylating agent can delay its myelosuppression nadir by 4 to 6 weeks?",
     ans="Lomustine", src=("ON", 46),
     why="The nitrosoureas (carmustine, lomustine) cause possibly fatal myelosuppression whose nadir may be delayed 4 to 6 weeks.",
     wrong=[("Cisplatin", "Cisplatin's distinguishing toxicities are nephrotoxicity, ototoxicity and neuropathy."),
            ("Busulfan", "Busulfan is listed with pulmonary fibrosis, seizures and hepatotoxicity."),
            ("Temozolomide", "Temozolomide is metabolized to a compound that methylates guanine; no delayed nadir is listed.")]),

dict(q="Which alkylating agent is listed with ototoxicity?",
     ans="Cisplatin", src=("ON", 47),
     why="The platinum analogs (cisplatin, carboplatin, oxaliplatin) cause nephrotoxicity, ototoxicity, peripheral neuropathy and hypersensitivity.",
     wrong=[("Busulfan", "Busulfan's listed toxicities are pulmonary fibrosis, seizures and hepatotoxicity."),
            ("Cyclophosphamide", "Cyclophosphamide is known for acrolein and hemorrhagic cystitis."),
            ("Dacarbazine", "Dacarbazine's listed toxicities are vomiting, alopecia and myelosuppression.")]),

dict(q="Which drug is metabolized to a compound that methylates guanine?",
     ans="Temozolomide", src=("ON", 48),
     why="Dacarbazine and temozolomide are metabolized to a compound that methylates guanine, inhibiting DNA, RNA and protein synthesis.",
     wrong=[("Busulfan", "Busulfan acts similar to the nitrogen mustards."),
            ("Ifosfamide", "Ifosfamide is a nitrogen mustard that forms acrolein."),
            ("Carboplatin", "Carboplatin is a platinum analog that binds and distorts DNA.")]),

dict(q="Which alkylating agent is listed with seizures among its toxicities?",
     ans="Busulfan", src=("ON", 49),
     why="Busulfan acts like the nitrogen mustards and is listed with myelosuppression, gastrointestinal effects, pulmonary fibrosis, seizures and hepatotoxicity.",
     wrong=[("Cisplatin", "Cisplatin's listed toxicities are nephrotoxicity, ototoxicity, neuropathy and hypersensitivity."),
            ("Lomustine", "Lomustine is a nitrosourea with delayed myelosuppression."),
            ("Dacarbazine", "Dacarbazine is listed with vomiting, alopecia and myelosuppression.")]),

# ---- hormonal therapy (slides 51-61) ----
dict(q="Which selective estrogen receptor modulator is an antagonist in breast tissue but an agonist in the endometrium?",
     ans="Tamoxifen", src=("ON", 54),
     why="Tamoxifen is an estrogen partial agonist: antagonist on breast tissue, agonist in endometrium, bone and liver.",
     wrong=[("Raloxifene", "Raloxifene is an antagonist in both breast and uterine tissue."),
            ("Fulvestrant", "Fulvestrant is a pure anti-estrogen that down-regulates the receptor."),
            ("Anastrozole", "Anastrozole is an aromatase inhibitor that lowers estrogen, not a receptor modulator.")]),

dict(q="Which hormonal drug is linked to endometrial cancer?",
     ans="Tamoxifen", src=("ON", 55),
     why="Tamoxifen's agonist action in the endometrium links it to endometrial cancer; it also causes hot flashes and venous thromboembolism.",
     wrong=[("Raloxifene", "Raloxifene is an antagonist in uterine tissue."),
            ("Letrozole", "Letrozole is an aromatase inhibitor listed with nausea, hot flashes, hair thinning and muscle pain."),
            ("Exemestane", "Exemestane is an irreversible aromatase inhibitor listed with visual disturbances and bone fractures.")]),

dict(q="Which selective estrogen receptor modulator is used mainly in osteoporosis?",
     ans="Raloxifene", src=("ON", 56),
     why="Raloxifene has estrogen effects in bone and the cardiovascular system, is an antagonist in breast and uterine tissue, and is used mainly in osteoporosis.",
     wrong=[("Tamoxifen", "Tamoxifen is used for estrogen-dependent breast tumors and their prevention."),
            ("Fulvestrant", "Fulvestrant is a pure anti-estrogen for hormone-sensitive metastatic breast cancer."),
            ("Anastrozole", "Anastrozole is an aromatase inhibitor.")]),

dict(q="Which drug is a selective estrogen receptor down-regulator, a pure anti-estrogen?",
     ans="Fulvestrant", src=("ON", 57),
     why="Fulvestrant is a selective estrogen receptor down-regulator, a pure anti-estrogen, for hormone-sensitive metastatic breast cancer.",
     wrong=[("Tamoxifen", "Tamoxifen is a partial agonist, not a pure anti-estrogen."),
            ("Raloxifene", "Raloxifene is a selective estrogen receptor modulator with estrogen effects in bone."),
            ("Exemestane", "Exemestane is a different drug class: an irreversible aromatase inhibitor that lowers estrogen production rather than down-regulating the receptor.")]),

dict(q="Which aromatase inhibitor acts irreversibly?",
     ans="Exemestane", src=("ON", 59),
     why="Exemestane is an irreversible aromatase inhibitor, lowering estrogen about 90 percent, for women no longer sensitive to tamoxifen.",
     wrong=[("Anastrozole", "Anastrozole is a competitive (reversible) aromatase inhibitor."),
            ("Letrozole", "Letrozole is a competitive aromatase inhibitor."),
            ("Fulvestrant", "Fulvestrant down-regulates the estrogen receptor; it is not an aromatase inhibitor.")]),

dict(q="Which drug is a competitive aromatase inhibitor for postmenopausal estrogen-sensitive breast cancer?",
     ans="Anastrozole", src=("ON", 58),
     why="Anastrozole and letrozole are competitive aromatase inhibitors that lower estrogen, given orally in postmenopausal estrogen-sensitive breast cancer.",
     wrong=[("Exemestane", "Exemestane is the irreversible aromatase inhibitor."),
            ("Tamoxifen", "Tamoxifen is a selective estrogen receptor modulator, not an aromatase inhibitor."),
            ("Fulvestrant", "Fulvestrant is a receptor down-regulator.")]),

dict(q="Which drug binds the androgen receptor to block testosterone stimulation of prostate cancer cells?",
     ans="Bicalutamide", src=("ON", 60),
     why="Flutamide, nilutamide and bicalutamide are synthetic anti-androgens that bind the androgen receptor; they are usually given with leuprolide or goserelin.",
     wrong=[("Goserelin", "Goserelin is a gonadotropin-releasing hormone analog that lowers testosterone through the pituitary, not a receptor blocker."),
            ("Anastrozole", "Anastrozole is an aromatase inhibitor that lowers estrogen."),
            ("Tamoxifen", "Tamoxifen acts at the estrogen receptor.")]),

dict(q="Which gonadotropin-releasing hormone analog desensitizes the pituitary when given continuously, lowering testosterone?",
     ans="Leuprolide", src=("ON", 61),
     why="Leuprolide and goserelin occupy the pituitary receptor continuously, desensitizing it and lowering follicle-stimulating and luteinizing hormone, so testosterone falls.",
     wrong=[("Flutamide", "Flutamide blocks the androgen receptor directly."),
            ("Fulvestrant", "Fulvestrant is a pure anti-estrogen."),
            ("Exemestane", "Exemestane irreversibly inhibits aromatase.")]),

dict(q="Which corticosteroid is used for lymphotoxic effects and also treats chemotherapy-induced nausea and vomiting?",
     ans="Dexamethasone", src=("ON", 51),
     why="Corticosteroids such as prednisone and dexamethasone are used for lymphotoxic effects and can treat chemotherapy-induced nausea and vomiting.",
     wrong=[("Fulvestrant", "Fulvestrant is a pure anti-estrogen."),
            ("Leuprolide", "Leuprolide is a gonadotropin-releasing hormone analog."),
            ("Anastrozole", "Anastrozole is an aromatase inhibitor.")]),

# ---- targeted and biologic agents (slides 62-78) ----
dict(q="Which drug is an oral myeloid tyrosine kinase inhibitor listed with nausea, vomiting and edema?",
     ans="Imatinib", src=("ON", 66),
     why="Imatinib is an oral myeloid tyrosine kinase inhibitor that lowers the kinases driving cell proliferation; its toxicities are nausea, vomiting and edema.",
     wrong=[("Gefitinib", "Gefitinib inhibits the epidermal growth factor receptor tyrosine kinase and causes diarrhea, rash and dry skin."),
            ("Rituximab", "Rituximab is a monoclonal antibody against CD20."),
            ("Bevacizumab", "Bevacizumab is an antibody against vascular endothelial growth factor.")]),

dict(q="Which epidermal growth factor receptor tyrosine kinase inhibitor causes diarrhea, rash and dry skin?",
     ans="Gefitinib", src=("ON", 66),
     why="Gefitinib inhibits the epidermal growth factor receptor tyrosine kinase; its toxicities are diarrhea, rash, nausea, vomiting and dry skin.",
     wrong=[("Imatinib", "Imatinib is the myeloid tyrosine kinase inhibitor, with nausea, vomiting and edema."),
            ("Alemtuzumab", "Alemtuzumab is an antibody against CD52."),
            ("Bevacizumab", "Bevacizumab is an antibody against vascular endothelial growth factor.")]),

dict(q="Which chimeric antibody targets the CD20 antigen on B lymphocytes?",
     ans="Rituximab", src=("ON", 68),
     why="Rituximab is a chimeric human-murine antibody to CD20 on B lymphocytes, causing complement-mediated lysis, apoptosis and antibody-mediated cytotoxicity.",
     wrong=[("Alemtuzumab", "Alemtuzumab binds CD52 on T and B cells."),
            ("Bevacizumab", "Bevacizumab binds vascular endothelial growth factor."),
            ("Imatinib", "Imatinib is a small-molecule tyrosine kinase inhibitor, not an antibody.")]),

dict(q="Which antibody binds the CD52 antigen on T and B cells, raising the risk of opportunistic infections?",
     ans="Alemtuzumab", src=("ON", 70),
     why="Alemtuzumab binds CD52 on T and B cells and induces cytotoxicity; it causes infusion reactions, decreased T cells and opportunistic infections.",
     wrong=[("Rituximab", "Rituximab binds CD20 on B lymphocytes."),
            ("Bevacizumab", "Bevacizumab binds vascular endothelial growth factor."),
            ("Gefitinib", "Gefitinib is a small-molecule tyrosine kinase inhibitor.")]),

dict(q="Which antibody blocks angiogenesis and causes severe hypertension and proteinuria?",
     ans="Bevacizumab", src=("ON", 71),
     why="Bevacizumab is an antibody to vascular endothelial growth factor, blocking angiogenesis; its toxicities are severe hypertension, proteinuria and heart failure.",
     wrong=[("Rituximab", "Rituximab targets CD20 and causes an infusion-related flu-like syndrome."),
            ("Alemtuzumab", "Alemtuzumab targets CD52 and causes opportunistic infections."),
            ("Imatinib", "Imatinib is a myeloid tyrosine kinase inhibitor with nausea, vomiting and edema.")]),

dict(q="Which antibody is listed with an infusion-related flu-like syndrome, urticaria and bronchospasm?",
     ans="Rituximab", src=("ON", 69),
     why="Rituximab's toxicities are an infusion-related flu-like syndrome, nausea, vomiting, urticaria, bronchospasm and mild myelosuppression.",
     wrong=[("Bevacizumab", "Bevacizumab is listed with severe hypertension, proteinuria and heart failure."),
            ("Imatinib", "Imatinib is listed with nausea, vomiting and edema."),
            ("Gefitinib", "Gefitinib is listed with diarrhea, rash and dry skin.")]),

dict(q="Which immunotherapy causes capillary leak syndrome with hypotension that often needs pressors?",
     ans="Aldesleukin", src=("ON", 77),
     why="Aldesleukin (interleukin-2) causes capillary leak syndrome with hypotension needing pressor therapy, arrhythmias, pulmonary edema and central nervous system edema.",
     wrong=[("Interferon alfa", "Interferon alfa causes flu-like symptoms and neuropsychiatric effects such as depression."),
            ("Rituximab", "Rituximab causes an infusion-related flu-like syndrome."),
            ("Bevacizumab", "Bevacizumab causes severe hypertension, not capillary leak hypotension.")]),

dict(q="Which immunotherapy causes depression, confusion and aggressive behavior, and is contraindicated in pregnancy?",
     ans="Interferon alfa", src=("ON", 75),
     why="Interferon alfa causes flu-like symptoms that diminish with time, plus dizziness, confusion, depression and aggressive behavior; it is contraindicated in pregnancy.",
     wrong=[("Rituximab", "Rituximab's toxicities are infusion-related: flu-like syndrome, urticaria and bronchospasm."),
            ("Bevacizumab", "Bevacizumab's toxicities are severe hypertension, proteinuria and heart failure."),
            ("Imatinib", "Imatinib's toxicities are nausea, vomiting and edema.")]),
]

# Out of scope (Dr. Wood, 49:11: which microtubule drugs build versus break microtubules is not tested), so held.
HELD_OUT_OF_SCOPE = ["Which drug promotes microtubule formation and prevents breakdown, leaving stable nonfunctional microtubules?",
                     "Which drug binds tubulin and disrupts microtubule formation so cells cannot complete mitosis?"]
_n = len(ITEMS)
ITEMS = [x for x in ITEMS if x["q"] not in HELD_OUT_OF_SCOPE]
assert len(ITEMS) == _n - 2
