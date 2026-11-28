# -*- coding: utf-8 -*-
"""Pharmacology I Exam 3 study guide -- section 4, Lecture 12 (Hematologic Medications).

Imported by build_pharm_e3_guide.py.

SOURCES
  Facts   "Hematologic Medications.pptx" (67 slides; Adam Wood, Pharm.D., DABAT). `python3 tools/pharm_e3_lib.py dump L12`
          prints the slide text. The deck has NO speaker notes. Every slide was rendered at 1920 px and viewed; the picture
          slides were read by eye into tools/pharm_e3/ocr.json under "L12" (5, 9, 10, 13/16, 14, 17, 30, 31, 34, 40, 44, 45,
          49). Slides 17, 30 and 31 are embedded drawings (vector EMF) that the deck render leaves blank; they were drawn
          with tools/emf_render.py.
  Figures tools/extract_pharm_e3_l12_figures.py (l12-fig-01 to l12-fig-09; it says what was left out and why). None
          shows a dose.
  Weight  Dr. Wood's live stream of 2026-11-17 (1:30:21). Star quotes were taken from the YouTube caption track and are
          reconciled against the Whisper transcript by the coordinator (tools/pharm_e3/wood.json). A star sets weight
          and adds no fact the slides lack.

CORRECTIONS ALOUD (keyed as said): the target INR (slide 50 prints 2-3.5; he said 2 to 3 for most patients, 2.5 to 3.5
for higher-risk patients, and told the class to star it) and ticagrelor's "Hepatic activation" (slide 25; he struck it
out live: it is not a prodrug; the loading dose stays). NO DOSES: the aspirin milligram figure (slide 15) and the
edoxaban dose cut (slide 58) are left out.
"""

TOC = '''  <a class="top-link" href="#hematologic">4 &middot; Hematologic Drugs</a>
  <a href="#hm-hemostasis">4.1 Objectives 1&ndash;2 &mdash; Hemostasis and how platelets are activated</a>
  <a href="#hm-aspirin">4.2 Objectives 1&ndash;6 &mdash; Aspirin and the other anti-inflammatories</a>
  <a href="#hm-adp">4.3 Objectives 1&ndash;9 &mdash; Adenosine diphosphate (P2Y12) receptor blockers</a>
  <a href="#hm-gp">4.4 Objectives 1&ndash;6 &mdash; Glycoprotein IIb/IIIa blockers</a>
  <a href="#hm-cascade">4.5 Objectives 2 and 9 &mdash; The coagulation cascade and the natural anticoagulants (with a memory aid)</a>
  <a href="#hm-heparin">4.6 Objectives 1&ndash;9 &mdash; Unfractionated heparin and heparin-induced thrombocytopenia</a>
  <a href="#hm-lmwh">4.7 Objectives 1&ndash;9 &mdash; Low molecular weight heparins and fondaparinux</a>
  <a href="#hm-dti">4.8 Objectives 1&ndash;4 &mdash; Direct thrombin inhibitors</a>
  <a href="#hm-warfarin">4.9 Objectives 1&ndash;10 &mdash; Warfarin</a>
  <a href="#hm-doac">4.10 Objectives 1&ndash;9 &mdash; The oral anticoagulants and their reversal agents</a>
  <a href="#hm-anemia">4.11 Objectives 1&ndash;10 &mdash; Anemia: erythropoiesis stimulating agents and iron</a>
  <a href="#hm-summary">4.12 Objectives 4 and 8&ndash;10 &mdash; Labs, antidotes, interactions, monitoring and patient education</a>'''


def star(at, quote, takeaway):
    return ('''
  <div class="prof-flag"><span class="prof-flag-label">&#9733; Professor emphasized</span>
    <p style="margin-top:2px">At %s of the recording: <em>&ldquo;%s&rdquo;</em></p>
    <p>%s</p>
  </div>
''' % (at, quote, takeaway))


def figx(src, w, h, alt, cap, cite, maxw=None):
    """A cited figure from tools/extract_pharm_e3_l12_figures.py, with its size and an optional width cap."""
    style = ' style="max-width:%dpx"' % maxw if maxw else ""
    return ('''
  <figure class="fig l12fig"%s><img src="pharm-e3-images/%s" loading="lazy" width="%d" height="%d" alt="%s"><figcaption>%s <span class="cite">Hematologic Medications.pptx, %s</span></figcaption></figure>
''' % (style, src, w, h, alt, cap, cite))


BODY = '''
<style>
  figure.l12fig{margin:14px 0 16px;max-width:640px}
  figure.l12fig img{display:block;width:100%;height:auto;border:1px solid var(--line);border-radius:8px;background:#fff}
  figure.l12fig figcaption{font-size:.86rem;line-height:1.45;color:var(--soft);margin-top:6px}
  figure.l12fig .cite{display:block;font-size:.78rem;opacity:.85;margin-top:2px}
</style>
<section class="deck" id="hematologic">
  <h2 class="deck-title">4 &middot; Hematologic Drugs</h2>
  <p class="lecturer">Adam Wood, Pharm.D., DABAT</p>
  <div class="io-box">
    <h3>Instructional Objectives</h3>
    <ol>
      <li>Identify hematologic drug classes and commonly used hematologic drugs.</li>
      <li>Describe the molecular mechanism of action of hematologic drugs.</li>
      <li>Identify indications for commonly used hematologic drugs.</li>
      <li>Describe absorption, distribution, metabolism, and excretion of hematologic drugs.</li>
      <li>Summarize side effects and toxic manifestations of hematologic drugs.</li>
      <li>Describe adverse effects of hematologic drugs.</li>
      <li>Identify contraindications for hematologic drugs.</li>
      <li>Discuss potential drug-drug, drug-food, and drug-herb interactions with hematologic drugs.</li>
      <li>List commonly used protocols and patient monitoring for hematologic drugs.</li>
      <li>Outline appropriate patient education for hematologic drugs.</li>
    </ol>
  </div>
  <p>The classes (Objective 1): <strong>antiplatelet agents</strong> (aspirin and the other nonsteroidal anti-inflammatory drugs, the
  adenosine diphosphate receptor blockers, the glycoprotein IIb/IIIa blockers), <strong>anticoagulants</strong> (unfractionated heparin, the low
  molecular weight heparins, fondaparinux, the direct thrombin inhibitors, warfarin and the oral anticoagulants), their <strong>reversal
  agents</strong>, and the <strong>anemia drugs</strong> (erythropoiesis stimulating agents and iron). Sections 4.1 to 4.11 take them in deck
  order; 4.12 gathers absorption and elimination, interactions, monitoring and patient education.</p>

  <div class="callout"><strong>The fourth of five lectures in Exam 3.</strong> Dr. Wood delivered Lecture 12 live on November 17, 2026
  (67 slides; the stream runs 1 hour 30 minutes). Platelets first, then the clotting cascade and the anticoagulants, then anemia.
  He calls these drugs <strong>chainsaws</strong>: very useful, and very easy to hurt someone with (19:17).</div>

  <div class="callout"><strong>What he stresses, and what he said he will not test.</strong> (Times are from the recording.)
  <ul>
    <li><strong>Which lab goes with which drug.</strong> &ldquo;You need to know which labs go with which drugs. That&rsquo;s going to be an important thing I will highlight and very likely to be on the test&rdquo; (32:44; again 37:16). For the test: <strong>aPTT for unfractionated heparin, anti-factor Xa for the low molecular weight heparins</strong> (52:07, &ldquo;I&rsquo;m not going to trick you&rdquo;), <strong>INR for warfarin</strong> (4.12).</li>
    <li><strong>The target INR</strong>: &ldquo;star this, underline it&rdquo; (1:12:07): <strong>2 to 3 for most patients</strong> (the slide prints 2-3.5; see 4.9).</li>
    <li><strong>Every antidote</strong> (41:33): protamine, vitamin K1, fresh frozen plasma, idarucizumab, prothrombin complex concentrate, andexanet alfa.</li>
    <li><strong>Synergy needs two different mechanisms</strong> (21:10, 30:15): an adenosine diphosphate blocker or a glycoprotein IIb/IIIa blocker with aspirin, yes; two drugs of the same class, no.</li>
    <li><strong>Factors X and II</strong> (&ldquo;10 and 2 on the steering wheel&rdquo;) are the two clotting factors to know (33:57).</li>
    <li><strong>Not tested, in his words:</strong> the whole clotting flowchart (4:22, &ldquo;I&rsquo;m not having you memorize this exact entire flowchart&rdquo;); which drug is a prodrug (26:30, &ldquo;I don&rsquo;t really care to know that&rdquo;); doses.</li>
    <li><strong>Slide points he corrected aloud:</strong> the target INR (slide 50) and ticagrelor&rsquo;s &ldquo;hepatic activation&rdquo; (slide 25: &ldquo;not true&hellip; like control strike that out&rdquo;, 26:16; ticagrelor is not a prodrug, the loading dose stays).</li>
  </ul></div>
'''

