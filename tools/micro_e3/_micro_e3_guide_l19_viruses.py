# -*- coding: utf-8 -*-
"""Lecture 19 guide fragment (the families): 19.4-19.25, slides 5-84 of
"PAJ5200.RNA viruses of Medical importance.pptx".

Exports TOC, BODY, TEST, NOTES for _micro_e3_guide_l19.py. Objective 3 is answered family by family in deck order:
orthomyxoviruses, bunyaviruses, arenaviruses, paramyxoviruses (parainfluenza, mumps, measles, respiratory syncytial
virus), rhabdoviruses, coronaviruses, togaviruses, flaviviruses, arboviruses and hemorrhagic fevers, retroviruses,
picornaviruses, caliciviruses, reoviruses, prions. Content is from the visible slides only; every slide was viewed as
a 1920-pixel render and every placed picture at full size.

Table 25.1 (the RNA virus family tree) is shown on seven slides (5, 18, 29, 37, 50, 65, 78) with red arrows drawn on
the slide (not in the picture) at the family that comes next; the picture is shown once (19.1, in the main module)
and each family heading names the slide whose arrow points at it.

Pictures left out: slide 2 (a bird chart, decoration), slide 25 (a map of 2026 measles case counts by state, case
tallies, not taught), slide 31 (a shark cartoon), slide 35 (an Old Yeller poster), slide 75 (a rhinovirus cartoon),
slide 85 (a meme). Credits: MH where the McGraw-Hill line is printed on the picture; other printed credits as
printed.
"""
from _micro_e3_guide_l19_figs import fig, MH  # noqa: F401

TOC = """
  <a class="sub-link" href="#rna-influenza">19.4 Objective 3 &mdash; Orthomyxoviruses: influenza</a>
  <a class="sub-link" href="#rna-bunya">19.5 Objective 3 &mdash; Bunyaviruses and hantavirus (Sin Nombre)</a>
  <a class="sub-link" href="#rna-arena">19.6 Objective 3 &mdash; Arenaviruses and Nipah virus</a>
  <a class="sub-link" href="#rna-paramyxo">19.7 Objective 3 &mdash; Paramyxoviruses, syncytia and parainfluenza</a>
  <a class="sub-link" href="#rna-mumps">19.8 Objective 3 &mdash; Mumps</a>
  <a class="sub-link" href="#rna-measles">19.9 Objective 3 &mdash; Measles and subacute sclerosing panencephalitis</a>
  <a class="sub-link" href="#rna-rsv">19.10 Objective 3 &mdash; Respiratory syncytial virus</a>
  <a class="sub-link" href="#rna-rabies">19.11 Objective 3 &mdash; Rhabdoviruses: rabies</a>
  <a class="sub-link" href="#rna-corona">19.12 Objective 3 &mdash; Coronaviruses and SARS-CoV-1</a>
  <a class="sub-link" href="#rna-rubella">19.13 Objective 3 &mdash; Togaviruses: rubella</a>
  <a class="sub-link" href="#rna-hcv">19.14 Objective 3 &mdash; Flaviviruses: hepatitis C virus</a>
  <a class="sub-link" href="#rna-arbo">19.15 Objective 3 &mdash; Arboviruses and the encephalitides</a>
  <a class="sub-link" href="#rna-hemorrhagic">19.16 Objective 3 &mdash; Hemorrhagic fevers: yellow fever and dengue</a>
  <a class="sub-link" href="#rna-hiv">19.17 Objective 3 &mdash; Retroviruses: human immunodeficiency virus and its spread</a>
  <a class="sub-link" href="#rna-aids">19.18 Objective 3 &mdash; Human immunodeficiency virus disease, diagnosis, AIDS and prevention</a>
  <a class="sub-link" href="#rna-polio">19.19 Objective 3 &mdash; Picornaviruses: poliovirus</a>
  <a class="sub-link" href="#rna-enterovirus">19.20 Objective 3 &mdash; Nonpolio enteroviruses</a>
  <a class="sub-link" href="#rna-hav">19.21 Objective 3 &mdash; Hepatitis A virus</a>
  <a class="sub-link" href="#rna-rhino">19.22 Objective 3 &mdash; Human rhinovirus</a>
  <a class="sub-link" href="#rna-norwalk">19.23 Objective 3 &mdash; Caliciviruses: the Norwalk agent</a>
  <a class="sub-link" href="#rna-rota">19.24 Objective 3 &mdash; Reoviruses: rotavirus</a>
  <a class="sub-link" href="#rna-prions">19.25 Objective 3 &mdash; Prions and spongiform encephalopathies</a>"""

INFLUENZA = """
  <h3 class="sub" id="rna-influenza">19.4 &middot; Objective 3 &mdash; Orthomyxoviruses: influenza (slides 5&ndash;13)</h3>
  <p>Slide 5&rsquo;s arrows point at the <strong>segmented-genome</strong> branch of Table 25.1: the orthomyxoviruses,
  bunyaviruses and arenaviruses (19.4&ndash;19.6).</p>
  <ul>
    <li><strong>3 distinct influenza virus types: A, B, C</strong> (slide 6).</li>
    <li><strong>Type A causes most influenza infections in humans</strong> (underlined on the slide), though there are
    sometimes cases of type B influenza diagnosed in northeast Florida and elsewhere (especially pediatric cases).</li>
    <li>The viral infection process (slide 6) and the H and N spikes (slide 7) are objective 1 (19.2); antigenic drift
    and shift (slides 9&ndash;11) are objective 2 (19.3).</li>
  </ul>
  <h4 class="subsub">Human influenza virus types and variant forms (Table 25.2, slide 8)</h4>
  """ + fig(8, 1, "l19-s008-influenza-types-table.jpg",
      "A textbook table titled Human Influenza Virus Types and Variant Forms with columns Type, H/N Subtype and Strain/History, listing type A subtypes H1N1, H2N2 and H3N2 with named strains, and types B and C with no subtype.",
      "<b>Table 25.2, human influenza virus types and variant forms.</b> Look for the pattern: only <b>type A</b> "
      "carries H/N subtypes and the pandemics (1918, Asian, Hong Kong); types B and C have none. Transcribed below.",
      MH) + """
  <table>
    <tr><th>Type</th><th>H/N subtype</th><th>Strain/History</th></tr>
    <tr><td rowspan="3"><strong>A</strong></td><td><strong>H1N1</strong></td><td>Spanish flu pandemic of 1918<br>
    A/New Jersey/76* (swine flu outbreak)<br>A/USSR/90/77<br>A/Texas/36/91</td></tr>
    <tr><td><strong>H2N2</strong></td><td>A/Singapore/57 (Asian flu pandemic)<br>A/Japan/62<br>A/Taiwan/64</td></tr>
    <tr><td><strong>H3N2</strong></td><td>A/Hong Kong/68 (Hong Kong flu pandemic)<br>A/Johannesburg/33/94</td></tr>
    <tr><td><strong>B</strong></td><td>None</td><td>B/Harbin/07/94</td></tr>
    <tr><td><strong>C</strong></td><td>None</td><td>C/JHB/2/66</td></tr>
  </table>
  <p class="src">*The last number is the year the virus appeared (the table&rsquo;s footnote).</p>
  <h4 class="subsub">The three types compared (slides 6, 9, 11)</h4>
  <table>
    <tr><th>Type</th><th>Genetic change</th><th>What it causes</th></tr>
    <tr><td><strong>Influenza A</strong></td><td><strong>BOTH antigenic drift and antigenic shift</strong></td>
    <td>Most influenza infections in humans; seasonal outbreaks and pandemics. This year mainly A(H1N1) or A(H3N2) so
    far (slide 9)</td></tr>
    <tr><td><strong>Influenza B</strong></td><td><strong>Only antigenic drift</strong> (random changes in the viral
    genome)</td><td>Sometimes diagnosed, especially pediatric cases (slide 6)</td></tr>
    <tr><td><strong>Influenza C</strong></td><td>&mdash;</td><td>Generally <strong>minor respiratory disease</strong>;
    <strong>probably not involved in epidemics</strong></td></tr>
  </table>
  <h4 class="subsub">Influenza A: the disease (slide 12)</h4>
  <ul>
    <li><strong>Acute, highly contagious respiratory illness.</strong></li>
    <li>Seasonal outbreaks and pandemics; <strong>among the top 10 causes of death in the United States</strong>, most
    commonly among the <strong>elderly and young children</strong>.</li>
    <li><strong>Binds to ciliated cells of the respiratory mucosa</strong> (think back to portal of entry and portal of
    exit).</li>
    <li>Causes <strong>rapid shedding of cells, stripping the respiratory epithelium</strong> and leading to severe
    inflammation.</li>
    <li>Fever, headache, myalgia, pharyngeal pain, shortness of breath, coughing.</li>
    <li><strong>Weakened host defenses predispose patients to secondary bacterial infections, especially bacterial
    pneumonia.</strong></li>
    <li>There is a <strong>non-zoonotic type A influenza in dogs</strong> (canine influenza: CI-H3N8 and CI-H3N2, for
    example).</li>
  </ul>
  <h4 class="subsub">Diagnosis, treatment, prevention (slide 13)</h4>
  <table>
    <tr><th>Diagnosis</th><td><strong>Rapid immunofluorescence tests</strong> detect <strong>influenza A antigens in a
    pharyngeal specimen</strong>; <strong>serological testing</strong> may be used to screen for antibody titer.</td></tr>
    <tr><th>Treatment</th><td>Alleviate symptoms and use antiviral drugs such as <strong>amantadine, rimantadine,
    zanamivir (Relenza) and oseltamivir (Tamiflu)</strong>. <strong>But influenza A viruses have recently developed a high
    rate of resistance to both amantadine and rimantadine.</strong></td></tr>
    <tr><th>Prevention</th><td>An <strong>annual vaccine</strong> is recommended each year; the seasonal recommendations
    include quadrivalent or trivalent influenza vaccine options (the slide links the Food and Drug Administration&rsquo;s
    2026&ndash;2027 vaccine composition page).</td></tr>
  </table>
"""

