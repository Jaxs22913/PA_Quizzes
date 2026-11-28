# -*- coding: utf-8 -*-
"""Section 19 of the Microbiology Exam 3 guide -- RNA Viruses of Medical Importance (Dr. Fair, 20 November 2026).

Same contract as _micro_e3_guide_l18.py (FIG, DECK, IMAGES, extract(), TOC, SECTION, TEST) so
tools/build_micro_e3_guide.py splices it like the others. The deck is 85 slides and 13 families plus prions, so the
body is written in two parts:
  this module                        the head, the family tree (19.1, Table 25.1), objectives 1-2 (19.2-19.3),
                                     objectives 4-6 drawn together (19.26-19.28), 19.29 (where the slides disagree)
                                     and the Test-yourself bank
  _micro_e3_guide_l19_viruses.py     objective 3 family by family in deck order (19.4-19.25); exports TOC, BODY,
                                     TEST, NOTES
Figures are declared inline with fig() (_micro_e3_guide_l19_figs.py), which records the picture for extract() and
writes the true width and height into the <img>.

Attribution: Dr. Fair (she/her). The deck file is "PAJ5200.RNA viruses of Medical importance.pptx" (her PAJ5200.*
naming); the calendar and the syllabus call it Lecture 19 (20 November 2026).

Instructional objectives are VERBATIM from the syllabus; the deck's objective slide (slide 3) matches. Their "RNA"
is written &#82;NA so the assembler's PROSE_FIXES do not expand it inside the quotation. They are
answered in order: objective 1 in 19.2, objective 2 in 19.3, objective 3 family by family in 19.4-19.25 (after the
family tree in 19.1), objective 4 in 19.26, objective 5 in 19.27, objective 6 in 19.28.

Content is from the VISIBLE slides only, text and pictures (speaker notes do not count). Every slide was viewed as a
1920-pixel render and every placed picture at full size. Picture-of-a-table slides transcribed row for row: Table
25.1 (slides 5, 18, 29, 37, 50, 65, 78: one picture, red arrows drawn on each slide), Table 25.2 (slide 8), Table
25.A (slide 63), Table 25.5 (slide 81). Pictures left out are listed in the fragment's docstring.

The MICROL19AUDIO comment marks where the recording box goes; the recording pass (the caller) inserts it. Nothing in
this module claims what was said aloud.
"""
import os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

from _micro_e3_guide_l19_figs import FIG, DECK, DECK_HTML, IMAGES, fig, extract, MH  # noqa: F401

import _micro_e3_guide_l19_viruses as V      # noqa: E402  (calls fig() at import)


TOC = """
  <a class="top-link" href="#rna-viruses">19 &middot; Ribonucleic Acid (RNA) Viruses of Medical Importance</a>
  <a class="sub-link" href="#rna-audio">&#9733; What the recording adds</a>
  <a class="sub-link" href="#rna-families">19.1 The RNA virus families at a glance (Table 25.1)</a>
  <a class="sub-link" href="#rna-replication">19.2 Objective 1 &mdash; The steps of RNA virus replication</a>
  <a class="sub-link" href="#rna-genetics">19.3 Objective 2 &mdash; How RNA viruses alter their genetics</a>""" + V.TOC + """
  <a class="sub-link" href="#rna-transmission">19.26 Objective 4 &mdash; How humans acquire each virus</a>
  <a class="sub-link" href="#rna-vaccines">19.27 Objective 5 &mdash; Vaccination against the RNA viruses</a>
  <a class="sub-link" href="#rna-labs">19.28 Objective 6 &mdash; The laboratory tests compared</a>
  <a class="sub-link" href="#rna-notes">19.29 Where the slides disagree, and where current practice differs</a>
"""