# ------------------------------------------------------------------------------------------------- 4.1 hemostasis
BODY += '''
  <h3 class="sub" id="hm-hemostasis">4.1 &middot; Objectives 1&ndash;2 &mdash; Hemostasis and how platelets are activated</h3>

  <p><strong>The balance [slide 4].</strong> Blood must <strong>stay fluid inside vessels</strong>, <strong>clot quickly at a vascular injury</strong>,
  and, if thrombi form, <strong>re-establish fluidity</strong>.</p>

  <p><strong>Four steps [slide 5].</strong></p>
  <ol>
    <li><strong>Vasospasm</strong> &mdash; local mediators (thromboxane A2).</li>
    <li><strong>Platelet plug</strong> &mdash; collagen and mediators.</li>
    <li><strong>Fibrin clot</strong> &mdash; tissue factors (prothrombin &rarr; thrombin; fibrinogen &rarr; fibrin).</li>
    <li><strong>Fibrinolysis</strong> &mdash; plasmin (plasminogen &rarr; plasmin; fibrin &rarr; split products).</li>
  </ol>
''' + figx("l12-fig-01.jpg", 628, 1135,
           "A vessel drawn four times down the page: injury with bleeding, then 1 vasospasm, 2 platelet plug formation (platelet adherence and aggregation), 3 fibrin clot formation (prothrombin to thrombin, fibrinogen to fibrin), 4 fibrinolysis (plasminogen to plasmin, fibrin to split products).",
           "The four steps of hemostasis: <strong>vasospasm, platelet plug, fibrin clot, fibrinolysis</strong>.", "slide 5", 300) + '''

  <p><strong>The injured vessel [slide 6].</strong> Three things start at once: <strong>tissue thromboplastin</strong> is released (activating the
  <strong>extrinsic</strong> pathway), <strong>collagen is exposed</strong> (activating factor XII and the <strong>intrinsic</strong> pathway, and making
  platelets adhere and release adenosine diphosphate (ADP), thromboxane A2 and prostaglandin H2), and the vessel <strong>constricts</strong>
  (serotonin; diminished flow). Thrombin makes fibrin; aggregated platelets make the plug; together they form a <strong>stable fibrin-platelet
  plug</strong> that blocks the hole, which plasmin later breaks into split products.</p>

  <p><strong>Why blood stays fluid [slides 7 and 8].</strong></p>
  <ul>
    <li><strong>Endothelial surfaces</strong>: smooth, with a glycocalyx (mucopolysaccharide) layer and <strong>thrombomodulin</strong>, which binds thrombin;
    the complex <strong>activates protein C, which inactivates factors V and VIII</strong>.</li>
    <li><strong>Antithrombin III</strong> circulates and binds and inactivates thrombin.</li>
    <li><strong>Heparin</strong> (from mast cells) binds antithrombin III and <strong>activates it 100- to 1000-fold</strong> to inactivate factors XII, XI, X and IX.</li>
    <li><strong>Prostacyclin (PGI2) inhibits</strong> platelet activation; <strong>thromboxane A2 (TXA2) stimulates</strong> it.</li>
    <li><strong>Plasmin digests fibrin</strong> and inactivates factors V, VIII and XII. About 50 known factors push coagulation one way or the other.</li>
  </ul>

  <p><strong>Platelet activation [slides 11 and 12].</strong></p>
  <ul>
    <li>Collagen is exposed. <strong>Glycoprotein Ib binds von Willebrand factor</strong>; collagen binds glycoprotein Ia/IIa; the platelet releases <strong>thromboxane A2 and ADP</strong>.</li>
    <li>ADP and thromboxane A2 change the platelet&rsquo;s shape, <strong>exposing glycoprotein IIb/IIIa</strong>.</li>
    <li><strong>Fibrinogen binds glycoprotein IIb/IIIa, cross-linking the platelet plug.</strong></li>
    <li><strong>Thrombin</strong> acts on the PAR1 and PAR4 receptors; <strong>ADP</strong> acts on the <strong>P2Y1 and P2Y12</strong> receptors. Both activate platelets.</li>
  </ul>
''' + figx("l12-fig-02.jpg", 929, 693,
           "Line drawing: a resting platelet; plaque rupture and platelet adhesion through von Willebrand factor; agonists released and platelet activation with glycoprotein IIb-IIIa expression; fibrinogen bridging activated platelets in platelet aggregation.",
           "Adhesion (von Willebrand factor), activation (glycoprotein IIb/IIIa is expressed) and aggregation (<strong>fibrinogen bridges</strong> one platelet to the next).", "slide 10", 560) + figx("l12-fig-03.jpg", 940, 613,
           "A platelet ringed by its agonists (epinephrine, platelet activating factor, thrombin, ADP, thromboxane A2, vasopressin, collagen, serotonin). Ticlopidine and clopidogrel block the ADP receptor, aspirin blocks the thromboxane A2 input, and glycoprotein IIb/IIIa receptor antagonists block the fibrinogen bridge between two platelets.",
           "Where the antiplatelet drugs act: <strong>clopidogrel at the ADP (P2Y1/P2Y12) receptor</strong>, <strong>aspirin on thromboxane A2 (through COX-1)</strong>, and the <strong>glycoprotein IIb/IIIa receptor antagonists</strong> on the fibrinogen bridge. The slide adds labels for thrombin&rsquo;s PAR1/PAR4 receptors and von Willebrand factor&rsquo;s glycoprotein Ib.", "slides 13 and 16", 600) + figx("l12-fig-04.jpg", 826, 267,
           "Two electron micrographs: smooth disc-shaped platelets before activation, and spiky clumped platelets after activation.",
           "Platelets <strong>before</strong> and <strong>after</strong> activation.", "slide 14", 560) + star("4:22", "I&rsquo;m not having you memorize this exact entire flowchart, but I just wanted you to kind of have an appreciation for just how complex the system is",
           "Learn where each drug acts, not the whole diagram.")