BUNYA = """
  <h3 class="sub" id="rna-bunya">19.5 &middot; Objective 3 &mdash; Bunyaviruses and hantavirus (Sin Nombre) (slides 14&ndash;15)</h3>
  <ul>
    <li><strong>Transmitted zoonotically</strong> and cause <strong>periodic epidemics</strong>; <strong>extremely dangerous
    biosafety level 4 viruses</strong> (Bunya is an area in Uganda and a region in Queensland, Australia).</li>
    <li><strong>Biosafety level 4</strong>, defined: the <strong>highest level of biosafety</strong> with the greatest risk
    of <strong>aerosol transmission</strong>; there typically is <strong>no prophylaxis or effective treatment</strong>
    (for example Ebola or Marburg).</li>
    <li>Bunyaviruses are most often transmitted by <strong>insect vectors such as ticks</strong> or <strong>nonliving
    reservoirs such as rodent waste</strong>: <strong>California encephalitis, Rift Valley fever, Korean hemorrhagic
    fever</strong>.</li>
  </ul>
  <div class="callout"><strong>Hantavirus: Sin Nombre, the American bunyavirus.</strong> An <strong>emerging
  disease</strong>: <strong>high fever, lung edema and pulmonary failure</strong>; a <strong>33% mortality rate</strong>.
  Its mode of transmission is unusual: carried by <strong>deer and harvest mice</strong>, transmitted via <strong>airborne
  dried animal waste</strong>. Its other names (&ldquo;Four-corners flu&rdquo;, &ldquo;Navajo flu&rdquo;) were protested
  during the 1993 outbreak (slide 14).</div>
  """ + fig(15, 1, "l19-s015-hantavirus-cases-map.jpg",
      "A map of the United States titled Total Cases (N = 416 in 32 States), states shaded by case count (0, 1 to 4, 5 to 9, 10 or more), the most cases in the western states and a blue circle where four southwestern states meet.",
      "<b>Hantavirus pulmonary syndrome, total cases by state.</b> Look for where the cases cluster: the "
      "<b>western states</b>, heaviest in the Southwest, with the blue circle on the <b>Four Corners</b> region of the "
      "1993 outbreak.", MH) + """
"""

ARENA = """
  <h3 class="sub" id="rna-arena">19.6 &middot; Objective 3 &mdash; Arenaviruses and Nipah virus (slides 16&ndash;17)</h3>
  <ul>
    <li><strong>Transmitted zoonotically</strong>; cause periodic epidemics; <strong>extremely dangerous biosafety level 4
    viruses</strong>.</li>
    <li>Diseases: <strong>Lassa fever</strong> (West Africa), <strong>Argentine hemorrhagic fever</strong>,
    <strong>Bolivian hemorrhagic fever</strong> and <strong>lymphocytic choriomeningitis</strong>.</li>
    <li><strong>Closely associated with a rodent host</strong> (<em>arena</em> means &ldquo;sand&rdquo;).</li>
    <li>Transmission through <strong>aerosols and direct contact with animal excreta</strong>.</li>
    <li>Another virus is called <strong>Nipah</strong>*, associated with <strong>Asian bat urine</strong>; it is named for
    a tropical palm tree and the Malaysian village where it was first identified.</li>
  </ul>
  """ + fig(17, 1, "l19-s017-arenavirus-micrographs.jpg",
      "Four electron micrographs labeled A to D: round virus particles budding from and lying beside a cell surface, close-ups of round particles with a grainy interior, and particles inside a cell; a 1,000 angstrom scale bar.",
      "<b>&ldquo;Tiny grains of sand?&rdquo;</b> The slide&rsquo;s only words beside these micrographs, on the "
      "arenavirus section: look for the <b>grainy, sand-like interior</b> of the round particles that gives the "
      "family its name (<em>arena</em>, sand).") + """
  <p class="src">Table 25.1 (19.1) lists California encephalitis under the arenaviruses, while slide 14 lists it under
  the bunyaviruses (19.29).</p>
"""

PARAMYXO = """
  <h3 class="sub" id="rna-paramyxo">19.7 &middot; Objective 3 &mdash; Paramyxoviruses, syncytia and parainfluenza (slides 18&ndash;21)</h3>
  <p>Slide 18&rsquo;s arrow points at the paramyxoviruses (measles, mumps) in Table 25.1.</p>
  <table>
    <tr><th>Paramyxoviridae (slide 19)</th><th>Viruses</th></tr>
    <tr><td><strong>Paramyxoviruses</strong></td><td>Parainfluenza, mumps virus (19.7, 19.8)</td></tr>
    <tr><td><strong>Morbillivirus</strong></td><td>The measles-type virus (19.9); somewhat more common in dogs or
    whales</td></tr>
    <tr><td><strong>Pneumovirus</strong></td><td>Also known as respiratory syncytial virus (19.10)</td></tr>
  </table>
  <ul>
    <li><strong>Respiratory transmission.</strong></li>
    <li>The envelope has glycoprotein and <strong>F spikes that initiate cell-to-cell fusion</strong>; fusion with
    neighboring cells causes <strong>multinucleate giant cells</strong> to form, called <strong>syncytia</strong>
    (literally &ldquo;together boxes or cells&rdquo;). <strong>Both respiratory syncytial virus and human
    immunodeficiency virus demonstrate this characteristic.</strong></li>
    <li>Syncytia may allow viruses to <strong>spread in the host more rapidly</strong>, or a virus may be
    &ldquo;designed&rdquo; as an oncolytic virus that targets cancer cells (&ldquo;the enemy of my enemy is my
    friend??&rdquo;).</li>
  </ul>
  """ + fig(20, 1, "l19-s020-paramyxovirus-syncytia.jpg",
      "Two panels: (a) a micrograph of a giant cell, many nuclei gathered in one large cell; (b) a drawing of a paramyxovirus entering host cell 1, uncoating, and new virions spreading to host cells 2 and 3 through a point of cell fusion.",
      "<b>Effects of paramyxoviruses.</b> Look for (a) the <b>giant cell</b> with its many <b>nuclei</b> (a "
      "syncytium) and (b) the <b>point of cell fusion</b>, where the virus passes from one host cell to the next "
      "without leaving the cells.", MH + " From Exeen M. Morgan and Fred Rapp, &ldquo;Measles Virus and Its Associated Diseases,&rdquo; Bacteriological Reviews, 41(3):636&ndash;666, 1977.") + """
  <h4 class="subsub">Parainfluenza (slide 21)</h4>
  <ul>
    <li><strong>As widespread as influenza</strong> but considered a <strong>more benign illness</strong>.</li>
    <li>Respiratory transmission; <strong>seen mostly in children</strong>.</li>
    <li>Minor cold, bronchitis, bronchopneumonia, <strong>croup</strong>.</li>
    <li><strong>No specific treatment</strong> available; supportive therapy.</li>
  </ul>
"""