SECTION_HEAD = """
<section class="deck" id="rna-viruses">
  <h2 class="deck-title">19 &middot; Ribonucleic Acid (RNA) Viruses of Medical Importance</h2>
  <p class="lecturer">Dr. Fair &middot; Lecture 19 &middot; 20 November 2026</p>
  <div class="io-box">
    <h3>Instructional Objectives</h3>
    <ol>
      <li>Recall the steps of &#82;NA virus replication.</li>
      <li>Explain the methods &#82;NA viruses use to alter their genetics.</li>
      <li>Compare and contrast the morphology, medium, laboratory tests, biochemical reactions, diseases, clinical
      manifestations, methods of treatment, and prevention of &#82;NA viruses of medical importance.</li>
      <li>Describe the modes of transmission by which humans acquire &#82;NA viruses of medical importance.</li>
      <li>Explain the principles and methods of vaccination against specific &#82;NA viruses that infect humans.</li>
      <li>Differentiate between the various laboratory tests used in the diagnosis of &#82;NA viruses that infect
      humans.</li>
    </ol>
  </div>

  <div class="callout"><strong>Sort first by envelope, then by strand.</strong> The RNA viruses of this lecture are
  assigned to families by their <strong>envelope</strong>, their <strong>capsid</strong> and the <strong>nature of their
  RNA genome</strong>; most are <strong>single-stranded</strong>, a few <strong>double-stranded</strong> (the
  reoviruses). Learn the family tree (19.1), how influenza, the paramyxoviruses and human immunodeficiency virus
  replicate (19.2) and how influenza and human immunodeficiency virus change their genes (19.3: <strong>drift, shift,
  reverse transcription</strong>); then each family&rsquo;s diseases (19.4&ndash;19.25); then the same viruses read
  across for <strong>transmission</strong> (19.26), <strong>vaccines</strong> (19.27) and <strong>laboratory
  tests</strong> (19.28). Prions (19.25) close the deck: infectious, but <strong>protein only</strong>.</div>

<!--MICROL19AUDIO-->
  <div class="prof-flag" id="rna-audio"><span class="prof-flag-label">&#9733; From the lecture recording &mdash; 20 November 2026</span>
  <p>About an hour and a quarter with Dr. Fair in two parts (Jaxon&rsquo;s recording): part 1, 45 minutes, from the
  influenza spike figure (slide 8) to the hemorrhagic fevers (slide 49), then the break; part 2, 33 minutes, from the
  retroviruses (slide 50) to the prions (slide 84). <b>Slides 1&ndash;7 were not recorded</b> (the title, the bird
  chart, the objectives, the introduction to the ribonucleic acid viruses, the first family table, how influenza
  replicates, and the hemagglutinin and neuraminidase subtypes); 19.1, 19.2 and the start of 19.4 rest on the slides
  alone. <b>One transcript only</b>: Notability&rsquo;s own; our second transcription was not ready, so the quotes
  below are from a single machine transcription (misheard names are written correctly here). Every claim was checked
  against the deck; where the two differ, the slide is what this guide teaches. As in her earlier lectures, Dr. Fair
  said almost nothing about what is on the exam, so the weighting comes from her minutes.</p>
  <p><b>Minutes she spent</b> (about 56 of content; stories and current-events asides, about 22 minutes, taken out):
  human immunodeficiency virus about 7, prions 6, acquired immunodeficiency syndrome about 5, rabies and polio about 4
  each (rabies took 10 minutes in the room, 6 of them stories), coronaviruses 3, the arboviruses about 2&frac12;, the
  paramyxoviruses and syncytia 2; arenaviruses, bunyaviruses, rubella, hepatitis C, antigenic drift and shift, and the
  rhinovirus about 1&frac12; to 2 each; 1&frac12; or less for each of the rest. Measles filled almost 6 minutes, but
  only 1 of them was the slides; the rest was measles in the news.</p>
  <table>
    <tr><th>What was said</th><th>What it means for you</th></tr>
    <tr><td><em>&ldquo;<mark class="prof-highlight">So when you start to see these syncytia forming, you know that
    it&rsquo;s characteristic of one of these viruses.</mark>&rdquo;</em> She came back to syncytia for respiratory
    syncytial virus and for human immunodeficiency virus. [part 1, 10:14; 19:39; part 2, 8:18]</td>
    <td>The most repeated idea of the lecture: 19.7 (slide 19: fusion makes multinucleate giant cells; &ldquo;Both RSV
    and HIV demonstrate this characteristic&rdquo;), 19.10 and 19.17 (slide 59).</td></tr>
    <tr><td><em>&ldquo;Influenza A, one of the reasons that it&rsquo;s so common is that RNA virus is capable of
    undergoing genetic changes that fall under both antigenic drift and antigenic shift.&rdquo;</em> Drift is
    &ldquo;completely random changes&rdquo;; shift recombines human, swine and bird strains. [part 1, 0:40&ndash;1:17;
    2:34]</td>
    <td>19.3 (slides 9&ndash;11): influenza A drifts and shifts, B only drifts, C causes minor disease.</td></tr>
    <tr><td>The measles, mumps and rubella vaccine, five times: mumps has &ldquo;a very reliable preventative known as
    MMR&rdquo;; rubella is <em>&ldquo;very, very tragic and preventable. Preventable using the MMR, especially testing
    of pregnant women.&rdquo;</em> [part 1, 13:02, 15:43, 18:22, 36:00, 36:59]</td>
    <td>19.8, 19.9 and 19.13 (slides 22, 27, 42), and 19.27. Congenital rubella&rsquo;s birth defects and the serology
    in pregnancy are slide 42.</td></tr>
    <tr><td><em>&ldquo;Remember, not alligator, not snake, and not shark.&rdquo;</em> And the local vectors:
    &ldquo;Raccoons or feral cats.&rdquo; [part 1, 22:21; 24:30; 23:47]</td>
    <td>19.11 (slides 30 and 33): rabies comes from mammal bites, scratches and saliva; never from a snake, shark or
    insect bite.</td></tr>
    <tr><td>Severe acute respiratory syndrome coronavirus 2: the spike proteins have &ldquo;an affinity for what are known
    as ACE2 receptors&rdquo;, so <em>&ldquo;it is a multi-system involvement because of those ACE2
    receptors.&rdquo;</em> [part 1, 34:24; 35:11]</td>
    <td>19.12 (slide 40: binds angiotensin-converting enzyme 2 receptors in humans).</td></tr>
    <tr><td><em>&ldquo;<mark class="prof-highlight">So a T helper cell count of 200 or less is a clinical diagnosis of
    AIDS in an HIV-positive individual.</mark>&rdquo;</em> Said twice in a row. And: <em>&ldquo;remember that their
    target is primarily going to be the T helper cells.&rdquo;</em> [part 2, 8:45&ndash;8:51; 2:50; 7:36]</td>
    <td>19.17 and 19.18 (slides 52, 60, 62). The slide&rsquo;s criteria: positive for the virus <strong>and</strong> a
    CD4 count fewer than 200, or CD4 cells under 14% of lymphocytes, or an AIDS-defining illness.</td></tr>
    <tr><td>Testing: an enzyme-linked immunosorbent assay or a rapid antibody test first, then <em>&ldquo;they would
    follow up with a Western blot. And remember that the Western blot is the one that&rsquo;s looking specific for
    proteins&rdquo;</em>; after a negative, <em>&ldquo;retested in three to six months.&rdquo;</em> [part 2,
    10:11&ndash;10:52]</td>
    <td>19.18 and 19.28 (slide 61): screen, then confirm to rule out false positives; retest for false negatives.</td></tr>
    <tr><td><em>&ldquo;It&rsquo;s a retrovirus, which means that the viruses have to encode for their own reverse
    transcriptase&rdquo;</em>, then the DNA is <em>&ldquo;incorporated into the human or host genome.&rdquo;</em> And:
    <em>&ldquo;don&rsquo;t say HIV virus, just stop.&rdquo;</em> [part 2, 2:00&ndash;2:50]</td>
    <td>19.17 (slide 52). Human immunodeficiency virus already ends in &ldquo;virus&rdquo;.</td></tr>
    <tr><td><em>&ldquo;Polio is not gone. Polio is not eradicated from planet Earth&rdquo;</em>; it is &ldquo;a naked
    virus &hellip; There&rsquo;s no spikes, there&rsquo;s no covering lipoproteins, there&rsquo;s nothing&rdquo;; and the
    inactivated polio vaccine is &ldquo;the one that is preferentially used.&rdquo; [part 2, 14:56; 16:52; 18:24]</td>
    <td>19.19 (slides 67&ndash;70): wild-type pockets in Pakistan and Afghanistan; the oral vaccine is no longer used
    in the United States.</td></tr>
    <tr><td><em>&ldquo;So polio and hepatitis A are primarily fecal-oral.&rdquo;</em> The same route for the Norwalk
    agent and the reoviruses. And the hepatitis viruses: &ldquo;There&rsquo;s five. And they&rsquo;re not related to
    each other.&rdquo; [part 2, 20:17; 19:43&ndash;20:13]</td>
    <td>19.21, 19.23, 19.24 and 19.26.</td></tr>
    <tr><td>Norwalk agent: <em>&ldquo;you&rsquo;re going to recover rapidly, yay, but you&rsquo;re not immune.
    &hellip; So you can get it again.&rdquo;</em> Reoviruses: <em>&ldquo;the one group on this picture that are
    double-stranded RNA. They&rsquo;re the weirdos.&rdquo;</em> [part 2, 24:39; 25:02]</td>
    <td>19.23 (slide 77) and 19.24 (slide 79).</td></tr>
    <tr><td>Prions: <em>&ldquo;These are not viruses. They&rsquo;re not even cells. All they are is infectious protein
    particles &hellip; There&rsquo;s no nucleic acid involved at all&rdquo;</em>; misfolding of the normal protein;
    &ldquo;Swiss cheese brain&rdquo;. [part 2, 26:44&ndash;27:45; 32:41]</td>
    <td>19.25 (slides 80&ndash;84). Six minutes, the most of any topic after human immunodeficiency virus.</td></tr>
  </table>
  <p><b>What she said not to need</b> (taught in this guide, not asked in the quizzes): the detail of the four clinical
  phases of rabies on slide 34 (&ldquo;don&rsquo;t dig down into the details, but they are recognizable nervous system
  involvement&rdquo;; 19.11), and drug names (&ldquo;Harvoni is one. Don&rsquo;t worry about the names&rdquo;, on the
  hepatitis C slide; 19.14). She named none of the influenza antivirals on slide 13, only saying they must be started
  very early, and moved past the busy list of AIDS-defining illnesses (slide 63; 19.18) without reading it. Drug names
  are listed in this guide as the slides give them; the quizzes do not ask them. She said nothing about Exam 3 itself.</p>
  <p><b>Where her spoken words differ from the slide</b> (the slide is what this guide teaches, and no quiz asks the
  point): hepatitis A has &ldquo;no specific vaccine or intervention, really&rdquo; (slide 73: <strong>an inactivated
  or attenuated vaccine is available</strong>; gamma globulin is for people entering endemic areas; 19.21); the
  measles, mumps and rubella vaccine has, &ldquo;one in a million &hellip; in a male child a very serious brain side
  effect&rdquo; (slide 27: subacute sclerosing panencephalitis is a complication of <strong>measles infection</strong>,
  one case in a million infections; 19.9); Koplik spots &ldquo;under the gums&rdquo; (slide 24: oral lesions); the polio
  vaccines as &ldquo;the live vaccine and then the attenuated vaccine&rdquo; (slide 70: Salk is
  <strong>inactivated</strong>, Sabin is attenuated); glycoproteins 41 and 120 both as vaccine hopes (slide 53: gp41 a
  drug target, gp120 a vaccine target); reovirus and rotavirus run together (slide 79: rotavirus is the leading viral
  cause of diarrheal illness and death in infants and children; reovirus causes cold-like illness and enteritis); prions
  &ldquo;no way to diagnose or detect&rdquo; (slide 83: brain biopsy, with electroencephalography and magnetic resonance
  imaging helping); Raboral as &ldquo;peanut butter crackers&rdquo; (slide 36: fish meal-based bait); parainfluenza
  &ldquo;maybe not as benign&rdquo; (slide 21: a more benign illness). She corrected no slide.</p>
  <p><b>Stories, not content</b>: the film <i>Contagion</i>, measles in the news and the media (about 5 minutes), a
  student&rsquo;s seal story and <i>Old Yeller</i> (about 5&frac12;), West Nile sentinel chickens, Walter Reed, Ryan
  White and Arthur Ashe, and kuru credited aloud to Jared Diamond (it was D. Carleton Gajdusek; the slide names no one).
  None of it is asked.</p>
  </div>
<!--/MICROL19AUDIO-->
"""