# ------------------------------------------------------------------------------------------------- 4.2 aspirin
BODY += '''
  <h3 class="sub" id="hm-aspirin">4.2 &middot; Objectives 1&ndash;6 &mdash; Aspirin and the other anti-inflammatories</h3>

  <p><strong>Aspirin [slides 15 and 18].</strong></p>
  <ul>
    <li><strong>Irreversibly acetylates the cyclooxygenase (COX) enzymes</strong>, both COX-1 and COX-2.</li>
    <li>Through COX-1 it <strong>blocks thromboxane A2 for the life of the platelet (7 to 10 days)</strong>; a platelet has no nucleus to make new enzyme.</li>
    <li>Through COX-2 it <strong>partially blocks prostacyclin (PGI2)</strong>; COX-2 is expressed in endothelial cells and with inflammation, and human prostacyclin comes from endothelial COX-2.</li>
    <li>COX is maximally inhibited at a low daily amount; <strong>higher doses inhibit prostacyclin, which limits the antiplatelet benefit</strong>. (The figure itself is a dose and is not tested.)</li>
    <li><strong>COX-2 inhibitors block prostacyclin and not thromboxane A2</strong>: the anti-clotting signal is lost while the pro-clotting signal stays.</li>
  </ul>
''' + figx("l12-fig-05.jpg", 1400, 952,
           "Flow diagram: membrane phospholipids, by phospholipase A, to arachidonic acid; by cyclooxygenase to PGG2 and PGH2; then four branches: thromboxane A2 (increased platelet aggregation, vasoconstriction), prostacyclin I2 (decreased platelet aggregation, increased renal blood flow, vasodilation, decreased gastric acid), prostaglandin E2 (increased renal blood flow, vasodilation, natriuresis, decreased gastric acid), prostaglandin F2 alpha (contracts the uterus, vasoconstriction, bronchoconstriction).",
           "The cyclooxygenase pathway: <strong>thromboxane A2 raises platelet aggregation</strong>; <strong>prostacyclin lowers it</strong> and protects the stomach.", "slide 17") + '''

  <p><strong>The other nonsteroidal anti-inflammatory drugs (NSAIDs) [slide 19].</strong> They are <strong>reversible</strong> COX inhibitors with
  <strong>very little platelet-inhibiting activity</strong>, and the effect ends when the drug is gone:</p>
  <table>
    <tr><th>Drug</th><th>How long COX is inhibited [slide 19]</th></tr>
    <tr><td>Aspirin</td><td><strong>7 to 10 days</strong> (irreversible)</td></tr>
    <tr><td>Ibuprofen, diflunisal</td><td>24 hours</td></tr>
    <tr><td>Naproxen, diclofenac, indomethacin</td><td>48 hours</td></tr>
    <tr><td>Piroxicam</td><td>72 hours</td></tr>
  </table>

  <p><strong>Side effects [slide 20].</strong> <strong>Gastrointestinal</strong>: dyspepsia, gastroesophageal reflux disease, peptic ulcer disease,
  <strong>gastrointestinal bleeding</strong>; <strong>bruising in up to 40 percent</strong> of patients.</p>
''' + star("11:29", "If you notice, I&rsquo;m not referring to all NSAIDs because at the end of the day, aspirin and NSAIDs, they do the same",
           "<mark class=\"prof-highlight\">Same enzyme, different grip: aspirin is irreversible (7 to 10 days); the others let go within days</mark> [slides 15 and 19].")

# ------------------------------------------------------------------------------------------------- 4.3 ADP blockers
BODY += '''
  <h3 class="sub" id="hm-adp">4.3 &middot; Objectives 1&ndash;9 &mdash; Adenosine diphosphate (P2Y12) receptor blockers</h3>

  <p><strong>Mechanism [slide 21].</strong> They <strong>block ADP binding to its platelet receptors</strong>. The <strong>P2Y1</strong> receptor pathway
  causes shape change and aggregation; the <strong>P2Y12</strong> receptor inhibits the cyclic adenosine monophosphate (cAMP)-induced inhibition of
  platelet activation. <strong>Both receptor types are needed for complete activation, so blocking one limits it.</strong> The result also
  interferes with fibrinogen binding to glycoprotein IIb/IIIa and with von Willebrand factor binding.</p>

  <p><strong>The class [slide 22].</strong> <strong>Clopidogrel (Plavix), ticagrelor (Brilinta), prasugrel (Effient).</strong></p>
  <ul>
    <li>Concentration-dependent inhibition of platelet activation.</li>
    <li><strong>Delayed: 2 to 3 days to a clinical effect, maximal at 8 to 11 days</strong>, so a <strong>loading dose</strong> is used when the effect is needed now (a patient going to the catheterization laboratory).</li>
    <li><strong>Synergistic with aspirin.</strong></li>
    <li><strong>Indications: prevent stroke, myocardial infarction, peripheral artery disease events, and clots with angioplasty.</strong></li>
  </ul>

  <table>
    <tr><th>Drug</th><th>What to know</th><th>Adverse effects</th></tr>
    <tr><td><strong>Clopidogrel</strong> [slide 23]</td><td>Binds the P2Y12 receptor; hepatic activation; loading dose; synergistic with aspirin</td><td>Hemorrhage, neutropenia, <strong>thrombotic thrombocytopenic purpura</strong> (rare), nausea, vomiting, diarrhea, rash</td></tr>
    <tr><td><strong>Prasugrel</strong> [slide 24]</td><td>P2Y12; <strong>recommended over clopidogrel because it inhibits platelets more</strong></td><td><strong>Hypertension</strong>, headache, <strong>hyperlipidemia</strong>, bleeding risk</td></tr>
    <tr><td><strong>Ticagrelor</strong> [slide 25]</td><td>P2Y12; has an active metabolite; loading dose; also recommended over clopidogrel</td><td><strong>Increased uric acid</strong>, major bleeding, <strong>dyspnea</strong></td></tr>
  </table>
  <p>Slide 25 also lists &ldquo;hepatic activation&rdquo; for ticagrelor; he struck that line out in the recording (it is not a prodrug; the loading
  dose stands). The slides give percentages for each adverse effect; the effect, not the number, is what to know.</p>
''' + star("21:10", "So there might be a question like that that says which of these following combinations would have synergistic antiplatelet effects. And so I put something like clopidogrel and ticagrelor, that&rsquo;s not going to be a good option because those both do the same thing. They&rsquo;re both ADP blockers.",
           "<mark class=\"prof-highlight\">Synergy = two different mechanisms</mark>: an ADP receptor blocker with aspirin adds up [slide 22]; two ADP receptor blockers together do not.") + star("26:25", "usually I wouldn&rsquo;t like spend a lot of time on the tests asking like which one of these is a prodrug. Like I don&rsquo;t really care to know that.",
           "Prodrug status is not the point; the ticagrelor uric acid rise and the prasugrel and ticagrelor preference over clopidogrel are.")