MUMPS = """
  <h3 class="sub" id="rna-mumps">19.8 &middot; Objective 3 &mdash; Mumps (slides 22&ndash;23)</h3>
  <ul>
    <li><strong>Epidemic parotitis</strong>; self-limited, associated with <strong>painful swelling of the parotid
    salivary glands</strong>.</li>
    <li><strong>Humans are the only reservoir.</strong></li>
    <li><strong>40% of infections are subclinical</strong>; long-term immunity likely.</li>
    <li>300 cases in the United States a year; <strong>incubation 2&ndash;3 weeks</strong>; fever, muscle pain and
    malaise, the <strong>classic swelling of one or both cheeks</strong>.</li>
    <li>Usually uncomplicated invasion of other organs; in <strong>20&ndash;30% of infected adult males</strong>, the
    epididymis (<strong>epididymitis</strong>) and testes (<strong>orchitis</strong>) may become infected; sterility is
    rare, though diminished fertility may occur.</li>
    <li>Symptomatic treatment; prevention by an <strong>attenuated viral vaccine, MMR</strong> (measles, mumps,
    rubella).</li>
  </ul>
  """ + fig(23, 1, "l19-s023-mumps.jpg",
      "A photograph of a young girl, crying, with a swollen jaw and cheek.",
      "<b>Mumps.</b> Look for the <b>swelling of the cheek and angle of the jaw</b>: the parotid salivary gland "
      "(slide 22&rsquo;s &ldquo;classic swelling of one or both cheeks&rdquo;).",
      MH + " &copy; Biophoto Associates/Photo Researchers, Inc.") + """
"""

MEASLES = """
  <h3 class="sub" id="rna-measles">19.9 &middot; Objective 3 &mdash; Measles and subacute sclerosing panencephalitis (slides 24&ndash;27)</h3>
  <ul>
    <li>Caused by <strong>morbillivirus</strong>; also known as <strong>&ldquo;red measles&rdquo; and
    &ldquo;rubeola&rdquo;</strong> (but different from German measles, rubella: 19.13).</li>
    <li><strong>Very contagious</strong>; transmitted by <strong>respiratory aerosols</strong>.</li>
    <li><strong>Humans are the only reservoir.</strong></li>
    <li>Around 4800 cases so far in 2026 (slide 24; slide 25&rsquo;s map shows them by state).</li>
    <li>The virus invades the respiratory tract.</li>
    <li>Sore throat, dry cough, headache, conjunctivitis, lymphadenitis, fever, <strong>Koplik spots</strong> (oral
    lesions) and <strong>exanthem</strong> (an erupting red rash).</li>
  </ul>
  """ + fig(26, 1, "l19-s026-koplik-spots-and-rash.jpg",
      "Two photographs: (a) the inside of a cheek with small pale spots, labeled Koplik's spots; (b) a child's back covered in a blotchy red rash.",
      "<b>Measles: Koplik spots and the exanthem.</b> Look for (a) the small pale <b>Koplik&rsquo;s spots</b> on the "
      "inner cheek, the oral lesions, and (b) the <b>erupting red rash</b> spread over the back.",
      MH + " &copy; Centers for Disease Control.") + """
  <h4 class="subsub">Measles, continued: subacute sclerosing panencephalitis (slide 27)</h4>
  <ul>
    <li>The <strong>most serious complication of measles</strong> is <strong>subacute sclerosing panencephalitis</strong>,
    a progressive neurological degeneration of the <strong>cerebral cortex, white matter and brain stem</strong>.</li>
    <li><strong>One case in a million infections</strong> (primarily male, for reasons not well known).</li>
    <li>Involves a <strong>defective virus spreading through the brain by cell fusion</strong>, destroying cells.</li>
    <li>Can lead to <strong>coma and death in months or years</strong>.</li>
    <li>The <strong>attenuated viral vaccine MMR</strong> is the recommended preventive.</li>
  </ul>
"""

RSV = """
  <h3 class="sub" id="rna-rsv">19.10 &middot; Objective 3 &mdash; Respiratory syncytial virus (slide 28)</h3>
  <ul>
    <li>Also called <strong>&ldquo;pneumovirus&rdquo;</strong>; infects the upper respiratory tract and produces
    <strong>giant multinucleate cells (syncytia)</strong>.</li>
    <li>The <strong>most prevalent cause of respiratory infection in children 6 months or younger</strong>, as they are
    most susceptible to serious disease.</li>
    <li><strong>Newborns can receive monoclonal antibodies as a form of passive immunization</strong>; <strong>vaccines
    are available for older children and adults</strong>. One product in television commercials now is
    &ldquo;Arexvy&rdquo;, recommended for adults over 60.</li>
    <li>The <strong>epithelia of the nose and eye</strong> are the main portal of entry; the virus <strong>replicates in
    the nasopharynx</strong>.</li>
    <li>Fever, rhinitis, pharyngitis, otitis, croup; <strong>older adults at greatest risk almost always have
    comorbidities</strong> such as congestive heart failure, chronic obstructive pulmonary disease, emphysema or
    diabetes.</li>
    <li>Treatment is generally to <strong>alleviate symptoms of fever and prevent dehydration</strong>.</li>
  </ul>
"""

RABIES = """
  <h3 class="sub" id="rna-rabies">19.11 &middot; Objective 3 &mdash; Rhabdoviruses: rabies (slides 29&ndash;36)</h3>
  <p>Slide 29&rsquo;s arrow points at the rhabdoviruses (rabies) in Table 25.1.</p>
  <ul>
    <li><strong>Rhabdovirus family; genus <em>Lyssavirus</em></strong> (<em>lyssa</em> = &ldquo;madness&rdquo;).</li>
    <li><strong>Enveloped and distinctly bullet-shaped.</strong></li>
    <li>Rabies is a <strong>slow, progressive zoonotic disease</strong>.</li>
    <li><strong>Primary reservoirs are wild mammals</strong>; it can be spread by both wild and domestic mammals by
    <strong>bites, scratches and inhalation of their saliva droplets</strong>. Rabies is also known as
    <strong>hydrophobia</strong> (&ldquo;fear of water&rdquo;).</li>
    <li>You do <strong>NOT</strong> acquire rabies from a <strong>snake, shark or insect bite</strong>.</li>
  </ul>
  """ + fig(32, 1, "l19-s032-rabies-virus-structure.jpg",
      "Two panels: (a) a colored electron micrograph of a bullet-shaped virus particle; (b) a drawing of the bullet-shaped virus cut away to show glycoprotein spikes on the envelope, the matrix protein and the coiled nucleocapsid.",
      "<b>Structure of the rabies virus.</b> Look for the <b>bullet shape</b> (rounded at one end, flat at the "
      "other) and the layers in (b): <b>glycoprotein spikes</b> on the envelope, the <b>matrix protein</b>, the "
      "coiled <b>nucleocapsid</b>.", MH) + """
  """ + fig(33, 1, "l19-s033-rabies-reservoirs-map.jpg",
      "A map of the United States shaded by the main wild reservoir of rabies in each region: skunks across the north-central and south-central states and California, raccoons along the East Coast, foxes in parts of the Southwest, Texas and Alaska, and coyotes in south Texas.",
      "<b>The wild reservoirs of rabies in the United States.</b> Look for the regions: <b>skunk</b> (the central "
      "states), <b>raccoon</b> (the East Coast, including Florida), <b>fox</b> and <b>coyote</b>. The slide adds: "
      "raccoons and feral cats are our main vectors here in northeast Florida.", MH) + """
  <h4 class="subsub">From the bite to the brain, and the clinical phases (slide 34)</h4>
  <ul>
    <li>The virus <strong>enters through a bite or scratch wound</strong>, <strong>grows at the trauma site for a
    week</strong> and multiplies, then <strong>enters nerve endings and advances toward the ganglia, spinal cord and
    brain</strong>.</li>
    <li>The infection cycle is considered <strong>complete when the virus replicates in the host&rsquo;s salivary
    glands</strong>.</li>
  </ul>
  <table>
    <tr><th>Clinical phase</th><th>What happens</th></tr>
    <tr><td><strong>Prodromal phase</strong></td><td>Fever, nausea, vomiting, headache, fatigue; some experience
    <strong>pain, burning, tingling sensations at the site of the wound</strong></td></tr>
    <tr><td><strong>Furious phase</strong></td><td>Agitation, disorientation, seizures, twitching,
    <strong>hydrophobia</strong></td></tr>
    <tr><td><strong>Dumb phase</strong></td><td><strong>Paralyzed</strong>, disoriented</td></tr>
    <tr><td><strong>Coma phase</strong></td><td>Progresses to coma, <strong>resulting in death</strong></td></tr>
  </table>
  <h4 class="subsub">Negri bodies and &ldquo;Raboral&rdquo;: diagnosis, treatment and control (slide 36)</h4>
  <ul>
    <li><strong>Often diagnosed at necropsy of the animal</strong>: intracellular inclusions (<strong>Negri
    bodies</strong>) in nervous tissue, especially in the <strong>brain</strong>; they are <strong>strongly
    eosinophilic</strong>. (Adelchi Negri was an assistant to Camillo Golgi.)</li>
    <li>A <strong>bite from a wild or stray animal</strong> demands <strong>assessment of the animal, meticulous wound
    care, and specific treatment</strong>.</li>
    <li>Preventive therapy is initiated if signs of rabies appear (slide 36&rsquo;s words; see 19.29).</li>
    <li><strong>Treatment: passive and active post-exposure immunization.</strong> Infuse the wound with <strong>human
    rabies immune globulin</strong> and gamma globulin; vaccination with <strong>human diploid cell vaccine</strong>, an
    <strong>inactivated vaccine</strong> given in <strong>6 doses with 2 boosters</strong>.</li>
    <li><strong>Control</strong>: vaccination of domestic animals, elimination of strays and ferals, and strict quarantine
    practices.</li>
    <li>A <strong>recombinant oral vaccine incorporated into bait for wild animals</strong>: fish meal-based packets called
    <strong>Raboral</strong>.</li>
  </ul>
  """ + fig(36, 1, "l19-s036-raboral-bait.jpg",
      "Two photographs: stacks of small brown bait blocks on wire racks, and one brown fish meal bait packet beside a coin and a sachet.",
      "<b>Raboral, the oral rabies vaccine bait.</b> Look for the <b>fish meal-based packets</b>: the recombinant "
      "oral vaccine inside is eaten by wild animals, the control step for wildlife (slide 36).") + """
"""

