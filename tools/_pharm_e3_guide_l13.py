# -*- coding: utf-8 -*-
"""Pharmacology I Exam 3 study guide -- section 5, Lecture 13 (Oncology Drugs).

Imported by build_pharm_e3_guide.py.

SOURCES
  Facts   "Oncology Jax Pharmacology.pptx" (85 slides; Adam Wood, Pharm.D., DABAT). `python3 tools/pharm_e3_lib.py dump L13`
          prints the slide text. The deck has NO speaker notes. Every slide was rendered at 1920 px and viewed. The two
          picture slides whose words a row relies on (15, the cell cycle with drug classes; 27, where each drug group
          acts) are read by eye into tools/pharm_e3/ocr.json under "L13".
  Figures tools/extract_pharm_e3_l13_figures.py (l13-fig-01 to 12; numbered names, captioned from the slide's own words).
          Slides 20 and 83 (printed doses), the Gliadel label (46) and the daunorubicin vial (41) are never shown.
  Weight  Dr. Wood's live stream of 2026-11-19 (1:39:15). Star boxes quote the YouTube caption track with its timestamps;
          the coordinator reconciles them against the Whisper transcript. A star sets weight and adds no fact.

SCOPE (his own words, kept as rules here and in every question): no question asks which cancer a traditional chemotherapy
drug treats (31:32); routes are not asked except that vinca alkaloids are fatal intrathecally (31:19); myelosuppression and
nausea and vomiting are never the thing that tells drugs apart (33:53); the carcinogen list (2:41), the protocol sheet
(18:55), abbreviations (30:09), the microtubule figure detail (54:17), the topoisomerase I-against-II strand difference
(55:18) and the tyrosine kinase mutation names (1:20:51) are not memorized.

SLIDES WIN (standing rule). NO DOSES: none are printed here; dose-dependent scheduling is described in words only.
"""

TOC = '''  <a class="top-link" href="#oncology">5 &middot; Oncology Drugs</a>
  <a href="#on-cancer">5.1 Objective 1 &mdash; Cancer: what it is and how it starts</a>
  <a href="#on-principles">5.2 Objectives 2 and 4 &mdash; Principles of therapy: growth, the cell cycle, cycles and combinations (with a memory aid)</a>
  <a href="#on-classes">5.3 Objective 1 &mdash; The drug classes and where each one acts</a>
  <a href="#on-antimetabolites">5.4 Objectives 1&ndash;4 &mdash; Antimetabolites and the methotrexate antidotes</a>
  <a href="#on-microtubule">5.5 Objectives 1&ndash;4 &mdash; Microtubule-targeting drugs: taxanes and vinca alkaloids</a>
  <a href="#on-topo">5.6 Objectives 1&ndash;4 &mdash; Topoisomerase inhibitors: epipodophyllotoxins, anthracyclines, camptothecins</a>
  <a href="#on-alkylating">5.7 Objectives 1&ndash;4 &mdash; Alkylating agents</a>
  <a href="#on-hormonal">5.8 Objectives 1&ndash;3 &mdash; Hormonal therapies</a>
  <a href="#on-targeted">5.9 Objectives 1&ndash;3 &mdash; Small molecule inhibitors and monoclonal antibodies</a>
  <a href="#on-immuno">5.10 Objectives 1&ndash;3 and 5 &mdash; Immunotherapies: interferon alfa and aldesleukin</a>
  <a href="#on-supportive">5.11 Objectives 4 and 5 &mdash; Monitoring, safe handling and supportive care</a>
  <a href="#on-summary">5.12 Objectives 3&ndash;5 &mdash; Unique against shared toxicities, the antidotes, monitoring and patient education</a>'''


def star(at, quote, takeaway):
    return ('''
  <div class="prof-flag"><span class="prof-flag-label">&#9733; Professor emphasized</span>
    <p style="margin-top:2px">At %s of the recording: <em>&ldquo;%s&rdquo;</em></p>
    <p>%s</p>
  </div>
''' % (at, quote, takeaway))


def figx(src, w, h, alt, cap, slide, maxw=None):
    style = ' style="max-width:%dpx"' % maxw if maxw else ""
    return ('''
  <figure class="fig l13fig"%s><img src="pharm-e3-images/%s" loading="lazy" width="%d" height="%d" alt="%s"><figcaption>%s <span class="cite">Oncology Jax Pharmacology.pptx, %s</span></figcaption></figure>
''' % (style, src, w, h, alt, cap, slide))


BODY = '''
<style>
  figure.l13fig{margin:14px 0 16px;max-width:640px}
  figure.l13fig img{display:block;width:100%;height:auto;border:1px solid var(--line);border-radius:8px;background:#fff}
  figure.l13fig figcaption{font-size:.86rem;line-height:1.45;color:var(--soft);margin-top:6px}
  figure.l13fig .cite{display:block;font-size:.78rem;opacity:.85;margin-top:2px}
</style>
<section class="deck" id="oncology">
  <h2 class="deck-title">5 &middot; Oncology Drugs</h2>
  <p class="lecturer">Adam Wood, Pharm.D., DABAT</p>
  <div class="io-box">
    <h3>Instructional Objectives</h3>
    <ol>
      <li>Identify drug classes used in the treatment of cancer in the following categories:
        <ol type="a">
          <li>Traditional chemotherapy</li>
          <li>Small molecule inhibitors</li>
          <li>Monoclonal antibodies</li>
          <li>Immunotherapies</li>
        </ol></li>
      <li>Describe the molecular mechanisms of action for different classes of cancer medications.</li>
      <li>Identify unique and common adverse events of drug classes used in the treatment of cancer.</li>
      <li>Describe clinical monitoring and clinical interventions for common side effects of drug classes used in the treatment of cancer.</li>
      <li>Discuss appropriate patient education related to commonly used oncology drug classes.</li>
    </ol>
  </div>

  <div class="callout"><strong>The last of five lectures in Exam 3.</strong> Dr. Wood delivered Lecture 13 live on November 19, 2026
  (85 slides; the stream runs 1 hour 39 minutes). It runs from <strong>how cancer grows and why chemotherapy is given the way it is</strong>,
  through the <strong>traditional chemotherapy classes</strong> (antimetabolites, microtubule drugs, topoisomerase inhibitors, alkylating agents),
  to the <strong>more targeted therapies</strong> (hormonal drugs, tyrosine kinase inhibitors, monoclonal antibodies, interferon and interleukin 2)
  and <strong>supportive care</strong>. Objective 1 maps onto the sections like this: traditional chemotherapy 5.4 to 5.7 (hormonal therapy 5.8);
  small molecule inhibitors and monoclonal antibodies 5.9; immunotherapies 5.10.</div>

  <div class="callout"><strong>What he stresses, and what he said he will not test.</strong> (From the recording; timestamps are the stream&rsquo;s.)
  <ul>
    <li><strong>Unique toxicities, not shared ones.</strong> &ldquo;I&rsquo;m not going to ask you which of these drugs causes nausea vomiting cuz they all do it&hellip; Which one of these causes myelosuppression? They all do it&rdquo; (33:53). Learn what sets each class apart (5.12).</li>
    <li><strong>Every antidote, and what it does.</strong> &ldquo;Not only just which antidote goes with which drug, but like what is it actually doing&rdquo; (42:20; again 46:28): leucovorin, sodium bicarbonate, glucarpidase, dexrazoxane, mesna, hyaluronidase (5.12).</li>
    <li><strong>The one route he will ask:</strong> vinca alkaloids are <strong>fatal if given intrathecally</strong> (31:19 and 50:42).</li>
    <li><strong>Anthracyclines:</strong> the lifetime maximum dose and cardiomyopathy (58:45), dexrazoxane (&ldquo;keep your D&rsquo;s together,&rdquo; 59:37). <strong>Irinotecan&rsquo;s diarrhea</strong> and why (1:00:40). <strong>Neutropenic precautions</strong> (1:33:46).</li>
    <li><strong>Not tested, in his words:</strong> which cancers each chemotherapy drug treats (31:32); routes, apart from the vinca alkaloids (31:19); the carcinogen list (2:41); the protocol sheet (18:55); the drugs&rsquo; abbreviations (30:09); the detail of the microtubule figure (54:17); the difference between topoisomerase I and II breaks (55:18); the mutation names for imatinib (1:20:51). And, as for every lecture, doses.</li>
  </ul></div>
'''