# ------------------------------------------------------------------------------------------------- 4.4 GP IIb/IIIa
BODY += '''
  <h3 class="sub" id="hm-gp">4.4 &middot; Objectives 1&ndash;6 &mdash; Glycoprotein IIb/IIIa blockers</h3>

  <p>All three are <strong>intravenous infusions</strong> that stop fibrinogen cross-linking platelets at glycoprotein IIb/IIIa.</p>
  <table>
    <tr><th>Drug</th><th>What it is and how it is used</th><th>Adverse effects</th></tr>
    <tr><td><strong>Abciximab (ReoPro)</strong> [slide 26]</td><td>Monoclonal antibody infusion (half-life 30 minutes); <strong>immediate onset; stays bound 18 to 24 hours after the infusion stops</strong>; expensive. <strong>Angioplasty with aspirin and heparin, to prevent restenosis.</strong></td><td>Bleeding, thrombocytopenia; <strong>immunogenic</strong>: some patients develop antibodies, so repeated use is questionable</td></tr>
    <tr><td><strong>Eptifibatide (Integrilin)</strong> [slide 27]</td><td><strong>Peptide</strong> inhibitor of fibrinogen binding; infusions up to 96 hours, with aspirin and heparin; <strong>acute coronary events and angioplasty</strong></td><td>Bleeding, thrombocytopenia; <strong>less immunogenic</strong></td></tr>
    <tr><td><strong>Tirofiban (Aggrastat)</strong> [slide 28]</td><td><strong>Non-peptide</strong> inhibitor; <strong>renal elimination</strong>; infusion used with heparin</td><td>Bleeding, <strong>bradycardia</strong>, dizziness</td></tr>
  </table>
  <p>Slide 26 calls abciximab a &ldquo;humanized&rdquo; monoclonal antibody, while the oncology deck teaches that a <em>-ximab</em> name means
  chimeric; no question turns on which it is.</p>
''' + star("30:15", "if I ask you which of these combinations of drugs provide synergy and I said tirofiban plus eptifibatide&hellip; those would not be good synergies because they&rsquo;re both doing the same thing. They block the 2B3A linkage. So instead, if I said something like aspirin plus tirofiban. That is a good combination because they&rsquo;re different mechanisms.",
           "<mark class=\"prof-highlight\">Two glycoprotein IIb/IIIa blockers: no synergy. A glycoprotein IIb/IIIa blocker plus aspirin: synergy.</mark>")

# ------------------------------------------------------------------------------------------------- 4.5 cascade
BODY += '''
  <h3 class="sub" id="hm-cascade">4.5 &middot; Objectives 2 and 9 &mdash; The coagulation cascade and the natural anticoagulants</h3>

  <p><strong>Two ways in, one way out [slides 30 and 31].</strong> The <strong>intrinsic system</strong> (glass, charged surfaces) runs XII &rarr; XI &rarr; IX
  (with VIII) and is measured by the <strong>activated partial thromboplastin time (aPTT)</strong>. The <strong>extrinsic system</strong> (tissue factor,
  thromboplastin) runs through VII and is measured by the <strong>prothrombin time (PT)</strong>. Both feed the <strong>common pathway</strong>:
  <strong>X &rarr; Xa</strong> (with V), which turns <strong>prothrombin (II) into thrombin (IIa)</strong>, which turns fibrinogen into fibrin; factor XIIIa makes
  it stable fibrin.</p>
  <p><strong>The natural anticoagulants [slide 31].</strong> <strong>Antithrombin III</strong> inactivates XIa, IXa, Xa and thrombin; <strong>tissue factor
  pathway inhibitor (TFPI)</strong> acts on VIIa and Xa; <strong>proteins C and S</strong> act on VIIIa and Va; <strong>thrombomodulin</strong> binds thrombin.</p>
''' + figx("l12-fig-06.jpg", 1200, 1603,
           "The coagulation cascade. Intrinsic system in red (XII, XI, IX, VIII, labeled aPTT), extrinsic system in blue (tissue factor, VII, labeled PT), common pathway in purple (X to Xa with V, prothrombin II to thrombin IIa, fibrinogen I to fibrin Ia, XIII to XIIIa, stable fibrin). Boxes for antithrombin III, TFPI, protein C and S and thrombomodulin with dashed arrows to the factors they inhibit.",
           "The cascade with its brakes: <strong>intrinsic (aPTT)</strong>, <strong>extrinsic (PT)</strong>, the <strong>common pathway through Xa and thrombin</strong>, and antithrombin III, tissue factor pathway inhibitor, proteins C and S and thrombomodulin.", "slide 31 (slide 30 is the same cascade without the inhibitors)", 520) + star("33:57", "what are the two most important clotting factors to know out of this whole cascade? Think about where your hands are supposed to be at when you&rsquo;re driving a car&hellip; It&rsquo;s on the steering wheel. It&rsquo;s on 10 and two.",
           "<mark class=\"prof-highlight\">Factors X and II (thrombin)</mark>: inhibit either and fibrin cannot form. Every anticoagulant in this lecture hits one or both.") + '''

  <div class="callout"><strong>Memory aid &mdash; driving the anticoagulant car.</strong> Wood&rsquo;s own picture is the steering wheel: hands at
  <strong>10 and 2</strong> = <strong>factors X and II</strong>, the two the drugs grab. Keep the car:
  <ul>
    <li><strong>The steering grip</strong> is what the drug blocks: heparin grips both hands (IIa and Xa equally); low molecular weight heparin and fondaparinux mostly the 10 o&rsquo;clock hand (Xa); the direct thrombin inhibitors and dabigatran the 2 o&rsquo;clock hand (IIa); rivaroxaban, apixaban and edoxaban the 10 (Xa); warfarin takes the parts out of the factory (II, VII, IX, X are never made).</li>
    <li><strong>The dashboard gauge</strong> is the lab: <strong>aPTT for heparin, anti-factor Xa for low molecular weight heparin (only when needed), INR for warfarin</strong>; the newer cars have no routine gauge.</li>
    <li><strong>The brake</strong> is the antidote: protamine for heparin; vitamin K1 (and fresh frozen plasma) for warfarin; idarucizumab for dabigatran; prothrombin complex concentrate or andexanet alfa for the factor Xa inhibitors.</li>
    <li><strong>The passengers</strong> are the platelets, a separate system: aspirin, the ADP receptor blockers and the glycoprotein IIb/IIIa blockers.</li>
  </ul>
  Where it breaks: the analogy says nothing about speed of onset; warfarin&rsquo;s slow start (and the heparin bridge) is in 4.9.</div>
'''