CORONA = """
  <h3 class="sub" id="rna-corona">19.12 &middot; Objective 3 &mdash; Coronaviruses and SARS-CoV-1 (slides 37&ndash;40)</h3>
  <p>Slide 37&rsquo;s arrows point at the togaviruses, flaviviruses and coronaviruses in Table 25.1 (19.12&ndash;19.14).</p>
  <ul>
    <li><strong>Coronaviruses</strong> are <strong>relatively large</strong> ribonucleic acid viruses with
    <strong>distinctively spaced spikes on their envelopes</strong> (a crown) (slide 38).</li>
    <li>Commonly found in <strong>domesticated mammals</strong>; may also be found in wild animal populations without
    causing illness. At least 20 strains are known, probably more.</li>
    <li><strong>Three main types of human coronavirus</strong> have been characterized: one group of strains causes the
    <strong>common cold</strong>; there is also an <strong>enteric group</strong>; and <strong>severe acute respiratory
    syndrome (SARS-CoV-1)</strong>: airborne transmission, approximately 7&ndash;9% of cases fatal in 2003&ndash;4, the
    virus <strong>disappeared in 2004</strong>.</li>
  </ul>
  <h4 class="subsub">Severe acute respiratory syndrome-associated coronavirus, SARS-CoV-1 (slide 39)</h4>
  <ul>
    <li>A <strong>newly emerging disease</strong>, first seen in 2002 in China; spread to 33 countries, killed fewer than
    1000 people, then <strong>vanished in 2004</strong>.</li>
    <li>Transmitted through <strong>droplets or direct contact with infectious droplets</strong>.</li>
    <li>Fever, body aches and malaise; patients <strong>may or may not experience respiratory symptoms</strong>; severe
    cases can result in respiratory distress and death.</li>
    <li><strong>Diagnosis relies on exclusion of other likely agents.</strong></li>
    <li>Treatment was <strong>supportive care</strong> (supplemental oxygen, intravenous fluids, oral and inhaled
    steroids).</li>
  </ul>
  """ + fig(40, 1, "l19-s040-sars-cov-2-structure.jpg",
      "A drawing of a round coronavirus, SARS-CoV-2, cut open: club-shaped spikes labeled Spike (S1 and S2) on the surface, the envelope (E) and membrane (M) proteins, and a coiled nucleocapsid (N) around single-stranded positive-sense RNA inside.",
      "<b>SARS-CoV-2.</b> Look for the parts labeled: the <b>spike (S1 and S2)</b> that gives the crown, the "
      "<b>envelope (E)</b>, <b>membrane (M)</b>, <b>nucleocapsid (N)</b> and the <b>single-stranded RNA (+)</b> "
      "genome. The slide&rsquo;s note: it <b>binds ACE-2 receptors in humans</b> (angiotensin-converting enzyme 2). The "
      "drawing is SARS-CoV-2; the slide text around it is SARS-CoV-1.") + """
"""

RUBELLA = """
  <h3 class="sub" id="rna-rubella">19.13 &middot; Objective 3 &mdash; Togaviruses: rubella (slides 41&ndash;42)</h3>
  <ul>
    <li>Caused by <strong>Rubivirus, a togavirus</strong> (single-stranded RNA with a <strong>loose envelope</strong>, so
    a &ldquo;toga&rdquo;).</li>
    <li>This is <strong>&ldquo;German measles&rdquo;</strong>, different from the measles of 19.9.</li>
    <li><strong>Endemic</strong> disease; most cases reported are <strong>adolescents and young adults</strong>.</li>
    <li>Transmitted through <strong>contact with respiratory secretions</strong>.</li>
  </ul>
  <table>
    <tr><th>Two clinical forms (slide 42)</th><th>What happens</th></tr>
    <tr><td><strong>Postnatal rubella</strong></td><td>Malaise, fever, sore throat, lymphadenopathy, rash;
    <strong>generally mild, lasting about 3 days</strong></td></tr>
    <tr><td><strong>Congenital rubella</strong></td><td>Infection during the <strong>1st trimester</strong> is most likely
    to induce <strong>miscarriage or multiple serious defects</strong>: cardiac abnormalities, ocular lesions, deafness,
    mental and physical retardation</td></tr>
  </table>
  <ul>
    <li><strong>Diagnosis based on serological testing.</strong></li>
    <li>No specific treatment available, but an <strong>attenuated viral vaccine, MMR</strong> (bold and underlined on
    the slide), is used preventively.</li>
  </ul>
"""

HCV = """
  <h3 class="sub" id="rna-hcv">19.14 &middot; Objective 3 &mdash; Flaviviruses: hepatitis C virus (slide 43)</h3>
  <ul>
    <li>A <strong>flavivirus</strong> (&ldquo;yellow&rdquo;, though the viruses themselves are not yellow); these viruses
    <strong>tend to cause jaundice</strong>.</li>
    <li>Acquired through <strong>blood contact</strong>: <strong>blood transfusions or needle sharing</strong> by drug
    abusers.</li>
    <li>Infections with varying characteristics: <strong>75&ndash;85% will remain infected indefinitely</strong>; it is
    possible to have severe symptoms without permanent liver damage; it is <strong>more common to have chronic liver
    disease without overt symptoms</strong>.</li>
    <li><strong>Cancer may also result from chronic infection</strong> (liver cancer and liver transplantation).</li>
    <li>Treatment with <strong>interferon and ribavirin</strong> to lessen liver damage; the Harvoni antiviral drug
    combination is now having some success in <strong>completely eradicating the virus</strong>, though it may be
    cost-prohibitive for some patients ($100,000 for 3 months&rsquo; treatment).</li>
    <li>Becoming better known in the &ldquo;baby boomer&rdquo; population; there are numerous television commercials for
    therapeutic drugs.</li>
  </ul>
"""