# ------------------------------------------------------------------------------------------------- 5.1
BODY += '''
  <h3 class="sub" id="on-cancer">5.1 &middot; Objective 1 &mdash; Cancer: what it is and how it starts</h3>

  <p><strong>Cancer [slide 3]</strong> is a disease of <strong>altered cell growth, cell division and differentiation</strong>: a mass of tissue whose
  proliferation is not controlled by normal physiological processes. On the slide: <strong>more growth factors</strong>, <strong>more cyclin-dependent
  kinases</strong>, altered gene expression (<strong>less p53</strong>, the gene that triggers apoptosis) and <strong>less contact inhibition</strong>.</p>

  <p><strong>Carcinogenesis [slide 4]</strong> is not fully understood. It runs in three stages:</p>
  <table>
    <tr><th>Stage</th><th>What happens [slide 4]</th></tr>
    <tr><td><strong>Initiation</strong></td><td>Normal cells are exposed to carcinogens; genetic alterations give a selective growth advantage, producing a clonal population of cancer cells</td></tr>
    <tr><td><strong>Promotion</strong></td><td>Carcinogens or other factors (diet, environmental exposures, drugs) provide a favorable environment for the cancerous cells to propagate</td></tr>
    <tr><td><strong>Progression</strong></td><td>Cancerous cells proliferate; important for invasion into local tissues and metastases</td></tr>
  </table>
''' + figx("l13-fig-01.jpg", 520, 368,
           "A circle of six colored segments around a tumor cell cluster, labeled sustaining proliferative signaling, evading growth suppressors, activating invasion and metastasis, enabling replicative immortality, inducing angiogenesis and resisting cell death.",
           "The functional capabilities of cancerous cells: <strong>sustaining proliferative signaling</strong>, evading growth suppressors, resisting cell death, enabling replicative immortality, <strong>inducing angiogenesis</strong>, activating invasion and metastasis.",
           "slide 6", 480) + '''
  <p><strong>Known carcinogens among drugs and hormones [slide 5]</strong> (for reference only): alkylating agents and anthracyclines and epipodophyllotoxins
  (leukemia), anabolic steroids (liver), phenacetin analgesics (renal, urinary bladder), tamoxifen (endometrium), topical coal tars (skin), diethylstilbestrol
  (vagina or cervix, endometrium, breast, testes), steroidal estrogens (endometrium, breast, liver), immunosuppressive drugs such as cyclosporine and
  azathioprine (lymphoma, skin), cyclophosphamide and ifosfamide (urinary bladder).</p>
''' + star("2:41", "I don&rsquo;t want you to memorize this list here, but there&rsquo;s plenty of different medications which can contribute to different types of cancers",
           "The carcinogen table is background. Two of its rows return later as drug facts: <mark class=\"prof-highlight\">tamoxifen is linked to endometrial cancer</mark> [slide 55], and cyclophosphamide&rsquo;s bladder toxicity [slide 45].")

# ------------------------------------------------------------------------------------------------- 5.2
BODY += '''
  <h3 class="sub" id="on-principles">5.2 &middot; Objectives 2 and 4 &mdash; Principles of therapy: growth, the cell cycle, cycles and combinations</h3>

  <p><strong>Seven principles [slides 7 to 23].</strong></p>
  <ol>
    <li><strong>A single &ldquo;clone-ogenic&rdquo; tumor stem cell can replicate without limit, so every tumor stem cell must be killed</strong> [slide 7].</li>
    <li><strong>Tumors grow in different patterns</strong>, which can change with the stage of disease: well differentiated or not, slow (colon, prostate) or fast (leukemia), localized or disseminated, and heterogeneous (many cells with different characteristics) [slide 7].</li>
    <li><strong>Gompertzian cell growth</strong> [slides 8 and 9]: each tumor takes a constant time to double, but the <strong>growth fraction falls as the tumor grows</strong>; growth is rapid at first and then flattens out as the tumor outgrows its nutrient supply. Chemotherapy kills by <strong>first-order kinetics</strong>: a <strong>constant fraction</strong> of cells per dose (99.9 percent = 3 log units), never a fixed number.</li>
    <li><strong>Remove the tumor first</strong> [slide 11]: surgery for well-localized, well-differentiated tumors; radiation for localized tumors not easily removed; chemotherapy for its <strong>systemic</strong> effect against metastatic cells. Chemotherapy targets <strong>all rapidly dividing cells</strong>.</li>
    <li><strong>Drug concentration, exposure time and frequency of administration</strong> are critical: maximize the benefit-to-risk ratio; the significant toxicity is myelosuppression [slide 13].</li>
    <li><strong>Early detection and treatment</strong> are the key to success, and patient education is part of that [slide 22].</li>
    <li><strong>Toxicity follows growth rate</strong> [slide 23]: the cells with the highest growth rates are hit &mdash; neoplastic cells (the desired effect), <strong>bone marrow</strong> (myelo- and immune suppression, so infections), the <strong>GI tract</strong> (oral and intestinal ulceration, stomatitis), <strong>hair</strong> (alopecia) and <strong>reproductive cells</strong> (sperm, menstrual irregularities).</li>
  </ol>
''' + figx("l13-fig-02.jpg", 921, 985,
           "A graph of the number of cancer cells on a log scale from 10 to the 0 up to 10 to the 12 against time, with levels marked subclinical, diagnosis, symptoms and death. A dashed curve rises steeply and flattens. After diagnosis, surgery drops the count sharply, and repeated sawtooth drops show chemotherapy cycles with partial regrowth between them; one line of cycles reaches zero, another regrows to death.",
           "Gompertzian growth and cell kill. A tumor is found only at about 10 to the 9 cells; <strong>surgery</strong> removes most of it, then each <strong>chemotherapy cycle</strong> kills a constant fraction and the survivors regrow between cycles, which is why every last cell has to be reached. Clinical detection: 10 to the 6 cells = 1 millimeter; 10 to the 9 = 1.24 centimeters, 1 gram; 10 to the 12 = 20 centimeters, 1 kilogram [slide 10].",
           "slides 9, 10 and 12 (the same graph)", 460) + '''

  <p><strong>Dosage regimen [slides 14 and 18].</strong> A <strong>high-dose, intermittent schedule</strong> allows the blood cells to recover; timing aims at maximum
  susceptibility (where the drug acts in the cell cycle, and where the tumor is on its growth curve). <strong>Combination therapy minimizes resistance and
  minimizes toxic effects.</strong> <strong>Adjuvant therapy</strong> treats or minimizes toxic effects: antiemetic drugs, and drugs that stimulate bone marrow growth.</p>

  <p><strong>The cell cycle [slide 16].</strong></p>
  <table>
    <tr><th>Phase</th><th>What happens [slide 16]</th></tr>
    <tr><td><strong>Mitosis (M)</strong></td><td>Cell division (30 to 60 minutes)</td></tr>
    <tr><td><strong>G0</strong></td><td>Resting phase, no division. <strong>Most non-malignant cells are in G0</strong></td></tr>
    <tr><td><strong>G1</strong></td><td>Post-mitotic phase: enzyme synthesis before DNA synthesis</td></tr>
    <tr><td><strong>S</strong></td><td>DNA synthesis</td></tr>
    <tr><td><strong>G2</strong></td><td>Pre-mitotic phase: protein and RNA synthesis</td></tr>
  </table>
  <p><strong>Tumor cells do not necessarily proliferate faster than normal cells, and anticancer agents are not selective for tumor cells</strong> [slide 16].
  <strong>Cell kinetic parameters [slide 17]:</strong> the <strong>growth fraction</strong> is the proportion of cells actively dividing in early growth; the
  <strong>S fraction</strong> (percentage of cells in S phase) implies how aggressive a tumor is; the <strong>doubling time</strong> is the time for the tumor to double in
  volume, and a short doubling time means an aggressive tumor.</p>
''' + figx("l13-fig-03.jpg", 935, 501,
           "The cell cycle drawn as a circle: G1, S, G2 and mitosis, with daughter cells leaving to G0 or differentiation. Drug groups are placed by phase: vinca alkaloids, taxanes, epothilones and halichondrins at mitosis; bleomycin and podophyllotoxins at G2; antimetabolites (antifolates, antipyrimidines, antipurines) at S; asparaginase at G1; nitrosoureas near G0. A bracket on the right lists cell-cycle phase-nonspecific agents: classic alkylating agents, anthracycline antibiotics, miscellaneous, nitrosoureas (also G0), mitomycin C, dactinomycin.",
           "Where the drugs act in the cycle: <strong>antimetabolites in S</strong>, <strong>vinca alkaloids and taxanes in mitosis</strong>, podophyllotoxins in G2; <strong>alkylating agents, anthracyclines and nitrosoureas are cell-cycle phase-nonspecific</strong>.",
           "slide 15") + star("12:59", "The two big phases we&rsquo;re going to focus on with our cell cycle specific drugs will include the S phase which we&rsquo;ll call this the synthesis phase&hellip; And then we&rsquo;ll target the M phase for mitosis.",
           "<mark class=\"prof-highlight\">S phase (antimetabolites) and M phase (the microtubule drugs) are the two phases to know.</mark>") + '''

  <p><strong>Timing of chemotherapy [slide 19].</strong></p>
  <table>
    <tr><th>Type</th><th>What it means [slide 19]</th><th>How it is given [slide 19]</th></tr>
    <tr><td><strong>Cell-cycle specific</strong></td><td>Only targets cells while they are in a particular phase</td><td>As <strong>continuous infusions</strong> or as <strong>multiple doses in a close timeframe</strong></td></tr>
    <tr><td><strong>Non-cell-cycle specific</strong></td><td>Not schedule dependent (<strong>dose dependent</strong>)</td><td>Can be given <strong>any time</strong></td></tr>
  </table>
  <p><strong>Chemotherapy is given in cycles</strong>: a defined, repeating schedule that <strong>allows recovery from toxicity</strong>, determined by clinical trials [slide 19].
  The protocol sheet on slide 20 is an example of such a schedule; it is not reproduced here because it prints doses.</p>
''' + star("18:55", "I don&rsquo;t want you to memorize anything from this, but more so the principles of what we&rsquo;re looking at.",
           "The protocol sheet is an illustration of cycles, not content.") + '''

  <p><strong>Other types of therapy [slide 21].</strong> <strong>Targeted therapy</strong>: small molecules that target specific extracellular receptors.
  <strong>Biologics</strong>: growth factors, vaccines, monoclonal antibodies, cytokines, which boost the host immune system to fight cancerous cells (5.9 and 5.10).</p>

  <p><strong>Resistance [slide 24]</strong> comes from: <strong>decreased uptake</strong> of the drug; <strong>decreased metabolism of a prodrug</strong>; <strong>increased metabolism</strong> of
  the drug; <strong>increased DNA repair enzymes</strong>; <strong>increased gene transcription of target enzymes</strong>; <strong>increased free radical scavengers</strong>; <strong>mutation of
  the target enzyme</strong>. <strong>Goals of therapy [slide 25]:</strong> curative or palliative treatment, chosen case by case.</p>

  <div class="callout"><strong>Memory aid &mdash; the cancer cell as a building site.</strong>
  <em>A story to hang the slide facts on. When a question asks for a fact, answer from the facts in this section, not from the story.</em>
  <ul>
    <li><strong>Antimetabolites are counterfeit bricks</strong> (5.4): they look like the real nucleotides, the builder cannot tell the difference, and the wall stops going up. Bricks are laid in <strong>S phase</strong>.</li>
    <li><strong>The microtubule drugs jam the crane that pulls the two halves apart</strong> (5.5): taxanes weld the crane so it can never be taken down; vinca alkaloids stop it being assembled. Either way the site is stuck in <strong>mitosis</strong>.</li>
    <li><strong>Topoisomerase inhibitors jam the cable winder</strong> (5.6): the DNA is cut to unwind and never rejoined, so the breaks pile up.</li>
    <li><strong>Alkylating agents pour glue on the blueprints</strong> (5.7): they bind and cross-link the DNA at any stage of the job, so they are <strong>cell-cycle nonspecific</strong>.</li>
    <li><strong>The antidotes are the clean-up crew</strong> (5.12): each one undoes one drug&rsquo;s damage in a specific way &mdash; a substitute part (leucovorin), a solvent (sodium bicarbonate), a demolition crew (glucarpidase), a sponge for the sparks (dexrazoxane), a neutralizer (mesna).</li>
    <li><strong>Where the story breaks:</strong> etoposide is a topoisomerase drug that the slide also says binds tubulin, and the hormonal and targeted drugs do not damage the building at all; they cut its supply lines.</li>
  </ul></div>
'''