# ------------------------------------------------------------------------------------------------- 4.6 heparin
BODY += '''
  <h3 class="sub" id="hm-heparin">4.6 &middot; Objectives 1&ndash;9 &mdash; Unfractionated heparin and heparin-induced thrombocytopenia</h3>

  <p><strong>What it is [slide 32].</strong> A <strong>glycosaminoglycan found in mast cells</strong>: 10 to 15 chains of about 200 to 300 sugar units on a
  core protein; molecular weight 3,000 to 30,000 daltons (average 12,000 to 15,000).</p>

  <p><strong>Mechanism [slide 33].</strong> <strong>Antithrombin III</strong> is a suicide substrate for the activated factors, <strong>IIa &gt; Xa &gt; IXa &gt;
  XIa &gt; XIIa</strong>. <strong>Heparin is a platform that binds thrombin and antithrombin together</strong>, increasing the inhibitory activity
  <strong>1000-fold</strong>. Binding thrombin and antithrombin together needs a sequence of 18 sugar units; binding Xa and antithrombin needs only 5.
  The factors are inactivated, and once antithrombin III and thrombin are bound, <strong>heparin is released</strong> to act again.</p>
''' + figx("l12-fig-07.jpg", 906, 393,
           "Two panels. Left: unfractionated heparin binds antithrombin and inactivates both activated factor Xa and activated factor IIa (thrombin); it also binds plasma proteins, endothelium and macrophages; aPTT measures anti-factor IIa activity. Right: low-molecular-weight heparin with antithrombin inactivates factor Xa but factor IIa is still activated; minimal anti-factor IIa activity.",
           "<strong>Unfractionated heparin inactivates both Xa and thrombin</strong> (the aPTT measures the anti-IIa effect); <strong>low molecular weight heparin inactivates Xa</strong> with minimal anti-IIa activity.", "slides 34 and 40") + '''

  <p><strong>Absorption and distribution [slide 35].</strong></p>
  <ul>
    <li>Extracted from <strong>porcine intestinal mucosa or bovine lung</strong>.</li>
    <li><strong>Not absorbed orally: given intravenously or subcutaneously.</strong> Immediate onset intravenously; a 1 to 2 hour delay subcutaneously.</li>
    <li><strong>Does not cross the placenta or the blood-brain barrier; not in breast milk</strong>; plasma protein bound.</li>
    <li>Dose-dependent half-life that <strong>may rise in cirrhosis and renal failure</strong>.</li>
  </ul>

  <p><strong>Monitoring and indications [slide 36].</strong> Monitored with the <strong>activated partial thromboplastin time (aPTT)</strong>: aPTT ratio =
  the patient&rsquo;s aPTT over the normal control aPTT; the test depends on the reagent and the instrument; <strong>therapeutic ratio 1.5 to 2.5</strong>.
  <strong>Indications: venous thrombosis, pulmonary embolism, myocardial infarction, coronary angioplasty.</strong></p>

  <p><strong>Toxicity [slide 37].</strong></p>
  <ul>
    <li><strong>Bleeding</strong> (major in 1 to 5 percent intravenously): <strong>reversed with protamine sulfate, which binds heparin.</strong></li>
    <li><strong>Heparin-induced thrombocytopenia (HIT)</strong> (0.5 percent): <strong>5 to 10 days after starting therapy</strong>, antibodies to heparin and
    <strong>platelet factor 4</strong> activate platelets. Platelets fall while micro-clots form.
      <ul>
        <li><strong>Discontinue heparin immediately.</strong></li>
        <li><strong>Give lepirudin, argatroban or danaparoid.</strong></li>
        <li><strong>Avoid low molecular weight heparin and warfarin until the thrombosis resolves.</strong></li>
      </ul></li>
  </ul>
''' + star("41:33", "Another thing I want you to highlight too is if I ever list an antidote because you know me, I&rsquo;m a toxicologist&hellip; when I when I come across them I want you guys to know them too",
           "<mark class=\"prof-highlight\">Heparin &rarr; protamine sulfate</mark> [slide 37]. Every antidote in the lecture is collected in 4.12.") + star("46:12", "heparin-induced thrombocytopenia or HIT as it&rsquo;s commonly known. And this is something that&rsquo;s not super common but is important enough to we need to identify when it happens because it can be life threatening.",
           "<mark class=\"prof-highlight\">HIT: platelets drop 5 to 10 days in, yet the patient clots. Stop heparin; switch to lepirudin, argatroban or danaparoid; no low molecular weight heparin or warfarin until the clot resolves</mark> [slide 37].")

# ------------------------------------------------------------------------------------------------- 4.7 LMWH, fondaparinux
BODY += '''
  <h3 class="sub" id="hm-lmwh">4.7 &middot; Objectives 1&ndash;9 &mdash; Low molecular weight heparins and fondaparinux</h3>

  <p><strong>What they are [slide 38].</strong> Glycosaminoglycans of lower molecular weight (1,000 to 10,000 daltons, mean 5,000; about 15 sugar
  units), derived chemically or enzymatically, <strong>about one third the size of unfractionated heparin</strong>. The preparations are
  <strong>not equivalent</strong>: <strong>enoxaparin (Lovenox)</strong>, dalteparin (Fragmin), tinzaparin (Innohep). Enoxaparin is the one he has seen used (48:04).</p>

  <p><strong>Mechanism [slide 39].</strong> They have a <strong>minimal effect on thrombin (IIa)</strong>: the chains lack the sequence that binds
  antithrombin III and thrombin together. Both kinds of heparin inhibit factor Xa to the same extent, so the ratio of Xa to IIa activity is
  <strong>1 to 1 for unfractionated heparin and 2-4 to 1 for low molecular weight heparin</strong>.</p>

  <p><strong>Use and monitoring [slide 41].</strong></p>
  <ul>
    <li>Given <strong>subcutaneously</strong>, fixed or weight-adjusted, once or twice daily; half-life 3 to 6 hours.</li>
    <li><strong>No effect on the aPTT.</strong></li>
    <li><strong>Lower the dose in renal failure and in the elderly.</strong></li>
    <li><strong>Monitoring is not done routinely; an anti-factor Xa assay is used in renal failure and at extremes of weight.</strong></li>
    <li>Toxicity: <strong>less bleeding than heparin</strong>; <strong>may still cause HIT</strong>.</li>
  </ul>
''' + star("52:07", "for testing purposes, know that PTT only applies to heparin, unfractionated heparin, and then anti-factor 10A is going to be applying to low molecular heparins. I&rsquo;m not going to trick you",
           "<mark class=\"prof-highlight\">aPTT = unfractionated heparin; anti-factor Xa = low molecular weight heparin</mark> [slides 36 and 41].") + '''

  <p><strong>Fondaparinux (Arixtra) [slide 42].</strong></p>
  <ul>
    <li>A <strong>synthetic pentasaccharide</strong> based on the antithrombin-binding region of heparin.</li>
    <li><strong>Selective factor Xa inhibitor; no monitoring.</strong></li>
    <li>Subcutaneous once daily; half-life 17 to 21 hours.</li>
    <li><strong>Not used in renal failure.</strong> <strong>Low incidence of HIT.</strong></li>
    <li>Uses: <strong>knee and hip replacement, pulmonary embolism, venous thrombosis.</strong></li>
  </ul>
'''

# ------------------------------------------------------------------------------------------------- 4.8 DTIs
BODY += '''
  <h3 class="sub" id="hm-dti">4.8 &middot; Objectives 1&ndash;4 &mdash; Direct thrombin inhibitors</h3>

  <p>Based on <strong>hirudin</strong>, a natural product of the <strong>medicinal leech&rsquo;s salivary glands</strong>: they <strong>inhibit thrombin
  directly</strong>, without antithrombin [slide 43].</p>
  <table>
    <tr><th>Drug</th><th>Use</th><th>Monitoring, route and elimination [slide 43]</th></tr>
    <tr><td><strong>Lepirudin (Refludan)</strong></td><td><strong>Heparin-induced thrombocytopenia</strong></td><td>aPTT 1.5 to 2.5 times normal; intravenous; <strong>renal excretion</strong></td></tr>
    <tr><td><strong>Bivalirudin (Angiomax)</strong></td><td><strong>Coronary angioplasty</strong></td><td>Intravenous; <strong>renal excretion</strong></td></tr>
    <tr><td><strong>Argatroban (Acova)</strong></td><td><strong>Heparin-induced thrombocytopenia</strong></td><td>aPTT 1.5 to 3 times normal; <strong>hepatic excretion</strong></td></tr>
  </table>
''' + star("55:50", "if they have really poor renal function, argatroban might be a more favorable option versus if they have poor hepatic function, you can use bivalirudin, lepirudin instead.",
           "<mark class=\"prof-highlight\">Pick by the organ that clears it: argatroban is hepatic (fine with poor kidneys); lepirudin and bivalirudin are renal</mark> [slide 43].")