FAMILIES = """
  <h3 class="sub" id="rna-families">19.1 &middot; The RNA virus families at a glance (slides 1, 4&ndash;5)</h3>
  <ul>
    <li>Viruses are a diverse group of <strong>acellular</strong> microorganisms that are <strong>neither prokaryotic
    nor eukaryotic</strong>. By definition viruses have <strong>DNA or RNA, but never both</strong> (slide 4).</li>
    <li>All viruses are <strong>obligate intracellular parasites</strong>: they must have an appropriate host cell for
    replication, and they are <strong>very specific</strong> about the type of host cells they attack.</li>
    <li>The viruses of this lecture are assigned to one of <strong>12 families based on their envelope, capsid, and the
    nature of their RNA genome</strong>; most have <strong>single-stranded RNA</strong>, just a few
    <strong>double-stranded RNA</strong>.</li>
  </ul>
  """ + fig(5, 1, "l19-s005-rna-virus-family-tree.jpg",
      "A textbook family tree titled RNA Viruses with Examples of Diseases: RNA viruses split into enveloped and nonenveloped; enveloped single-stranded viruses split into segmented and non-segmented genomes, plus the retroviruses whose single-stranded genome encodes reverse transcriptase; nonenveloped viruses split into single-stranded and double-stranded genomes. A small drawing of each family's virus sits beside its name.",
      "<b>Table 25.1, RNA viruses with examples of diseases.</b> The deck shows it seven times (slides 5, 18, 29, "
      "37, 50, 65, 78), each with red arrows at the family taught next. Look for the three splits: "
      "<b>enveloped or not</b>, <b>single- or double-stranded</b>, and, for enveloped single-stranded viruses, "
      "<b>segmented or not</b> (the retroviruses stand apart: their genome <b>encodes reverse transcriptase</b>). "
      "Transcribed below.", MH) + """
  <div class="table-scroll" style="overflow-x:auto;-webkit-overflow-scrolling:touch"><table style="min-width:640px">
    <tr><th>Envelope</th><th>Genome</th><th>Family</th><th>Example diseases (Table 25.1)</th><th>In this guide</th></tr>
    <tr><td rowspan="10"><strong>Enveloped</strong></td><td rowspan="3">Single-stranded, <strong>segmented</strong></td>
    <td><strong>Orthomyxoviruses</strong></td><td>Influenza</td><td>19.4</td></tr>
    <tr><td><strong>Bunyaviruses</strong></td><td>Hantavirus</td><td>19.5</td></tr>
    <tr><td><strong>Arenaviruses</strong></td><td>California encephalitis</td><td>19.6 (see 19.29)</td></tr>
    <tr><td rowspan="6">Single-stranded, <strong>non-segmented</strong></td><td><strong>Paramyxoviruses</strong></td>
    <td>Measles, Mumps</td><td>19.7&ndash;19.10</td></tr>
    <tr><td><strong>Rhabdoviruses</strong></td><td>Rabies</td><td>19.11</td></tr>
    <tr><td><strong>Filoviruses</strong></td><td>Ebola fever</td><td>19.5 (Ebola as a biosafety level 4 example)</td></tr>
    <tr><td><strong>Togaviruses</strong></td><td>Rubella</td><td>19.13</td></tr>
    <tr><td><strong>Flaviviruses</strong></td><td>Dengue fever</td><td>19.14, 19.16</td></tr>
    <tr><td><strong>Coronaviruses</strong></td><td>SARS (severe acute respiratory syndrome)</td><td>19.12</td></tr>
    <tr><td>Single-stranded genome <strong>encodes reverse transcriptase</strong></td><td><strong>Retroviruses</strong></td>
    <td>AIDS (acquired immunodeficiency syndrome)</td><td>19.17&ndash;19.18</td></tr>
    <tr><td rowspan="3"><strong>Nonenveloped</strong></td><td rowspan="2">Single-stranded</td>
    <td><strong>Picornaviruses</strong></td><td>Polio, Hepatitis A</td><td>19.19&ndash;19.22</td></tr>
    <tr><td><strong>Caliciviruses</strong> (spelled &ldquo;Calciviruses&rdquo; on the slides)</td><td>Norwalk enteritis</td>
    <td>19.23</td></tr>
    <tr><td><strong>Double-stranded</strong></td><td><strong>Reoviruses</strong></td><td>Rotavirus diarrhea</td><td>19.24</td></tr>
  </table></div>
  """ + fig(1, 1, "l19-s001-rna-virus-micrographs.jpg",
      "Six electron micrographs of virus particles, each labeled with its family: Paramyxoviridae (NS-), Rhabdoviridae (NS-), Reoviridae (S, ds), Orthomyxoviridae (S-), Bunyaviridae (S-) and Filoviridae (NS-), with a 100 nanometer scale bar and a key.",
      "<b>The families under the electron microscope (the title slide).</b> The key: <b>RNA viruses negative strand "
      "(&minus;) and double strand (ds); S = segmented, NS = non-segmented</b>. Look for the shapes: the bullet of "
      "the rhabdoviruses, the long thread of the filoviruses, the round reoviruses (segmented and "
      "double-stranded).") + """
  <div class="pearl"><p><strong>Read the tree as three questions.</strong> Envelope? (only the picornaviruses,
  caliciviruses and reoviruses go without.) Strands? (only the <strong>reoviruses</strong> are double-stranded.)
  Segments? (the <strong>orthomyxoviruses, bunyaviruses and arenaviruses</strong>: segments are what let influenza swap
  a whole strand in an antigenic shift, 19.3.)</p></div>
"""