ARBO = """
  <h3 class="sub" id="rna-arbo">19.15 &middot; Objective 3 &mdash; Arboviruses and the encephalitides (slides 44&ndash;48)</h3>
  <ul>
    <li><strong>Arboviruses</strong>: viruses spread by <strong>arthropod vectors</strong> (&ldquo;arthropod-borne&rdquo;):
    <strong>mosquitoes, ticks, flies and gnats</strong> (underlined on the slide).</li>
    <li><strong>More than 400 viruses</strong> in this group, <strong>across the spectrum of RNA and DNA viruses</strong>
    (including togaviruses, flaviviruses, some bunyaviruses and reoviruses): a grouping by how they spread, not one
    family.</li>
    <li>Most illnesses are <strong>mild fevers</strong>, but some may cause <strong>severe encephalitis</strong> and
    <strong>life-threatening hemorrhagic fever</strong> (slide 44).</li>
  </ul>
  <h4 class="subsub">Influence of the transmission vector (slide 45)</h4>
  <ul>
    <li>Vectors and viruses tend to be clustered in the <strong>tropics and subtropics</strong>; many temperate zones have
    periodic epidemics.</li>
    <li>Arbovirus life cycles are <strong>closely tied to the ecology of the vectors</strong>.</li>
    <li>Infections <strong>peak when the arthropod is actively feeding and reproducing</strong>. For mosquitoes,
    <strong>only the females must consume blood</strong> (hematophagous = &ldquo;blood eating&rdquo;).</li>
    <li>Humans can serve as a <strong>dead end of transmission</strong>, as <strong>accidental hosts</strong>, or as a
    <strong>maintenance reservoir</strong>.</li>
    <li><strong>Controlling the vector helps to control the disease</strong> (underlined on the slide): mosquito control by
    biological or chemical means, elimination of standing water.</li>
  </ul>
  """ + fig(46, 1, "l19-s046-arbovirus-world-map.jpg",
      "A world map titled Distribution of some major arboviral diseases, with shaded and outlined areas for West Nile fever, yellow fever, dengue fever, St. Louis encephalitis and Japanese encephalitis, and labels for Colorado tick fever, LaCrosse, western, eastern and Venezuelan equine encephalitis, Mayaro, Rocio, Rift Valley, Congolian hemorrhagic, Kyasanur, Crimean, Omsk, Ross River fever and Murray Valley encephalitis.",
      "<b>Distribution of some major arboviral diseases (figure 25.12).</b> Look for the clustering in the "
      "<b>tropics and subtropics</b> (yellow fever, dengue) and the North American ones of slide 48: "
      "<b>Colorado tick fever</b>, <b>LaCrosse</b>, <b>western and eastern equine encephalitis</b> (WEE, EEE), "
      "<b>St. Louis encephalitis</b>, <b>West Nile</b>.", MH) + """
  <h4 class="subsub">General characteristics of arbovirus infections (slide 47)</h4>
  <table>
    <tr><th>Form</th><th>What happens</th></tr>
    <tr><td><strong>Acute arbovirus infection</strong></td><td>Undifferentiated <strong>mild fever with rash</strong>;
    <strong>no long-term effects</strong>; fever, headache, myalgia, joint stiffness, rash (so it may be frequently
    ignored)</td></tr>
    <tr><td><strong>Viral encephalitis</strong></td><td>Brain, meninges and spinal cord involved: convulsions, tremor,
    paralysis, loss of coordination, memory deficits, changes in speech and personality, coma; <strong>survivors may
    experience permanent brain damage</strong></td></tr>
  </table>
  <h4 class="subsub">The North American arboviral diseases (slide 48)</h4>
  <table>
    <tr><th>Disease</th><th>Where and what the slide says</th></tr>
    <tr><td><strong>Colorado tick fever</strong></td><td>The <strong>most common tick-borne viral fever in the United
    States</strong>, especially the Rocky Mountain states</td></tr>
    <tr><td><strong>Western equine encephalitis</strong></td><td>Western United States and Canada; <strong>extremely
    dangerous to infants and small children</strong></td></tr>
    <tr><td><strong>Eastern equine encephalitis</strong></td><td>Eastern United States and Canada</td></tr>
    <tr><td><strong>California encephalitis</strong></td><td>2 strains: the <strong>California strain</strong> (western
    states; little human impact) and the <strong>LaCrosse strain</strong> (eastern United States and Canada; a
    <strong>prevalent cause of viral encephalitis</strong>)</td></tr>
    <tr><td><strong>St. Louis encephalitis</strong></td><td>The <strong>most common of all in America</strong>; epidemics
    in midwestern and southern states; <strong>inapparent infections are very common</strong></td></tr>
    <tr><td><strong>West Nile encephalitis</strong> and <strong>Zika</strong></td><td>West Nile in the local news, Zika in
    the international news; <strong>any United States cases of Zika were travel-related</strong></td></tr>
  </table>
"""

HEMORRHAGIC = """
  <h3 class="sub" id="rna-hemorrhagic">19.16 &middot; Objective 3 &mdash; Hemorrhagic fevers: yellow fever and dengue (slide 49)</h3>
  <table>
    <tr><th></th><th>Yellow fever</th><th>Dengue fever</th></tr>
    <tr><td><strong>Where</strong></td><td><strong>Eliminated in the United States</strong> but still a risk for
    <strong>travelers</strong> to countries where it is endemic</td><td>Not common in the continental United States;
    carried by tourists to Hawaii in 2005 and possibly to Miami from time to time</td></tr>
    <tr><td><strong>Vector</strong></td><td>Two patterns of transmission: the <strong>urban cycle</strong>, humans and
    mosquitoes (<em>Aedes aegypti</em>); the <strong>sylvan cycle</strong>, forest monkeys and mosquitoes, mainly in South
    America</td><td>A <strong>flavivirus</strong> carried by the <strong><em>Aedes</em> mosquito</strong></td></tr>
    <tr><td><strong>Disease</strong></td><td>Acute fever, headache, muscle pain; may progress to <strong>oral hemorrhage,
    nosebleed, vomiting, jaundice, and liver and kidney damage</strong>; a significant mortality rate</td>
    <td><strong>Usually mild</strong>; <strong>dengue hemorrhagic shock syndrome</strong>, &ldquo;<strong>break-bone
    fever</strong>&rdquo;: extreme muscle and joint pain; can be fatal in some cases</td></tr>
  </table>
"""

HIV = """
  <h3 class="sub" id="rna-hiv">19.17 &middot; Objective 3 &mdash; Retroviruses: human immunodeficiency virus (HIV) and its spread (slides 50&ndash;57)</h3>
  <p>Slide 50&rsquo;s arrow points at the retroviruses (acquired immunodeficiency syndrome) in Table 25.1: the
  single-stranded genome that <strong>encodes reverse transcriptase</strong>.</p>
  <h4 class="subsub">Human immunodeficiency virus infection and acquired immunodeficiency syndrome (slide 51)</h4>
  <ul>
    <li><strong>Human immunodeficiency virus (HIV-1 and HIV-2)</strong>; <strong>acquired immunodeficiency syndrome
    (AIDS)</strong>.</li>
    <li>First emerged in the early 1980s as &ldquo;GRID&rdquo; among homosexual males, mainly in Los Angeles and San
    Francisco; HIV-1 may have originated from a <strong>chimpanzee virus</strong> (chimpanzees as food, bush meat);
    1959 is the first documented case of AIDS.</li>
  </ul>
  <h4 class="subsub">HIV-1 and HIV-2 (slide 52)</h4>
  <ul>
    <li>A <strong>retrovirus with single-stranded RNA</strong>, genus <strong><em>Lentivirus</em></strong>.</li>
    <li>Encodes the <strong>reverse transcriptase enzyme</strong> (underlined), which makes a <strong>double-stranded DNA
    from the single-stranded RNA genome</strong>; another critical enzyme for the virus is RNA-dependent RNA polymerase.
    <strong>&ldquo;These two enzymes are critical for the &lsquo;success&rsquo; of HIV&rdquo;</strong> (bold and underlined
    on the slide; see 19.29 on the second enzyme).</li>
    <li><strong>The viral genes are then permanently integrated into host DNA.</strong></li>
    <li>Human immunodeficiency virus is the cause of acquired immunodeficiency syndrome: HIV-1 and HIV-2. (The slide asks
    you to refrain from saying &ldquo;HIV virus&rdquo;: the V is already the virus.)</li>
    <li><strong>T-cell lymphotropic viruses I and II</strong>: closely associated with <strong>leukemia and
    lymphoma</strong>.</li>
    <li>The virus can only infect host cells that have the <strong>required CD4 marker</strong> (underlined)
    <strong>plus a co-receptor</strong> (for example T-helper cells).</li>
  </ul>
  """ + fig(53, 1, "l19-s053-hiv-structure.jpg",
      "Two drawings: (a) a round HIV particle with GP-120 knobs on GP-41 stalks in the envelope, and inside a capsid holding two RNA strands with protease, integrase and reverse transcriptase molecules; (b) a close-up of the envelope's antireceptor spikes, GP-120 binding a CD4 receptor and GP-41 near a co-receptor on a white blood cell.",
      "<b>The general structure of HIV (figure 25.13).</b> Look for (a) the <b>GP-120</b> and <b>GP-41</b> envelope "
      "spikes, the <b>RNA strands</b> in the <b>capsid</b>, and its three enzymes: <b>protease</b>, "
      "<b>integrase</b>, <b>reverse transcriptase</b>; (b) GP-120 docking on the <b>CD4 receptor</b> beside the "
      "<b>co-receptor</b> on a white blood cell. The slide: envelope glycoproteins gp41 and gp120 are showing some "
      "promise as a <b>drug target</b> and an <b>HIV vaccine target</b>, respectively.", MH) + """
  <h4 class="subsub">Epidemiology (slides 54, 56)</h4>
  <ul>
    <li>Transmission occurs by <strong>direct and specific routes</strong>: mainly through <strong>sexual
    intercourse</strong> and <strong>transfer of blood or blood products</strong>; babies <em>may</em> be infected
    <strong>in utero or during birth, and from breast feeding</strong>. With prenatal treatment for the mother, the rate
    of babies born with the virus may be 1% or less in some countries (slide 54).</li>
    <li>The virus <strong>does not survive long outside the body</strong>; <strong>urine, sweat, tears and saliva are not
    considered likely sources of infection</strong>.</li>
    <li>First designated a nationally notifiable infection in 1984 (slide 56).</li>
    <li>Men account for 70% of new infections (for example men who have sex with men), although young African women in
    the sex trade are disproportionately infected (especially in southern Africa).</li>
    <li><strong>Anal sex provides a portal of entry</strong>; the <strong>receptive partner is more likely to be
    infected</strong> due to trauma of the rectal mucosa.</li>
    <li><strong>Intravenous drug abusers</strong> can be carriers; a significant factor in its spread to the heterosexual
    population.</li>
    <li>In 2024, an estimated 40&ndash;41 million infected worldwide, about 1 million in the United States, about 2
    million of them children; the highest prevalence is in <strong>sub-Saharan Africa</strong>.</li>
  </ul>
  """ + fig(55, 1, "l19-s055-infection-by-hiv.jpg",
      "A drawing of the routes of HIV into the body: blood exposure through needles, direct blood exposure through lacerations during sex or intimate contact, and semen or vaginal fluid exposure, plus infected macrophages and epithelial cells; virus and infected white blood cells collect around a dendritic cell under the skin, then spread to a lymph node, bone marrow and the circulation.",
      "<b>Infection by HIV.</b> Look for the <b>portals of entry</b> across the top (needles, blood through "
      "<b>lacerations</b>, semen and vaginal fluid), the <b>dendritic cells underlying the skin</b> that shelter and "
      "amplify the virus, and its spread to <b>lymphatic organs, bone marrow and circulation</b>.", MH) + """
  """ + fig(57, 1, "l19-s057-hiv-prevalence-map.jpg",
      "A world map shaded by adult HIV prevalence in percent, from under 0.1 to over 20; the darkest reds cover southern and eastern Africa.",
      "<b>Adult HIV prevalence worldwide.</b> Look for the darkest shading (above 15&ndash;20% of adults) in "
      "<b>southern and eastern Africa</b>: slide 56&rsquo;s &ldquo;highest prevalence in sub-Saharan Africa&rdquo;.") + """
"""

