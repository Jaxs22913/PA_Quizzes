#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Build 'Pharmacology I Exam 3: Most Likely 40 (Version 3: Drug Names)': eight per lecture, every answer choice a
specific drug name (Jaxon's Exam 2 request: "you can repeat concepts from the first 2 to drill home but on this I want
drug names not classes, cause I need to know the drugs in the classes").

SAME EVIDENCE AND GATE AS VERSION 1 (tools/build_pharm_e3_most_likely_40.py). The facts are the same most-likely facts
(repeating V1/V2 concepts is allowed here), asked with four drug names. Sources, reused VERBATIM: the rapid-drill ITEMS
(tools/pharm_drill_hf.py, _aa, _pulm, _heme, _onc, rendered exactly as tools/render_pharm_e3_drills.py does) and shipped
pool/vignette questions whose four options are already drug names. No question text is copied from Version 1 or 2
(a ranked item whose stem is already in V1/V2 is skipped and the next one is taken). No new questions are written.

DRUG-NAME CHECK (is_drug_options): every option is at most six words and names no class ('class', 'inhibitor',
'blocker', 'agonist', 'diuretic', 'regimen', 'therapy' ...), no laboratory value and no plain-English answer; the
selection is printed so a person reads every option set.

    python3 tools/build_pharm_e3_most_likely_40_v3.py   # needs V1 and V2 sets; writes ..._v3_sets.json + _v3_report.json
    python3 tools/render_pharm_e3_most_likely_40_v3.py
"""
import json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import build_pharm_e3_most_likely_40 as V1   # noqa: E402
import blind_review as BR                     # noqa: E402

P = V1.P
OUT = os.path.join(HERE, "pharm_e3_most_likely_40_v3_sets.json")
REPORT = os.path.join(HERE, "pharm_e3_most_likely_40_v3_report.json")
SEED = 20261205
NOT_DRUG = re.compile(r"(?i)\b(class(es)?|inhibitors?|blockers?|agonists?|antagonists?|diuretics?|analogs?|agents?|"
                      r"drugs?|regimen|therapy|serum|level|syndrome|none|no|both|it|they|the|a|an|of|to|and|with|plus|"
                      r"or|from|because|potassium|sodium chloride|hypo\w+|hyper\w+)\b")


def is_drug_options(q):
    for o in q["opts"]:
        t = V1.plain(o[0])
        if len(t.split()) > 6 or NOT_DRUG.search(t):
            return "an option is not a drug name: %r" % t
    return None


D = dict(drill=True)
RANK3 = {
    "L9": [
        P("A 63-year-old man with stable heart failure with reduced ejection fraction needs a beta blocker", "hf-bb-mortality", "wood #30", "Carvedilol.", "drug choice vignette"),
        P("A patient with class III heart failure takes a loop diuretic", "hf-bb-mortality", "wood #30", "Carvedilol add-on.", "add-on"),
        P("Which of these beta blockers is one of the three that reduce mortality", "hf-bb-mortality", "wood #30", "Carvedilol.", "drill", **D),
        P("A patient with heart failure reports seeing yellow-green halos", "dig-xanthopsia", "wood #35", "Digoxin.", "adverse effect"),
        P("Which heart failure drug causes xanthopsia", "dig-xanthopsia", "wood #35", "Digoxin.", "drill", **D),
        P("Which drug must not be taken together with sacubitril-valsartan?", "arni-acei", "wood #44", "Lisinopril.", "interaction"),
        P("Which drug must not be given with an angiotensin-converting enzyme inhibitor and needs a 36-hour", "arni-acei", "wood #44",
          "Sacubitril-valsartan.", "drill", **D),
        P("A 68-year-old woman with digoxin toxicity has life-threatening ventricular arrhythmias", "dig-fab", "wood #38", "Digoxin immune Fab.", "drug choice vignette"),
        P("Which drug rapidly reverses life-threatening digoxin toxicity?", "dig-fab", "wood #38", "Digoxin immune Fab.", "drug choice"),
        P("Which agent, made by immunizing sheep, rapidly reverses digoxin toxicity?", "dig-fab", "wood #38", "Digoxin immune Fab.", "drill", **D),
        P("A 64-year-old man is admitted with acute decompensated heart failure and marked hypertension", "inotrope-bp", "wood #41", "Milrinone.", "drug choice vignette"),
        P("A patient in acute decompensated failure has high blood pressure and poor output", "inotrope-bp", "wood #41", "Milrinone.", "drug choice"),
        P("A 72-year-old man admitted with decompensated heart failure is on a furosemide infusion", "metolazone-low-crcl", "wood #16, #17", "Metolazone.", "drug choice vignette"),
        P("Which diuretic keeps its effect at a low creatinine clearance?", "metolazone-low-crcl", "wood #16, #17", "Metolazone.", "drug choice"),
        P("Which thiazide-type drug is classically singled out as effective at a low creatinine clearance?", "metolazone-low-crcl",
          "wood #16, #17", "Metolazone.", "drill", **D),
        P("A 62-year-old man with heart failure has reduced ejection fraction, normal sinus rhythm", "ivabradine-who", "wood #42", "Ivabradine.", "drug choice vignette"),
        P("Which drug is added in sinus rhythm with a heart rate above 70", "ivabradine-who", "wood #42", "Ivabradine.", "drill", **D),
        P("Which aldosterone antagonist is the alternative when spironolactone causes gynecomastia?", "spiro-switch", "wood #20 (his switch shape)",
          "Eplerenone.", "drill", **D),
        P("A 60-year-old man has type 2 diabetes and stable heart failure with reduced ejection fraction", "sglt2-addon", "wood #45", "Dapagliflozin.", "add-on vignette"),
        P("Which drug's clearance is decreased by loop diuretics, raising its toxicity?", "loop-lithium", "wood #10 (lithium not cleared)", "Lithium.", "drill", **D),
        P("Which drug has its ototoxicity potentiated by loop diuretics?", "loop-ototox", "wood #10", "Gentamicin.", "drill", **D),
        P("A 61-year-old woman with metastatic breast cancer has symptomatic hypercalcemia", "loop-hypercalcemia", "wood #7", "Furosemide.", "indication vignette"),
        P("A 58-year-old woman who has taken a potassium-sparing diuretic combined with hydrochlorothiazide", "triamterene-anemia",
          "L9.json side effects", "Triamterene.", "adverse effect vignette"),
        P("Which potassium-sparing diuretic is associated with megaloblastic anemia?", "triamterene-anemia", "L9.json", "Triamterene.", "adverse effect"),
        P("A 61-year-old woman with acute decompensated heart failure needs short-term intravenous support", "dobutamine", "wood #41", "Dobutamine.", "class vignette"),
        P("A 34-year-old man who lives near sea level plans a rapid ascent", "cai-uses", "wood #21", "Acetazolamide.", "indication vignette"),
    ],
    "L10": [
        P("Which antiarrhythmic causes cinchonism", "quinidine-cinchonism", "wood #52", "Quinidine.", "drill", **D),
        P("Which antiarrhythmic causes a lupus-like syndrome, more often in slow acetylators?", "procainamide-lupus", "wood #54", "Procainamide.", "drill", **D),
        P("Which beta blocker is beta-1 selective, with less bronchospasm than propranolol?", "bb-asthma", "wood #59, #60", "Metoprolol.", "drill", **D),
        P("Which antiarrhythmic can cause potentially fatal pneumonitis and pulmonary fibrosis?", "amio-lung", "wood #66", "Amiodarone.", "drill", **D),
        P("Which drug is the listed treatment for torsades de pointes?", "torsades-mg", "wood #72", "Magnesium sulfate.", "drill", **D),
        P("Which antiarrhythmic may stop the heart for 2 to 3 seconds?", "adenosine", "wood #70", "Adenosine.", "drill", **D),
        P("Which antiarrhythmic works best on sodium channels in ischemic tissue", "lidocaine-ischemic", "wood #55", "Lidocaine.", "drill", **D),
        P("Which antiarrhythmic causes marked QT prolongation, with torsades de pointes", "dofetilide-qt", "wood #67", "Dofetilide.", "drill", **D),
        P("A 64-year-old man had a myocardial infarction two years ago and now has frequent premature ventricular", "ic-mortality", "wood #57", "Flecainide.", "contraindication vignette"),
        P("Which antiarrhythmic increases mortality in myocardial infarction?", "ic-mortality", "wood #57", "Flecainide.", "drill", **D),
        P("Which beta blocker also inhibits potassium channels?", "sotalol", "wood #68", "Sotalol.", "drill", **D),
        P("Which beta blocker is given intravenously and is short acting?", "esmolol", "wood #61", "Esmolol.", "drill", **D),
        P("Which antiarrhythmic should be avoided with calcium channel blockers and beta blockers?", "digoxin-avoid", "wood #71", "Digoxin.", "drill", **D),
        P("A 68-year-old man with atrial flutter takes quinidine, metoprolol, warfarin and digoxin", "quinidine-qt", "wood #53 (QT prolongation, torsades)",
          "Quinidine.", "adverse effect vignette"),
        P("A 71-year-old woman with atrial fibrillation also has heart failure with severely depressed pump function", "ccb-hf", "wood #69, L10.json contra",
          "Diltiazem.", "contraindication vignette"),
        P("A 70-year-old man with glaucoma needs a class IA drug for ventricular tachycardia", "disopyramide-glaucoma", "L10.json contra",
          "Disopyramide.", "contraindication vignette"),
    ],
    "L11": [
        P("A 59-year-old man receiving mechanical ventilation develops pneumonia on hospital day 8", "vap-regimen", "wood #78 (DEFINITE)",
          "The gram-positive drug the broad regimen needs.", "regimen vignette"),
        P("Which drug supplies the gram-positive coverage in a broad regimen of meropenem plus amikacin?", "vap-regimen", "wood #78 (DEFINITE)",
          "Vancomycin.", "drill", **D),
        P("Which tuberculosis drug induces cytochrome P450 enzymes", "rifampin-inducer", "wood #85", "Rifampin.", "drill", **D),
        P("Which tuberculosis drug decreases red-green color discrimination?", "ethambutol-eyes", "wood #86", "Ethambutol.", "drill", **D),
        P("Which smoking cessation drug is avoided in seizure disorders", "bupropion-seizure", "wood #102", "Bupropion.", "drill", **D),
        P("Which smoking cessation drug is listed with a black box warning", "varenicline-bbw", "wood #104", "Varenicline.", "drill", **D),
        P("Which tuberculosis drug causes peripheral neuritis from pyridoxine deficiency", "inh-b6", "wood #84", "Isoniazid.", "drill", **D),
        P("A 67-year-old woman with worsening kidney function has late-onset hospital-acquired pneumonia", "linezolid-renal", "wood #80",
          "Linezolid.", "drug choice vignette"),
        P("Which antibiotic gives great methicillin-resistant Staphylococcus aureus coverage with no dose adjustment", "linezolid-renal",
          "wood #80", "Linezolid.", "drill", **D),
        P("Which antipseudomonal cephalosporin is a fourth-generation cephalosporin?", "cefepime-not-ceftazidime", "wood #79", "Cefepime.", "drill", **D),
        P("Which anaphylaxis drug blocks inflammatory mediators at the cellular level but takes several hours", "steroid-slow", "wood #90",
          "Methylprednisolone.", "drill", **D),
        P("A 42-year-old woman with asthma develops wheezing every time she takes aspirin", "montelukast-aspirin", "L11.json indications",
          "Montelukast.", "indication vignette"),
        P("A 27-year-old woman who is 12 weeks pregnant is diagnosed with active pulmonary tuberculosis", "pza-pregnancy",
          "wood #87 ('this one is going to be avoided' in pregnancy)", "Pyrazinamide.", "contraindication vignette"),
        P("Which tuberculosis drug is to be avoided in pregnancy?", "pza-pregnancy", "wood #87", "Pyrazinamide.", "drill", **D),
        P("A 48-year-old man with a seizure disorder develops late-onset hospital-acquired pneumonia", "carbapenem-seizure",
          "L11.json contra", "Meropenem.", "drug choice vignette"),
        P("A 38-year-old man with severe allergic asthma receives his first subcutaneous omalizumab", "omalizumab-anaphylaxis",
          "wood #97 (biologics: interleukin versus IgE)", "Anaphylaxis.", "adverse effect vignette"),
        P("Which tuberculosis drug colors tears, sweat and urine orange?", "rifampin-orange", "wood #85", "Rifampin.", "drill", **D),
    ],
    "L12": [
        P("Which drug reverses bleeding from unfractionated heparin by binding heparin?", "antidote-heparin", "41:33 (antidotes)", "Protamine.", "drill", **D),
        P("Which anticoagulant is monitored with the activated partial thromboplastin time ratio", "lab-ufh", "32:44, 52:07 (labs per drug)", "Heparin.", "drill", **D),
        P("Which anticoagulant has no effect on the activated partial thromboplastin time and is checked with an anti-factor Xa",
          "lab-lmwh", "52:07", "Enoxaparin.", "drill", **D),
        P("Which oral anticoagulant is reversed with idarucizumab?", "antidote-dabigatran", "41:33", "Dabigatran.", "drill", **D),
        P("Which oral factor Xa inhibitor should not be used in atrial fibrillation when creatinine clearance is above 95",
          "edoxaban-crcl", "1:21:01", "Edoxaban.", "drill", **D),
        P("Which oral factor Xa inhibitor is a P-glycoprotein substrate mainly metabolized by CYP3A4", "apixaban-interactions",
          "1:21:01", "Apixaban.", "drill", **D),
        P("Which reversal agent is a modified version of factor Xa carrying a boxed warning", "andexanet-bbw", "1:21:54", "Andexanet alfa.", "drill", **D),
        P("A 76-year-old woman with heparin-induced thrombocytopenia also has severe renal failure", "argatroban-renal", "55:50", "Argatroban.", "drug choice vignette"),
        P("Which direct thrombin inhibitor used in heparin-induced thrombocytopenia is cleared by the liver", "argatroban-renal", "55:50",
          "Argatroban.", "drill", **D),
        P("Which drug is given for an international normalized ratio above 5", "antidote-warfarin-inr", "41:33", "Phytonadione.", "drill", **D),
        P("Which anticoagulant is monitored with the international normalized ratio?", "lab-warfarin", "32:44", "Warfarin.", "drill", **D),
        P("A 70-year-old woman taking apixaban for atrial fibrillation has a major gastrointestinal bleed", "antidote-xa", "41:33",
          "Andexanet alfa.", "drug choice vignette"),
        P("Which P2Y12 receptor blocker raises uric acid", "ticagrelor-urate", "26:25", "Ticagrelor.", "drill", **D),
        P("A patient should be warned that which drug commonly turns the stools black?", "iron-stools", "1:27:23", "Ferrous sulfate.", "drill", **D),
        P("Which anticoagulant crosses the placenta and is contraindicated in pregnancy?", "warfarin-pregnancy", "L12.json contra", "Warfarin.", "drill", **D),
        P("A 60-year-old man is having coronary angioplasty and needs an intravenous drug that prevents fibrinogen", "gp2b3a",
          "28:35 (repeated abciximab use: antibodies)", "Eptifibatide.", "drug choice vignette"),
        P("Which drug irreversibly acetylates cyclooxygenase", "aspirin-irreversible", "11:29", "Aspirin.", "drill", **D),
    ],
    "L13": [
        P("Which drug is fatal if given intrathecally?", "vinca-intrathecal", "31:19 DEFINITE; 50:42", "Vincristine.", "drill", **D),
        P("Which drug chelates iron to prevent free radical generation", "dexrazoxane", "59:37", "Dexrazoxane.", "drill", **D),
        P("Which antidote binds and inactivates acrolein", "mesna", "1:04:13", "Mesna.", "drill", **D),
        P("Which antidote is a reduced folate that bypasses the dihydrofolate reductase block", "leucovorin", "42:20", "Leucovorin.", "drill", **D),
        P("Which antidote directly metabolizes methotrexate", "glucarpidase", "42:20", "Glucarpidase.", "drill", **D),
        P("Which antidote alkalinizes the urine to prevent methotrexate precipitation", "bicarbonate", "42:20", "Sodium bicarbonate.", "drill", **D),
        P("Which topoisomerase I inhibitor causes far more diarrhea", "irinotecan", "1:00:40", "Irinotecan.", "drill", **D),
        P("Which camptothecin causes far more diarrhea than the other?", "irinotecan", "1:00:40", "Irinotecan.", "adverse effect"),
        P("A 60-year-old man notices ringing in his ears and trouble hearing during his chemotherapy", "platinum-ototox", "32:41", "Cisplatin.", "adverse effect vignette"),
        P("Which alkylating agent is listed with seizures among its toxicities?", "busulfan", "1:09:18", "Busulfan.", "drill", **D),
        P("Which alkylating agent is listed as causing seizures along with pulmonary fibrosis?", "busulfan", "1:09:18", "Busulfan.", "adverse effect"),
        P("Which antimetabolite is listed with hand-foot syndrome?", "hand-foot", "32:41", "Capecitabine.", "drill", **D),
        P("Which hormonal drug is linked to endometrial cancer?", "tamoxifen-endometrial", "1:13:51", "Tamoxifen.", "drill", **D),
        P("Which drug breaks down subdermal tissue to aid absorption after chemotherapy extravasation?", "hyaluronidase", "46:28",
          "Hyaluronidase.", "drill", **D),
        P("A 68-year-old woman with osteoporosis and an intact uterus wants a selective estrogen receptor modulator", "raloxifene",
          "1:15:34", "Raloxifene.", "drug choice vignette"),
        P("A 74-year-old man on leuprolide for prostate cancer needs a drug that blocks testosterone", "antiandrogen-with-gnrh",
          "1:17:36", "Bicalutamide.", "drug choice vignette"),
        P("Which taxane is listed with peripheral neuropathy and hypersensitivity?", "paclitaxel", "49:27", "Paclitaxel.", "drill", **D),
        P("Which taxane is listed with fluid retention?", "docetaxel-fluid", "49:27", "Docetaxel.", "drill", **D),
        P("Which antimetabolite causes flu-like symptoms that can be treated with acetaminophen?", "gemcitabine-flu", "34:33", "Gemcitabine.", "drill", **D),
        P("Which drug forms the toxic metabolite acrolein", "cyclophosphamide", "1:04:13", "Cyclophosphamide.", "drill", **D),
    ],
}


def main():
    v1 = json.load(open(V1.OUT, encoding="utf-8"))["set1"]
    v2 = json.load(open(os.path.join(HERE, "pharm_e3_most_likely_40_v2_sets.json"), encoding="utf-8"))["set1"]
    old = {V1.norm(q["q"]) for q in v1 + v2}
    uni = V1.load_universe()
    rec = BR.load_records()
    chosen, skipped = {}, {}
    for l in V1.LECS:
        chosen[l], skipped[l] = V1.select(uni, rec, l, RANK3[l], V1.PER_LEC, banned_stems=old, extra_check=is_drug_options)
    V1.print_selection(chosen, skipped)
    for l in V1.LECS:
        for c in chosen[l]:
            print("   %s %-60s | %s" % (l, V1.plain(c["q"]["q"])[:60], " / ".join(o[0] for o in c["q"]["opts"])))
    if "--need-review" in sys.argv:
        V1.write_need(skipped, sys.argv[sys.argv.index("--need-review") + 1], chosen)
    src = {"drill": sum(1 for l in V1.LECS for c in chosen[l] if c["ref"].startswith("drill-")),
           "pool": sum(1 for l in V1.LECS for c in chosen[l] if not c["ref"].startswith("drill-"))}
    ok = V1.finish(chosen, SEED, OUT, REPORT, "Version 3: drug names as every answer choice",
                   extra_report={"sources": src, "stems_copied_from_v1_v2": 0, "skipped_above_the_cut": skipped})
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