OBJ12 = """
  <h3 class="sub" id="rna-replication">19.2 &middot; Objective 1 &mdash; The steps of RNA virus replication (slides 6&ndash;7, 19&ndash;20, 52&ndash;53, 58)</h3>
  <p>The deck teaches replication through three viruses: <strong>influenza</strong> (slide 6, the &ldquo;viral infection
  process&rdquo;), the <strong>paramyxoviruses</strong> (slides 19&ndash;20, fusion) and <strong>human
  immunodeficiency virus</strong> (slides 52 and 58). Every one of them needs an appropriate host cell and is very
  specific about it (slide 4).</p>
  <h4 class="subsub">Influenza: the viral infection process (slides 6&ndash;7)</h4>
  <ol>
    <li>The virus <strong>attaches to, and multiplies in, the cells of the respiratory tract</strong> (slide 6); it binds
    the <strong>ciliated cells</strong> of the respiratory mucosa (slide 12). The spike that binds is
    <strong>hemagglutinin (H)</strong>: 15 subtypes, the <strong>most important virulence factor</strong>, in that it
    allows <strong>binding to host cells</strong> (slide 7).</li>
    <li><strong>Segments of the RNA genome enter the nucleus</strong>, where they are <strong>transcribed and then
    translated</strong>.</li>
    <li><strong>Finished viruses are assembled and budded off</strong> the host cell <strong>with an envelope
    &ldquo;stolen&rdquo; from host cell envelope materials</strong>.</li>
    <li>The other spike, <strong>neuraminidase (N)</strong> (9 subtypes), <strong>hydrolyzes mucus and assists viral
    budding and release</strong> from host cells (slide 7).</li>
  </ol>
  <h4 class="subsub">Paramyxoviruses: entry, uncoating and cell-to-cell fusion (slides 19&ndash;20)</h4>
  <ul>
    <li>The envelope carries glycoprotein and <strong>F spikes that initiate cell-to-cell fusion</strong>.</li>
    <li>The virus enters host cell 1 and is <strong>uncoated</strong>; new virions pass to host cells 2 and 3 at the
    <strong>point of cell fusion</strong> (slide 20&rsquo;s drawing, 19.7).</li>
    <li>Fusion with neighboring cells forms <strong>multinucleate giant cells, syncytia</strong>, which may let the virus
    spread in the host more rapidly. Respiratory syncytial virus and human immunodeficiency virus both do this.</li>
  </ul>
  <h4 class="subsub">Human immunodeficiency virus: a retrovirus (slides 52&ndash;53, 58)</h4>
  <table>
    <tr><th>Step</th><th>What happens (slide)</th></tr>
    <tr><td><strong>Entry to the body</strong></td><td>Through a <strong>mucous membrane or skin</strong>, to the
    <strong>dendritic phagocytes beneath the epithelium</strong>; multiplies and is shed; taken up and amplified by
    <strong>macrophages</strong> (58)</td></tr>
    <tr><td><strong>Attachment</strong></td><td>To <strong>CD4 plus a co-receptor</strong>: only cells with the CD4 marker
    (for example T-helper cells) can be infected (52, 58); the envelope&rsquo;s <strong>GP-120</strong> binds the CD4
    receptor (53)</td></tr>
    <tr><td><strong>Penetration</strong></td><td>The virus <strong>fuses with the cell membrane</strong> (58)</td></tr>
    <tr><td><strong>Reverse transcription</strong></td><td><strong>Reverse transcriptase</strong> makes a
    <strong>double-stranded DNA copy</strong> of the single-stranded viral RNA (52, 58)</td></tr>
    <tr><td><strong>Integration</strong></td><td>The viral DNA is <strong>integrated into the host chromosome</strong>:
    the viral genes are <strong>permanently</strong> integrated into host DNA (52, 58); the virion carries
    <strong>integrase</strong> molecules (53)</td></tr>
    <tr><td><strong>Outcome</strong></td><td>A <strong>lytic infection</strong>, or the virus <strong>remains
    latent</strong> (years or decades?) (58); giant T cells and syncytia spread it <strong>directly from cell to
    cell</strong> (59)</td></tr>
  </table>

  <h3 class="sub" id="rna-genetics">19.3 &middot; Objective 2 &mdash; How RNA viruses alter their genetics (slides 9&ndash;11, 52, 58)</h3>
  <p><strong>Both the H and N glycoproteins frequently undergo genetic changes, thereby decreasing the effectiveness of
  the host immune response</strong> (slide 9). Two ways:</p>
  <table>
    <tr><th></th><th>Antigenic drift</th><th>Antigenic shift</th></tr>
    <tr><td><strong>What it is</strong></td><td><strong>Constant mutation</strong>: viruses <strong>gradually change their
    amino acid composition</strong> (think of genetic drift: random chance mutations in any genome)</td>
    <td>One of the <strong>genes or RNA strands is substituted</strong> with a gene or strand of RNA <strong>from another
    influenza virus from a different animal host</strong> (think of it as a <strong>recombination &ldquo;event&rdquo;</strong>,
    combining, for example, human, bird and swine flu strains)</td></tr>
    <tr><td><strong>Pace</strong></td><td>Gradual</td><td>An event</td></tr>
    <tr><td><strong>Which types</strong> (slide 11)</td><td><strong>Influenza A</strong> and <strong>influenza
    B</strong> (B <strong>only</strong> drifts)</td><td><strong>Influenza A only</strong> (A does <strong>both</strong>)</td></tr>
    <tr><td><strong>Example</strong></td><td>The yearly strains: this year mainly A(H1N1) or A(H3N2) (slide 9)</td>
    <td>The <strong>2009&ndash;10 influenza A pandemic</strong>: an <strong>H1N1</strong> strain carrying a novel
    combination of North American swine flu + North American avian (bird) flu + human flu + 2 Asian/European swine flu
    viruses (slide 9); slide 10&rsquo;s duck and human viruses mixing in a pig</td></tr>
  </table>
  """ + fig(10, 1, "l19-s010-antigenic-shift.jpg",
      "A drawing: a duck influenza virus carrying HA and NA RNA and a human influenza virus both infect a pig; out comes a human influenza virus with a duck HA spike, which infects a man whose immune system has no recall for duck antigens.",
      "<b>An antigenic shift event (slide 10).</b> Look for the <b>pig</b> as the mixing vessel: a "
      "duck virus and a human virus infect the same animal, and a <b>human influenza virus with a duck HA "
      "spike</b> comes out. The last label: the <b>immune system has no recall for duck antigens</b>.", MH) + """
  <p>Influenza C causes generally minor respiratory disease and is <strong>probably not involved in epidemics</strong>
  (slide 11). Because the spikes keep changing, <strong>an annual vaccine is recommended each year</strong> (slide 13,
  19.27).</p>
  <h4 class="subsub">Reverse transcription and integration (slides 52, 58)</h4>
  <p>The retroviruses change the host&rsquo;s genetics rather than their own spikes: <strong>reverse transcriptase</strong>
  makes double-stranded DNA from the single-stranded RNA genome, and the <strong>viral genes are then permanently
  integrated into host DNA</strong>. Integrated, the virus can produce a lytic infection or <strong>remain latent</strong>
  for years. Slide 52 names a second &ldquo;critical&rdquo; enzyme, RNA-dependent RNA polymerase (19.29).</p>
  <div class="pearl"><p><strong>Drift is a typo, shift is a transplant.</strong> Drift: small random mutations pile up
  (A and B). Shift: a whole strand from another animal&rsquo;s influenza virus is swapped in (A only), so the immune
  system has no recall for it: the pandemic strains.</p></div>
"""


