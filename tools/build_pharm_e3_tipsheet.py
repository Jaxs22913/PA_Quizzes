#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Pharmacology I Exam 3 tip sheet: the big adverse effect of each drug + how drugs work together.

Written 2026-12-02 from a classmate's read of the exam: "know the most prominent adverse effects of
the drugs and how some drugs work together, whether synergistic or antagonistic."

Every row cites a slide and carries `verify` strings that must appear on that slide
(pharm_e3_lib.slide_text); the page is NOT written if any is missing.

    python3 tools/build_pharm_e3_tipsheet.py
"""
import os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
from _pharm_ref_shell import page
import pharm_e3_lib as L
from build_pharm_e3_charts import EXTRA_CSS, KICK, COLORS, table

OUT = os.path.join(ROOT, "Pharmacology I Exam 3", "pharm-exam-3-big-effects-and-combos.html")

# ---------------------------------------------------------------- combinations
# (pair, what happens, why / what to do, lecture, slide, [verify])
SYNERGY = [
    ("Adenosine diphosphate (ADP) receptor blocker + aspirin<br><span class=g>clopidogrel, prasugrel, ticagrelor</span>",
     "<b>Synergistic</b> antiplatelet effect.",
     "Two different platelet pathways blocked at once (the P2Y12 receptor and cyclooxygenase), so more platelet inhibition, and more bleeding.",
     "L12", 22, ["Synergistic with ASA"]),
    ("Glycoprotein IIb/IIIa blocker + aspirin + heparin<br><span class=g>abciximab, eptifibatide</span>",
     "Given <b>together on purpose</b> in angioplasty and acute coronary events.",
     "Stacked antiplatelet and anticoagulant effect; bleeding is the main adverse effect of the combination.",
     "L12", 26, ["Angioplasty with ASA and heparin"]),
    ("Loop diuretic + aminoglycoside",
     "<b>Potentiates ototoxicity</b> (hearing loss).",
     "Both damage the ear; together the risk adds up.",
     "L9", 19, ["Aminoglycosides", "potentiates ototoxicity"]),
    ("Vancomycin + other nephrotoxic drugs",
     "<b>More nephrotoxicity</b>.",
     "Vancomycin is nephrotoxic, especially with other nephrotoxins (for example an aminoglycoside).",
     "L11", 29, ["nephrotoxins"]),
    ("Potassium-sparing diuretic + ACE (angiotensin-converting enzyme) inhibitor, angiotensin receptor blocker or potassium supplement",
     "<b>Hyperkalemia</b> (additive).",
     "Every one of them raises potassium. The slide says use caution.",
     "L9", 33, ["Caution with ACEI and Angiotensin blockers", "Caution with Potassium supplements"]),
    ("Sacubitril-valsartan + ACE (angiotensin-converting enzyme) inhibitor",
     "<b>Do not use together</b>.",
     "Allow a <b>36-hour washout</b> after the ACE inhibitor before starting sacubitril-valsartan.",
     "L9", 81, ["Don", "use along with ACE inhibitor", "36 hour washout"]),
    ("Digoxin + calcium channel blocker or beta blocker",
     "<b>Avoid</b> the combination.",
     "Digoxin already slows the ventricular rate and can induce heart block; verapamil, diltiazem and beta blockers slow the atrioventricular node too.",
     "L10", 44, ["Avoid calcium blockers"]),
    ("Bupropion + monoamine oxidase inhibitor (MAOI)",
     "<b>Avoid</b>.",
     "Use caution with noradrenergic antidepressants too (tricyclics, venlafaxine). Bupropion is also avoided in seizure disorders.",
     "L11", 105, ["patients taking MAOIs"]),
]
ON_PURPOSE = [
    ("Tuberculosis: isoniazid + rifampin + ethambutol + pyrazinamide",
     "Combination therapy for 2 months, then isoniazid + rifampin for 4.",
     "<b>Never a single agent in active disease</b>: that breeds resistance. Isoniazid alone only for prophylaxis.",
     "L11", 36, ["single agents in active disease"]),
    ("Chemotherapy combinations",
     "Combination therapy <b>minimizes resistance</b> and <b>minimizes toxic effects</b>.",
     "Supportive drugs (antiemetics, bone-marrow stimulants) are added to treat the toxicity.",
     "L13", 18, ["Minimizes resistance", "Minimizes toxic effects"]),
    ("Long-acting beta-2 agonist + inhaled corticosteroid<br><span class=g>formoterol/budesonide, formoterol/mometasone, salmeterol/fluticasone</span>",
     "Fixed combination inhalers (Symbicort, Dulera, Advair).",
     "One opens the airway, the other controls the inflammation.",
     "L11", 74, ["Salmeterol/fluticasone"]),
    ("Potassium-sparing diuretic + hydrochlorothiazide<br><span class=g>amiloride, triamterene</span>",
     "Most often used <b>in combination</b> with other diuretics or antihypertensives.",
     "Weak diuretics alone; paired with a thiazide that wastes potassium (Moduretic, Dyazide, Maxzide).",
     "L9", 32, ["Most often used in combination"]),
]
ANTAG = [
    ("NSAID (nonsteroidal anti-inflammatory drug) + loop diuretic",
     "<b>Blunts</b> the natriuretic and blood-pressure response.",
     "The diuretic works less well.",
     "L9", 19, ["blunt the natriuretic"]),
    ("NSAID (nonsteroidal anti-inflammatory drug) + thiazide diuretic",
     "<b>Blocks prostaglandins</b> and attenuates the natriuretic action.",
     "Same idea as the loops: the NSAID weakens the diuretic.",
     "L9", 29, ["attenuate natriuretic"]),
    ("Vitamin K (green leafy vegetables) + warfarin",
     "<b>Decreases</b> warfarin's action.",
     "Warfarin is a <b>vitamin K antagonist</b> (it blocks vitamin K epoxide reductase), so more vitamin K works against it.",
     "L12", 49, ["green leafy vegetables"]),
    ("Rifampin + many drugs",
     "<b>Induces</b> cytochrome P450 enzymes (CYP1A2, CYP2C9, CYP3A4), so the other drug's level falls.",
     "Lowers anticoagulants, contraceptives, chloramphenicol, digoxin, ketoconazole and theophylline.",
     "L11", 42, ["Induces P450 enzymes", "contraceptives"]),
    ("Loop diuretic + ACE (angiotensin-converting enzyme) inhibitor",
     "<b>Opposite effects on potassium</b>.",
     "The loop lowers potassium, the ACE inhibitor raises it: check the balance.",
     "L9", 56, ["potassium"]),
]
LEVELS = [
    ("Amiodarone + digoxin, warfarin, flecainide, phenytoin, procainamide",
     "<b>Increases</b> the levels of all five.",
     "Lower the other drug's dose; watch digoxin toxicity and bleeding.",
     "L10", 33, ["increases digoxin, warfarin, flecainide, phenytoin, procainamide"]),
    ("Loop or thiazide diuretic + digoxin",
     "<b>Increases digoxin toxicity</b>.",
     "The diuretic causes hypokalemia and hypomagnesemia, which cause arrhythmias on digoxin. Keep potassium <b>above 4.0 mEq/L</b>.",
     "L9", 29, ["Increase digitalis toxicity", "4.0"]),
    ("Loop diuretic + lithium",
     "Lithium clearance falls, so <b>lithium toxicity rises</b>.",
     "", "L9", 19, ["Lithium"]),
    ("Loop diuretic + warfarin",
     "<b>Compete for plasma protein binding</b>.",
     "More free warfarin.", "L9", 19, ["compete for plasma protein binding"]),
    ("Warfarin + CYP2C9 inhibitors, protein-binding displacers or antibiotics",
     "<b>Increases</b> warfarin's action (bleeding).",
     "Antibiotics kill gut bacteria, an important source of vitamin K. Liver disease and old age also raise its effect.",
     "L12", 49, ["CYP2C9 inhibition", "Protein binding interactions", "antibiotics"]),
    ("Methotrexate + drugs that displace it from albumin",
     "<b>Increases methotrexate toxicity</b>.",
     "Methotrexate is highly protein bound to albumin.",
     "L13", 34, ["drugs displacing it may increase toxicity"]),
    ("Quinidine + codeine or morphine",
     "Quinidine is a <b>CYP2D6 inhibitor</b>.",
     "The slide lists it as the clinical interaction.",
     "L10", 10, ["CYP 2D6 inhibitor"]),
]
REVERSAL = [
    ("Heparin (unfractionated)", "<b>Protamine sulfate</b> (binds heparin).", "", "L12", 37, ["protamine sulfate"]),
    ("Heparin-induced thrombocytopenia",
     "Stop heparin; give <b>lepirudin, argatroban or danaparoid</b>.",
     "<b>Avoid low molecular weight heparin and warfarin</b> until the thrombosis resolves.", "L12", 37, ["Argatroban", "Avoid LMW heparin and warfarin"]),
    ("Warfarin", "<b>Vitamin K1 (phytonadione)</b> when INR (international normalized ratio) is over 5.",
     "Serious bleeding at any INR: <b>fresh frozen plasma + vitamin K</b>.", "L12", 52, ["Phytonadione", "fresh frozen plasma"]),
    ("Dabigatran", "<b>Idarucizumab</b> (Praxbind), a monoclonal antibody against dabigatran.",
     "Clotting risk rises once it is given.", "L12", 55, ["Monoclonal antibody targeted against dabigatran"]),
    ("Apixaban, rivaroxaban (factor Xa inhibitors)", "<b>Andexanet alfa</b>; prothrombin complex concentrate (PCC) is also listed.",
     "Andexanet carries a black box for secondary thrombosis.", "L12", 59, ["reverse bleeding due to apixaban and rivaroxaban"]),
    ("Digoxin", "<b>Digoxin immune Fab</b>: binds digoxin more tightly than digoxin binds the sodium-potassium pump.",
     "Rapidly reverses toxicity.", "L9", 72, ["Rapidly reverse toxicity"]),
    ("Methotrexate", "<b>Leucovorin rescue</b> (folinic acid bypasses the dihydrofolate reductase block).",
     "Also sodium bicarbonate (alkalinizes urine) and glucarpidase (breaks methotrexate down; for renal failure).", "L13", 34, ["Leucovorin", "Glucarpidase"]),
    ("Doxorubicin and other anthracyclines", "<b>Dexrazoxane</b>: chelates iron, protects the heart.", "", "L13", 42, ["Dexrazoxane"]),
    ("Cyclophosphamide, ifosfamide", "<b>Mesna</b>: binds and inactivates acrolein (prevents hemorrhagic cystitis).",
     "Give with vigorous hydration.", "L13", 45, ["Mesna", "Binds to and inactivates acrolein"]),
    ("Isoniazid peripheral neuritis", "<b>Pyridoxine (vitamin B6)</b>.", "", "L11", 39, ["pyridoxine"]),
]

# ---------------------------------------------------------------- signature adverse effects
# (drug, the big one(s), also worth knowing, lecture, slide, [verify])
BIG = {
 "L9": [
  ("Loop diuretics<br><span class=g>furosemide, bumetanide</span>", "Hypokalemia, volume depletion, <b>ototoxicity</b>", "Hyperuricemia (gout), hyperglycemia, contraction alkalosis", "L9", 18, ["Ototoxicity"]),
  ("Thiazides<br><span class=g>hydrochlorothiazide</span>", "Hypokalemia, hyperuricemia, hyperglycemia", "Hypercalcemia (calcium is kept), raised LDL cholesterol", "L9", 27, ["Hypercalcemia"]),
  ("Potassium-sparing<br><span class=g>amiloride, triamterene</span>", "<b>Hyperkalemia</b>", "Triamterene: megaloblastic anemia", "L9", 33, ["Hyperkalemia", "Megaloblastic anemia"]),
  ("Spironolactone", "<b>Hyperkalemia</b>, <b>gynecomastia</b>", "Testicular atrophy, menstrual irregularities; eplerenone has less androgen effect", "L9", 38, ["Gynecomastia"]),
  ("Acetazolamide", "<b>Metabolic acidosis</b>", "The only diuretic that causes acidosis instead of alkalosis", "L9", 43, ["acidosis"]),
  ("ACE (angiotensin-converting enzyme) inhibitors", "<b>Dry cough</b>, <b>angioedema</b>, hyperkalemia", "Hypotension, kidney impairment", "L9", 56, ["Cough", "Angioedema"]),
  ("Digoxin", "GI first (anorexia, nausea), <b>yellow-green vision</b>, arrhythmias", "Toxicity is worse with <b>low potassium</b>, low magnesium, high calcium", "L9", 68, ["xanthopsia"]),
  ("Milrinone", "Ventricular arrhythmias, thrombocytopenia", "Long-term use raises mortality", "L9", 76, ["Thrombocytopenia"]),
  ("Ivabradine", "<b>Phosphenes</b> (flashes of light), bradycardia", "Atrial fibrillation", "L9", 80, ["phosphenes"]),
  ("Sacubitril-valsartan", "Hypotension, hyperkalemia, cough, renal insufficiency", "", "L9", 81, ["hypotension, hyperkalemia, cough"]),
  ("SGLT2 (sodium-glucose cotransporter 2) inhibitors", "<b>Genital fungal infections</b>, hypotension", "", "L9", 82, ["fungal"]),
 ],
 "L10": [
  ("All antiarrhythmics", "<b>Proarrhythmia</b>: every one can cause arrhythmias", "", "L10", 3, ["induce arrhythmias"]),
  ("Quinidine (IA)", "<b>Diarrhea</b> (30 to 50 percent), <b>cinchonism</b>, torsades", "Thrombocytopenia", "L10", 11, ["Cinchonism"]),
  ("Procainamide (IA)", "<b>Lupus-like syndrome</b>", "Worse in slow acetylators", "L10", 13, ["Lupus"]),
  ("Disopyramide (IA)", "<b>Anticholinergic</b> effects, heart failure", "", "L10", 15, ["antimuscarinic"]),
  ("Lidocaine (IB)", "<b>CNS toxicity</b>; <b>nystagmus is the early sign</b>", "Seizures", "L10", 19, ["Nystagmus"]),
  ("Flecainide (IC)", "<b>Increased mortality after myocardial infarction</b>", "", "L10", 23, ["mortality"]),
  ("Propranolol (II)", "<b>Bronchospasm</b>, heart block, heart failure", "Metoprolol: less bronchospasm (beta-1 selective)", "L10", 28, ["bronchospasm"]),
  ("Amiodarone (III)", "<b>Pulmonary fibrosis</b>, thyroid (hyper or hypo), <b>blue-gray skin</b>", "Corneal deposits, liver dysfunction, photosensitivity", "L10", 33, ["pulmonary fibrosis", "Blue-Grey skin"]),
  ("Dofetilide, sotalol (III)", "<b>Torsades de pointes</b> (QT prolongation)", "Sotalol: bronchospasm too", "L10", 34, ["Torsades"]),
  ("Verapamil, diltiazem (IV)", "Hypotension, edema", "Avoid in ventricular arrhythmias", "L10", 39, ["Hypotension, edema"]),
  ("Adenosine", "<b>Flushing</b>, chest burning; brief asystole", "", "L10", 42, ["Flushing"]),
  ("Magnesium sulfate", "Bradycardia, flushing; respiratory paralysis", "", "L10", 45, ["respiratory paralysis"]),
 ],
 "L11": [
  ("Aminoglycosides, vancomycin", "<b>Ototoxicity + nephrotoxicity</b>", "", "L11", 28, ["Ototoxicity"]),
  ("Imipenem/cilastatin", "<b>Seizures</b>", "", "L11", 25, ["Seizures"]),
  ("Isoniazid", "<b>Peripheral neuritis</b> (give B6), <b>hepatitis</b>", "Lupus-like syndrome", "L11", 39, ["Peripheral neuritis"]),
  ("Rifampin", "<b>Orange secretions</b>, <b>CYP450 induction</b>", "Hepatitis, flu-like syndrome", "L11", 42, ["orange"]),
  ("Ethambutol", "<b>Red-green color loss</b>, decreased visual acuity", "", "L11", 44, ["red-green"]),
  ("Pyrazinamide", "<b>Hepatitis</b>, <b>hyperuricemia</b>", "Given only the first 2 months", "L11", 45, ["hyperuricemic"]),
  ("Beta-2 agonists (albuterol, salmeterol)", "<b>Tachycardia, tremor</b>", "Hyperglycemia, insomnia", "L11", 71, ["Tremors"]),
  ("Inhaled corticosteroids", "<b>Oral thrush</b>", "Growth suppression in children at high dose", "L11", 73, ["candidiasis"]),
  ("Theophylline", "<b>Seizures and arrhythmias</b> above 20", "Narrow window: therapeutic 5 to 20", "L11", 84, ["convulsions"]),
  ("Ipratropium, tiotropium", "<b>Anticholinergic</b>: dry mouth, blurry vision", "", "L11", 87, ["dry"]),
  ("Omalizumab", "<b>Anaphylaxis</b>", "", "L11", 79, ["Anaphylaxis"]),
  ("Systemic corticosteroids", "<b>Adrenal suppression</b> (taper)", "Hyperglycemia, hypertension, myopathy, immunosuppression", "L11", 89, ["Adrenal"]),
  ("Varenicline", "Nausea; <b>neuropsychiatric</b> events", "", "L11", 107, ["Nausea"]),
 ],
 "L12": [
  ("Aspirin", "<b>GI bleeding</b>, peptic ulcer", "Irreversible: lasts the platelet's life (7 to 10 days)", "L12", 20, ["PUD", "bleeding"]),
  ("Clopidogrel", "Bleeding; <b>TTP</b> (thrombotic thrombocytopenic purpura, rare)", "Neutropenia", "L12", 23, ["TTP"]),
  ("Ticagrelor", "<b>Dyspnea</b>, raised uric acid, major bleeding", "", "L12", 25, ["Dyspnea"]),
  ("Glycoprotein IIb/IIIa blockers", "Bleeding, <b>thrombocytopenia</b>", "Abciximab is immunogenic", "L12", 26, ["Thrombocytopenia"]),
  ("Heparin", "Bleeding; <b>HIT at 5 to 10 days</b>", "Low molecular weight heparin: less bleeding, can still cause HIT", "L12", 37, ["5-10 days"]),
  ("Warfarin", "<b>Bleeding</b>; <b>skin necrosis</b> (protein C or S deficiency); <b>birth defects</b>", "Contraindicated in pregnancy", "L12", 52, ["Skin necrosis", "Birth defects"]),
  ("Dabigatran", "Bleeding, <b>gastritis/dyspepsia</b>", "", "L12", 54, ["Gastritis"]),
  ("Rivaroxaban, apixaban, edoxaban", "Bleeding, GI upset", "", "L12", 56, ["GI upset"]),
  ("Epoetin, darbepoetin", "<b>Black box</b>: death, MI, stroke, VTE; some cancers", "Hypertension", "L12", 62, ["Hypertension"]),
  ("Oral iron", "<b>Constipation</b>, <b>black stools</b>", "", "L12", 65, ["Constipation"]),
 ],
 "L13": [
  ("All traditional chemotherapy", "<b>Myelosuppression</b>: the most common dose-limiting effect", "Alopecia, mucositis, GI ulceration", "L13", 81, ["most common dose-limiting"]),
  ("Methotrexate", "Myelosuppression, <b>renal toxicity</b> (precipitates in tubules), hepatotoxicity", "", "L13", 34, ["Renal toxicity"]),
  ("Fluorouracil, capecitabine", "<b>Hand-foot syndrome</b>", "Diarrhea, mucositis", "L13", 31, ["Hand"]),
  ("Cytarabine", "<b>Cerebellar syndrome</b> (high doses), conjunctivitis", "", "L13", 29, ["erebellar"]),
  ("Paclitaxel", "<b>Peripheral neuropathy</b>, hypersensitivity", "Docetaxel: fluid retention", "L13", 36, ["neurotoxicity"]),
  ("Vincristine", "<b>Neurotoxicity</b>, constipation / paralytic ileus", "Vinblastine: myelosuppression instead", "L13", 37, ["paralytic ileus"]),
  ("Doxorubicin (anthracyclines)", "<b>Cardiomyopathy / heart failure</b>, <b>red urine</b>", "Lifetime max dose, baseline echo; strong vesicant", "L13", 42, ["Cardiomyopathy", "Red discoloration"]),
  ("Irinotecan", "<b>Diarrhea</b>", "", "L13", 43, ["iarrhea"]),
  ("Cyclophosphamide, ifosfamide", "<b>Hemorrhagic cystitis</b> (acrolein)", "Ifosfamide: encephalopathy", "L13", 45, ["hemorrhagic cystitis"]),
  ("Cisplatin", "<b>Nephrotoxicity</b>, <b>ototoxicity</b>", "Severe nausea and vomiting", "L13", 47, ["Nephrotoxicity", "Ototoxicity"]),
  ("Busulfan", "<b>Pulmonary fibrosis</b>", "Seizures", "L13", 49, ["fibrosis"]),
  ("Tamoxifen", "<b>DVT/PE</b>, <b>endometrial cancer</b>, hot flashes", "Good for bone and cholesterol", "L13", 55, ["endometrial"]),
  ("Leuprolide, goserelin", "Hot flashes, impotence, gynecomastia", "", "L13", 61, ["Impotence"]),
  ("Bevacizumab", "<b>Severe hypertension</b>, proteinuria", "Heart failure", "L13", 71, ["proteinuria"]),
  ("Rituximab, alemtuzumab", "<b>Infusion reactions</b>; alemtuzumab: opportunistic infections", "", "L13", 70, ["opportunistic infections"]),
  ("Aldesleukin (interleukin 2)", "<b>Capillary leak syndrome</b>", "", "L13", 77, ["apillary leak"]),
 ],
}


def check():
    bad = []
    rows = SYNERGY + ON_PURPOSE + ANTAG + LEVELS + REVERSAL + [r for v in BIG.values() for r in v]
    for r in rows:
        lec, sl, ver = r[-3], r[-2], r[-1]
        txt = L.norm(L.slide_text(lec, sl))
        for v in ver:
            if L.norm(v) not in txt:
                bad.append("%s slide %d: %r not found | %s" % (lec, sl, v, r[0][:50]))
    return bad, len(rows)


def src(lec, sl):
    return '<td class="sl">%s<br><span class="g">slide %d</span></td>' % (lec, sl)


def combo_table(rows):
    hdr = [("Drugs", ' class="dn-h"'), ("What happens", ""), ("Why / what to do", ""), ("Source", ' class="sl-h"')]
    return table(hdr, ['<tr><td class="dn">%s</td><td class="ct">%s</td><td class="ct">%s</td>%s</tr>' % (a, b, c, src(l, s)) for a, b, c, l, s, _ in rows])


def sec(sid, color, title, tag, inner, note=""):
    return ('<section id="%s"><div class="shead"><span class="dot" style="background:%s"></span><h2>%s <span class="tag">%s</span></h2></div>%s%s</section>'
            % (sid, color, title, tag, note, inner))


def main():
    bad, n = check()
    if bad:
        print("\n".join(bad)); sys.exit("slide check failed: %d missing -- page not written" % len(bad))
    print("slide check: %d rows, every verify string found on its slide" % n)
    secs = [
        sec("synergy", "#1f5d3a", "Synergistic or additive: they add up", "%d" % len(SYNERGY), combo_table(SYNERGY),
            '<div class="note">Two drugs pushing the <b>same</b> direction. Usually the exam point is the shared adverse effect (bleeding, ototoxicity, hyperkalemia) or &ldquo;do not combine.&rdquo;</div>'),
        sec("antagonistic", "#b3261e", "Antagonistic: one works against the other", "%d" % len(ANTAG), combo_table(ANTAG),
            '<div class="note">One drug <b>blunts</b> the other, or speeds up its breakdown so its level falls.</div>'),
        sec("levels", "#a24d0d", "One drug raises the other's level or toxicity", "%d" % len(LEVELS), combo_table(LEVELS)),
        sec("reversal", "#7a4b9a", "Reversal agents and antidotes", "%d" % len(REVERSAL), combo_table(REVERSAL),
            '<div class="note">The deliberate antagonist: the drug that undoes the first one. Pair them in both directions (&ldquo;protamine reverses ___&rdquo;).</div>'),
        sec("purpose", "#3a6ea5", "Combined on purpose", "%d" % len(ON_PURPOSE), combo_table(ON_PURPOSE)),
    ]
    hdr = [("Drug or class", ' class="dn-h"'), ("The big one", ""), ("Also worth knowing", ""), ("Source", ' class="sl-h"')]
    for lec, rows in BIG.items():
        secs.append(sec("big-" + lec.lower(), COLORS[lec],
                        "Big adverse effects: Lecture %d, %s" % (L.LECTURES[lec]["n"], L.LECTURES[lec]["title"]), "%d drugs" % len(rows),
                        table(hdr, ['<tr><td class="dn">%s</td><td class="ct">%s</td><td class="ct">%s</td>%s</tr>' % (a, b, c, src(l, s)) for a, b, c, l, s, _ in rows])))
    toc = ('<a href="#synergy">Synergistic</a><a href="#antagonistic">Antagonistic</a><a href="#levels">Raises levels</a>'
           '<a href="#reversal">Reversal agents</a><a href="#purpose">Combined on purpose</a>'
           + "".join('<a href="#big-%s">Big effects L%d</a>' % (l.lower(), L.LECTURES[l]["n"]) for l in BIG))
    notes = ('<div class="note"><b>Why this page exists.</b> A classmate who saw the exam said it is straightforward: know each drug&rsquo;s '
             '<b>most prominent adverse effects</b> and how drugs <b>work together</b>, synergistic or antagonistic. The combinations come first, then '
             'one row per drug with the adverse effect to know cold. Every row is checked against the slide it cites. For every adverse effect, see the full Side Effects chart.</div>')
    html = page(title="Big Effects &amp; Drug Combos &mdash; Pharmacology I Exam 3 (Class of 2028)", kicker=KICK,
                h1="Big Adverse Effects &amp; Drug Combinations",
                sub="How Exam 3 drugs work together (synergistic, antagonistic, level-raising, reversal agents), then the one adverse effect to know for each drug.",
                legend="", notes=notes, toc=toc, body=EXTRA_CSS + "\n".join(secs),
                footer_note="Every row is checked against its slide by <code>tools/build_pharm_e3_tipsheet.py</code> before this page is written.")
    open(OUT, "w", encoding="utf-8").write(html)
    print("wrote", os.path.relpath(OUT, ROOT), len(html) // 1024, "KB")


if __name__ == "__main__":
    main()