AIDS = """
  <h3 class="sub" id="rna-aids">19.18 &middot; Objective 3 &mdash; Human immunodeficiency virus disease, diagnosis, acquired immunodeficiency syndrome (AIDS) and prevention (slides 58&ndash;64)</h3>
  <h4 class="subsub">Pathogenesis and virulence factors (slide 58)</h4>
  <ol>
    <li>The virus <strong>enters through a mucous membrane or skin</strong> and travels to <strong>dendritic phagocytes
    beneath the epithelium</strong>, multiplies, and is shed.</li>
    <li>It is <strong>taken up and amplified by macrophages</strong> in the skin, lymph organs, bone marrow and blood.</li>
    <li>It <strong>attaches to CD4 and a co-receptor</strong>, then <strong>fuses with the cell membrane</strong>.</li>
    <li><strong>Reverse transcriptase makes a DNA copy of the viral RNA</strong>; this viral DNA is then
    <strong>integrated into the host chromosome</strong>.</li>
    <li>It can produce a <strong>lytic infection or remain latent</strong> (for years or decades?).</li>
  </ol>
  <table>
    <tr><th>Primary effects of infection (slide 59)</th><th>Secondary effects</th></tr>
    <tr><td><strong>Extreme leukopenia</strong>, lymphocytes in particular<br>Formation of <strong>giant T cells and
    other syncytia</strong> (multinucleate enlarged host cells), letting the virus <strong>spread directly from cell to
    cell</strong><br>Infected macrophages release the virus in the <strong>central nervous system</strong>, with toxic
    effect and inflammation</td>
    <td><strong>Destruction of CD4 lymphocytes (T-helper cells)</strong> allows <strong>opportunistic infections and
    malignancies</strong>. <strong>Tuberculosis</strong> is one of the most frequent causes of death among people living
    with the virus.</td></tr>
  </table>
  <h4 class="subsub">Signs and symptoms (slide 60)</h4>
  <ul>
    <li>Symptoms are directly related to the <strong>viral blood level and the level of T-helper cells</strong>.</li>
    <li>The initial infection often involves <strong>mononucleosis-like symptoms</strong> that soon disappear.</li>
    <li>The <strong>asymptomatic phase can last 2&ndash;15 years</strong> (average 10).</li>
    <li>The virus destroys the immune system. When <strong>CD4 cell levels fall below 200</strong> (the slide writes
    &ldquo;200/mL&rdquo;), AIDS symptoms appear: fever, swollen lymph nodes, diarrhea, weight loss, neurological
    symptoms, opportunistic infections and cancers.</li>
  </ul>
  <h4 class="subsub">Diagnosis of the infection (slide 61)</h4>
  <p>Testing is based on <strong>detection of antibodies specific to the virus</strong> in serum or other fluids, done at
  <strong>2 levels</strong>:</p>
  <table>
    <tr><th>Level</th><th>Tests</th><th>Why</th></tr>
    <tr><td><strong>1. Initial screening</strong> (for example a suspected exposure)</td><td><strong>ELISA</strong>
    (enzyme-linked immunosorbent assay), <strong>latex agglutination</strong> and <strong>rapid antibody tests</strong></td>
    <td><strong>Rapid results but may give false positives</strong></td></tr>
    <tr><td><strong>2. Follow up</strong></td><td><strong>Western blot analysis</strong> (to detect proteins and
    antibodies)</td><td><strong>To rule out any false positives</strong> (bold and underlined on the slide)</td></tr>
  </table>
  <p><strong>False negatives can also occur</strong>: persons who may have been exposed should be <strong>tested a second
  time 3&ndash;6 months later</strong>.</p>
  <h4 class="subsub">Clinical diagnosis of AIDS (slide 62)</h4>
  <div class="callout"><p>A patient meets the criteria when they are:</p>
  <ol>
    <li><strong>Positive for the virus</strong>, and</li>
    <li>fulfill <strong>one</strong> of the additional guidelines:
      <ul>
        <li>a <strong>CD4 count of fewer than 200 cells/ml of blood</strong>;</li>
        <li>their <strong>CD4 cells account for fewer than 14% of all lymphocytes</strong>;</li>
        <li>they experience <strong>one or more of a Centers for Disease Control and Prevention-provided list of
        AIDS-defining illnesses</strong> (Table 25.A, below).</li>
      </ul></li>
  </ol></div>
  """ + fig(63, 1, "l19-s063-aids-defining-illnesses.jpg",
      "A textbook table titled AIDS-Defining Illnesses with six columns by body system: skin and mucous membranes, nervous system, cardiovascular and lymphatic or multiple organ systems, respiratory tract, gastrointestinal tract, and genitourinary or reproductive tract.",
      "<b>Table 25.A, AIDS-defining illnesses.</b> Look for the opportunistic infections and cancers by body "
      "system: cytomegalovirus retinitis, Kaposi sarcoma, <i>Pneumocystis</i> pneumonia, tuberculosis, chronic "
      "herpes simplex ulcers, invasive cervical carcinoma. Transcribed below.", MH) + """
  <div class="table-scroll" style="overflow-x:auto;-webkit-overflow-scrolling:touch"><table style="min-width:760px">
    <tr><th>Skin and/or mucous membranes (includes eyes)</th><th>Nervous system</th><th>Cardiovascular and lymphatic
    system or multiple organ systems</th><th>Respiratory tract</th><th>Gastrointestinal tract</th><th>Genitourinary
    and/or reproductive tract</th></tr>
    <tr><td>Cytomegalovirus retinitis (with loss of vision)<br>Herpes simplex chronic ulcers (&gt;1 month duration)<br>
    Kaposi sarcoma</td>
    <td>Cryptococcosis, extrapulmonary<br>HIV encephalopathy<br>Lymphoma, primarily in brain<br>Progressive multifocal
    leukoencephalopathy<br>Toxoplasmosis of the brain</td>
    <td>Coccidioidomycosis, disseminated or extrapulmonary<br>Cytomegalovirus (other than liver, spleen, nodes)<br>
    Histoplasmosis, disseminated or extrapulmonary<br>Burkitt lymphoma<br>Immunoblastic lymphoma<br><em>Mycobacterium
    kansasii</em>, disseminated or extrapulmonary<br><em>Mycobacterium tuberculosis</em>, disseminated or
    extrapulmonary<br><em>Salmonella</em> septicemia, recurrent<br>Wasting syndrome</td>
    <td>Candidiasis of trachea, bronchi, or lungs<br>Herpes simplex bronchitis or pneumonitis<br><em>Mycobacterium
    avium</em> complex<br>Tuberculosis (<em>Mycobacterium tuberculosis</em>)<br><em>Pneumocystis (carinii) jiroveci</em>
    pneumonia<br>Pneumonia, recurrent in 12-month period</td>
    <td>Candidiasis of esophagus, gastrointestinal tract<br>Herpes simplex chronic ulcers (&gt;1 month duration) or
    esophagitis<br>Isosporiasis (diarrhea caused by <em>Isospora</em>), chronic intestinal (&gt;1 month duration)<br>
    Cryptosporidiosis, chronic intestinal (&gt;1 month duration)</td>
    <td>Invasive cervical carcinoma<br>Herpes simplex chronic ulcers (&gt;1 month duration)</td></tr>
  </table></div>
  <h4 class="subsub">Preventing and treating the infection (slide 64)</h4>
  <table>
    <tr><th>Prevention: <strong>no vaccine is presently available</strong>, but exposure can be mitigated</th>
    <th>Treatment: <strong>no cure yet</strong>; therapies slow the disease or diminish the symptoms</th></tr>
    <tr><td>Mutually monogamous sexual relationships<br>Condoms or other latex barriers such as dental dams<br>
    <strong>Universal precautions for health care workers</strong><br><strong>Pre-exposure prophylaxis</strong>
    medications</td>
    <td>Inhibit viral enzymes: <strong>reverse transcriptase, protease, integrase</strong><br>Inhibit fusion of
    virus-infected cells<br>Inhibit viral integration<br><strong>Highly active antiretroviral therapy</strong> (HAART)<br>
    CRISPR gene editing of host DNA?</td></tr>
  </table>
"""