def _t(rows, head):
    out = ['<div class="table-scroll" style="overflow-x:auto;-webkit-overflow-scrolling:touch">'
           '<table>', "    <tr>" + "".join("<th>%s</th>" % h for h in head) + "</tr>"]
    for r in rows:
        out.append("    <tr><td><strong>%s</strong></td>" % r[0] + "".join("<td>%s</td>" % c for c in r[1:]) + "</tr>")
    out.append("  </table></div>")
    return "\n".join(out)


TRANSMISSION = [
    ("Influenza A", "Respiratory: binds ciliated cells of the respiratory mucosa (portal of entry and exit); acute, highly contagious (12)", "19.4"),
    ("Bunyaviruses", "Zoonotic; insect vectors such as ticks, or nonliving reservoirs such as rodent waste (14)", "19.5"),
    ("Hantavirus (Sin Nombre)", "Carried by deer and harvest mice; <strong>airborne dried animal waste</strong> (14)", "19.5"),
    ("Arenaviruses", "Zoonotic, a rodent host; <strong>aerosols and direct contact with animal excreta</strong> (16)", "19.6"),
    ("Nipah virus", "Associated with <strong>Asian bat urine</strong> (16)", "19.6"),
    ("Paramyxoviruses, parainfluenza", "Respiratory transmission (19, 21)", "19.7"),
    ("Mumps", "Not stated on the mumps slide; humans the only reservoir (22), and slide 19 gives respiratory transmission for the paramyxoviruses", "19.8"),
    ("Measles", "<strong>Respiratory aerosols</strong>; very contagious; humans the only reservoir (24)", "19.9"),
    ("Respiratory syncytial virus", "Epithelia of the <strong>nose and eye</strong> the main portal of entry (28)", "19.10"),
    ("Rabies", "Wild and domestic mammals: <strong>bites, scratches, inhalation of saliva droplets</strong>; not from a snake, shark or insect bite (30)", "19.11"),
    ("Coronaviruses, SARS-CoV-1", "Airborne (38); droplets or direct contact with infectious droplets (39)", "19.12"),
    ("Rubella", "<strong>Contact with respiratory secretions</strong> (41); mother to fetus in the 1st trimester (congenital rubella, 42)", "19.13"),
    ("Hepatitis C", "<strong>Blood contact</strong>: blood transfusions, needle sharing (43)", "19.14"),
    ("Arboviruses", "<strong>Arthropod vectors</strong>: mosquitoes, ticks, flies, gnats (44); only female mosquitoes take blood (45)", "19.15"),
    ("Yellow fever", "Mosquitoes: urban cycle (humans and <em>Aedes aegypti</em>), sylvan cycle (forest monkeys) (49)", "19.16"),
    ("Dengue", "The <em>Aedes</em> mosquito (49)", "19.16"),
    ("Human immunodeficiency virus", "<strong>Sexual intercourse</strong>, <strong>blood or blood products</strong> (needles), in utero, during birth, breast feeding (54, 55); not urine, sweat, tears or saliva (54)", "19.17"),
    ("Poliovirus", "<strong>Fecal-oral</strong> (68, 69)", "19.19"),
    ("Nonpolio enteroviruses", "Similar to poliovirus in epidemiological and infectious characteristics (71)", "19.20"),
    ("Hepatitis A", "<strong>Fecal-oral</strong>; reservoirs are asymptomatic short-term carriers or patients (72)", "19.21"),
    ("Rhinovirus", "<strong>Contaminated hands and fomites</strong> (less from droplets) (74)", "19.22"),
    ("Norwalk agent", "<strong>Fecal-oral</strong> in schools, camps, cruise ships, nursing homes (77)", "19.23"),
    ("Rotavirus", "<strong>Oral-fecal</strong> (79)", "19.24"),
    ("Prions", "Contact with infected brain tissue, some organ meats or cerebrospinal fluid; corneal grafts, contaminated human growth hormone (82); eating meat of cattle with bovine spongiform encephalopathy (83); cannibalism and funeral practices (kuru, 82)", "19.25"),
]