# ------------------------------------------------------------------------------------------------- 5.3
BODY += '''
  <h3 class="sub" id="on-classes">5.3 &middot; Objective 1 &mdash; The drug classes and where each one acts</h3>

  <table>
    <tr><th>Category (objective 1)</th><th>Classes and drugs in this lecture</th><th>Section</th></tr>
    <tr><td><strong>Traditional chemotherapy</strong></td><td>Antimetabolites (pyrimidine analogs, purine analogs, folate antagonists); microtubule-targeting drugs (taxanes, vinca alkaloids); topoisomerase inhibitors (epipodophyllotoxins, anthracyclines, camptothecins); alkylating agents (nitrogen mustards, nitrosoureas, platinum analogs, other alkylators). Hormonal therapies sit beside them</td><td>5.4 to 5.8</td></tr>
    <tr><td><strong>Small molecule inhibitors</strong></td><td>Tyrosine kinase inhibitors: imatinib, gefitinib</td><td>5.9</td></tr>
    <tr><td><strong>Monoclonal antibodies</strong></td><td>Rituximab, alemtuzumab, bevacizumab</td><td>5.9</td></tr>
    <tr><td><strong>Immunotherapies</strong></td><td>Interferon alfa, aldesleukin (interleukin 2)</td><td>5.10</td></tr>
  </table>
''' + figx("l13-fig-05.jpg", 520, 428,
           "A central column runs from purine and pyrimidine synthesis to ribonucleotides, deoxyribonucleotides, DNA, RNA, proteins and then enzymes, microtubules and differentiation. Boxes on each side name drug groups with green arrows to the step they block: mercaptopurine and thioguanine inhibit purine ring biosynthesis; pemetrexed and methotrexate inhibit dihydrofolate reduction; fluorouracil inhibits thymidylate synthesis; gemcitabine, cytarabine and others inhibit DNA synthesis; camptothecins, etoposide, teniposide, daunorubicin and doxorubicin block topoisomerase function; platinum analogs, alkylating agents, mitomycin and temozolomide form adducts with DNA; L-asparaginase inhibits protein synthesis; epothilones, taxanes, vinca alkaloids and estramustine inhibit microtubule function; protein tyrosine kinase inhibitors and antibodies block signaling pathways.",
           "Where each group acts, from nucleotide synthesis to microtubules: <strong>purine analogs</strong> stop purine ring biosynthesis, <strong>methotrexate</strong> dihydrofolate reduction, <strong>fluorouracil</strong> thymidylate synthesis, <strong>cytarabine and gemcitabine</strong> DNA synthesis; <strong>topoisomerase blockers</strong> act on DNA, <strong>platinum and alkylating agents form adducts</strong> with it; <strong>taxanes and vinca alkaloids</strong> act on microtubules; <strong>tyrosine kinase inhibitors and antibodies</strong> block signaling pathways.",
           "slide 27 (the deck notes the list is not exhaustive, slide 26)", 560)