POLIO = """
  <h3 class="sub" id="rna-polio">19.19 &middot; Objective 3 &mdash; Picornaviruses: poliovirus (slides 65&ndash;70)</h3>
  <p>Slide 65&rsquo;s arrow points at the picornaviruses (polio, hepatitis A) in Table 25.1: <strong>nonenveloped,
  single-stranded</strong>.</p>
  <table>
    <tr><th>Picornaviruses (slide 66): &ldquo;pico&rdquo; = small, a small RNA genome</th><th>What they cause</th></tr>
    <tr><td><strong><em>Enterovirus</em></strong></td><td><strong>Poliovirus, hepatitis A virus,
    coxsackieviruses</strong></td></tr>
    <tr><td><strong><em>Rhinovirus</em></strong></td><td>One of the causative agents of the <strong>common cold</strong></td></tr>
    <tr><td><strong><em>Cardiovirus</em></strong></td><td>Infects <strong>heart and brain</strong></td></tr>
    <tr><td><strong><em>Aphthovirus</em></strong></td><td><strong>&ldquo;Foot-and-mouth disease&rdquo;</strong> (in
    cloven-foot animals)</td></tr>
  </table>
  <h4 class="subsub">Poliovirus and poliomyelitis (slide 67)</h4>
  <ul>
    <li><strong>Poliomyelitis</strong>: an <strong>acute enteroviral infection of the spinal cord</strong> that can cause
    <strong>neuromuscular paralysis</strong>.</li>
    <li><strong>Poliovirus</strong>: a <strong>naked capsid</strong>; <strong>resistant to acid, bile and
    detergents</strong>; it <strong>can survive stomach acids when ingested</strong>. Counterintuitive, but these
    nonenveloped viruses are very hardy survivors.</li>
    <li>Worldwide vaccination programs have reduced polio cases, but <strong>eradication remains elusive</strong>: at least
    30 countries, including the United States, have <strong>circulating vaccine-derived poliovirus</strong>. Oral polio
    vaccine has not been used in the United States since 2000, so the single case in New York state (Rockland County,
    2022) is likely travel-related.</li>
    <li>The last endemic pockets of <strong>wild-type polio</strong> are <strong>Pakistan and Afghanistan</strong>, where
    there are concerns about the safety of the oral (Sabin) vaccine as well as socio-political unrest.</li>
  </ul>
  """ + fig(68, 1, "l19-s068-picornavirus-structure.jpg",
      "Two panels: (a) a drawing of a many-sided capsid with a looped RNA core inside; (b) an electron micrograph of many small round virus particles packed in rows.",
      "<b>Typical structure of a picornavirus.</b> Look for (a) the <b>naked capsid</b>, no envelope, around the "
      "<b>RNA core</b>, and (b) how <b>small</b> the particles are, packed like a crystal (&ldquo;pico&rdquo; = small).",
      MH + " &copy; Science VU-CDC/Visuals Unlimited.") + """
  """ + fig(68, 2, "l19-s068-fecal-oral-transmission.jpg",
      "A drawing of a person drinking from a glass, with arrows tracing virus from the mouth and throat down to the stomach and intestine, out in the feces, and from the intestine up the spinal cord to the brain; parts labeled a to d.",
      "<b>Fecal-oral transmission.</b> The letters are not explained on the slide; follow the arrows: swallowed "
      "in water (a), the throat (b), down to the stomach and intestine and out in the <b>feces</b> (d), and up the "
      "<b>spinal cord</b> (c) to the brain, where the virus goes if the viremia persists (slide 69).", MH) + """
  <h4 class="subsub">How polio spreads and progresses (slide 69)</h4>
  <ul>
    <li><strong>Polio is transmitted by the fecal-oral route</strong> (bold on the slide).</li>
    <li>Polioviruses <strong>adhere to receptors of mucosal cells in the oropharynx and intestine</strong>, multiply,
    and are <strong>shed in throat and feces</strong>; some leak into the blood.</li>
    <li>Most infections are short-term, mild <strong>viremia</strong> (the detectable presence of viruses in the
    bloodstream).</li>
    <li>Some patients develop mild nonspecific symptoms: fever, headache, nausea, sore throat, myalgia.</li>
    <li><strong>If viremia persists, the virus usually spreads to the spinal cord and brain.</strong></li>
  </ul>
  <h4 class="subsub">Treatment and prevention (slide 70)</h4>
  <ul>
    <li>Treatment is <strong>largely supportive</strong> for pain management; respiratory failure may require artificial
    ventilation; physical therapy may be part of rehabilitation.</li>
    <li>Prevention through vaccination programs using:</li>
  </ul>
  <table>
    <tr><th>Vaccine</th><th>Type</th><th>In the United States</th></tr>
    <tr><td><strong>Inactivated polio vaccine (IPV), the Salk vaccine</strong></td><td><strong>Inactivated</strong></td>
    <td>The one used</td></tr>
    <tr><td><strong>Oral polio vaccine (OPV), the Sabin vaccine</strong></td><td><strong>Attenuated virus</strong></td>
    <td><strong>No longer recommended</strong> (not used since 2000, slide 67); the source of circulating
    vaccine-derived poliovirus</td></tr>
  </table>
  <p>Worldwide eradication was anticipated in 2017; it did not happen.</p>
"""

ENTERO = """
  <h3 class="sub" id="rna-enterovirus">19.20 &middot; Objective 3 &mdash; Nonpolio enteroviruses (slide 71)</h3>
  <ul>
    <li>The most common are the <strong>coxsackieviruses A and B</strong>, the <strong>echoviruses</strong> and the
    nonpolio enteroviruses.</li>
    <li><strong>Similar to poliovirus</strong> in epidemiological and infectious characteristics <strong>but less
    virulent</strong>.</li>
    <li>Responsible for <strong>respiratory infections, conjunctivitis and hand-foot-mouth disease</strong>.</li>
    <li>Rare cases of coxsackievirus and echovirus <strong>paralysis, aseptic meningitis and encephalitis</strong>.</li>
  </ul>
"""

HAV = """
  <h3 class="sub" id="rna-hav">19.21 &middot; Objective 3 &mdash; Hepatitis A virus (slides 72&ndash;73)</h3>
  <ul>
    <li>A <strong>cubical picornavirus</strong>, relatively <strong>resistant to heat and acid</strong>, and
    interestingly, <strong>not related to hepatitis B or hepatitis C</strong> (bold and underlined on the slide).</li>
    <li><strong>Not carried chronically</strong>; the principal reservoirs are <strong>asymptomatic, short-term
    carriers</strong> or patients with clinical disease.</li>
    <li><strong>Fecal-oral transmission</strong> (bold and underlined); it <strong>multiplies in the small
    intestine</strong>, enters the blood and is carried to the liver.</li>
    <li><strong>Most infections are subclinical</strong> or vague, flu-like symptoms; <strong>jaundice is seldom
    present</strong>.</li>
    <li><strong>No specific treatment</strong> once the symptoms begin (slide 73).</li>
    <li><strong>Inactivated or attenuated viral vaccine available.</strong></li>
    <li><strong>Pooled immune serum (gamma globulin)</strong> is recommended for those <strong>entering hepatitis A
    endemic areas</strong>.</li>
  </ul>
  <div class="pearl"><p><strong>Hepatitis A against hepatitis C.</strong> Hepatitis A: a picornavirus, fecal-oral,
  <strong>not carried chronically</strong>, jaundice seldom, a vaccine and pooled immune globulin. Hepatitis C (19.14): a
  flavivirus, <strong>blood</strong> (transfusion, needle sharing), <strong>75&ndash;85% infected
  indefinitely</strong>, chronic liver disease and cancer, no vaccine on the slides. Slide 72: the two (and hepatitis B)
  are not related.</p></div>
"""