VACCINES = [
    ("Influenza", "<strong>Annual vaccine</strong>, recommended each year; quadrivalent or trivalent options (13)", "Yearly because H and N keep changing (drift and shift, 19.3)"),
    ("Mumps", "<strong>MMR</strong>, an <strong>attenuated</strong> viral vaccine (22)", "Live, weakened virus"),
    ("Measles", "<strong>MMR</strong>, attenuated: the recommended preventive (27)", "Also prevents subacute sclerosing panencephalitis"),
    ("Rubella", "<strong>MMR</strong>, attenuated, used preventively (42)", "No specific treatment, so prevention"),
    ("Respiratory syncytial virus", "Newborns: <strong>monoclonal antibodies</strong> (<strong>passive</strong> immunization); older children and adults: <strong>vaccines</strong> (Arexvy for adults over 60) (28)", "Passive for the newborn, active for older ages"),
    ("Rabies", "<strong>Post-exposure</strong>: passive, <strong>human rabies immune globulin</strong> (and gamma globulin) infused into the wound, plus active, <strong>human diploid cell vaccine</strong>, <strong>inactivated</strong>, 6 doses with 2 boosters (36)", "Passive and active together after the bite"),
    ("Rabies in animals", "Vaccination of <strong>domestic animals</strong>; for wildlife a <strong>recombinant oral vaccine in bait</strong>, Raboral (fish meal packets) (36)", "Control at the reservoir"),
    ("Poliovirus", "<strong>Inactivated polio vaccine (Salk)</strong>; <strong>oral polio vaccine (Sabin)</strong>, <strong>attenuated</strong>, no longer recommended in the United States (70)", "The attenuated oral vaccine can give circulating vaccine-derived poliovirus (67)"),
    ("Hepatitis A", "<strong>Inactivated or attenuated</strong> viral vaccine; <strong>pooled immune serum/gamma globulin</strong> for those entering endemic areas (73)", "Passive protection for travelers"),
    ("Human immunodeficiency virus", "<strong>No vaccine presently available</strong>; pre-exposure prophylaxis, barriers, universal precautions (64); gp120 shows promise as a vaccine target (53)", "&mdash;"),
    ("Rhinovirus", "A vaccine anytime soon <strong>highly unlikely</strong>: a unique molecular surface, more than 110 serotypes (74)", "&mdash;"),
    ("Biosafety level 4 viruses (bunya-, arenaviruses)", "Typically <strong>no prophylaxis</strong> or effective treatment (14)", "&mdash;"),
]

LABS = [
    ("Influenza A", "<strong>Rapid immunofluorescence test</strong>", "Influenza A <strong>antigens</strong> in a <strong>pharyngeal specimen</strong> (13)"),
    ("Influenza", "<strong>Serological testing</strong>", "Screens for <strong>antibody titer</strong> (13)"),
    ("Rabies", "<strong>Necropsy of the animal</strong>", "<strong>Negri bodies</strong>: intracellular inclusions in nervous tissue, especially the brain; <strong>strongly eosinophilic</strong> (36)"),
    ("SARS-CoV-1", "<strong>Diagnosis by exclusion</strong>", "Exclusion of other likely agents (39)"),
    ("Rubella", "<strong>Serological testing</strong>", "Diagnosis based on it (42)"),
    ("Human immunodeficiency virus, level 1", "<strong>ELISA</strong> (enzyme-linked immunosorbent assay), <strong>latex agglutination</strong>, <strong>rapid antibody tests</strong>", "Initial screening for <strong>antibodies</strong>: rapid but may give <strong>false positives</strong> (61)"),
    ("Human immunodeficiency virus, level 2", "<strong>Western blot</strong>", "Follow-up to detect proteins and antibodies and <strong>rule out false positives</strong> (61)"),
    ("Human immunodeficiency virus, retest", "Repeat testing", "False negatives occur: retest <strong>3&ndash;6 months</strong> after a possible exposure (61)"),
    ("Acquired immunodeficiency syndrome", "Clinical criteria", "Positive for the virus <strong>and</strong> one of: CD4 fewer than 200 cells/ml; CD4 fewer than 14% of lymphocytes; an AIDS-defining illness (62, 63)"),
    ("Prions (variant Creutzfeldt-Jakob disease)", "<strong>Biopsied brain or nervous tissue</strong>; electroencephalography and magnetic resonance imaging help", "No antibody forms (Table 25.5), so no serology; the brain shows spongiform lesions (83, 81, 84)"),
]

OBJ456 = """
  <h3 class="sub" id="rna-transmission">19.26 &middot; Objective 4 &mdash; How humans acquire each virus (drawn together)</h3>
  <p>Every route the slides give, virus by virus (slide numbers in brackets); the family sections above have the
  detail.</p>
  """ + _t([(a, b, c) for a, b, c in TRANSMISSION], ["Virus", "How humans acquire it (slide)", "Section"]) + """
  <div class="pearl"><p><strong>The routes in four groups.</strong> <strong>Breathed in</strong>: influenza,
  parainfluenza, mumps, measles, respiratory syncytial virus, SARS-CoV-1, rubella, and hantavirus from dried rodent
  waste. <strong>Swallowed</strong> (fecal-oral): polio, hepatitis A, Norwalk, rotavirus. <strong>Blood and
  sex</strong>: human immunodeficiency virus, hepatitis C. <strong>Bitten</strong>: rabies (a mammal), the arboviruses,
  yellow fever and dengue (an arthropod). Rhinovirus rides on hands and fomites.</p></div>

  <h3 class="sub" id="rna-vaccines">19.27 &middot; Objective 5 &mdash; Vaccination against the RNA viruses (drawn together)</h3>
  <p>The principles the slides use: an <strong>attenuated</strong> (live, weakened) vaccine (MMR, the oral Sabin polio
  vaccine, one hepatitis A option); an <strong>inactivated</strong> vaccine (the Salk polio vaccine, the rabies human
  diploid cell vaccine, one hepatitis A option); <strong>passive immunization</strong> with ready-made antibody
  (monoclonal antibodies for newborns against respiratory syncytial virus, human rabies immune globulin, pooled immune
  globulin for hepatitis A); and a <strong>recombinant oral bait</strong> for wild animals (Raboral).</p>
  """ + _t([(a, b, c) for a, b, c in VACCINES], ["Virus", "Vaccine or immunization (slide)", "The principle"]) + """
  <div class="pearl"><p><strong>MMR covers three of this lecture&rsquo;s viruses</strong>: mumps (slide 22), measles
  (slide 27) and rubella (slide 42), each an <strong>attenuated</strong> viral vaccine. <strong>Polio is the
  contrast</strong>: Salk is <strong>inactivated</strong> (used in the United States), Sabin <strong>attenuated</strong>
  and oral (no longer recommended there).</p></div>

  <h3 class="sub" id="rna-labs">19.28 &middot; Objective 6 &mdash; The laboratory tests compared (drawn together)</h3>
  """ + _t([(a, b, c) for a, b, c in LABS], ["Virus", "Test", "What it detects or decides (slide)"]) + """
  <div class="pearl"><p><strong>Antigen, antibody, tissue, exclusion.</strong> Influenza A: an <strong>antigen</strong>
  test (rapid immunofluorescence) plus <strong>antibody</strong> titer. Rubella and human immunodeficiency virus:
  <strong>antibody</strong> tests, the latter screened then confirmed (Western blot). Rabies and prions:
  <strong>tissue</strong> (Negri bodies at necropsy; a brain biopsy). SARS-CoV-1: <strong>exclusion</strong> of other
  agents.</p></div>
"""