# ------------------------------------------------------------------------------------------------- 5.4
BODY += '''
  <h3 class="sub" id="on-antimetabolites">5.4 &middot; Objectives 1&ndash;4 &mdash; Antimetabolites and the methotrexate antidotes</h3>

  <p><strong>The class [slide 28].</strong> Antimetabolites are <strong>similar to the nucleotides that make up DNA and RNA</strong>; the body cannot tell them from the
  naturally occurring nucleotides. They <strong>disrupt replication and cell division by preventing production of nucleic acids</strong>, and they are <strong>not
  selective</strong> for cancerous cells. Three categories: <strong>pyrimidine analogs, purine analogs, folate antagonists</strong>.</p>

  <table>
    <tr><th>Drug</th><th>Mechanism</th><th>Toxicity that marks it</th><th>Intervention</th></tr>
    <tr><td><strong>Cytarabine</strong> (pyrimidine analog) [slide 29]</td><td><strong>Cytidine analog</strong>; phosphorylated, it <strong>inhibits DNA polymerase</strong> (disrupts strand elongation) and is incorporated into DNA as a <strong>chain terminator</strong></td><td>Dose-limiting leukopenia and thrombocytopenia; nausea, vomiting, mucositis; <strong>cerebellar syndrome</strong> at large doses (dysarthria, nystagmus, ataxia), seen with renal dysfunction; <strong>conjunctivitis or keratitis</strong></td><td>Steroid or saline eye drops</td></tr>
    <tr><td><strong>Gemcitabine</strong> (pyrimidine analog) [slide 30]</td><td>Structurally related to cytarabine: a <strong>fluorine-substituted deoxycytidine analog</strong>; inhibits DNA polymerase once incorporated, and <strong>inhibits ribonucleotide reductase</strong> (no deoxyribonucleotides)</td><td>The shared toxicities, plus <strong>flu-like symptoms</strong></td><td><strong>Acetaminophen</strong> for the flu-like symptoms</td></tr>
    <tr><td><strong>Fluorouracil</strong>; <strong>capecitabine</strong> (converted to fluorouracil) [slide 31]</td><td>A <strong>false pyrimidine</strong>: <strong>inhibits thymidylate synthase</strong> and thymidine formation; incorporated into RNA to inhibit its function</td><td>Dose-limiting leukopenia, <strong>diarrhea</strong>, mucositis; cerebellar syndrome at large doses; <strong>hand-foot syndrome</strong>; conjunctivitis or keratitis</td><td>Steroid or saline eye drops</td></tr>
    <tr><td><strong>Mercaptopurine, thioguanine</strong> (purine analogs) [slide 32]</td><td><strong>Prevent purine synthesis</strong> (adenine, guanine); incorporated into DNA and inhibit DNA polymerase</td><td><strong>Hepatotoxicity</strong> and myelosuppression from toxic metabolites; <strong>pharmacogenetic changes in enzyme expression can worsen toxicity</strong></td><td>Testing enzyme expression first lets the dose be lowered for patients who cannot process the drug</td></tr>
    <tr><td><strong>Methotrexate</strong> (folate antagonist) [slides 33 and 34]</td><td><strong>Inhibits dihydrofolate reductase</strong>, so tetrahydrofolate stores fall, thymidylate and purine synthesis fall and RNA and DNA production fall. Also used in rheumatologic conditions</td><td>Myelosuppression, GI toxicity, <strong>hepatotoxicity</strong>, <strong>renal toxicity from methotrexate precipitating in the renal tubules</strong>; highly bound to albumin, so <strong>drugs that displace it may increase toxicity</strong></td><td><strong>Leucovorin, sodium bicarbonate, glucarpidase</strong> (below)</td></tr>
  </table>
''' + star("33:23", "Now, what&rsquo;s unique here? The cerebellar syndrome, this is unique to these pyrimidine analogs&hellip; I&rsquo;m not going to ask you which of these drugs causes nausea vomiting cuz they all do it, right? Which one of these causes myelosuppression? They all do it, okay?",
           "<mark class=\"prof-highlight\">Cerebellar syndrome (dysarthria, nystagmus, ataxia) = the pyrimidine analogs</mark> [slides 29 and 31]. Myelosuppression and nausea never tell one chemotherapy drug from another.") + figx("l13-fig-06.jpg", 488, 368,
           "The folate cycle: tetrahydrofolate (THF) becomes N5,N10-methylene-tetrahydrofolate, which gives its carbon when deoxyuridine monophosphate (dUMP) is turned into deoxythymidine monophosphate (dTMP) by thymidylate synthetase, on the way to DNA; the resulting dihydrofolate (DHF) is recycled to tetrahydrofolate by dihydrofolate reductase (DHFR). A black X marked MTX blocks dihydrofolate reductase, and a black X marked 5-FU blocks thymidylate synthetase.",
           "Two drugs, one cycle: <strong>methotrexate blocks dihydrofolate reductase</strong>, so folate cannot be recycled; <strong>fluorouracil blocks thymidylate synthetase</strong>, so no thymidine is made for DNA.",
           "slides 31 and 33", 520) + '''

  <p><strong>The methotrexate antidotes [slide 34].</strong></p>
  <table>
    <tr><th>Antidote</th><th>What it does [slide 34]</th><th>When</th></tr>
    <tr><td><strong>Folinic acid (leucovorin)</strong> &mdash; &ldquo;leucovorin rescue&rdquo;</td><td>A <strong>reduced folate that bypasses the dihydrofolate reductase block</strong></td><td>Dosing and duration are determined by methotrexate levels</td></tr>
    <tr><td><strong>Sodium bicarbonate</strong></td><td><strong>Alkalinizes the urine</strong> to prevent methotrexate precipitating and to enhance its elimination</td><td>To protect the kidney</td></tr>
    <tr><td><strong>Glucarpidase</strong></td><td><strong>Directly metabolizes methotrexate</strong></td><td>Expensive; good for patients with <strong>renal failure or very high levels</strong></td></tr>
  </table>
''' + star("42:20", "Whenever we have an antidote, I want you to make note of that. And not only just which antidote goes with which drug, but like what is it actually doing? Like be able to describe what these antidotes do to help limit the toxicity from something like methotrexate.",
           "<mark class=\"prof-highlight\">Know each antidote&rsquo;s drug AND its action</mark>: leucovorin bypasses the dihydrofolate reductase block; bicarbonate alkalinizes the urine; glucarpidase breaks methotrexate down. The full antidote table is in 5.12.")

# ------------------------------------------------------------------------------------------------- 5.5
BODY += '''
  <h3 class="sub" id="on-microtubule">5.5 &middot; Objectives 1&ndash;4 &mdash; Microtubule-targeting drugs: taxanes and vinca alkaloids</h3>

  <p><strong>Microtubules [slide 35]</strong> are an integral part of the cytoskeleton and give the cell its structure; they help separate chromosomes and <strong>form
  the mitotic spindle</strong> during replication. Two classes act on them: the <strong>taxanes</strong> and the <strong>vinca alkaloids</strong>.</p>

  <table>
    <tr><th></th><th>Taxanes (plant alkaloids): paclitaxel, docetaxel [slide 36]</th><th>Vinca alkaloids: vincristine, vinblastine, vinorelbine [slide 37]</th></tr>
    <tr><td><strong>Mechanism</strong></td><td><strong>Promote microtubule formation and prevent breakdown</strong>: stable but nonfunctional microtubules that block mitosis</td><td><strong>Bind tubulin and disrupt microtubule formation</strong>: cells cannot complete mitosis</td></tr>
    <tr><td><strong>Toxicity</strong></td><td>Myelosuppression for both; <strong>docetaxel: fluid retention</strong>; <strong>paclitaxel: neurotoxicity (peripheral neuropathies) and hypersensitivity</strong></td><td><strong>Fatal if given intrathecally.</strong> Vinblastine and vinorelbine: dose-limiting <strong>myelosuppression</strong>. Vincristine: dose-limiting <strong>neurotoxicity</strong>, including <strong>paralytic ileus and constipation</strong>. Vesicants</td></tr>
    <tr><td><strong>Intervention</strong></td><td><strong>Both require pretreatment with corticosteroids</strong> to limit side effects</td><td>Never by the intrathecal route; good venous access against extravasation (5.11)</td></tr>
  </table>
  <p>The vincristine row on slide 37 also says &ldquo;including hand-foot syndrome&rdquo;; hand-foot syndrome is keyed to fluorouracil and capecitabine in this guide, and
  no question asks it of vincristine.</p>
''' + star("50:42", "These agents here are fatal if given intrathecally. How do we know this? Because someone&rsquo;s accidentally gotten this intrathecally before&hellip; they could be getting on the same day IV vincristine and also intrathecal methotrexate and mix-ups can happen. But this is a fatal reaction.",
           "<mark class=\"prof-highlight\">Vinca alkaloids: fatal if given intrathecally</mark> [slide 37]. This is the one route he said he would ask (31:19); every bag carries a warning sticker.") + figx("l13-fig-07.jpg", 600, 444,
           "Three microtubule cylinders built of alpha and beta tubulin, each with a plus end at the top and a minus end at the bottom: in a, green cones labeled vinblastine bind at the plus end; in b, yellow blocks labeled tubulin-colchicine complex sit along the wall; in c, red diamonds labeled paclitaxel bind inside the wall.",
           "Different drugs bind microtubules at different sites (vinblastine at the end, paclitaxel along the wall). He said the exact sites are not important for this course: know that taxanes stabilize and vinca alkaloids prevent assembly.",
           "slide 38", 520) + star("54:17", "You can kind of see different places where they&rsquo;re working on the microtubules. It&rsquo;s not really so important for our purposes.",
           "The binding sites are not asked.")