# ------------------------------------------------------------------------------------------------- 4.9 warfarin
BODY += '''
  <h3 class="sub" id="hm-warfarin">4.9 &middot; Objectives 1&ndash;10 &mdash; Warfarin</h3>

  <p><strong>Origin [slide 44].</strong> Named for the <strong>Wisconsin Alumni Research Foundation</strong>: in 1939 dicoumarol in spoiled sweet clover
  silage was found to cause a bleeding disorder in cattle; it became a rodenticide in 1948. It is a racemic mixture: the <strong>S-enantiomer has 2 to 5
  times the anticoagulant activity</strong> of the R-enantiomer.</p>

  <p><strong>Mechanism [slides 45 and 46].</strong> A <strong>vitamin K antagonist</strong>. Factors <strong>II, VII, IX and X and proteins C and S</strong> are made
  in the liver and <strong>need reduced vitamin K</strong>. <strong>Warfarin inhibits vitamin K epoxide reductase</strong> (the two-step recycling of vitamin K
  epoxide to vitamin K to reduced vitamin K; the first step is blocked at much lower doses). At therapeutic levels it cuts the synthesis of these
  factors by 30 to 50 percent and the activity of those made by 10 to 40 percent. <strong>It has no effect on factors already made</strong>, so its onset
  is delayed.</p>
''' + figx("l12-fig-08.jpg", 592, 628,
           "The vitamin K cycle: descarboxy-prothrombin (Glu) is carboxylated to prothrombin (Gla) while reduced vitamin K (KH2) becomes vitamin K epoxide (KO); warfarin, marked with a blue X, blocks the recycling of KO back to KH2.",
           "<strong>Warfarin blocks the recycling of vitamin K epoxide</strong>, so prothrombin and the other factors are made without their working (carboxylated) form.", "slide 45", 340) + '''

  <p><strong>The delay and the bridge [slide 47].</strong> Half-lives: <strong>factor VII and protein C 4 to 6 hours</strong> (the shortest), factor IX 21 to
  30 hours, factor X 27 to 48 hours, factor II 60 hours or more, protein S 40 to 60 hours. The anticoagulant effect begins within 24 hours, but the
  <strong>antithrombotic effect takes 5 to 7 days</strong>. <strong>Protein C (an anticoagulant) is depleted first, so the first 24 to 48 hours are
  hypercoagulable: cover with heparin in high-risk patients.</strong></p>
''' + star("1:03:47", "we&rsquo;re going to do what we call a bridge. And so, that bridge is going to be where we continue to run the heparin until the warfarin is therapeutic and then we can turn it off.",
           "<mark class=\"prof-highlight\">Start warfarin under heparin cover and stop the heparin only when warfarin is therapeutic</mark> [slide 47].") + '''

  <p><strong>Pharmacokinetics [slide 48].</strong> Oral, <strong>100 percent absorbed</strong>; half-life about 36 hours (steady state in 3 to 5 days);
  <strong>99 percent bound to albumin</strong>; metabolized in the liver: <strong>S-warfarin by CYP2C9</strong>, R-warfarin by CYP1A2 and 3A4.
  <strong>Crosses the placenta: contraindicated in pregnancy.</strong> Not present in breast milk.</p>

  <p><strong>Interactions (Objective 8) [slide 49].</strong></p>
  <table>
    <tr><th>Effect on warfarin</th><th>Agents that alter&hellip;</th></tr>
    <tr><td><strong>Decreased</strong> (clot risk)</td><td>Uptake and metabolism of the drug, or <strong>vitamin K intake (green leafy vegetables)</strong>; the synthesis, function or clearance of clotting factors</td></tr>
    <tr><td><strong>Increased</strong> (bleeding risk)</td><td><strong>CYP2C9 inhibition</strong>; <strong>protein-binding displacement</strong>; <strong>antibiotics</strong>, which cut the vitamin K made by gut bacteria; poor liver function (low factor levels); old age</td></tr>
  </table>
''' + figx("l12-fig-09.jpg", 236, 236,
           "A list headed Vitamin K: broccoli, cabbage, cauliflower, collard greens, endive, kale, green scallions, red leaf lettuce, mustard greens, spinach, turnip greens, watercress, Brussels sprouts, mayonnaise, canola and soybean oil.",
           "Vitamin K foods to keep steady on warfarin (education).", "slide 49", 260) + star("1:09:43", "anything that blocks CYP2C9. There&rsquo;s one really particular antibiotic I want to focus on here. Bactrim. Sulfamethoxazole and trimethoprim. Really well-known strong inhibitor of CYP2C9.",
           "His example of a CYP2C9 inhibitor (the slide says &ldquo;CYP2C9 inhibition&rdquo; without naming one): an elderly patient on warfarin given sulfamethoxazole/trimethoprim for a urinary infection can bleed. The slide fact is the class of interaction.") + '''

  <p><strong>Monitoring [slides 50 and 51].</strong> Warfarin levels are not measured. The <strong>prothrombin time (PT)</strong> is measured (it reflects
  factors II, VII and X) but varies from laboratory to laboratory; the <strong>international normalized ratio (INR)</strong> normalizes it:
  INR = (patient PT / reference PT) raised to the International Sensitivity Index.</p>
  <table>
    <tr><th>Target INR</th><th>Who</th></tr>
    <tr><td><strong>2 to 3</strong> (said aloud and starred; the slide prints &ldquo;Target INR 2-3.5&rdquo;)</td><td><strong>Most patients</strong></td></tr>
    <tr><td><strong>2.5 to 3.5</strong> (said aloud)</td><td><strong>Higher-risk patients</strong>: slide 51 lists &ldquo;higher levels in high risk patients&rdquo;: <strong>mechanical heart valves</strong>, warfarin resistance</td></tr>
  </table>
  <p><strong>Warfarin sensitivity</strong> (about 10 percent): <strong>CYP2C9 alleles</strong> with much less efficient metabolism (10 to 20 percent of
  Caucasians, under 5 percent of African Americans) [slide 51].</p>
''' + star("1:12:07", "Target INR though, and this is really important to know, this is a number I definitely want you to commit to memory. So star this, underline it. For the vast majority of patients, the therapeutic INR is two to three.",
           "<mark class=\"prof-highlight\">Target INR 2 to 3 for most patients; 2.5 to 3.5 for higher-risk patients such as mechanical heart valves.</mark> &ldquo;Don&rsquo;t say I didn&rsquo;t warn you&rdquo; (1:12:49). The slide&rsquo;s 2-3.5 is the printed range; his spoken correction is what is keyed.") + '''

  <p><strong>Toxicity and reversal [slide 52].</strong></p>
  <ul>
    <li><strong>Bleeding: know the signs and symptoms.</strong> Under 5 percent at an INR of 2 to 3.5; <strong>INR over 4 raises the risk of intracranial hemorrhage</strong>.</li>
    <li><strong>INR over 5: give vitamin K1 (phytonadione)</strong> by mouth, intravenously or subcutaneously (AquaMEPHYTON, Mephyton, Konakion).</li>
    <li><strong>Serious bleeding at any INR: fresh frozen plasma plus vitamin K.</strong></li>
    <li><strong>Birth defects.</strong></li>
    <li><strong>Skin necrosis in protein C or S deficiency.</strong></li>
  </ul>
'''

