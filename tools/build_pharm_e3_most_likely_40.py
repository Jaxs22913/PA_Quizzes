#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Build 'Pharmacology I Exam 3: Most Likely 40 (Version 1)' (Jaxon's standing request of 2026-10-05: "When you get all the
content make the Most likely Questions exam again. 40 questions each.").

THE SHAPE. Forty questions, EIGHT PER LECTURE (equal weighting, as the Exam 2 sets: Lectures 9 to 13 = diuretics and heart
failure, antiarrhythmics, pulmonary, hematologic, oncology), chosen as the questions Dr. Wood is most likely to ask. Nobody
can know what will be asked; this is an evidence-ranked bet, and the page says so. Version 2 (build_..._v2.py) is the
next-most-likely set and never re-asks a Version 1 fact unless Wood promised it outright; Version 3 (build_..._v3.py)
asks with specific drug names as every answer choice.

THE EVIDENCE (read from files, none invented; each pick in RANK names its own):
  1. WOOD  tools/pharm_e3/wood.json (105 timestamped entries, Lectures 9-11; numbers below are 0-based positions in
           'entries'); for Lectures 12 and 13, his caption-timestamped statements (the guide's Professor-emphasized boxes
           quote the same lines): labs per drug "very likely to be on the test" (32:44), "for testing purposes, PTT only
           applies to unfractionated heparin and anti-factor 10a to the low molecular weight heparins" (52:07), every
           antidote (41:33; 42:20 "which antidote goes with which drug AND what it is actually doing"), target INR 2-3
           ("commit to memory", 1:12:07), synergy combinations (21:10, 30:15), edoxaban CrCl > 95 and apixaban
           interactions (1:21:01), unique toxicities over shared ones (32:41, 33:53), vinca alkaloids fatal intrathecally
           (31:19 "I'm not really going to quiz you on the routes. There's one specific case where I will"; 50:42).
  2. GUIDE the Exam 3 study guide's Professor-emphasized boxes ("Pharmacology I Exam 3/pharm-exam-3-study-guide.html").
  3. KCZ   tools/pharm_e3/L9..L13.json killers and absolute contraindications.
  4. MCINNIS indications, patient education, side effects and contraindications outrank mechanism.
  5. SCOPE  what Wood said he will NOT test is never picked: channel affinity, the pathogen lists, the vancomycin trough
           number, the second-line tuberculosis list, which interleukin a biologic blocks, prodrug status, which cancer a
           traditional chemotherapy drug treats, routes (except the vinca alkaloids), which drug causes nausea or
           myelosuppression, the topoisomerase strand-break difference, the mutation names, and every dose.

HOW THE PICKS ARE MADE. RANK below is a hand-made, ranked list per lecture (most likely first). Each entry names the
question by the start of its stem, a FACT tag (the single fact it tests), its Wood/guide evidence and why. Version 1
takes, per lecture, the first EIGHT entries that pass the gate, one question per fact; Version 2 continues down the same
list. Items lower in a lecture's list are the alternates that take a slot when an item above them fails the gate, so a
review that goes stale during repairs swaps in the next-best question instead of shipping an unreviewed one.