# ------------------------------------------------------------------------------------------------- 5.6
BODY += '''
  <h3 class="sub" id="on-topo">5.6 &middot; Objectives 1&ndash;4 &mdash; Topoisomerase inhibitors: epipodophyllotoxins, anthracyclines, camptothecins</h3>

  <p><strong>Topoisomerases I and II [slide 39]</strong> break and reseal DNA strands so the DNA can wind and unwind; topoisomerase I makes single-strand breaks and
  topoisomerase II double-strand breaks. The inhibitors leave the breaks unrepaired. Three groups: <strong>epipodophyllotoxins, anthracyclines, camptothecins</strong>.</p>
''' + figx("l13-fig-08.jpg", 1275, 1280,
           "Two columns, topoisomerase I and topoisomerase II, each showing the enzyme binding DNA, a drug trapping the enzyme-DNA complex, and DNA replication running into the trapped complex, leading to mutagenesis or recombination and finally a red starburst labeled cell death.",
           "A topoisomerase inhibitor traps the enzyme on cut DNA; when replication reaches the trapped complex the breaks become permanent and the cell dies.",
           "slide 39", 460) + star("55:18", "Topoisomerase one causes single strand breaks, topoisomerase two causes double strand breaks. I don&rsquo;t care if you memorize the difference, just know they&rsquo;re causing these strand breaks to occur and you cannot fix them.",
           "Know <em>which drugs</em> block topoisomerase I (camptothecins) and II (etoposide, anthracyclines); the single-against-double-strand difference is not asked.") + '''

  <table>
    <tr><th>Group and drugs</th><th>Mechanism</th><th>Toxicity</th><th>Intervention</th></tr>
    <tr><td><strong>Epipodophyllotoxins</strong>: etoposide, teniposide [slide 40]</td><td><strong>Inhibit topoisomerase II</strong>, causing DNA strand breakage (the slide also lists binding tubulin)</td><td>Dose-limiting myelosuppression; nausea, vomiting; alopecia</td><td>&mdash;</td></tr>
    <tr><td><strong>Anthracyclines</strong>: doxorubicin, daunorubicin, mitoxantrone [slides 41 and 42]</td><td><strong>Inhibit topoisomerase II</strong>; <strong>intercalate into DNA</strong>; <strong>free radical production</strong></td><td>Myelosuppression; <strong>cardiomyopathy and heart failure</strong> (the myocardium has limited ability to detoxify free radicals); alopecia; <strong>red discoloration of urine, sweat</strong>; <strong>strong vesicants</strong></td><td><strong>A lifetime maximum dose</strong>; a <strong>baseline echocardiogram</strong>; antidote <strong>dexrazoxane</strong>, which <strong>chelates iron to prevent free radical generation</strong> (cardioprotective)</td></tr>
    <tr><td><strong>Camptothecins</strong>: topotecan, irinotecan [slide 43]</td><td><strong>Inhibit topoisomerase I</strong></td><td>Dose-limiting myelosuppression (both); <strong>diarrhea, irinotecan far more than topotecan</strong>; nausea, vomiting; alopecia; <strong>decreased cholinesterase activity (irinotecan)</strong></td><td>&mdash;</td></tr>
  </table>
''' + figx("l13-fig-09.jpg", 500, 188,
           "Line drawings: the doxorubicin molecule plus a DNA double helix gives a DOX-DNA complex, with an arrow pointing to the flat doxorubicin ring wedged between the base pairs.",
           "Doxorubicin <strong>intercalates</strong>: its flat ring slides between the DNA base pairs.",
           "slide 41", 520) + star("58:45", "Notice the unique toxicities here. Cardiomyopathy and heart failure. These drugs actually have a lifetime max dose that you can ever receive. That&rsquo;s kind of unique. We&rsquo;ve never seen a drug before where it says you can only get this much and then never ever again.",
           "<mark class=\"prof-highlight\">Anthracyclines: cardiomyopathy and heart failure; a lifetime maximum dose; baseline echocardiogram</mark> [slide 42].") + star("59:37", "So daunorubicin, doxorubicin, dexrazoxane, keep your D&rsquo;s together, that could help. And what this will do is it&rsquo;ll actually chelate iron. And this helps to prevent the free radical formation in the first place.",
           "<mark class=\"prof-highlight\">Dexrazoxane chelates iron, so fewer free radicals reach the heart</mark> [slide 42]. He added that the red color shows in urine and sweat and can interfere with color-based laboratory tests.") + star("1:00:40", "Irinotecan causing diarrhea. Why does it cause diarrhea in particular? Is because it actually works as a cholinesterase inhibitor&hellip; This will cause acetylcholine levels to go up, which will activate the muscarinic receptors in the GI tract to increase peristalsis to cause diarrhea.",
           "<mark class=\"prof-highlight\">Irinotecan&rsquo;s diarrhea comes from decreased cholinesterase activity</mark> [slide 43]: more acetylcholine, more gut motility.")

# ------------------------------------------------------------------------------------------------- 5.7
BODY += '''
  <h3 class="sub" id="on-alkylating">5.7 &middot; Objectives 1&ndash;4 &mdash; Alkylating agents</h3>

  <p><strong>The class [slide 44].</strong> The <strong>oldest and most useful class</strong> of chemotherapy, developed after <strong>myelosuppression and lymph node shrinkage
  were seen after mustard gas exposure</strong> in World War I; clinical trials proved their use in the mid-1940s. They <strong>covalently bind to alkyl groups in proteins and
  DNA</strong> and <strong>may cross-link between strands or between bases in the same strand</strong>; they are <strong>cell-cycle non-specific</strong>. Class toxicity: cytotoxic,
  mutagenic, teratogenic, carcinogenic, myelosuppressive, and <strong>pulmonary fibrosis</strong>.</p>

  <table>
    <tr><th>Group and drugs</th><th>What sets it apart</th><th>Toxicity</th><th>Intervention</th></tr>
    <tr><td><strong>Nitrogen mustards</strong>: cyclophosphamide, ifosfamide [slide 45]</td><td>Used for many solid tumors and hematologic cancers</td><td><strong>Toxic metabolite acrolein causes a hemorrhagic cystitis</strong>; central nervous system toxicity, <strong>encephalopathy (more with ifosfamide)</strong>; renal toxicity; myelosuppression; alopecia; nausea and vomiting</td><td>Antidote <strong>mesna</strong>: <strong>binds to and inactivates acrolein</strong>; give with <strong>vigorous hydration</strong></td></tr>
    <tr><td><strong>Nitrosoureas</strong>: carmustine, lomustine [slide 46]</td><td><strong>Lipophilic, so used for brain cancers</strong>; can prepare patients for a bone marrow transplant</td><td><strong>Myelosuppression, possibly fatal</strong>; the nadir may be <strong>delayed 4 to 6 weeks</strong> and can last up to 2 weeks</td><td>Keep following counts for weeks</td></tr>
    <tr><td><strong>Platinum analogs</strong>: cisplatin, carboplatin, oxaliplatin [slide 47]</td><td><strong>Bind to and distort DNA</strong> so the bases cannot line up</td><td><strong>Nephrotoxicity</strong>; <strong>ototoxicity</strong>; <strong>peripheral neuropathy</strong>; hypersensitivity or anaphylaxis; severe nausea and vomiting</td><td>Nephrotoxicity is managed with <strong>vigorous hydration</strong></td></tr>
    <tr><td><strong>Other alkylators</strong>: dacarbazine, temozolomide [slide 48]</td><td>Metabolized to <strong>MTIC, which methylates guanine</strong>; inhibit DNA, RNA and protein synthesis</td><td>Vomiting, alopecia, myelosuppression</td><td>&mdash;</td></tr>
    <tr><td><strong>Other alkylator</strong>: busulfan [slide 49]</td><td>Acts like the nitrogen mustards</td><td>Myelosuppression; GI; <strong>pulmonary fibrosis</strong>; <strong>seizures</strong>; <strong>hepatotoxicity</strong></td><td>Watch lungs and liver</td></tr>
  </table>
''' + figx("l13-fig-10.jpg", 856, 488,
           "Two DNA double helices with platinum atoms bound to guanine bases: on the left, platinum links guanines on opposite strands (labeled inter-strand cross-links) and one platinum binds a protein; on the right, platinum links neighboring bases on one strand (labeled intra-strand adduct); N7-guanine is labeled in red.",
           "Platinum binds guanine (at N7) and <strong>cross-links</strong> the DNA, between strands or within one strand, so the bases cannot line up.",
           "slide 47", 560) + star("1:04:13", "This can form a toxic metabolite called acrolein. And acrolein is not great because once it gets into the bladder, it can actually cause this hemorrhagic cystitis here. We fortunately do have an antidote for this, and this is a drug called Mesna.",
           "<mark class=\"prof-highlight\">Cyclophosphamide and ifosfamide &rarr; acrolein &rarr; hemorrhagic cystitis; mesna binds acrolein, plus vigorous hydration</mark> [slide 45].") + star("1:09:18", "This one is notable because this one is really well known for causing pulmonary fibrosis. It&rsquo;s called busulfan lung.",
           "<mark class=\"prof-highlight\">Busulfan: pulmonary fibrosis</mark> (with seizures and hepatotoxicity) [slide 49]. Pulmonary fibrosis is on the class slide too [slide 44].")