# ------------------------------------------------------------------------------------------------- 4.10 oral anticoagulants
BODY += '''
  <h3 class="sub" id="hm-doac">4.10 &middot; Objectives 1&ndash;9 &mdash; The oral anticoagulants and their reversal agents</h3>

  <p><strong>Why alternatives [slide 53].</strong> Warfarin is <strong>highly diet dependent, needs frequent monitoring and has multiple drug
  interactions</strong>, though it is <strong>easily reversible</strong>. The alternatives: dabigatran etexilate (Pradaxa), rivaroxaban (Xarelto),
  apixaban (Eliquis); edoxaban (Savaysa) follows on slide 58.</p>

  <table>
    <tr><th>Drug</th><th>Class</th><th>Uses</th><th>What sets it apart</th><th>Reversal</th></tr>
    <tr><td><strong>Dabigatran (Pradaxa)</strong> [slide 54]</td><td><strong>Oral direct thrombin inhibitor</strong> (blocks fibrinogen &rarr; fibrin and activation of factors V, VIII, XI, XIII)</td><td>Deep vein thrombosis, pulmonary embolism, atrial fibrillation</td><td>No routine monitoring; <strong>gastritis, dyspepsia</strong>; <strong>renally excreted, dialyzable</strong>, adjusted for creatinine clearance</td><td><strong>Idarucizumab</strong></td></tr>
    <tr><td><strong>Rivaroxaban (Xarelto)</strong> [slide 56]</td><td><strong>Oral factor Xa inhibitor</strong></td><td>Deep vein thrombosis, atrial fibrillation, pulmonary embolism</td><td>No routine monitoring; gastrointestinal upset; renally excreted but no specific dose adjustment</td><td><strong>Prothrombin complex concentrate</strong>; andexanet alfa</td></tr>
    <tr><td><strong>Apixaban (Eliquis)</strong> [slide 57]</td><td><strong>Oral factor Xa inhibitor</strong></td><td>Deep vein thrombosis, atrial fibrillation, pulmonary embolism</td><td><strong>P-glycoprotein substrate; metabolized by CYP3A4</strong>: the drug-interaction member</td><td><strong>Prothrombin complex concentrate</strong>; andexanet alfa</td></tr>
    <tr><td><strong>Edoxaban (Savaysa)</strong> [slide 58]</td><td><strong>Oral factor Xa inhibitor</strong></td><td>Deep vein thrombosis, atrial fibrillation, pulmonary embolism</td><td><strong>Should not be used in atrial fibrillation with creatinine clearance above 95 mL/min</strong>: increased risk of stroke (a lower dose at reduced clearance; the amount is not tested)</td><td><strong>Prothrombin complex concentrate</strong>; andexanet alfa theoretically</td></tr>
  </table>
''' + star("1:21:01", "So this one you do have to look out for those drug interactions, which is fairly unique for this one amongst the group And then edoxaban, this one&rsquo;s the one unique point with this is that you can&rsquo;t actually use it in patients whose renal function is too good.",
           "<mark class=\"prof-highlight\">Apixaban = the interactions one (P-glycoprotein, CYP3A4); edoxaban = not with kidneys that work too well (creatinine clearance over 95 mL/min, stroke)</mark> [slides 57 and 58].") + '''

  <p><strong>Idarucizumab (Praxbind) [slide 55].</strong> A <strong>monoclonal antibody against dabigatran</strong>, for <strong>rapid reversal</strong> before
  <strong>emergency surgery</strong> or for <strong>uncontrolled bleeding</strong>. Clotting risk rises once it is given, so consider another anticoagulant
  (heparin). Adverse reactions: <strong>anaphylaxis</strong> (the one to focus on, 1:19:54), hypokalemia, delirium, constipation.</p>

  <p><strong>Andexanet alfa (Andexxa) [slide 59].</strong> A <strong>modified factor Xa</strong> that binds and neutralizes the drug; designed to
  <strong>reverse bleeding from apixaban and rivaroxaban</strong>, theoretically edoxaban too. <strong>Boxed warning: secondary thrombosis</strong>
  (myocardial infarction, ischemic stroke, venous thromboembolism, death).</p>
''' + star("1:21:54", "remember the there&rsquo;s a block box warning for this one that once you reverse the 10 inhibitor they&rsquo;re going to go right",
           "<mark class=\"prof-highlight\">Andexanet alfa: boxed warning for thrombosis</mark>; once the anticoagulant is reversed, the patient is back at their clot risk [slide 59].")

# ------------------------------------------------------------------------------------------------- 4.11 anemia
BODY += '''
  <h3 class="sub" id="hm-anemia">4.11 &middot; Objectives 1&ndash;10 &mdash; Anemia: erythropoiesis stimulating agents and iron</h3>

  <p><strong>Goals [slide 60].</strong> <strong>Increase oxygen-carrying capacity, decrease the signs and symptoms of anemia, decrease the need for
  transfusions</strong>, with an <strong>erythropoiesis stimulating agent (ESA)</strong> and iron. <strong>Hemoglobin is the monitoring value.</strong></p>

  <p><strong>Anemia of chronic kidney disease: hemoglobin thresholds [slide 61].</strong></p>
  <table>
    <tr><th>Hemoglobin</th><th>What to do</th></tr>
    <tr><td><strong>9 to 10 g/dL</strong></td><td><strong>Consider an ESA</strong> in every chronic kidney disease patient</td></tr>
    <tr><td><strong>Above 10</strong> (above 11 on renal replacement therapy)</td><td><strong>Discontinue the ESA</strong></td></tr>
    <tr><td><strong>Kept above 13 g/dL</strong></td><td><strong>Increased mortality: boxed warning</strong></td></tr>
  </table>
  <p>Hemoglobin may still fall if iron is not correctly supplemented.</p>

  <p><strong>The ESAs [slide 62].</strong> <strong>Epoetin alfa (Epogen, Procrit)</strong> and <strong>darbepoetin alfa (Aranesp)</strong>, given from three times a
  week to every 4 weeks.</p>
  <ul>
    <li><strong>Boxed warnings: increased risk of death, myocardial infarction, stroke and venous thromboembolism</strong>; increased risk of some cancers (breast, non-small cell lung, lymphoid).</li>
    <li>Adverse effects: <strong>hypertension</strong>, <strong>vascular access thrombosis</strong>.</li>
  </ul>
''' + star("1:24:00", "the big reason why we want to be really careful and not really shoot for a quote unquote normal hemoglobin levels is because what we find is once you start to push them up to those normal levels, they actually have an increased risk for mortality. It&rsquo;s a black box warning for this.",
           "<mark class=\"prof-highlight\">Do not push hemoglobin to normal: above 13 g/dL mortality rises (boxed warning)</mark> [slides 61 and 62].") + '''

  <p><strong>Iron [slides 63 to 66].</strong></p>
  <ul>
    <li><strong>Required by most chronic kidney disease patients on an ESA</strong>; keep up iron, vitamin B12 and folate (often lost with renal replacement therapy). Oral iron alone may be insufficient in chronic kidney disease (about 10 percent absorbed) [slide 63].</li>
    <li><strong>Oral</strong>: ferrous sulfate, ferrous gluconate, ferrous fumarate. <strong>Intravenous</strong>: iron dextran (DexFerrum), sodium ferric gluconate (Ferrlecit), iron sucrose (Venofer), ferumoxytol (Feraheme) [slide 64].</li>
    <li><strong>Oral iron adverse effects</strong>: constipation, nausea, abdominal cramping (may be over 50 percent), <strong>blackened stools</strong>. <strong>Intravenous iron</strong>: <strong>allergic reactions</strong>; hypotension, dizziness and headache, <strong>limited by slower infusions</strong>; arthralgia, arthritis [slide 65].</li>
    <li><strong>Choosing</strong>: <strong>oral if possible</strong> (fewer side effects, cheaper), the product with the fewest side effects per dosage unit; <strong>intravenous is more likely for renal replacement therapy patients</strong> [slide 66].</li>
    <li><strong>Monitoring</strong>: <strong>iron status every 3 months on ESA therapy</strong>, monthly when starting or titrating the ESA; <strong>hemoglobin at least every 3 months</strong>, monthly on renal replacement therapy, weekly to monthly when starting [slide 66].</li>
  </ul>
''' + star("1:27:23", "it can even cause this kind of black and discoloration of the stools, so you want to warn people about that so they don&rsquo;t think they&rsquo;re having a upper GI bleed",
           "<mark class=\"prof-highlight\">Teach: oral iron turns stools black</mark>; that alone is not a bleed [slide 65].")