RHINO = """
  <h3 class="sub" id="rna-rhino">19.22 &middot; Objective 3 &mdash; Human rhinovirus (slides 74&ndash;76)</h3>
  <ul>
    <li><strong>More than 110 serotypes</strong> are associated with the <strong>&ldquo;common cold&rdquo;</strong>.</li>
    <li><strong>Sensitive to acidic environments</strong>; <strong>optimum temperature 33&nbsp;&deg;C</strong> (in the
    nasal cavities).</li>
    <li>A <strong>unique molecular surface</strong> makes development of a <strong>vaccine anytime soon highly
    unlikely</strong>.</li>
    <li>Many strains circulate at any given time; acquired from <strong>contaminated hands and fomites</strong> (and to a
    lesser extent from droplets).</li>
    <li>Headache, chills, fatigue, sore throat, cough, nasal drainage (slide 76).</li>
    <li><strong>Treat the symptoms</strong>; be diligent with <strong>handwashing</strong> and take care when handling
    nasal secretions or fomites such as used tissues.</li>
  </ul>
  <div class="pearl"><p><strong>Acid splits the picornaviruses.</strong> Poliovirus (resistant to acid, bile and
  detergents) and hepatitis A (resistant to heat and acid) survive the stomach and spread fecal-oral; rhinovirus is
  <strong>sensitive to acid</strong>, likes the cool nose (33&nbsp;&deg;C) and spreads by hands and fomites.</p></div>
"""

NORWALK = """
  <h3 class="sub" id="rna-norwalk">19.23 &middot; Objective 3 &mdash; Caliciviruses: the Norwalk agent (slide 77)</h3>
  <p>(The slides spell the family &ldquo;calciviruses&rdquo;; Table 25.1 lists them beside the picornaviruses as
  nonenveloped, single-stranded, with Norwalk enteritis.)</p>
  <ul>
    <li>The <strong>&ldquo;Norwalk agent&rdquo;</strong> is best known; believed to cause <strong>one-third of all viral
    gastroenteritis</strong> cases.</li>
    <li>Transmitted by the <strong>fecal-oral route</strong> in <strong>schools, camps, cruise ships, nursing
    homes</strong>.</li>
    <li><strong>Infection can occur in all ages at any time of year</strong> (bold and underlined on the slide).</li>
    <li><strong>Acute onset</strong> of nausea, vomiting, cramps, diarrhea, chills.</li>
    <li>Rapid and complete recovery is possible, but <strong>little immunity occurs</strong> (so you can get it
    again).</li>
  </ul>
"""

ROTA = """
  <h3 class="sub" id="rna-rota">19.24 &middot; Objective 3 &mdash; Reoviruses: rotavirus (slides 78&ndash;79)</h3>
  <p>Slide 78&rsquo;s arrow points at the reoviruses (rotavirus diarrhea) in Table 25.1: the only
  <strong>double-stranded</strong> branch.</p>
  <ul>
    <li>An <strong>unusual double-stranded RNA genome</strong>.</li>
    <li>The two best known:
      <ul>
        <li><strong>Rotavirus</strong>: <strong>oral-fecal transmission</strong>; the <strong>primary viral cause of
        mortality and morbidity from diarrhea in infants and children</strong>. Treatment with <strong>rehydration and
        electrolyte replacement</strong>.</li>
        <li><strong>Reovirus</strong>: a cold-like upper respiratory infection, enteritis.</li>
      </ul></li>
  </ul>
"""

PRIONS = """
  <h3 class="sub" id="rna-prions">19.25 &middot; Objective 3 &mdash; Prions and spongiform encephalopathies (slides 80&ndash;84)</h3>
  <ul>
    <li><strong>Prions</strong>: <strong>proteinaceous infectious particles</strong>, <strong>smaller than
    viruses</strong>; highly <strong>resistant to chemicals, radiation and heat</strong>. <strong>No nucleic acids are
    present</strong> in prions: they are <strong>protein only</strong> (underlined on the slide).</li>
    <li>They cause <strong>transmissible spongiform encephalopathies</strong> in humans and other mammals.</li>
    <li><strong>Neurodegenerative diseases with extremely long incubation periods</strong> (once called &ldquo;slow virus
    diseases&rdquo;). <strong>Protein misfolding</strong> plays an important role.</li>
    <li>Stanley Prusiner received the Nobel Prize (Physiology or Medicine) in 1997, after more than a decade of
    disbelief that these infectious particles were protein only.</li>
  </ul>
  """ + fig(81, 1, "l19-s081-prion-properties-table.jpg",
      "A textbook table titled Properties of the Agents of Spongiform Encephalopathies listing eight properties, from very resistant to chemicals, radiation and heat to transmitted only by close, direct contact with infected tissues and secretions.",
      "<b>Table 25.5, properties of the agents of spongiform encephalopathies.</b> Look for what a prion does "
      "<b>not</b> do: no virus morphology, not integrated, <b>no inflammation</b>, <b>no antibody</b>. Transcribed "
      "below.", MH) + """
  <table>
    <tr><th>Properties of the agents of spongiform encephalopathies (Table 25.5, slide 81)</th></tr>
    <tr><td>Very resistant to chemicals, radiation, and heat (can withstand autoclaving)</td></tr>
    <tr><td>Do not present virus morphology in electron microscopy of infected brain tissue</td></tr>
    <tr><td>Not integrated into nucleic acid of infected host cells</td></tr>
    <tr><td>Proteinaceous</td></tr>
    <tr><td>Do not elicit inflammatory reaction or cytopathic effects in host</td></tr>
    <tr><td>Do not elicit antibody formation in host</td></tr>
    <tr><td>Responsible for vacuoles and abnormal fibers forming in brain of host</td></tr>
    <tr><td>Transmitted only by close, direct contact with infected tissues and secretions</td></tr>
  </table>
  <h4 class="subsub">Human transmissible spongiform encephalopathies (slides 82&ndash;83)</h4>
  <table>
    <tr><th>Disease</th><th>What the slides say</th></tr>
    <tr><td><strong>Kuru</strong> (&ldquo;laughing disease&rdquo;)</td><td>Known among the Fore tribe in New Guinea;
    directly associated with <strong>human cannibalism and funeral practices</strong></td></tr>
    <tr><td><strong>Creutzfeldt-Jakob disease</strong></td><td>An <strong>alteration in the structure of the normal PrP
    protein</strong> in the brain (abnormal PrP); called the human version of &ldquo;mad cow disease&rdquo;</td></tr>
    <tr><td><strong>Variant Creutzfeldt-Jakob disease</strong></td><td>Became apparent in the late 1990s <strong>after
    eating meat from cattle with bovine spongiform encephalopathy</strong>; median age at death 28 years; best known in
    the United Kingdom, France</td></tr>
  </table>
  <ul>
    <li><strong>The presence of ANY abnormal PrP converts normal PrP into the abnormal form</strong> (protein
    misfolding), so it is a <strong>long-term, self-perpetuating disease</strong> once it starts (underlined on the
    slide).</li>
    <li>Accumulation of abnormal PrP results in <strong>nerve cell death, spongiform damage and severe loss of brain
    function</strong>.</li>
    <li><strong>Transmission</strong>: direct or indirect contact with <strong>infected brain tissue, some organ meats or
    cerebrospinal fluid</strong>; also implicated from <strong>corneal grafts or contaminated human growth
    hormone</strong> (slide 82).</li>
    <li><strong>Diagnosis</strong>: difficult, with a possible decades-long incubation; it requires <strong>examination of
    biopsied brain or nervous tissue</strong>, although <strong>electroencephalography and magnetic resonance
    imaging</strong> can provide good diagnostic information (slide 83).</li>
    <li><strong>Prevention relies on avoidance of potentially contaminated tissue: cuisines that use organ meat, gland
    tissue and bone marrow are known risks</strong> (bold and underlined on the slide).</li>
    <li>Treatment focuses on easing symptoms and supportive care of the terminal patient.</li>
  </ul>
  """ + fig(84, 1, "l19-s084-spongiform-encephalopathy.jpg",
      "Two stained brain tissue micrographs: (a) normal tissue with neurons and glial cells labeled; (b) tissue riddled with round clear holes labeled spongiform lesions, among neurons and glial cells.",
      "<b>Effects of spongiform encephalopathy.</b> Compare (a) normal brain tissue, <b>neurons</b> and <b>glial "
      "cells</b>, with (b) the same tissue full of round empty <b>spongiform lesions</b> (the vacuoles of Table "
      "25.5), with no inflammatory cells.",
      MH + " &copy; M. Abbey/Photo Researchers, Inc.; Pr. J.J. Hauw/ISM/Phototake.") + """
"""

BODY = (INFLUENZA + BUNYA + ARENA + PARAMYXO + MUMPS + MEASLES + RSV + RABIES + CORONA + RUBELLA + HCV + ARBO
        + HEMORRHAGIC + HIV + AIDS + POLIO + ENTERO + HAV + RHINO + NORWALK + ROTA + PRIONS)

TEST = []
NOTES = []