# ------------------------------------------------------------------------------------------------- 5.8
BODY += '''
  <h3 class="sub" id="on-hormonal">5.8 &middot; Objectives 1&ndash;3 &mdash; Hormonal therapies</h3>

  <p><strong>Why they work [slides 51 to 53].</strong> Tumor growth in certain tissues is regulated by steroid hormones. Steroid hormones bind a steroid responsive
  element on DNA, which activates gene expression (usually of growth factors); in the presence of hormone, oncogenes can drive tumor growth. So hormonal therapy is
  <strong>effective for hormone-sensitive cancers</strong> (prostate, breast, endometrial) and aims to <strong>antagonize the receptors or prevent production</strong> of the sex
  hormones. <strong>Anti-estrogens</strong>: breast, uterine, cervix, ovaries. <strong>Anti-androgens</strong>: testicular and prostate. <strong>Corticosteroids</strong>
  (prednisone, dexamethasone) are used for their <strong>lymphotoxic</strong> effects &mdash; glucocorticoids suppress white blood cells and lower leukemic cells in acute
  lymphoblastic leukemia &mdash; and <strong>also treat chemotherapy-induced nausea and vomiting</strong>.</p>

  <table>
    <tr><th>Drug</th><th>Class</th><th>Agonist or antagonist, and where</th><th>Use</th><th>Toxicity</th></tr>
    <tr><td><strong>Tamoxifen</strong> [slides 54 and 55]</td><td>Estrogen partial agonist: a selective estrogen receptor modulator; competes with estrogen for the receptor</td><td><strong>Antagonist on breast tissue; agonist in endometrium, bone, liver</strong></td><td>Estrogen-dependent breast tumors; has been used to reduce the risk of breast tumors in women with a strong family history</td><td>Hot flashes, nausea, vomiting, myelosuppression, <strong>deep vein thrombosis, pulmonary embolism</strong>; <strong>linked to endometrial cancer</strong>. Positive estrogenic effects on bone and cholesterol</td></tr>
    <tr><td><strong>Raloxifene</strong> [slide 56]</td><td>Selective estrogen receptor modulator</td><td>Estrogen effects in bone and the cardiovascular system; <strong>antagonist in breast AND uterine tissue</strong></td><td><strong>Mainly osteoporosis</strong></td><td>&mdash;</td></tr>
    <tr><td><strong>Fulvestrant</strong> [slide 57]</td><td>Selective estrogen receptor down regulator</td><td><strong>Pure anti-estrogen</strong></td><td>Hormone-sensitive metastatic breast cancer</td><td>Nausea, pain, vasodilatation, headache</td></tr>
    <tr><td><strong>Anastrozole, letrozole</strong> [slide 58]</td><td><strong>Competitive aromatase inhibitors</strong></td><td>Lower estrogen</td><td>Taken by mouth in postmenopausal estrogen-sensitive breast cancer; <strong>replacing tamoxifen</strong></td><td>Nausea, hot flashes, hair thinning, muscle pain</td></tr>
    <tr><td><strong>Exemestane</strong> [slide 59]</td><td><strong>Irreversible aromatase inhibitor</strong></td><td>Lowers estrogen about 90 percent</td><td>Women <strong>no longer sensitive to tamoxifen</strong></td><td>Nausea, hot flashes, edema, fatigue; fewer gynecological symptoms; <strong>more visual disturbances and bone fractures</strong></td></tr>
    <tr><td><strong>Flutamide, nilutamide, bicalutamide</strong> [slide 60]</td><td>Synthetic anti-androgens</td><td><strong>Bind the androgen receptor</strong>, blocking testosterone stimulation of cancer cells</td><td>Prostate cancer; <strong>usually given with leuprolide or goserelin</strong></td><td><strong>Gynecomastia</strong>, GI distress</td></tr>
    <tr><td><strong>Leuprolide, goserelin</strong> [slide 61]</td><td>Gonadotropin-releasing hormone analogs</td><td>Occupy the luteinizing hormone-releasing hormone receptor in the pituitary <strong>continuously</strong>, <strong>desensitize</strong> it and inhibit release of follicle-stimulating and luteinizing hormone, which drive testosterone release</td><td>Lower testosterone</td><td>Impotence, hot flashes, gynecomastia, nausea, vomiting</td></tr>
  </table>
  <p>In the recording he linked the effects to the mechanism: removing estrogen brings menopausal effects and bone loss; blocking testosterone brings feminizing effects
  (gynecomastia); tamoxifen&rsquo;s agonism in the liver raises clotting factors, hence the clots, and in the endometrium, hence the cancer link. Hormonal drugs are more targeted than
  traditional chemotherapy: no life-threatening myelosuppression, but fewer patients they can treat.</p>
'''

# ------------------------------------------------------------------------------------------------- 5.9
BODY += '''
  <h3 class="sub" id="on-targeted">5.9 &middot; Objectives 1&ndash;3 &mdash; Small molecule inhibitors and monoclonal antibodies</h3>

  <p><strong>Protein kinases [slide 63]</strong> are a critical part of signal transduction (the genome codes about 550 protein kinases and 130 protein phosphatases). Two types:
  <strong>receptor tyrosine kinases</strong> (insulin, epidermal growth factor, platelet-derived growth factor, fibroblast growth factor and vascular endothelial growth factor
  receptors) and <strong>enzymatic tyrosine kinases</strong> (MAP, RAS, MEK). Targeted therapy uses <strong>small molecules that target specific receptors</strong> [slide 21].</p>
''' + figx("l13-fig-11.jpg", 900, 512,
           "Four panels: 1, two receptor tyrosine kinase proteins sit in the membrane as inactive monomers with tyrosines on their cytoplasmic tails; 2, signal molecules bind and the receptors pair into a dimer; 3, six ATP give six ADP as the tyrosines become phosphorylated, a fully activated receptor tyrosine kinase; 4, inactive relay proteins bind the phosphorylated tyrosines and become activated, producing cellular responses 1 and 2.",
           "A <strong>receptor tyrosine kinase</strong>: the signal pairs the receptors, they phosphorylate each other&rsquo;s tyrosines, and relay proteins carry the growth signal on. A tyrosine kinase inhibitor stops that signal.",
           "slide 64") + figx("l13-fig-04.jpg", 520, 526,
           "A growth factor receptor in the cell membrane: 1, an antibody blocks the receptor from outside; 2, an antibody binds the growth factor itself; 3, tyrosine kinase inhibitors block the kinase domain inside the cell; 4, an X blocks the downstream MAPK pathway signal to DNA.",
           "Where targeted drugs act: <strong>antibodies</strong> on the receptor or its growth factor outside the cell; <strong>tyrosine kinase inhibitors</strong> on the kinase domain inside.",
           "slide 21", 440) + '''

  <table>
    <tr><th>Drug</th><th>Target</th><th>Toxicity</th></tr>
    <tr><td><strong>Imatinib</strong> (oral) [slide 66]</td><td>A <strong>myeloid tyrosine kinase inhibitor</strong>: lowers the myeloid tyrosine kinases responsible for cell proliferation</td><td>Nausea, vomiting, <strong>edema</strong></td></tr>
    <tr><td><strong>Gefitinib</strong> [slide 66]</td><td>An <strong>epidermal growth factor receptor tyrosine kinase inhibitor</strong></td><td>Diarrhea, <strong>rash</strong>, nausea, vomiting, <strong>dry skin</strong></td></tr>
  </table>
''' + star("1:20:51", "Do I expect you to memorize those? No. But I want you to get is the concept. Is it because these are so laser focused for these specific cancer types",
           "The mutation names on slide 66 are not asked. The concept is: a narrow target means fewer toxicities (no wiped-out marrow, gut or hair) but fewer patients who can use the drug.") + '''

  <p><strong>Monoclonal antibodies [slide 67].</strong> The name gives the build: <strong>-ximab = chimeric</strong>, <strong>-umab = humanized</strong>.</p>
  <table>
    <tr><th>Antibody</th><th>Target and action</th><th>Toxicity</th></tr>
    <tr><td><strong>Rituximab</strong> [slides 68 and 69]</td><td>A <strong>chimeric human-murine antibody to CD20 on B lymphocytes</strong>; 90 percent of non-Hodgkin lymphoma cells express CD20, which regulates a step in cell-cycle activation. Blocking CD20 brings complement-mediated lysis, apoptosis and antibody-mediated cytotoxicity</td><td><strong>Infusion-related flu-like syndrome</strong>; nausea, vomiting; urticaria; bronchospasm; mild myelosuppression</td></tr>
    <tr><td><strong>Alemtuzumab</strong> [slide 70]</td><td>Binds the <strong>CD52 antigen on T and B lymphomas</strong> and induces cellular cytotoxicity; lymphomas and chronic lymphocytic leukemia</td><td>Infusion reaction, <strong>decreased T cells, opportunistic infections</strong></td></tr>
    <tr><td><strong>Bevacizumab</strong> [slide 71]</td><td>An antibody to <strong>vascular endothelial growth factor</strong>: blocks <strong>angiogenesis</strong></td><td><strong>Severe hypertension</strong>, <strong>proteinuria</strong>, heart failure</td></tr>
  </table>
  <p>In the recording he described pretreating rituximab infusions (acetaminophen, an antihistamine, a corticosteroid) to limit the infusion reactions; the slide lists the reaction itself.
  Note that the hematologic lecture calls abciximab &ldquo;humanized&rdquo; although its name ends in -ximab; no question turns on that.</p>
'''