# ------------------------------------------------------------------------------------------------- 4.12 summary
BODY += '''
  <h3 class="sub" id="hm-summary">4.12 &middot; Objectives 4 and 8&ndash;10 &mdash; Labs, antidotes, interactions, monitoring and patient education</h3>
''' + star("32:44", "you need to know which labs go with which drugs. That&rsquo;s going to be an important thing I will highlight and very likely to be on the test here.",
           "<mark class=\"prof-highlight\">Lab per drug</mark>: the first table below.") + '''

  <h4 class="subsub">Which lab goes with which drug (Objective 9)</h4>
  <table>
    <tr><th>Drug</th><th>Lab</th></tr>
    <tr><td><strong>Unfractionated heparin</strong></td><td><strong>aPTT</strong> (activated partial thromboplastin time), ratio 1.5 to 2.5 [slide 36]</td></tr>
    <tr><td><strong>Low molecular weight heparins</strong></td><td>None routinely; <strong>anti-factor Xa</strong> in renal failure and at extremes of weight; no effect on the aPTT [slide 41]</td></tr>
    <tr><td><strong>Fondaparinux</strong></td><td>None [slide 42]</td></tr>
    <tr><td><strong>Lepirudin, argatroban</strong></td><td><strong>aPTT</strong> [slide 43]</td></tr>
    <tr><td><strong>Warfarin</strong></td><td><strong>PT and INR</strong>; target 2 to 3 for most patients (printed 2-3.5) [slide 50]</td></tr>
    <tr><td><strong>Dabigatran, rivaroxaban, apixaban, edoxaban</strong></td><td>None routinely [slides 54, 56 to 58]</td></tr>
    <tr><td><strong>Epoetin alfa, darbepoetin alfa</strong></td><td><strong>Hemoglobin</strong>, plus iron status [slides 60 and 66]</td></tr>
  </table>

  <h4 class="subsub">Antidotes and reversal</h4>
  <table>
    <tr><th>Drug</th><th>Reverse with</th></tr>
    <tr><td><strong>Unfractionated heparin</strong></td><td><strong>Protamine sulfate</strong> (binds heparin) [slide 37]</td></tr>
    <tr><td><strong>Warfarin</strong>, INR over 5</td><td><strong>Vitamin K1 (phytonadione)</strong> [slide 52]</td></tr>
    <tr><td><strong>Warfarin</strong>, serious bleeding at any INR</td><td><strong>Fresh frozen plasma plus vitamin K</strong> [slide 52]</td></tr>
    <tr><td><strong>Dabigatran</strong></td><td><strong>Idarucizumab</strong> [slides 54 and 55]</td></tr>
    <tr><td><strong>Rivaroxaban, apixaban, edoxaban</strong></td><td><strong>Prothrombin complex concentrate</strong> [slides 56 to 58]; <strong>andexanet alfa</strong> for apixaban and rivaroxaban (edoxaban theoretically) [slide 59]</td></tr>
  </table>

  <h4 class="subsub">Absorption, distribution, metabolism and excretion (Objective 4)</h4>
  <ul>
    <li><strong>Unfractionated heparin:</strong> not absorbed orally (intravenous or subcutaneous); no placenta, blood-brain barrier or breast milk; half-life rises in cirrhosis and renal failure [slide 35].</li>
    <li><strong>Low molecular weight heparins:</strong> subcutaneous; lower the dose in renal failure and the elderly [slide 41]. <strong>Fondaparinux:</strong> subcutaneous once daily; not in renal failure [slide 42].</li>
    <li><strong>Direct thrombin inhibitors:</strong> lepirudin and bivalirudin renal, argatroban hepatic [slide 43]. <strong>Tirofiban:</strong> renal [slide 28].</li>
    <li><strong>Warfarin:</strong> oral, 100 percent absorbed, 99 percent albumin bound, CYP2C9 (S) and CYP1A2/3A4 (R), crosses the placenta [slide 48].</li>
    <li><strong>Dabigatran:</strong> renal, dialyzable [slide 54]. <strong>Rivaroxaban:</strong> renal, no specific adjustment [slide 56]. <strong>Apixaban:</strong> P-glycoprotein, CYP3A4 [slide 57]. <strong>Edoxaban:</strong> not with creatinine clearance above 95 mL/min in atrial fibrillation [slide 58].</li>
  </ul>

  <h4 class="subsub">Interactions (Objective 8)</h4>
  <ul>
    <li><strong>Synergy</strong>: an ADP receptor blocker plus aspirin [slides 22 to 25]; glycoprotein IIb/IIIa blockers are given with aspirin and heparin [slides 26 to 28]. Two drugs of the same mechanism give no synergy.</li>
    <li><strong>Warfarin</strong>: vitamin K foods lower its effect; CYP2C9 inhibitors, protein-binding displacement, antibiotics, liver disease and old age raise it [slide 49].</li>
    <li><strong>Apixaban</strong>: P-glycoprotein and CYP3A4 interactions [slide 57].</li>
  </ul>

  <h4 class="subsub">Patient education (Objective 10)</h4>
  <ul>
    <li><strong>Every anticoagulant and antiplatelet drug</strong>: bleeding and bruising; know the signs [slides 20 and 52].</li>
    <li><strong>Aspirin and other NSAIDs</strong>: stomach upset, reflux, ulcers, gastrointestinal bleeding [slide 20].</li>
    <li><strong>Ticagrelor</strong>: uric acid rises and breathlessness (dyspnea) can occur [slide 25].</li>
    <li><strong>Warfarin</strong>: keep the vitamin K intake steady; frequent INR checks; many drug interactions; not in pregnancy [slides 48, 49 and 53].</li>
    <li><strong>Oral iron</strong>: constipation and cramping are common; stools turn black [slide 65].</li>
  </ul>

  <div class="callout"><strong>What is left out of this section, and why.</strong>
  <ul>
    <li><strong>Doses</strong>: the aspirin amount (slide 15) and the edoxaban dose reduction (slide 58). Not tested in this course.</li>
    <li><strong>Percentages and half-lives</strong> are printed where the slides give them but are not asked as numbers.</li>
    <li><strong>Points the recording corrected</strong>: the target INR (slide 50; 2 to 3 is keyed) and ticagrelor&rsquo;s hepatic activation (slide 25; struck out).</li>
    <li><strong>A conflict between decks</strong>: abciximab is called humanized on slide 26, while the oncology deck says a <em>-ximab</em> name is chimeric; nothing is asked on it.</li>
    <li><strong>Slides not represented as figures:</strong> 1 (title), 2 (the deck&rsquo;s own objectives), the section title slides (3, 29), 9 (a stock micrograph), 16 (a duplicate of 13), the chemical structures (23, 27, 28, 32, 44) and 67 (&ldquo;Questions?&rdquo;).</li>
  </ul></div>

</section>
'''