NOTES = """
  <h3 class="sub" id="rna-notes">19.29 &middot; Where the slides disagree, and where current practice differs</h3>
  <p>The slides are what this guide teaches and what the quizzes key; each line says where they disagree with each other
  or with current practice.</p>
  <ul>
    <li><strong>California encephalitis: bunyavirus or arenavirus?</strong> Table 25.1 (slide 5) prints California
    encephalitis under the <strong>arenaviruses</strong>; slide 14 lists it among the <strong>bunyavirus</strong> diseases
    (with Rift Valley fever and Korean hemorrhagic fever), and slide 48 teaches it as an arbovirus encephalitis. Learn it
    with the bunyaviruses (slide 14); the table line is not asked.</li>
    <li><strong>Nipah virus on the arenavirus slide.</strong> Slide 16 lists Nipah (bat urine) under the arenaviruses.
    Current classification differs: Nipah is a paramyxovirus (a henipavirus). Know its source (Asian bat urine).</li>
    <li><strong>&ldquo;12 families&rdquo;.</strong> Slide 4 says 12; Table 25.1 draws 13 (it includes the filoviruses,
    which the deck names only as an example of a biosafety level 4 virus, Ebola).</li>
    <li><strong>SARS-CoV-1: airborne or droplet?</strong> Slide 38: &ldquo;Airborne transmission&rdquo;; slide 39:
    transmitted through droplets or direct contact with infectious droplets. The drawing on slide 40 is SARS-CoV-2, not
    SARS-CoV-1. Neither route is asked against the other.</li>
    <li><strong>Human immunodeficiency virus&rsquo;s &ldquo;two critical enzymes&rdquo;.</strong> Slide 52 names reverse transcriptase and
    RNA-dependent RNA polymerase; slide 53&rsquo;s drawing shows protease, integrase and reverse transcriptase, and slide
    64&rsquo;s drug targets are reverse transcriptase, protease and integrase. Current understanding differs: the virus
    carries no RNA-dependent RNA polymerase (the host cell transcribes the integrated provirus). Know reverse
    transcriptase; the second enzyme is not asked.</li>
    <li><strong>The CD4 threshold&rsquo;s unit.</strong> Slide 60: below &ldquo;200/mL&rdquo;; slide 62: fewer than
    &ldquo;200 cells/ml of blood&rdquo;. The number, 200, is what both teach; current practice counts cells per microliter
    (200 cells/&micro;L).</li>
    <li><strong>The confirmatory test for human immunodeficiency virus.</strong> Slide 61: screen with an enzyme-linked immunosorbent assay (ELISA), latex agglutination or rapid antibody tests,
    then Western blot to rule out false positives. Current practice differs: laboratories now screen with an
    antigen/antibody combination test and confirm with an antibody differentiation assay (and a viral load test), not a
    Western blot. Answer from the slide.</li>
    <li><strong>Amantadine and rimantadine.</strong> Slide 13 lists them as influenza drugs, then notes influenza A&rsquo;s
    high rate of resistance to both. Current guidelines do not recommend them for influenza.</li>
    <li><strong>Influenza vaccine valency.</strong> Slide 13: quadrivalent or trivalent options. Current United States
    seasonal vaccines are trivalent.</li>
    <li><strong>Influenza subtypes.</strong> Slide 7: 15 hemagglutinin and 9 neuraminidase subtypes. Counts that include
    bat influenza viruses are higher (18 and 11). Know the slide&rsquo;s roles of H and N.</li>
    <li><strong>Rabies post-exposure treatment.</strong> Slide 36: human diploid cell vaccine &ldquo;given in 6 doses with 2
    boosters&rdquo;, and &ldquo;preventive therapy is initiated if signs of rabies appear&rdquo;. Current practice differs:
    post-exposure prophylaxis starts promptly after the exposure, before any sign (once signs appear rabies is almost
    always fatal), and a previously unvaccinated person gets rabies immune globulin plus 4 vaccine doses (5 if
    immunocompromised).</li>
    <li><strong>Hepatitis A vaccine.</strong> Slide 73: &ldquo;inactivated or attenuated&rdquo;. The vaccines used in the
    United States are inactivated.</li>
    <li><strong>Hepatitis C treatment and price.</strong> Slide 43: interferon and ribavirin, and Harvoni at $100,000 for 3
    months. Current treatment is all-oral direct-acting antivirals, which cure most patients; interferon is no longer
    used, and prices have fallen. The price is not asked.</li>
    <li><strong>Prion transmission.</strong> Table 25.5 (slide 81): &ldquo;transmitted only by close, direct contact with
    infected tissues and secretions&rdquo;; slide 82 adds indirect contact, corneal grafts and contaminated human growth
    hormone, and slide 83 eating meat from cattle with bovine spongiform encephalopathy. Learn slides 82&ndash;83&rsquo;s
    list.</li>
    <li><strong>Polio vaccines.</strong> Slide 70: the oral Sabin vaccine is no longer recommended in the United States;
    slide 67: it has not been used there since 2000. They agree.</li>
    <li><strong>Hepatitis A virus&rsquo;s genus.</strong> Slide 66 lists hepatitis A virus under <em>Enterovirus</em>.
    Current taxonomy places it in its own picornavirus genus, <em>Hepatovirus</em>. Answer from the slide.</li>
    <li><strong>Hepatitis A protection for travelers.</strong> Slide 73: pooled immune serum (gamma globulin) is
    recommended for those entering endemic areas. Current guidance prefers the hepatitis A vaccine, keeping immune
    globulin for those who cannot be vaccinated.</li>
    <li><strong>Diagnosing prion disease.</strong> Slide 83: examination of biopsied brain or nervous tissue, with the
    electroencephalogram and magnetic resonance imaging giving good information. Current practice also uses a
    cerebrospinal fluid test for misfolded prion protein (RT-QuIC, real-time quaking-induced conversion), with biopsy or
    autopsy as the definitive test.</li>
    <li><strong>&ldquo;DNA or RNA, but never both&rdquo;.</strong> Slide 4&rsquo;s definition is the classic one; a few
    viruses are now known to carry both kinds of nucleic acid at some stage. Answer from the slide.</li>
    <li><strong>The most common arboviral encephalitis.</strong> Slide 48 calls St. Louis encephalitis &ldquo;most common
    of all in America&rdquo;. Current surveillance makes West Nile virus the leading arboviral disease in the United
    States. Answer from the slide.</li>
    <li><strong>Biosafety level 4.</strong> Slide 14 calls the bunyaviruses biosafety level 4 viruses; in current practice
    not every bunyavirus (hantavirus, for example) is handled at level 4.</li>
    <li><strong>Numbers that are not asked.</strong> Case counts, years and percentages of slides 9, 22, 24, 38&ndash;39,
    51, 54, 56 and 83 are background, as are the Arexvy, Harvoni and Raboral brand names beyond what they are.</li>
  </ul>
""" + ("\n".join("  " + n for n in V.NOTES) if V.NOTES else "") + """

  <button type="button" class="test-yourself-btn" onclick="window.openTestYourself('Test yourself &mdash; RNA Viruses of Medical Importance', TEST_YOURSELF.rnaviruses)">Test yourself! &rarr;</button>
  <p class="src">Source: <em>RNA Viruses of Medical Importance</em> (""" + DECK_HTML + """), Slides
  1&ndash;85, and the PAJ 5200 syllabus instructional objectives.</p>
</section>
"""

SECTION = SECTION_HEAD + FAMILIES + OBJ12 + V.BODY + OBJ456 + NOTES