# ------------------------------------------------------------------------------------------------- 5.10
BODY += '''
  <h3 class="sub" id="on-immuno">5.10 &middot; Objectives 1&ndash;3 and 5 &mdash; Immunotherapies: interferon alfa and aldesleukin</h3>

  <p><strong>Immunotherapy [slide 72].</strong> Tumor cells express proteins on their surface (&ldquo;tumor associated cell surface antigens&rdquo;) that the patient&rsquo;s immune
  system can attack, but tumor cells are <strong>less antigenic than foreign cells</strong>.</p>
  <table>
    <tr><th></th><th>Interferon alfa [slides 73 to 75]</th><th>Aldesleukin (interleukin 2) [slides 76 to 78]</th></tr>
    <tr><td><strong>What it is</strong></td><td>Alfa 2a and alfa 2b; a human recombinant form made in <i>E. coli</i></td><td>Interleukins are molecular messengers between leukocytes; interleukin 2 is the <strong>T-cell growth factor</strong></td></tr>
    <tr><td><strong>Action</strong></td><td>Increases the <strong>cytotoxicity of natural killer cells</strong>, the <strong>phagocytic ability of macrophages</strong> and the macrophage&rsquo;s ability to present processed antigen to T-helper cells</td><td>Regulates the proliferation, differentiation and recruitment of T cells, B cells and thymocytes</td></tr>
    <tr><td><strong>Adverse effects</strong></td><td><strong>Flu-like symptoms</strong> (fever, chills, myalgia, headache, hair loss) that <strong>diminish with time with daily administration</strong>; dizziness, confusion, <strong>depression</strong>, aggressive behavior, decreased mental status, visual problems, coma</td><td>Fever, chills, myalgia, nausea, vomiting; <strong>capillary leak syndrome</strong> with hypotension (most need pressor therapy); arrhythmias, myocardial infarction, heart failure; pulmonary edema and failure; central nervous system effects up to seizures and coma; hepatotoxicity; myelosuppression</td></tr>
    <tr><td><strong>Avoid / caution</strong></td><td><strong>Contraindicated in pregnancy</strong>; no breastfeeding; passes to the fetus</td><td><strong>Extreme caution</strong> in cardiac, pulmonary, renal or hepatic disease or seizure disorders; avoid pregnancy and breastfeeding</td></tr>
    <tr><td><strong>Patient education</strong></td><td>The flu-like symptoms ease with time; report mood changes</td><td><strong>Patients should understand that serious adverse effects occur with normal therapeutic doses</strong></td></tr>
  </table>
  <p>Interferon&rsquo;s indication list (slide 74) is long and is not asked. In the recording he added that interferon carries boxed warnings for neuropsychiatric effects such as depression;
  the slide lists the effects themselves.</p>
'''

# ------------------------------------------------------------------------------------------------- 5.11
BODY += '''
  <h3 class="sub" id="on-supportive">5.11 &middot; Objectives 4 and 5 &mdash; Monitoring, safe handling and supportive care</h3>

  <p><strong>Dosing and administration [slide 79].</strong> Many regimens are <strong>count dependent</strong>: the hematologic system needs varying time to recover, so
  <strong>monitor platelets and the absolute neutrophil count</strong>. <strong>Monitor organ function</strong>: renal function, urinalysis, hepatic function. Watch how each drug is
  dosed: by age, by body surface area, or by weight.</p>

  <p><strong>Safety and handling [slide 80].</strong> <strong>Proper personal protective equipment</strong> when handling or giving chemotherapy: gloves, gowns, shoe covers; a mask and
  eye protection if there is a risk of aerosolization. <strong>Patient excreta should be considered hazardous</strong> (diapers, blood); for how long depends on the drug.</p>

  <p><strong>Hematologic supportive care [slide 81].</strong> <strong>Myelosuppression is the most common dose-limiting side effect</strong>, and it takes time to develop.
  <strong>White blood cells deplete faster than platelets</strong> because of their life spans (6 to 12 hours against 5 to 10 days); <strong>anemia can occur months after
  chemotherapy</strong> (the red cell lives 120 days). The patient has a higher risk of infection, anemia and bleeding. <strong>Avoid rectal administration in neutropenic
  patients</strong>, and <strong>avoid fresh flowers or fruits that don&rsquo;t need to be peeled</strong>. Counts can be corrected with <strong>time, replacement, or colony
  stimulating factors</strong>.</p>
''' + figx("l13-fig-12.jpg", 520, 507,
           "Hematopoiesis: a totipotent stem cell gives a lymphocyte progenitor (B cells, T cells, natural killer cells; interleukins 1, 2, 3, 4 and 6) and a myeloid progenitor that leads to red blood cells (erythropoietin), granulocytes (granulocyte-macrophage and granulocyte colony-stimulating factors), monocytes (macrophage colony-stimulating factor) and, through the megakaryocyte, platelets (interleukins 6 and 11, thrombopoietin).",
           "Each blood line has its own growth factor; the short-lived white cells fall first after chemotherapy, platelets later and red cells months later. Colony stimulating factors can bring the counts back.",
           "slide 81", 480) + star("1:33:46", "When a patient is receiving chemotherapy and they&rsquo;re neutropenic, remember it&rsquo;s not just the blood cells that are affected, it&rsquo;s also their GI cells too. And so what you&rsquo;ll find is in the rectum, the tissue becomes what they call friable&hellip; anything there placed in the rectum could cause little micro tears. And what else lives in the rectum? Bacteria.",
           "<mark class=\"prof-highlight\">No suppositories, rectal temperatures or rectal examinations in the neutropenic patient</mark> [slide 81]: the friable rectal lining tears and lets gut bacteria into the blood.") + '''

  <p><strong>GI supportive care [slide 82].</strong> <strong>Nausea and vomiting are very common</strong> with chemotherapy (the antiemetics belong to the GI lecture). The slide
  83 table ranks drugs by emetogenic potential; it prints doses and is not reproduced. <strong>Mucositis</strong> is very painful, may stop the patient eating and drinking, and invites
  infection: <strong>good oral hygiene, salt rinses, chlorhexidine</strong>.</p>

  <p><strong>Skin [slide 84].</strong> <strong>Alopecia</strong> is very distressing for patients and has <strong>no good pharmacotherapy</strong>. <strong>Extravasation</strong> of
  <strong>anthracyclines, vinca alkaloids and taxanes</strong> causes <strong>severe tissue damage</strong>; most cases are managed with <strong>cold or hot compresses depending on the
  drug</strong>, and <strong>hyaluronidase</strong> can break down subdermal tissue to aid absorption. In the recording he added the prevention: good venous access, a central line
  (a peripherally inserted central catheter or a port) rather than a peripheral vein.</p>
'''