THE GATE (same review logic as tools/pharm_e3_masters_partition.py: review_state() over page_q()):
  * reused VERBATIM (stem, options, explanations, cite) from the shipped topic sets (tools/pharm_e3_sets/*.json), the
    vignette sets of each lecture, or the rapid-drill ITEMS (rendered exactly as tools/render_pharm_e3_drills.py does);
  * ONLY items whose tools/blind_review.json record is clean (blind pick = key AND a current audit PASS);
  * no key states a dose, frequency or regimen (DOSE_KEY, as the masters); dose-like numbers Wood told the class to
    memorize are listed in MEMORIZE_YOURSELF for the report instead;
  * not gameable (key longest by 8+ characters and 18%+), not a numeric ordered option set (its order would break when
    the key moves), four options, every explanation 60+ characters.
  --draft also admits unreviewed (never flagged) items, marks them, and writes the hashes that need review to
  --need-review FILE; never ship a --draft build.

POSITIONS. Inside every lecture the keys are dealt 2/2/2/2 over A-D (10/10/10/10 overall), with no run of the same
letter longer than two; the key moves with its explanation.

    python3 tools/build_pharm_e3_most_likely_40.py      # writes tools/pharm_e3_most_likely_40_sets.json + _report.json
    python3 tools/build_pharm_e3_most_likely_40_v2.py   # then V2 (reads the V1 report)
    python3 tools/build_pharm_e3_most_likely_40_v3.py   # then V3 (reads V1 and V2)
    python3 tools/render_pharm_e3_most_likely_40.py     # and the three renderers
"""
import copy
import html as H
import importlib
import json
import os
import random
import re
import sys
from collections import Counter, defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import pharm_e3_masters_partition as M          # noqa: E402  (review_state, page_q, DOSE_KEY, gameable, loaders' keys)
import blind_review as BR                        # noqa: E402
import render_pharm_e3_drills as RD              # noqa: E402  (drill questions exactly as their pages carry them)
from _option_order import ordered_kind, is_monotonic   # noqa: E402

FOLDER = os.path.join(ROOT, "Pharmacology I Exam 3")
OUT = os.path.join(HERE, "pharm_e3_most_likely_40_sets.json")
REPORT = os.path.join(HERE, "pharm_e3_most_likely_40_report.json")
SEED = 20261203
PER_LEC = 8
LECS = M.LECS
LEC_NAME = {"L9": "Lecture 9: Diuretics and Heart Failure Drugs", "L10": "Lecture 10: Antiarrhythmic Drugs",
            "L11": "Lecture 11: Pulmonary Infections, Asthma and COPD", "L12": "Lecture 12: Hematologic Drugs",
            "L13": "Lecture 13: Oncology Drugs"}
DRILL_MOD = {"L9": "pharm_drill_hf", "L10": "pharm_drill_aa", "L11": "pharm_drill_pulm", "L12": "pharm_drill_heme",
             "L13": "pharm_drill_onc"}
DRAFT = "--draft" in sys.argv

# Facts Wood promised outright WILL be on the exam (first person, about the exam, not 'important' / 'know this' /
# 'very likely' / 'there might be a question like'). Only these may be re-asked in Version 2.
DEFINITE = {
    "vap-regimen": "L11 22:56 (wood.json #78): 'If I put an answer choice and I say, hey, you're suspecting a patient has "
                   "ventilator associated pneumonia, which of these regimens is going to be sufficient for empiric "
                   "treatment? ... There will be a question like this on the test'",
    "vinca-intrathecal": "L13 31:19: 'I'm not really going to quiz you on the routes. There's one specific case where I "
                         "will, so that'll come up later' -> 50:42 'these agents here are fatal if given intrathecally'",
}
NOT_DEFINITE_NOTE = ("emphasis or likelihood only, so NOT re-asked in Version 2: L12 labs 'very likely to be on the test' "
                     "(32:44) and 'for testing purposes' (52:07); target INR 'I definitely want you to commit to memory' "
                     "(1:12:07, about memorizing, not about the exam); 'there might be a question like that' on synergy "
                     "(21:10); 'if I ask you which of these combinations' (30:15); L11 quick relief versus control 'easy "
                     "test questions I can ask' (#91); stepwise asthma 'I could either ask you' (#100); L10 torsades 'a great "
                     "pimping question from preceptors' (#72); L13 antidotes 'I want you to make note of that' (42:20).")
MEMORIZE_YOURSELF = [
    "Digoxin target level about 0.5 to 1 (L9 48:19, wood.json #33: 'I'm probably not going to quiz you specifically on "
    "the level ... it is very easy to get toxic'): a level, not asked here.",
    "Amiodarone half-life about 40 days (26 to 107), the reason for loading doses (L10 36:42, #64): the loading-dose idea "
    "is asked, the dose is not.",
    "Systemic corticosteroids: taper after more than 5 days (L11 1:22:13, #98 'Remember, if they're on it for more than "
    "five days, you have to taper'): the shipped item's key is a dosing instruction, so it is excluded by the no-dose rule.",
    "Target INR 2 to 3 for most patients, 2.5 to 3.5 for higher-risk patients (L12 1:12:07, 'a number I definitely want "
    "you to commit to memory'): a lab target, not a dose; asked when its reviewed item passes the gate (see the report).",
    "Unfractionated heparin activated partial thromboplastin time (aPTT) ratio 1.5 to 2.5 (L12, slide 37): a lab target; "
    "the lab-per-drug link is asked.",
]

# --------------------------------------------------------------------------------------------------------------
# RANK: per lecture, most likely first. stem = the start of the shipped stem (unique within the lecture);
# drill=True looks only in that lecture's rapid-drill ITEMS. wood = wood.json entry numbers (L9-L11) or the caption
# timestamp (L12/L13). V1 takes the first 8 that pass the gate (one per fact); V2 continues down the list.
# --------------------------------------------------------------------------------------------------------------
def P(stem, fact, ev, why, shape, drill=False):
    return dict(stem=stem, fact=fact, ev=ev, why=why, shape=shape, drill=drill)


RANK = {
    "L9": [
        P("A 67-year-old man with heart failure takes lisinopril and a potassium supplement", "kspare-hyperkalemia",
          "wood #18, #5 (standing rule: know what every drug does to potassium)",
          "Potassium-sparing diuretic on top of an ACE inhibitor and a supplement: 'you can kill somebody very easily with potassium'.",
          "adverse effect vignette"),
        P("A 63-year-old man with stable heart failure with reduced ejection fraction needs a beta blocker", "hf-bb-mortality",
          "wood #30, #27 (mortality versus symptoms rule)", "'Only like three specific beta blockers' reduce mortality.", "drug choice vignette"),
        P("A patient with class III heart failure takes a loop diuretic", "hf-bb-mortality", "wood #30, #27",
          "Same fact asked as add-on: the mortality beta blocker.", "add-on"),
        P("Which three beta blockers reduce mortality in heart failure?", "hf-bb-mortality", "wood #30", "The three named.", "class"),
        P("A patient with heart failure reports seeing yellow-green halos", "dig-xanthopsia", "wood #35 ('pathognomonic for digoxin')",
          "Visual change as the digoxin-toxicity clue.", "adverse effect"),
        P("Which term names the yellow-green vision of digoxin toxicity?", "dig-xanthopsia", "wood #35", "Xanthopsia by name.", "adverse effect"),
        P("A 74-year-old woman with heart failure takes digoxin and hydrochlorothiazide", "dig-electrolytes",
          "wood #37 ('the big deal to watch for is the electrolytes')", "Low potassium from the diuretic drives digoxin toxicity.", "monitoring vignette"),
        P("A 70-year-old man with heart failure takes digoxin and furosemide. He has had days of vomiting", "dig-electrolytes",
          "wood #37", "Same fact from the vomiting side.", "adverse effect vignette"),
        P("Which diuretic-related abnormality raises the risk of digoxin toxicity?", "dig-electrolytes", "wood #37", "Hypokalemia.", "adverse effect"),
        P("Which drug must not be taken together with sacubitril-valsartan?", "arni-acei", "wood #44 ('you would not want to use this with an ACE inhibitor')",
          "Never with an ACE inhibitor (washout).", "contraindication / interaction"),
        P("A 72-year-old man admitted with decompensated heart failure is on a furosemide infusion", "metolazone-low-crcl",
          "wood #16, #17 ('metolazone could make a rock pee')", "The thiazide that still works at a very low clearance.", "drug choice vignette"),
        P("Which diuretic keeps its effect at a low creatinine clearance?", "metolazone-low-crcl", "wood #16, #17", "Metolazone.", "drug choice"),
        P("Which electrolyte abnormality can thiazides cause that loop diuretics do not?", "thiazide-calcium",
          "wood #11, #12 ('some students get a little confused'), #15; guide star", "The calcium paradox.", "adverse effect"),
        P("A 64-year-old man with a history of gout starts a loop diuretic", "loop-gout", "wood #8 (gout from the hyperuricemia)",
          "Loop adverse-effect list.", "adverse effect vignette"),
        P("Which patient history calls for caution with a loop diuretic", "loop-gout", "wood #8", "Gout.", "adverse effect"),
        P("A 64-year-old man is admitted with acute decompensated heart failure and marked hypertension", "inotrope-bp",
          "wood #41 (his drug-choice shape: hypertensive -> milrinone, hypotensive -> dobutamine or dopamine)",
          "His own stem shape.", "drug choice vignette"),
        P("A patient in acute decompensated failure has high blood pressure and poor output", "inotrope-bp", "wood #41", "Milrinone.", "drug choice"),
        P("Which type of diuretic reduces mortality in advanced heart failure?", "aldo-mortality",
          "wood #39, #27 (mortality versus symptoms rule)", "Aldosterone antagonists reduce mortality.", "indication"),
        P("A patient on a loop diuretic is started on an angiotensin-converting enzyme inhibitor. What should be monitored?",
          "acei-k-renal", "wood #5 (standing rule: potassium), #18", "Potassium and renal function.", "monitoring"),
        P("A 62-year-old man with heart failure has reduced ejection fraction, normal sinus rhythm and a resting heart rate",
          "ivabradine-who", "wood #42 ('maxed out on beta blockers ... heart rate above 70')", "His ivabradine rule.", "drug choice vignette"),
        P("A 68-year-old woman with digoxin toxicity has life-threatening ventricular arrhythmias", "dig-fab",
          "wood #38 (immune Fab rapidly reverses toxicity)", "The antidote.", "drug choice vignette"),
        P("Which drug rapidly reverses life-threatening digoxin toxicity?", "dig-fab", "wood #38", "Digoxin immune Fab.", "drug choice"),
        P("Which diuretic class produces the largest urine output?", "loop-potency", "wood #3; guide star (5:14)",
          "Loops: 'most bang for your buck'.", "drug choice"),
        P("Which adverse effect in men is characteristic of spironolactone?", "spiro-androgen", "wood #19, #20",
          "Weak androgen effects; switch to eplerenone.", "adverse effect"),
        P("A 60-year-old man has type 2 diabetes and stable heart failure with reduced ejection fraction", "sglt2-addon",
          "wood #45 ('another one of those necessary add-on medications')", "SGLT2 inhibitor add-on.", "add-on vignette"),
        P("Which infection risk rises with sodium-glucose cotransporter 2 (SGLT2) inhibitors?", "sglt2-fungal", "wood #45",
          "The SGLT2 adverse effect.", "adverse effect"),
        P("Which home measurement best detects worsening fluid overload in heart failure?", "daily-weights", "wood #28",
          "Daily weights.", "monitoring / education"),
        P("Which diuretic continues to work when creatinine clearance falls below 30", "loop-low-gfr", "wood #6",
          "Loops still work at a low GFR.", "drug choice"),
        P("Which diuretic class is preferred, in low doses, for chronic hypertension?", "thiazide-htn", "wood #14",
          "Thiazides for chronic hypertension (longer acting than loops).", "drug choice"),
        P("A 55-year-old woman takes acetazolamide for glaucoma", "cai-acidosis", "wood #22 ('different than your other diuretics')",
          "Metabolic acidosis.", "adverse effect vignette"),
        P("Which acid-base disturbance can thiazides cause?", "diuretic-alkalosis", "wood #22 (other diuretics: contraction alkalosis)",
          "Metabolic alkalosis.", "adverse effect"),
        P("A patient has symptoms of heart failure with a preserved ejection fraction", "diastolic", "wood #24",
          "Systolic versus diastolic.", "class"),
        P("A 66-year-old woman with long-standing hypertension has exertional breathlessness", "diastolic", "wood #24",
          "Same fact as a vignette.", "physiology vignette"),
        P("A 61-year-old woman with acute decompensated heart failure needs short-term intravenous support", "dobutamine",
          "wood #41", "Dobutamine is the selective beta-1 inotrope.", "class vignette"),
        P("A 58-year-old woman who has taken a potassium-sparing diuretic combined with hydrochlorothiazide", "triamterene-anemia",
          "L9.json side effects (triamterene megaloblastic anemia)", "Unique side effect.", "adverse effect vignette"),
        P("Which agents are carbonic anhydrase inhibitors applied to the eye for glaucoma?", "cai-uses",
          "wood #21 ('works good for glaucoma ... altitude sickness ... epilepsy')", "The non-diuretic uses.", "indication"),
        P("A 34-year-old man who lives near sea level plans a rapid ascent", "cai-uses", "wood #21", "Mountain sickness.", "indication vignette"),
        P("A 60-year-old man with heart failure takes lisinopril, carvedilol, furosemide and digoxin. Over three weeks",
          "acei-cough", "wood #29 (ACE inhibitors or ARBs mandatory) with the HTN-lecture cough rule", "Lisinopril cough.", "adverse effect vignette"),
        P("A 59-year-old man with cirrhosis and ascites starts furosemide", "loop-hypok", "wood #4, #5 (potassium rule)",
          "Loop hypokalemia.", "adverse effect vignette"),
        P("A 61-year-old woman with metastatic breast cancer has symptomatic hypercalcemia", "loop-hypercalcemia",
          "wood #7 (loop indications include hypercalcemia)", "Furosemide with saline.", "indication vignette"),
        P("Which antibiotic class adds to the ototoxicity of loop diuretics?", "loop-ototox", "wood #8, #10 (aminoglycoside potentiation)",
          "Loop interactions.", "interaction"),
        P("A 63-year-old woman recently started a drug for heart failure and reports transient patches of brightness",
          "ivabradine-visual", "wood #43 ('this unique side effect, the visual impairment')", "Phosphenes.", "adverse effect vignette"),
        P("Which visual adverse effect is described for ivabradine?", "ivabradine-visual", "wood #43", "Phosphenes.", "adverse effect"),
        P("Besides edema, which cardiovascular conditions are indications for aldosterone antagonists?", "aldo-indications",
          "wood #39", "Hypertension and heart failure.", "indication"),
        P("Beta blockers decrease the need for which procedure in heart failure?", "bb-transplant", "wood #30", "Heart transplant.", "indication"),
        P("Which hemodynamic improvement do beta blockers eventually produce in heart failure?", "bb-ef", "wood #31 (start low, go slow)",
          "Ejection fraction rises over time.", "indication"),
        P("How do loop diuretics interact with warfarin?", "loop-warfarin", "wood #10 (loop interactions)", "Protein binding.", "interaction"),
        P("Which condition raises aldosterone secondarily and is treated with an aldosterone antagonist?", "aldo-cirrhosis",
          "wood #39", "Cirrhosis.", "indication"),
    ],
    "L10": [
        P("A 66-year-old woman takes quinidine to maintain rhythm after atrial flutter", "quinidine-cinchonism",
          "wood #52 (cinchonism 'linked to this particular drug')", "The quinidine triad.", "adverse effect vignette"),
        P("A 52-year-old woman known to be a slow acetylator has taken oral procainamide", "procainamide-lupus",
          "wood #54 ('anytime you see acetylation ... lupus-like syndrome')", "Acetylation marker.", "adverse effect vignette"),
        P("A 58-year-old man with asthma has atrial fibrillation with a fast ventricular rate", "bb-asthma",
          "wood #59, #60 (his drug-choice shape); guide star", "Beta-1 selective in asthma.", "drug choice vignette"),
        P("A patient with asthma needs a beta blocker for a supraventricular arrhythmia", "bb-asthma", "wood #60", "Metoprolol.", "drug choice"),
        P("A 66-year-old man has taken amiodarone for two years. He now has a dry cough", "amio-lung",
          "wood #66 (chronic amiodarone: lungs, skin, eyes, thyroid, liver)", "Pulmonary fibrosis, the fatal one.", "adverse effect vignette"),
        P("A 61-year-old woman taking sotalol faints", "torsades-mg", "wood #72 ('It's always magnesium sulfate')",
          "Torsades treatment.", "drug choice vignette"),
        P("A 28-year-old woman has sudden palpitations", "adenosine-psvt", "wood #70, #73 (his PSVT case: adenosine first)",
          "Adenosine for PSVT.", "drug choice vignette"),
        P("A 62-year-old man in the coronary unit with an acute myocardial infarction has frequent ventricular premature beats",
          "lidocaine-ischemic", "wood #55 (higher affinity in ischemic tissue, intravenous, ventricles)", "Lidocaine in MI.", "drug choice vignette"),
        P("A 69-year-old woman with atrial fibrillation is started on dofetilide", "dofetilide-qt",
          "wood #67 ('torsades is really the biggest risk ... start this in the hospital')", "QT watch.", "monitoring vignette"),
        P("A 64-year-old man had a myocardial infarction two years ago and now has frequent premature ventricular",
          "ic-mortality", "wood #57 ('Class IC rhythm control ... patients dying')", "Flecainide after MI.", "contraindication vignette"),
        P("Sotalol combines the actions of which two antiarrhythmic classes?", "sotalol", "wood #68", "An -olol that is class II plus III.", "class"),
        P("A 72-year-old man in the intensive care unit after surgery has a supraventricular tachycardia", "esmolol",
          "wood #61 (short-acting, titratable)", "Esmolol.", "drug choice vignette"),
        P("Which drugs are listed to avoid alongside digoxin?", "digoxin-avoid", "wood #71", "No calcium channel or beta blocker on top.", "interaction"),
        P("A 59-year-old man has sustained ventricular tachycardia after a myocardial infarction", "ii-iv-supraventricular",
          "wood #48 (standing rule: classes II and IV only above the ventricles)", "Verapamil avoided in VT.", "contraindication vignette"),
        P("Lidocaine toxicity shows mainly in which system?", "lidocaine-cns", "wood #56 (toxicity is in the brain: seizures)",
          "Central nervous system.", "adverse effect"),
        P("A 62-year-old woman on amiodarone for a year reports fatigue, weight gain", "amio-thyroid",
          "wood #66, #63 (thyroid hormone analog)", "Hypothyroidism.", "adverse effect vignette"),
        P("Quinidine's listed drug interaction comes from inhibiting which enzyme?", "quinidine-2d6", "wood #51", "CYP2D6.", "interaction"),
        P("Which risk is shared by every antiarrhythmic drug?", "proarrhythmia", "wood #46", "Any antiarrhythmic can cause an arrhythmia.", "adverse effect"),
        P("A 60-year-old man has recurrent ventricular tachycardia that has not responded", "amio-vt", "wood #65",
          "Amiodarone for refractory VT.", "drug choice vignette"),
        P("A 70-year-old man takes digoxin and warfarin. He is started on amiodarone", "amio-interactions",
          "L10.json killers / interactions", "Both rise.", "interaction vignette"),
        P("A 34-year-old man is about to receive adenosine", "adenosine-education", "wood #70", "What to expect.", "education vignette"),
    ],
    "L11": [
        P("A 72-year-old man who received intravenous antibiotics last month develops ventilator-associated pneumonia",
          "vap-regimen", "wood #78 (DEFINITE: 'There will be a question like this on the test'), #77", "His promised question.", "regimen choice vignette"),
        P("A 66-year-old woman is admitted to a hospital ward with community-acquired pneumonia. Before her first antibiotic",
          "cultures-first", "wood #74 ('This is really, really important')", "Cultures before antibiotics.", "protocol vignette"),
        P("A 28-year-old man with persistent asthma asks to use salmeterol by itself", "laba-alone",
          "wood #94 ('you never ever ever ever ever ever use a long acting beta agonist by itself')", "Standing rule.", "contraindication vignette"),
        P("A 35-year-old woman started inhaled fluticasone a month ago and now has white plaques", "ics-thrush",
          "wood #96 (rinse the mouth); guide star", "Thrush.", "adverse effect vignette"),
        P("A 26-year-old woman starting four-drug therapy for active pulmonary tuberculosis takes an oral contraceptive",
          "rifampin-inducer", "wood #85 ('this is not an inhibitor, this is an inducer')", "Rifampin induction.", "interaction vignette"),
        P("A 40-year-old woman six weeks into four-drug tuberculosis therapy says traffic-light colors", "ethambutol-eyes",
          "wood #86 ('Ethambutol = the eyes')", "Red-green discrimination.", "adverse effect vignette"),
        P("A 19-year-old woman stung by a bee develops hives, wheezing", "epi-anaphylaxis",
          "wood #89 ('airway or circulation in trouble: epinephrine now')", "Intramuscular epinephrine.", "drug choice vignette"),
        P("A 45-year-old man with a seizure disorder wants medication to help him quit smoking", "bupropion-seizure",
          "wood #102", "Bupropion lowers the seizure threshold.", "contraindication vignette"),
        P("A proposed empiric regimen for nosocomial pneumonia with multidrug-resistant risk factors is cefepime, piperacillin",
          "vap-regimen", "wood #78 (DEFINITE), #77 ('two gram-negative drugs, two different mechanisms')",
          "The promised regimen question from the other side: what makes a regimen wrong.", "regimen check"),
        P("A 58-year-old man who drinks heavily is starting isoniazid", "inh-liver", "wood #84; guide star", "Isoniazid hepatitis.", "adverse effect vignette"),
        P("Which drug group is used to reverse acute bronchospasm in asthma?", "quick-relief",
          "wood #91 (standing rule: quick relief or controller, 'easy test questions I can ask')", "Quick relief.", "drug choice"),
        P("A 36-year-old man with a history of depression asks about starting varenicline", "varenicline-bbw",
          "wood #104 (boxed warning)", "Neuropsychiatric events.", "adverse effect vignette"),
        P("A patient starting a controller inhaler is told it can take up to 8 weeks", "ics-onset",
          "wood #95 ('up to eight weeks ... important to educate')", "Inhaled corticosteroid onset.", "education"),
        P("A 24-year-old woman with asthma now uses her albuterol inhaler several times a day", "rescue-overuse",
          "wood #93 ('burning through their rescue inhaler')", "Poor control.", "protocol vignette"),
        P("Why are corticosteroids not relied on for the immediate reversal of anaphylaxis?", "steroid-slow",
          "wood #90 ('they take hours')", "Steroids are slow.", "protocol"),
        P("A 70-year-old man with ventilator-associated pneumonia receives tobramycin", "aminoglycoside-toxicity",
          "wood #81 ('watch the levels like a hawk ... ototoxicity and nephrotoxicity')", "Aminoglycoside toxicity.", "monitoring vignette"),
        P("Which drug used for nosocomial pneumonia needs no dose adjustment for renal function?", "linezolid-renal",
          "wood #80 ('the one thing that doesn't require renal dose adjustment')", "Linezolid.", "monitoring"),
        P("A 45-year-old man taking isoniazid for tuberculosis develops numbness", "inh-b6", "wood #84 (pyridoxine)", "Pyridoxine.", "adverse effect vignette"),
        P("Why is ceftazidime rarely used as the antipseudomonal cephalosporin", "cefepime-not-ceftazidime", "wood #79", "Resistance.", "drug choice"),
        P("A 45-year-old man has finished the first two months of four-drug therapy", "ripe", "wood #83 (RIPE)", "Continuation phase.", "protocol vignette"),
        P("Which regular therapy is acceptable on its own in chronic obstructive pulmonary disease", "copd-vs-asthma",
          "wood #101 (COPD is not asthma), #94", "LABA alone acceptable in COPD only.", "drug choice"),
    ],
    "L12": [
        P("A 48-year-old woman with a pulmonary embolism is started on a continuous intravenous unfractionated heparin",
          "lab-ufh", "32:44 'which labs go with which drugs ... very likely to be on the test'; 52:07 'PTT only applies to "
          "unfractionated heparin'; guide star", "Lab per drug, the one he flagged most.", "monitoring vignette"),
        P("A 69-year-old woman is starting warfarin for atrial fibrillation with no mechanical valve", "target-inr",
          "1:12:07 'Target INR ... a number I definitely want you to commit to memory. So star this'; guide star",
          "Target INR 2-3.", "monitoring vignette"),
        P("For most patients taking warfarin, what is the therapeutic international normalized ratio?", "target-inr",
          "1:12:07", "Same fact, direct form.", "monitoring"),
        P("A 72-year-old man on an intravenous heparin infusion develops brisk bleeding", "antidote-heparin",
          "41:33 'if I ever list an antidote ... I want you guys to know them'; guide star", "Protamine.", "drug choice vignette"),
        P("A 75-year-old man taking dabigatran for atrial fibrillation is hit by a car", "antidote-dabigatran",
          "41:33 (antidotes)", "Idarucizumab.", "drug choice vignette"),
        P("A 66-year-old man is leaving the hospital after a coronary stent. The team wants dual antiplatelet", "synergy",
          "21:10 'which of these following combinations would have synergistic antiplatelet effects'; 30:15; guide star",
          "Different mechanisms synergize.", "combination vignette"),
        P("A 50-year-old marathon runner with atrial fibrillation has a creatinine clearance of 120", "edoxaban-crcl",
          "1:21:01 'the one unique point with this'; guide star", "Edoxaban above CrCl 95.", "contraindication vignette"),
        P("A 67-year-old woman has been on an unfractionated heparin infusion for 7 days", "hit",
          "46:12 'important enough ... because it can be life threatening'; L12.json killer", "HIT recognition.", "adverse effect vignette"),
        P("A 68-year-old man received andexanet alfa for a rivaroxaban-related bleed", "andexanet-bbw",
          "1:21:54 'there's a black box warning for this one'; L12.json killer", "Secondary thrombosis.", "adverse effect vignette"),
        P("A 45-year-old woman who weighs 160 kg is on enoxaparin", "lab-lmwh",
          "52:07 'anti-factor 10A is going to be applying to low molecular heparins'; 32:44", "Anti-factor Xa assay.", "monitoring vignette"),
        P("Which oral factor Xa inhibitor is a P-glycoprotein substrate metabolized mainly", "apixaban-interactions",
          "1:21:01 'you do have to look out for those drug interactions, which is fairly unique for this one'", "Apixaban.", "interaction"),
        P("A 73-year-old man on warfarin has a routine international normalized ratio of 6.2", "antidote-warfarin-inr",
          "41:33 (antidotes); L12.json killer (INR over 5)", "Vitamin K1.", "drug choice vignette"),
        P("A 57-year-old man with a large pulmonary embolism has been on intravenous heparin for a day", "bridge",
          "1:03:47 'we're going to do what we call a bridge'; guide star", "Overlap heparin.", "protocol vignette"),
        P("A 76-year-old woman with heparin-induced thrombocytopenia also has severe renal failure", "argatroban-renal",
          "55:50 'if they have really poor renal function, argatroban'; guide star", "Argatroban.", "drug choice vignette"),
        P("A 54-year-old man is starting ferrous sulfate tablets", "iron-stools",
          "1:27:23 'you want to warn people about that'; guide star", "Black stools.", "education vignette"),
        P("Why should hemoglobin not be pushed to normal levels", "esa-hb13",
          "1:24:00 (increased risk once pushed to normal); L12.json killer (boxed warning)", "Mortality above 13.", "adverse effect"),
        P("A 31-year-old woman on warfarin for a prior deep vein thrombosis learns she is pregnant", "warfarin-pregnancy",
          "L12.json absolute contraindication", "Crosses the placenta.", "contraindication vignette"),
        P("A 74-year-old man stable on warfarin is given a 10-day course of an oral antibiotic", "warfarin-antibiotic",
          "1:09:43 (warfarin interactions; his antibiotic example)", "Fewer gut bacteria, less vitamin K.", "interaction vignette"),
        P("A 70-year-old woman taking apixaban for atrial fibrillation has a major gastrointestinal bleed", "antidote-xa",
          "41:33 (antidotes)", "Andexanet alfa.", "drug choice vignette"),
        P("A 64-year-old woman is switched from warfarin to rivaroxaban", "lab-doac", "32:44 (labs per drug)",
          "No routine monitoring.", "monitoring vignette"),
        P("A 70-year-old man with a history of gout was switched from clopidogrel to ticagrelor", "ticagrelor-urate",
          "26:25 (the ticagrelor uric acid rise is the point, not prodrug status)", "Uric acid.", "adverse effect vignette"),
    ],
    "L13": [
        P("A 7-year-old boy is scheduled to receive vincristine and methotrexate on the same", "vinca-intrathecal",
          "31:19 DEFINITE ('There's one specific case where I will' quiz routes); 50:42; guide star", "Fatal intrathecally.", "contraindication vignette"),
        P("By which route must a vinca alkaloid such as vincristine never be given?", "vinca-intrathecal",
          "31:19 DEFINITE; 50:42", "Same promised fact, direct form.", "contraindication"),
        P("How does dexrazoxane protect the heart during doxorubicin therapy?", "dexrazoxane",
          "59:37 'keep your D's together ... it'll actually chelate iron'; 42:20 (what the antidote does); guide star",
          "Antidote and its action.", "antidote action"),
        P("A 58-year-old man with worsening kidney function is receiving large doses of cytarabine", "cerebellar",
          "33:53 'The cerebellar syndrome, this is unique to these pyrimidine analogs'; guide star", "Unique toxicity.", "adverse effect vignette"),
        P("A 41-year-old woman is about to receive cyclophosphamide", "mesna",
          "1:04:13 (acrolein, hemorrhagic cystitis, 'we fortunately do have an antidote'); 46:28; guide star", "Mesna.", "antidote vignette"),
        P("How does leucovorin (folinic acid) protect healthy cells during methotrexate therapy?", "leucovorin",
          "42:20 'not only just which antidote goes with which drug, but ... what is it actually doing'", "Bypasses the block.", "antidote action"),
        P("Why can a patient receive only a limited lifetime amount of an anthracycline?", "anthracycline-cardio",
          "58:45 'Notice the unique toxicities here. Cardiomyopathy and heart failure ... a lifetime max'; guide star",
          "Cumulative cardiomyopathy.", "monitoring"),
        P("Which enzyme activity is decreased by irinotecan", "irinotecan",
          "1:00:40 'Why does it cause diarrhea in particular? ... cholinesterase inhibitor'; guide star", "Why irinotecan causes diarrhea.", "adverse effect"),
        P("A 30-year-old man receiving busulfan has a generalized seizure", "busulfan",
          "1:09:18 'really well known for causing pulmonary fibrosis. It's called busulfan lung'; guide star", "Busulfan.", "adverse effect vignette"),
        P("Which alkylating agent is listed as causing seizures along with pulmonary fibrosis?", "busulfan", "1:09:18", "Busulfan.", "adverse effect"),
        P("A 15-year-old boy receiving chemotherapy is neutropenic and has a fever", "neutropenic-rectal",
          "1:33:46 (friable rectal tissue in neutropenia); guide star", "No rectal route.", "contraindication vignette"),
        P("Which route of administration should be avoided in a neutropenic patient", "neutropenic-rectal", "1:33:46", "Rectal.", "contraindication"),
        P("Which antidote alkalinizes the urine to keep methotrexate from precipitating", "bicarbonate",
          "42:20 (antidote and action); 46:28", "Sodium bicarbonate.", "antidote action"),
        P("A 47-year-old woman develops acute renal failure while methotrexate levels remain very high", "glucarpidase",
          "42:20 (antidote and action)", "Glucarpidase metabolizes methotrexate.", "antidote vignette"),
        P("A 48-year-old woman's doxorubicin infusion leaks into the tissue", "hyaluronidase",
          "46:28 'know which antidotes go with which drug and then what type of toxicities'", "Hyaluronidase for extravasation.", "antidote vignette"),
        P("A 55-year-old woman taking capecitabine reports red, painful palms", "hand-foot",
          "32:41 (unique toxicities 'super important')", "Hand-foot syndrome.", "adverse effect vignette"),
        P("A 62-year-old postmenopausal woman taking tamoxifen reports new vaginal bleeding", "tamoxifen-endometrial",
          "1:13:51 (agonist in the endometrium -> endometrial cancer)", "Endometrial cancer.", "adverse effect vignette"),
        P("A 61-year-old man develops fever, chills and muscle aches after each dose of gemcitabine", "gemcitabine-flu",
          "34:33 (pre-treat with acetaminophen)", "Acetaminophen.", "supportive care vignette"),
        P("A 60-year-old man notices ringing in his ears and trouble hearing during his chemotherapy", "platinum-ototox",
          "32:41 (unique toxicities)", "Cisplatin.", "adverse effect vignette"),
        P("A 67-year-old woman with heart failure needs a taxane", "docetaxel-fluid", "49:27 'docetaxel can cause fluid retention ... heart failure'",
          "Docetaxel.", "contraindication vignette"),
        P("A 34-year-old man calls the day after his first doxorubicin dose because his urine is red", "anthracycline-red",
          "57:50 (red color 'important for certain side effects')", "Expected effect.", "education vignette"),
        P("A 46-year-old man received lomustine 10 days ago", "nitrosourea-nadir", "L13.json (delayed nadir)", "Counts fall later.", "monitoring vignette"),
        P("A 50-year-old woman is about to receive her first paclitaxel infusion", "taxane-pretreat",
          "49:41 ('we actually pre-treat the patient with things like corticosteroids')", "Corticosteroid pretreatment.", "supportive care vignette"),
        P("A 47-year-old man on interferon alfa becomes withdrawn and depressed", "interferon-neuro",
          "1:27:34 (neuropsychiatric effects, black box warnings)", "Neuropsychiatric effect.", "adverse effect vignette"),
        P("A 56-year-old man develops fever, chills and hives during his first rituximab infusion", "rituximab-infusion",
          "1:23:51 ('pre-treatment is really, really important')", "Infusion reaction.", "adverse effect vignette"),
        P("A 69-year-old woman treated with alemtuzumab develops an opportunistic infection", "alemtuzumab-t",
          "1:24:37 ('by reducing these immune cells, you can cause opportunistic infection')", "Decreased T cells.", "adverse effect vignette"),
        P("A 68-year-old woman with osteoporosis and an intact uterus wants a selective estrogen receptor modulator",
          "raloxifene", "1:15:34 (raloxifene), L13.json", "Raloxifene spares the uterus.", "drug choice vignette"),
        P("A 53-year-old woman on cisplatin has a rising serum creatinine", "platinum-hydration", "32:41 (unique toxicities); L13.json",
          "Vigorous hydration.", "monitoring vignette"),
        P("A 9-year-old boy is about to start mercaptopurine", "mp-pharmacogenetics", "32:41 (unique toxicities)",
          "Pharmacogenetic toxicity.", "monitoring vignette"),
        P("A 57-year-old woman on tamoxifen develops a swollen, painful calf", "tamoxifen-dvt", "1:13:51 (clotting factor production)",
          "Deep vein thrombosis.", "adverse effect vignette"),
        P("A 74-year-old man on leuprolide for prostate cancer needs a drug that blocks testosterone", "antiandrogen-with-gnrh",
          "1:17:36 (anti-androgens with leuprolide)", "Bicalutamide.", "drug choice vignette"),
        P("A 66-year-old woman on methotrexate is started on another drug that is highly bound to albumin", "mtx-albumin",
          "41:16 (methotrexate toxicity)", "Displacement raises toxicity.", "interaction vignette"),
        P("A 63-year-old woman is switched to exemestane", "exemestane", "1:16:23 (more anti-estrogen, more side effects)",
          "Visual changes and fractures.", "education vignette"),
    ],
}


# ----------------------------------------------------------------------------------------------- loading
def plain(s):
    return H.unescape(re.sub(r"<[^>]+>", " ", s or ""))


def norm(s):
    return re.sub(r"\s+", " ", plain(s)).strip().lower()


def load_universe():
    """{lec: [(src, ref, q)]}: every shipped question of the lecture, as its page carries it."""
    uni = defaultdict(list)
    for l in LECS:
        for k in M.TOPIC_KEYS[l]:
            d = json.load(open(os.path.join(HERE, "pharm_e3_sets", k + ".json"), encoding="utf-8"))
            for sk in sorted(d):
                for i, q in enumerate(d[sk]):
                    uni[l].append(("pool", "%s:%s:%d" % (k, sk, i), q))
        v = json.load(open(os.path.join(HERE, M.VIGNETTES[l]), encoding="utf-8"))
        for sk in sorted(v):
            for i, q in enumerate(v[sk]):
                uni[l].append(("pool", "vig-%s:%s:%d" % (l, sk, i), q))
        mod = importlib.import_module(DRILL_MOD[l])
        for i, q in enumerate(RD.build(mod.ITEMS, "Topic")):
            uni[l].append(("drill", "drill-%s:%d" % (l, i), q))
    return uni


def find(uni, lec, pick):
    want = norm(pick["stem"])
    src = "drill" if pick.get("drill") else "pool"
    hits = [(r, q) for s, r, q in uni[lec] if s == src and norm(q["q"]).startswith(want)]
    stems = {norm(q["q"]) for _, q in hits}
    assert len(stems) <= 1, "%s: stem prefix %r matches %d different questions" % (lec, pick["stem"], len(stems))
    return hits[0] if hits else (None, None)


def review_state(rec, q):
    """M.review_state, but the option misconception tags (`mis`, third element) the question carries are KEPT rather
    than looked up again. Reason: tools/blind_review.py's source index also reads this script's own *_sets.json, and
    a previous build's copy would otherwise shadow the pool module's current tags. The sets files written here carry
    the source's current tags, so the page check (which looks them up) hashes the same thing."""
    r = {k: v for k, v in q.items() if not k.startswith("_") and k not in ("mis", "slot", "ordered", "lead")}
    bq = BR.Q(M.FOLDER, "pool", 0, r)
    bq = BR.attach_sources([bq])[0]
    b = BR.blind_of(rec, bq.h)
    if not b:
        return "none", bq.h
    if BR.norm(b.get("pick_text") or "") != BR.norm(bq.opts[bq.key][0]):
        return "flagged", bq.h
    a = BR.audit_current(rec, bq)
    if not a:
        old = (rec.get(bq.h) or {}).get("passes", {}).get("audit")
        return ("flagged" if old and old.get("verdict") != "pass" and old.get("ah") == bq.ah else "none"), bq.h
    return ("clean" if a["verdict"] == "pass" else "flagged"), bq.h


def gate(rec, q):
    """(ok, reason, review_state, hash) for one candidate question."""
    st, h = review_state(rec, q)
    key = q["opts"][q["c"]][0]
    if M.DOSE_KEY.search(re.sub(r"mg/(dL|g)|mL/min|mEq/L|g/dL", "", plain(key))):
        return False, "dose in the key", st, h
    if len(q["opts"]) != 4:
        return False, "not four options", st, h
    if not q["opts"][q["c"]][1].startswith("Correct"):
        return False, "key explanation does not open Correct", st, h
    if any(len(o[1]) < 60 for o in q["opts"]):
        return False, "an explanation under 60 characters", st, h
    if M.gameable(q["opts"], q["c"]):
        return False, "gameable (key longest)", st, h
    texts = [o[0] for o in q["opts"]]
    if ordered_kind(texts) and not is_monotonic(texts):
        return False, "numeric options out of order", st, h
    if st == "clean":
        return True, "clean", st, h
    if DRAFT and st == "none":
        return True, "DRAFT: unreviewed", st, h
    return False, "review " + st, st, h


def select(uni, rec, lec, rank, n, banned_facts=(), banned_stems=(), definite_ok=True, extra_check=None):
    """Walk the ranked list; take the first n that pass the gate, one per fact. banned_facts are skipped unless DEFINITE
    (and definite_ok). Returns (chosen, skipped)."""
    chosen, skipped, used = [], [], set()
    for pick in rank:
        if len(chosen) == n:
            break
        ref, q = find(uni, lec, pick)
        tag = dict(stem=pick["stem"], fact=pick["fact"])
        if q is None:
            skipped.append(dict(tag, reason="missing (stem not found; edited or removed?)")); continue
        if pick["fact"] in used:
            continue                                    # the same fact already has a question in this set
        if pick["fact"] in banned_facts and not (definite_ok and pick["fact"] in DEFINITE):
            continue
        if norm(q["q"]) in banned_stems:
            skipped.append(dict(tag, ref=ref, reason="stem already used in an earlier version")); continue
        if extra_check:
            why = extra_check(q)
            if why:
                skipped.append(dict(tag, ref=ref, reason=why)); continue
        ok, why, st, h = gate(rec, q)
        if not ok:
            skipped.append(dict(tag, ref=ref, reason=why, hash=h)); continue
        used.add(pick["fact"])
        chosen.append(dict(pick=pick, ref=ref, q=copy.deepcopy(q), state=st, hash=h))
    return chosen, skipped


def is_fixed(q):
    """A numeric option set keeps its ascending order, so its key letter cannot move."""
    return bool(ordered_kind([o[0] for o in q["opts"]]))


def deal_positions(fixed, rng):
    """fixed: per question None or the letter it must keep, in blocks of 8 (one block per lecture). Each block holds
    exactly two of each letter; no run longer than two anywhere."""
    blocks = [fixed[i:i + PER_LEC] for i in range(0, len(fixed), PER_LEC)]
    for _ in range(200000):
        pos = []
        for b in blocks:
            rest = [0, 0, 1, 1, 2, 2, 3, 3]
            for f in b:
                if f is not None:
                    rest.remove(f)
            rng.shuffle(rest)
            it = iter(rest)
            pos += [f if f is not None else next(it) for f in b]
        run, ok = 1, True
        for a, b in zip(pos, pos[1:]):
            run = run + 1 if a == b else 1
            if run > 2:
                ok = False
                break
        if ok:
            return pos
    raise SystemExit("could not deal positions")


def finish(chosen_by_lec, seed, out_path, report_path, label, extra_report=None):
    """Deal positions, re-check the gate on the dealt question, write sets + report. chosen_by_lec: {lec: [chosen]}."""
    rec = BR.load_records()
    short = {l: PER_LEC - len(chosen_by_lec[l]) for l in LECS if len(chosen_by_lec[l]) < PER_LEC}
    if short:
        print("SHORT of gate-passing items (nothing written): %s" % short)
        return False
    order = [c for l in LECS for c in chosen_by_lec[l]]
    pos = deal_positions([c["q"]["c"] if is_fixed(c["q"]) else None for c in order], random.Random(seed))
    out = []
    for c, want in zip(order, pos):
        q = c["q"]
        o = [list(x[:3]) for x in q["opts"]]     # text, explanation, mis (the renderers drop mis)
        key = o.pop(q["c"])
        o.insert(want, key)
        r = {"topic": q.get("topic", ""), "io": "Topic — " + LEC_NAME[lec_of(c, chosen_by_lec)], "q": q["q"],
             "opts": o, "c": want, "cite": q["cite"]}
        if q.get("img"):
            r["img"] = q["img"]
        st, h = review_state(rec, r)
        assert h == c["hash"] and (st == "clean" or (DRAFT and st == "none")), (c["ref"], st)
        out.append(r)
    stems = [norm(q["q"]) for q in out]
    assert len(set(stems)) == len(stems) == PER_LEC * len(LECS)
    cnt = Counter(q["c"] for q in out)
    assert [cnt[i] for i in range(4)] == [10, 10, 10, 10], cnt
    for i, l in enumerate(LECS):
        blk = Counter(q["c"] for q in out[i * PER_LEC:(i + 1) * PER_LEC])
        assert [blk[k] for k in range(4)] == [2, 2, 2, 2], (l, blk)
    wood = json.load(open(os.path.join(HERE, "pharm_e3", "wood.json"), encoding="utf-8"))["entries"]
    rep = {
        "label": label, "mode": "DRAFT (unreviewed items admitted; do not ship)" if DRAFT else "FINAL (clean blind + audit only)",
        "counts_per_lecture": {l: len(chosen_by_lec[l]) for l in LECS},
        "positions": {"ABCD"[k]: v for k, v in sorted(cnt.items())},
        "positions_per_lecture": {l: "".join("ABCD"[q["c"]] for q in out[i * PER_LEC:(i + 1) * PER_LEC])
                                  for i, l in enumerate(LECS)},
        "memorize_yourself": MEMORIZE_YOURSELF,
        "picks": [],
    }
    for c, r in zip(order, out):
        ev = c["pick"]["ev"]
        ids = [int(x) for x in re.findall(r"#(\d+)", ev)]
        rep["picks"].append(dict(lecture=lec_of(c, chosen_by_lec), ref=c["ref"], fact=c["pick"]["fact"],
                                 shape=c["pick"]["shape"], evidence=ev, why=c["pick"]["why"],
                                 wood_quotes={i: plain(wood[i]["quote"])[:220] for i in ids if i < len(wood)},
                                 review=c["state"], hash=c["hash"], answer="ABCD"[r["c"]], question=plain(r["q"])))
    if extra_report:
        rep.update(extra_report)
    json.dump({"set1": out}, open(out_path, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    json.dump(rep, open(report_path, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("wrote %s (%d questions) and %s [%s]" % (os.path.basename(out_path), len(out), os.path.basename(report_path), rep["mode"]))
    print("positions %s; per lecture %s" % (rep["positions"], rep["positions_per_lecture"]))
    return True


def lec_of(c, chosen_by_lec):
    for l in LECS:
        if any(x is c for x in chosen_by_lec[l]):
            return l
    raise KeyError(c["ref"])


def print_selection(chosen_by_lec, skipped_by_lec):
    for l in LECS:
        print("%s: %d chosen" % (LEC_NAME[l], len(chosen_by_lec[l])))
        for c in chosen_by_lec[l]:
            print("   + %-22s %-26s %s" % (c["ref"], c["pick"]["fact"], plain(c["q"]["q"])[:80]))
        for s in skipped_by_lec[l]:
            print("   - skipped %-24s %s (%s)" % (s["fact"], s["stem"][:60], s["reason"]))


def write_need(skipped_by_lec, path, chosen_by_lec=None):
    """Hashes of ranked items held back only because they are unreviewed (and, in --draft, the chosen unreviewed ones):
    judge these (tools/blind_review.py export --ids) and re-run."""
    hs = {s["hash"] for l in LECS for s in skipped_by_lec[l] if s.get("hash") and "none" in s["reason"]}
    hs |= {c["hash"] for l in LECS for c in (chosen_by_lec or {}).get(l, []) if c["state"] == "none"}
    hs = sorted(hs)
    open(path, "w").write("\n".join(hs) + ("\n" if hs else ""))
    print("wrote %d hashes needing review to %s" % (len(hs), path))


def main():
    uni = load_universe()
    rec = BR.load_records()
    chosen, skipped = {}, {}
    for l in LECS:
        chosen[l], skipped[l] = select(uni, rec, l, RANK[l], PER_LEC)
    print_selection(chosen, skipped)
    if "--need-review" in sys.argv:
        write_need(skipped, sys.argv[sys.argv.index("--need-review") + 1], chosen)
    ok = finish(chosen, SEED, OUT, REPORT, "Version 1: most likely",
                extra_report={"skipped_above_the_cut": skipped, "definite_promises": DEFINITE,
                              "not_definite": NOT_DEFINITE_NOTE})
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