_TEST = [
    '{q:"Which influenza type undergoes both antigenic drift and antigenic shift?", '
    'choices:["Influenza B","Influenza C","Influenza A","All three types equally"],correct:2, '
    'explain:"Influenza A undergoes both drift (gradual random mutation) and shift (a gene or strand swapped in from an '
    'influenza virus of another animal host). Influenza B only drifts; influenza C causes generally minor disease and is '
    'probably not involved in epidemics."}',
    '{q:"What is antigenic shift in influenza?", '
    'choices:["Gradual random mutations that change the amino acid composition",'
    '"A gene or ribonucleic acid strand replaced by one from an influenza virus of another animal host",'
    '"Integration of viral genes into the host chromosome","Loss of the neuraminidase spike"],correct:1, '
    'explain:"Shift is a recombination event: a gene or strand of ribonucleic acid is substituted from another influenza '
    'virus of a different animal host (human, bird, swine), as in the 2009-10 H1N1 pandemic strain. Gradual random '
    'mutation is antigenic drift."}',
    '{q:"What does the influenza neuraminidase spike do?", '
    'choices:["Hydrolyzes mucus and assists viral budding and release","Binds the virus to host cells",'
    '"Fuses neighboring cells into syncytia","Copies the genome into deoxyribonucleic acid"],correct:0, '
    'explain:"Neuraminidase (N, 9 subtypes) hydrolyzes mucus and assists budding and release. Hemagglutinin (H, 15 '
    'subtypes) is the most important virulence factor because it allows binding to host cells."}',
    '{q:"How is the Sin Nombre hantavirus transmitted to humans?", '
    'choices:["Mosquito bites","Airborne dried waste of deer and harvest mice","Fecal-oral spread in camps",'
    '"Bites of raccoons and feral cats"],correct:1, '
    'explain:"Sin Nombre, the American bunyavirus, is carried by deer and harvest mice and transmitted via airborne dried '
    'animal waste, an unusual mode; it causes high fever, lung edema and pulmonary failure with a 33% mortality rate."}',
    '{q:"What is the most serious complication of measles?", '
    'choices:["Orchitis","Congenital deafness","Subacute sclerosing panencephalitis","Hydrophobia"],correct:2, '
    'explain:"Subacute sclerosing panencephalitis: a defective virus spreads through the brain by cell fusion, a '
    'progressive degeneration of cortex, white matter and brain stem, about one case in a million, leading to coma and '
    'death. Orchitis is a mumps complication; congenital defects are rubella."}',
    '{q:"How are newborns protected against respiratory syncytial virus?", '
    'choices:["The attenuated measles, mumps, rubella (MMR) vaccine","Monoclonal antibodies as passive immunization",'
    '"Pooled immune globulin before travel","An annual inactivated vaccine"],correct:1, '
    'explain:"Newborns can receive monoclonal antibodies, a form of passive immunization; vaccines are available for older '
    'children and adults. Children 6 months or younger are most susceptible to serious disease."}',
    '{q:"How is rabies often diagnosed?", '
    'choices:["Rapid immunofluorescence of a pharyngeal swab","Western blot of serum",'
    '"Negri bodies in the brain at necropsy of the animal","Exclusion of other likely agents"],correct:2, '
    'explain:"Rabies is often diagnosed at necropsy of the animal: Negri bodies, strongly eosinophilic intracellular '
    'inclusions in nervous tissue, especially the brain. Treatment after a bite is human rabies immune globulin in the '
    'wound plus the inactivated human diploid cell vaccine."}',
    '{q:"Which disease does the attenuated measles, mumps, rubella (MMR) vaccine NOT prevent?", '
    'choices:["Mumps","Rubella","Measles","Hepatitis A"],correct:3, '
    'explain:"The measles, mumps, rubella (MMR) vaccine, an attenuated viral vaccine, prevents mumps, measles and rubella. Hepatitis A has its own inactivated or '
    'attenuated vaccine, and pooled immune globulin is given to those entering endemic areas."}',
    '{q:"An initial screening test for human immunodeficiency virus is positive. What follows, per the two-level scheme?", '
    'choices:["A Western blot to rule out a false positive","A CD4 count to confirm infection",'
    '"Nothing: rapid tests do not give false positives","Brain biopsy"],correct:0, '
    'explain:"Screening (enzyme-linked immunosorbent assay, latex agglutination, rapid antibody tests) is rapid but may give false positives, so it is '
    'followed by Western blot analysis. False negatives also occur, so an exposed person is retested 3 to 6 months later."}',
    '{q:"Which is one criterion for a clinical diagnosis of acquired immunodeficiency syndrome in a virus-positive patient?", '
    'choices:["CD4 count fewer than 200 cells per milliliter of blood","Any positive rapid antibody test",'
    '"Mononucleosis-like symptoms","CD4 cells more than 14% of lymphocytes"],correct:0, '
    'explain:"Positive for the virus plus one of: CD4 fewer than 200 cells/ml, CD4 fewer than 14% of all lymphocytes, or '
    'one or more of the listed defining illnesses (Table 25.A). Mononucleosis-like symptoms belong to the initial infection."}',
    '{q:"Which polio vaccine is inactivated?", '
    'choices:["The Sabin oral vaccine","The Salk vaccine","Both","Neither"],correct:1, '
    'explain:"The inactivated polio vaccine is the Salk vaccine; the oral polio vaccine (Sabin) is an attenuated virus and '
    'is no longer recommended in the United States, and circulating vaccine-derived poliovirus is now found in at least 30 '
    'countries."}',
    '{q:"Which picornavirus is sensitive to acid?", '
    'choices:["Poliovirus","Hepatitis A virus","Human rhinovirus","Coxsackievirus"],correct:2, '
    'explain:"Human rhinovirus is sensitive to acidic environments, grows best at 33 degrees Celsius in the nasal '
    'cavities and spreads by hands and fomites. Poliovirus resists acid, bile and detergents, and hepatitis A resists heat '
    'and acid: both survive the stomach and spread fecal-oral."}',
    '{q:"Which RNA virus family has a double-stranded genome?", '
    'choices:["Picornaviruses","Reoviruses","Caliciviruses","Orthomyxoviruses"],correct:1, '
    'explain:"The reoviruses (rotavirus, reovirus) have an unusual double-stranded ribonucleic acid genome; the other '
    'families are single-stranded. Rotavirus, spread oral-fecal, is the primary viral cause of diarrheal mortality in '
    'infants and children."}',
    '{q:"Which property belongs to prions?", '
    'choices:["They contain a small ribonucleic acid genome","They elicit strong antibody formation",'
    '"They are protein only, with no nucleic acid","They are destroyed by autoclaving"],correct:2, '
    'explain:"Prions are proteinaceous infectious particles with no nucleic acid; they withstand chemicals, radiation and '
    'heat (even autoclaving), elicit no inflammation or antibody, and misfold normal PrP into abnormal PrP, leaving '
    'spongiform damage."}',
]

TEST = """
    rnaviruses: [
""" + ",\n".join("      " + t.strip() for t in _TEST + list(V.TEST)) + """
    ],
"""