# ------------------------------------------------------------------------------------------------- 5.12
BODY += '''
  <h3 class="sub" id="on-summary">5.12 &middot; Objectives 3&ndash;5 &mdash; Unique against shared toxicities, the antidotes, monitoring and patient education</h3>

  <p><strong>Common adverse events (objective 3): every traditional chemotherapy drug</strong> causes myelosuppression, nausea and vomiting, mucositis or stomatitis and alopecia,
  because they kill rapidly dividing cells [slide 23]. These never identify a drug.</p>

  <p><strong>Unique adverse events (objective 3).</strong></p>
  <table>
    <tr><th>Unique toxicity</th><th>Drug or class</th></tr>
    <tr><td>Cerebellar syndrome (dysarthria, nystagmus, ataxia)</td><td>Pyrimidine analogs: cytarabine, fluorouracil [slides 29 and 31]</td></tr>
    <tr><td>Flu-like symptoms (treated with acetaminophen)</td><td>Gemcitabine [slide 30]</td></tr>
    <tr><td>Hand-foot syndrome</td><td>Fluorouracil, capecitabine [slide 31]</td></tr>
    <tr><td>Hepatotoxicity worsened by enzyme genetics</td><td>Mercaptopurine, thioguanine [slide 32]</td></tr>
    <tr><td>Renal toxicity from precipitation in the tubules</td><td>Methotrexate [slide 34]</td></tr>
    <tr><td>Fluid retention</td><td>Docetaxel [slide 36]</td></tr>
    <tr><td>Peripheral neuropathy and hypersensitivity</td><td>Paclitaxel [slide 36]</td></tr>
    <tr><td>Fatal if given intrathecally; neurotoxicity with paralytic ileus (vincristine)</td><td>Vinca alkaloids [slide 37]</td></tr>
    <tr><td>Cardiomyopathy and heart failure (lifetime maximum dose); red urine and sweat</td><td>Anthracyclines [slide 42]</td></tr>
    <tr><td>Diarrhea from decreased cholinesterase activity</td><td>Irinotecan [slide 43]</td></tr>
    <tr><td>Hemorrhagic cystitis (acrolein); encephalopathy, more with ifosfamide</td><td>Cyclophosphamide, ifosfamide [slide 45]</td></tr>
    <tr><td>Delayed nadir, 4 to 6 weeks</td><td>Nitrosoureas [slide 46]</td></tr>
    <tr><td>Nephrotoxicity, ototoxicity, peripheral neuropathy</td><td>Platinum analogs [slide 47]</td></tr>
    <tr><td>Pulmonary fibrosis, seizures</td><td>Busulfan (pulmonary fibrosis also on the alkylator class slide) [slides 44 and 49]</td></tr>
    <tr><td>Endometrial cancer, deep vein thrombosis and pulmonary embolism</td><td>Tamoxifen [slide 55]</td></tr>
    <tr><td>Gynecomastia</td><td>Anti-androgens; leuprolide, goserelin [slides 60 and 61]</td></tr>
    <tr><td>Opportunistic infections, decreased T cells</td><td>Alemtuzumab [slide 70]</td></tr>
    <tr><td>Severe hypertension, proteinuria</td><td>Bevacizumab [slide 71]</td></tr>
    <tr><td>Depression, confusion; flu-like symptoms that fade</td><td>Interferon alfa [slide 75]</td></tr>
    <tr><td>Capillary leak syndrome</td><td>Aldesleukin [slide 77]</td></tr>
  </table>

  <p><strong>Antidotes and protective drugs (objective 4).</strong></p>
  <table>
    <tr><th>Antidote or intervention</th><th>For</th><th>What it does</th></tr>
    <tr><td><strong>Leucovorin</strong> (folinic acid)</td><td>Methotrexate</td><td>A reduced folate that bypasses the dihydrofolate reductase block [slide 34]</td></tr>
    <tr><td><strong>Sodium bicarbonate</strong></td><td>Methotrexate</td><td>Alkalinizes the urine to prevent precipitation and enhance elimination [slide 34]</td></tr>
    <tr><td><strong>Glucarpidase</strong></td><td>Methotrexate (renal failure, very high levels)</td><td>Directly metabolizes methotrexate [slide 34]</td></tr>
    <tr><td><strong>Dexrazoxane</strong></td><td>Anthracyclines</td><td>Chelates iron to prevent free radical generation: cardioprotective [slide 42]</td></tr>
    <tr><td><strong>Mesna</strong></td><td>Cyclophosphamide, ifosfamide</td><td>Binds to and inactivates acrolein; given with vigorous hydration [slide 45]</td></tr>
    <tr><td><strong>Vigorous hydration</strong></td><td>Platinum analogs</td><td>Manages nephrotoxicity [slide 47]</td></tr>
    <tr><td><strong>Corticosteroid pretreatment</strong></td><td>Paclitaxel, docetaxel</td><td>Limits side effects [slide 36]</td></tr>
    <tr><td><strong>Acetaminophen</strong></td><td>Gemcitabine</td><td>Treats the flu-like symptoms [slide 30]</td></tr>
    <tr><td><strong>Steroid or saline eye drops</strong></td><td>Cytarabine, fluorouracil</td><td>Treat conjunctivitis and keratitis [slides 29 and 31]</td></tr>
    <tr><td><strong>Hyaluronidase</strong>; cold or hot compresses</td><td>Extravasation (anthracyclines, vinca alkaloids, taxanes)</td><td>Breaks down subdermal tissue to aid absorption [slide 84]</td></tr>
    <tr><td><strong>Colony stimulating factors</strong>, replacement, time</td><td>Myelosuppression</td><td>Restore the counts [slide 81]</td></tr>
    <tr><td><strong>Salt rinses, chlorhexidine</strong>, oral hygiene</td><td>Mucositis</td><td>Protect the mouth from pain and infection [slide 82]</td></tr>
  </table>
''' + star("46:28", "So again, know which antidotes go with which drug and then what type of toxicities are actually trying to manage.",
           "<mark class=\"prof-highlight\">Antidote, drug, toxicity, action: all four for each row of the table above.</mark>") + '''

  <h4 class="subsub">Clinical monitoring (objective 4)</h4>
  <ul>
    <li><strong>Counts before each cycle:</strong> platelets and the absolute neutrophil count [slide 79]; for the nitrosoureas, keep watching for 4 to 6 weeks [slide 46].</li>
    <li><strong>Organ function:</strong> renal function, urinalysis, hepatic function [slide 79]; renal function especially with high-dose cytarabine and fluorouracil (cerebellar syndrome) and methotrexate [slides 29, 31 and 34].</li>
    <li><strong>Anthracyclines:</strong> a baseline echocardiogram and the lifetime maximum dose [slide 42].</li>
    <li><strong>Methotrexate:</strong> levels guide leucovorin dosing [slide 34]. <strong>Alkylating agents:</strong> pulmonary fibrosis [slide 44].</li>
    <li><strong>Mercaptopurine:</strong> genetic differences in enzyme expression change toxicity [slide 32].</li>
  </ul>

  <h4 class="subsub">Patient education (objective 5)</h4>
  <ul>
    <li><strong>Neutropenia:</strong> no rectal medications or temperatures; avoid fresh flowers and unpeeled fruit; report fever [slide 81].</li>
    <li><strong>Anthracyclines:</strong> urine and sweat may turn red [slide 42].</li>
    <li><strong>Mouth care:</strong> oral hygiene, salt rinses, chlorhexidine [slide 82]. <strong>Alopecia:</strong> no good drug prevents it [slide 84].</li>
    <li><strong>Infusion site:</strong> report pain or swelling at the line (extravasation) [slide 84].</li>
    <li><strong>Tamoxifen:</strong> report leg swelling, chest pain or abnormal uterine bleeding [slide 55]. <strong>Interferon:</strong> flu-like symptoms fade with time; report low mood [slide 75]. <strong>Aldesleukin:</strong> serious effects occur even at normal doses [slide 78].</li>
    <li><strong>Pregnancy:</strong> interferon is contraindicated and aldesleukin avoided [slides 75 and 78].</li>
    <li><strong>Handling at home:</strong> excreta are hazardous for a time after treatment [slide 80].</li>
  </ul>

  <div class="callout"><strong>What is left out of this section, and why.</strong>
  <ul>
    <li><strong>Doses</strong>: the protocol sheet (slide 20) and the emetogenic table (slide 83) print doses and are not shown; schedules (interferon, rituximab, fulvestrant, leuprolide) are not asked.</li>
    <li><strong>Which cancers each chemotherapy drug treats</strong> (slides 29, 31 to 33, 45, 66, 70, 71, 74): not tested, in his words. The 5-fluorouracil slide repeats cytarabine&rsquo;s &ldquo;many types of leukemia&rdquo;; that line is not used.</li>
    <li><strong>Routes</strong> other than the fatal intrathecal vinca alkaloids; <strong>abbreviations</strong> of the drug names; the <strong>mutation names</strong> on slide 66.</li>
    <li><strong>Slide points not asked:</strong> etoposide &ldquo;binds tubulin&rdquo; (slide 40, beside its topoisomerase II mechanism) and vincristine &ldquo;hand-foot syndrome&rdquo; (slide 37).</li>
    <li><strong>Slides not represented as figures:</strong> 1 (title), 2 (objectives), section titles (26, 50, 62), 85 (&ldquo;Questions?&rdquo;), the chemical structures and plant photographs, the mustard gas poster (44), the Gliadel wafer (46), and the epidermal growth factor receptor cascade (65).</li>
  </ul></div>

</section>
'''
