# -*- coding: utf-8 -*-
# Microbiology Exam 3, Lecture 19 — RNA Viruses of Medical Importance (Dr. Fair, 20 November 2026), pool A: the
# front of the deck, slides 1-17: RNA virus basics (4) and the RNA virus family tree (Table 25.1, slide 5),
# influenza types A, B and C (6, 11), the slide-6 infection steps (attach and multiply in respiratory cells; genome
# segments enter the nucleus, transcribed then translated; assembled and budded with a host-derived envelope), the
# hemagglutinin and neuraminidase spikes (7), Table 25.2 subtypes (8), antigenic drift against shift (9-11, with the
# slide-10 drawing), influenza A disease (12), diagnosis, treatment and the annual vaccine (13), bunyaviruses,
# biosafety level 4 and Sin Nombre hantavirus (14-15), arenaviruses, Lassa fever, lymphocytic choriomeningitis and
# Nipah (16-17).
#
# FROM THE VISIBLE SLIDES ONLY (text and pictures; speaker notes not used). Picture-only content used: slide 5
# (Table 25.1: enveloped against nonenveloped; single-stranded segmented = orthomyxoviruses/influenza,
# bunyaviruses/hantavirus, arenaviruses; nonsegmented = paramyxoviruses, rhabdoviruses, filoviruses (Ebola fever),
# togaviruses (rubella), flaviviruses, coronaviruses; single-stranded genome encoding reverse transcriptase =
# retroviruses; nonenveloped single-stranded = picornaviruses (polio, hepatitis A) and caliciviruses; nonenveloped
# double-stranded = reoviruses (rotavirus diarrhea)), slide 8 (Table 25.2: type A subtypes H1N1 (Spanish flu
# pandemic), H2N2 (Asian flu pandemic), H3N2 (Hong Kong flu pandemic); types B and C "None"), slide 10 (duck and
# human influenza viruses into a pig -> "Human influenza virus with duck HA spike" -> "Immune system has no recall
# for duck antigens"), slide 15 (hantavirus pulmonary syndrome map, United States), slide 17 (four electron
# micrographs captioned "Tiny grains of sand?"). Picture items: l19-fig-01 x2 (slide 10), l19-fig-02 x1 (slide 17).
#
# Four options throughout. KEYS ARE WRITTEN SHORT ON PURPOSE — detail lives in the explanation. Every key
# authored at position 0 with the only "Correct." opener; `mis` names each distractor's misconception.
#
# HELD, and why:
#   - slide 2 (bird chart) and the URLs on 13 and 14: excluded by the brief.
#   - Table 25.2 strain names and years, the 33% Sin Nombre mortality, the 1993 outbreak names, the case counts on
#     the slide-15 map, "top 10 causes of death": dates, counts, percentages; not keyed (some appear in
#     explanations).
#   - H count "15" and N count "9" (slide 7): one numeric item was drafted and dropped for count trivia; the
#     functions of the two spikes are asked instead.
#   - Canine influenza (slide 12, "non-zoonotic type A influenza in dogs"): used only as a distractor fact.
#   - Type B "especially pediatric cases" (slide 6): a hedged aside, not keyed.
#   - Why the vaccine is annual: slide 13 says an annual vaccine is recommended and slide 9 says H and N change,
#     decreasing the host immune response, but no slide links the two; no item keys that causal link.
# CONFLICTS:
#   - Table 25.1 (slide 5) prints "California encephalitis" under Arenaviruses (the red arrows point at the three
#     segmented families), while slide 14 lists California encephalitis as a bunyavirus. Not asked either way;
#     California encephalitis is not used as a key or distractor.
#   - Nipah (slide 16) sits on the arenavirus slide as "Another virus is called Nipah*" without being called an
#     arenavirus. Its family is never asked; only its bat-urine source is keyed.
# SPELLING: Table 25.1 "Calciviruses" -> caliciviruses (not used in any option); "Norwalk enteritis" not used.
#   US spelling throughout.
from micro_l19_common import *

POOL_A = [

# ---------------------------------------------------------------- RNA virus groups (4)
Q("RNA virus groups", IO3,
  "A newly found virus is analyzed for its genetic material. Which nucleic acid content is true of every virus?",
  ("One type, never both",
   "Correct. Viruses are acellular microorganisms, neither prokaryotic nor eukaryotic, and by definition a virus "
   "has DNA (deoxyribonucleic acid) or RNA (ribonucleic acid), but never both. So the virus will carry one kind "
   "of nucleic acid, which is why viruses are first split into DNA and RNA groups."),
  [("Both types together",
    "Carrying both nucleic acids is what cells do, and viruses are acellular. By definition a virus has DNA "
    "(deoxyribonucleic acid) or RNA (ribonucleic acid), never both, so finding one rules out the other.",
    "virus treated like a cell"),
   ("No nucleic acid",
    "Every virus has a genome: by definition it carries DNA (deoxyribonucleic acid) or RNA (ribonucleic acid). "
    "What it lacks is a cell of its own, which is why it is an obligate intracellular parasite.",
    "acellular confused with genome-free"),
   ("Always ribonucleic acid",
    "Ribonucleic acid (RNA) viruses are only one group: by definition a virus has DNA (deoxyribonucleic acid) or "
    "RNA, never both. The DNA viruses form the other group, so RNA is not universal.",
    "the lecture's group taken for all viruses")],
  c(4)),

Q("RNA virus groups", IO3,
  "A virus with a double-stranded ribonucleic acid (RNA) genome and no envelope causes diarrhea. Which family is it?",
  ("Reoviruses",
   "Correct. Most RNA (ribonucleic acid) viruses are single-stranded and only a few are double-stranded. On the "
   "RNA virus family tree the one nonenveloped, double-stranded family is the reoviruses, with rotavirus diarrhea "
   "as the example disease."),
  [("Picornaviruses",
    "Picornaviruses are also nonenveloped, which makes them tempting, but their genome is single-stranded. They "
    "are the polio and hepatitis A family; the double-stranded nonenveloped family is the reoviruses.",
    "nonenveloped single-stranded family"),
   ("Retroviruses",
    "Retroviruses are enveloped and single-stranded, with a genome that encodes reverse transcriptase. The family "
    "that is both nonenveloped and double-stranded, with rotavirus diarrhea, is the reoviruses.",
    "enveloped reverse-transcribing family"),
   ("Orthomyxoviruses",
    "Orthomyxoviruses, the influenza family, are enveloped with a single-stranded segmented genome. The "
    "nonenveloped double-stranded family, the rotavirus one, is the reoviruses.",
    "segmented confused with double-stranded")],
  c(4, 5)),

Q("RNA virus groups", IO3,
  "Influenza is an enveloped virus with a single-stranded, segmented genome. Which family does it belong to?",
  ("Orthomyxoviruses",
   "Correct. Influenza belongs to the orthomyxoviruses. On the RNA (ribonucleic acid) family tree they sit under "
   "enveloped, single-stranded, segmented genome, alongside the bunyaviruses and arenaviruses, while measles and "
   "mumps sit in the nonsegmented paramyxovirus branch."),
  [("Paramyxoviruses",
    "Paramyxoviruses share the enveloped single-stranded branch but have a nonsegmented genome; measles and mumps "
    "are their examples. The segmented influenza family is the orthomyxoviruses.",
    "name look-alike, nonsegmented"),
   ("Picornaviruses",
    "Picornaviruses are nonenveloped single-stranded viruses such as polio and hepatitis A. Influenza is "
    "enveloped and segmented, which places it in the orthomyxoviruses.",
    "envelope status ignored"),
   ("Togaviruses",
    "Togaviruses are enveloped and single-stranded but nonsegmented, with rubella as the example. Influenza's "
    "segmented genome places it with the orthomyxoviruses.",
    "segmentation ignored")],
  c(5, 6)),

Q("RNA virus groups", IO3,
  "An enveloped virus has a single-stranded genome that encodes reverse transcriptase. Which family is it?",
  ("Retroviruses",
   "Correct. On the RNA (ribonucleic acid) family tree, the enveloped branch splits into ordinary single-stranded "
   "genomes and a single-stranded genome that encodes reverse transcriptase. That second branch holds only the "
   "retroviruses, whose example disease is AIDS (acquired immunodeficiency syndrome)."),
  [("Reoviruses",
    "Reoviruses are nonenveloped with a double-stranded genome; rotavirus diarrhea is their example. The "
    "enveloped family whose genome encodes reverse transcriptase is the retroviruses.",
    "name look-alike"),
   ("Coronaviruses",
    "Coronaviruses are enveloped, single-stranded and nonsegmented, with SARS (severe acute respiratory syndrome) "
    "as the example, but they are not on the reverse transcriptase branch. That branch is the retroviruses.",
    "other enveloped single-stranded family"),
   ("Arenaviruses",
    "Arenaviruses are enveloped and single-stranded with a segmented genome, the rodent-linked Lassa fever "
    "family. The only family whose genome encodes reverse transcriptase is the retroviruses.",
    "segmented family")],
  c(5)),

# ---------------------------------------------------------------- Influenza (6)
Q("Influenza", IO3,
  "Which influenza virus type causes most influenza infections in humans?",
  ("Type A",
   "Correct. There are three distinct influenza types, A, B and C, and type A causes most influenza infections in "
   "humans. It is also the type with H and N subtypes, the one behind seasonal outbreaks and pandemics, and the "
   "only one that undergoes antigenic shift as well as drift."),
  [("Type B",
    "Type B does cause some cases, and is sometimes diagnosed especially in children, but it is not the main "
    "cause. Type A causes most human influenza infections, and type B undergoes only antigenic drift.",
    "the occasional type taken for the main one"),
   ("Type C",
    "Type C generally causes minor respiratory disease in humans and is probably not involved in epidemics. Most "
    "human influenza infections are caused by type A.",
    "minor type"),
   ("Types B and C equally",
    "Types B and C together are not the main cause; neither has H and N subtypes, and type C is probably not even "
    "involved in epidemics. Type A causes most human influenza infections.",
    "the non-A types lumped together")],
  c(6, 8, 11)),

Q("Influenza", IO3,
  "An influenza type generally causes only minor respiratory disease in humans and is probably not involved in epidemics. Which type is it?",
  ("Type C",
   "Correct. Influenza C is known to cause generally minor respiratory disease in humans and is probably not "
   "involved in epidemics. Like type B it has no H and N subtypes, in contrast to type A, which causes most human "
   "infections and seasonal outbreaks and pandemics."),
  [("Type A",
    "Type A is the opposite of minor: it causes most human infections, seasonal outbreaks and pandemics, and "
    "undergoes both antigenic drift and shift. The minor, nonepidemic type is C.",
    "the main type"),
   ("Type B",
    "Type B causes some human cases and undergoes antigenic drift, but it is not the one described as generally "
    "minor and probably not epidemic. That description belongs to type C.",
    "the other non-A type"),
   ("Canine type A",
    "Canine influenza is a non-zoonotic type A influenza of dogs (H3N8 and H3N2 strains), not a mild human type. "
    "The type that causes minor human respiratory disease and probably no epidemics is C.",
    "animal strain")],
  c(11, 12)),

Q("Influenza", IO3,
  "During a seasonal outbreak an adult develops fever, headache, myalgia, pharyngeal pain, shortness of breath and cough. Which virus is most likely?",
  ("Influenza A virus",
   "Correct. Influenza A is an acute, highly contagious respiratory illness of seasonal outbreaks and pandemics, "
   "with fever, headache, myalgia, pharyngeal pain, shortness of breath and coughing. The seasonal setting and "
   "this full respiratory picture point to it."),
  [("Influenza C virus",
    "Influenza C generally causes only minor respiratory disease and is probably not involved in epidemics, so it "
    "does not fit a seasonal outbreak with this many symptoms. That picture is influenza A.",
    "minor type"),
   ("Sin Nombre virus",
    "Sin Nombre hantavirus causes high fever, lung edema and pulmonary failure after breathing airborne dried "
    "deer or harvest mouse waste, not a contagious seasonal respiratory illness. Fever with myalgia and sore throat in an outbreak is "
    "influenza A.",
    "competing respiratory illness"),
   ("Lassa fever virus",
    "Lassa fever is an arenavirus disease of West Africa, spread through aerosols and contact with rodent "
    "excreta, not an acute contagious respiratory illness. These seasonal respiratory symptoms fit influenza A.",
    "competing febrile illness")],
  c(12, 11, 14, 16)),

Q("Influenza", IO3,
  "Influenza A enters through the respiratory tract. Which cells of the respiratory mucosa does it bind?",
  ("Ciliated cells",
   "Correct. Influenza A binds to ciliated cells of the respiratory mucosa, its portal of entry and exit. It then "
   "causes rapid shedding of these cells, stripping the respiratory epithelium and leading to severe "
   "inflammation."),
  [("Red blood cells",
    "Red blood cells are not the target named for influenza A, even though its spike is called hemagglutinin. "
    "Hemagglutinin lets the virus bind host cells, and the cells it binds are the ciliated respiratory cells.",
    "spike name taken literally"),
   ("Mucus-secreting glands",
    "Mucus is what neuraminidase hydrolyzes, clearing the way for the virus, but the cells influenza A binds are "
    "the ciliated cells of the respiratory mucosa.",
    "neuraminidase target confused with binding target"),
   ("Lung immune cells",
    "Influenza A does not bind immune cells of the lung; it binds ciliated cells of the respiratory mucosa. The "
    "weakened host defenses that follow then predispose to secondary bacterial pneumonia.",
    "defense cells taken as target")],
  c(7, 12)),

Q("Influenza", IO3,
  "An older adult recovering from influenza A becomes sicker, with weakened host defenses. Which complication is she predisposed to?",
  ("Bacterial pneumonia",
   "Correct. Influenza A strips the respiratory epithelium, and the weakened host defenses predispose patients to "
   "secondary bacterial infections, especially bacterial pneumonia. Deaths from influenza occur most commonly "
   "among the elderly and young children."),
  [("Pulmonary syndrome",
    "Hantavirus pulmonary syndrome is caused by Sin Nombre virus, acquired from airborne dried deer and harvest "
    "mouse waste, not as a sequel to influenza. The named influenza complication is secondary bacterial pneumonia.",
    "other virus's lung disease"),
   ("Choriomeningitis",
    "Lymphocytic choriomeningitis is an arenavirus disease spread by aerosols and contact with rodent excreta, "
    "not a complication of influenza. After influenza A, weakened defenses predispose to bacterial pneumonia.",
    "other virus's disease"),
   ("Hemorrhagic fever",
    "Hemorrhagic fevers such as Lassa, Argentine, Bolivian and Korean hemorrhagic fever come from arenaviruses "
    "and bunyaviruses carried by rodents. Influenza A's secondary complication is bacterial pneumonia.",
    "zoonotic disease confused with influenza")],
  c(12, 14, 16)),

Q("Influenza", IO3,
  "Which hemagglutinin-neuraminidase subtype caused both the Spanish flu pandemic and the 2009-10 influenza A pandemic?",
  ("H1N1",
   "Correct. The Spanish flu pandemic was influenza A H1N1 (hemagglutinin 1, neuraminidase 1), and the 2009-10 "
   "pandemic was also an H1N1 strain, carrying a novel combination of swine, avian and human flu viruses. H1N1 "
   "and H3N2 are also the main influenza A subtypes identified this season."),
  [("H2N2",
    "H2N2 (hemagglutinin 2, neuraminidase 2) is the subtype of the Asian flu pandemic strain. Both the Spanish "
    "flu and the 2009-10 pandemic were H1N1. Spanish flu sits on the H1N1 line of the influenza A subtype table.",
    "other pandemic subtype"),
   ("H3N2",
    "H3N2 (hemagglutinin 3, neuraminidase 2) is the Hong Kong flu pandemic subtype and one of this season's main "
    "influenza A subtypes. The Spanish flu and the 2009-10 pandemic were H1N1.",
    "other pandemic subtype"),
   ("H3N8",
    "H3N8 (hemagglutinin 3, neuraminidase 8) is a canine influenza strain, a non-zoonotic type A influenza of "
    "dogs. The Spanish flu and the 2009-10 human pandemic were H1N1.",
    "dog strain")],
  c(8, 9, 12)),

# ---------------------------------------------------------------- Influenza replication (5)
Q("Influenza replication", IO1,
  "Influenza has just attached to cells of the respiratory tract. Where do its genome segments go to be transcribed?",
  ("The host nucleus",
   "Correct. In the influenza infection process the virus attaches to and multiplies in respiratory tract cells, "
   "then the segments of its RNA (ribonucleic acid) genome enter the nucleus, where they are transcribed and then "
   "translated. Assembly and budding come last."),
  [("The cell membrane",
    "The cell membrane is where the finished virus leaves: virions are budded off with an envelope taken from host "
    "cell materials. Transcription of the genome segments happens after they enter the nucleus.",
    "the exit step put first"),
   ("The ciliated surface",
    "The ciliated surface of the respiratory mucosa is where influenza binds, the attachment step that has "
    "already happened. The genome segments then enter the nucleus to be transcribed and translated.",
    "the attachment site"),
   ("The viral envelope",
    "The envelope is not a site of transcription; it is host cell material the virus takes as it buds off at the "
    "end. Transcription follows entry of the genome segments into the nucleus.",
    "envelope as a workplace")],
  c(6, 12)),

Q("Influenza replication", IO1,
  "Which sequence gives the influenza infection process in order?",
  ("Attach, genome to nucleus, bud",
   "Correct. The virus first attaches to and multiplies in respiratory tract cells; segments of the RNA "
   "(ribonucleic acid) genome then enter the nucleus to be transcribed and translated; finally finished viruses "
   "are assembled and budded off with an envelope taken from the host cell."),
  [("Bud, attach, genome to nucleus",
    "Budding cannot come first: it is how finished viruses leave, gaining their host-derived envelope. The order "
    "is attachment to respiratory cells, genome segments into the nucleus, then assembly and budding.",
    "exit step first"),
   ("Genome to nucleus, attach, bud",
    "The genome cannot reach the nucleus before the virus has attached to a respiratory tract cell. Attachment "
    "comes first, then the segments enter the nucleus, then assembly and budding.",
    "entry before attachment"),
   ("Attach, bud, genome to nucleus",
    "Budding releases finished viruses, so it cannot precede transcription and translation in the nucleus. After "
    "attachment the segments enter the nucleus; assembly and budding are the last step.",
    "release before synthesis")],
  c(6)),

Q("Influenza replication", IO1,
  "Influenza genome segments have been transcribed and translated in the host nucleus. What is the next step?",
  ("Assembly and budding",
   "Correct. After the RNA (ribonucleic acid) segments are transcribed and translated, the finished viruses are "
   "assembled and budded off the host cell with an envelope stolen from host cell envelope materials. "
   "Neuraminidase assists this budding and release."),
  [("Attachment to new cells",
    "Attachment to respiratory tract cells is the first step of the process, not the step after synthesis. "
    "After transcription and translation come assembly and budding from the host cell.",
    "first step placed later"),
   ("Release as naked virions",
    "Influenza does not leave naked: finished viruses are budded off with an envelope taken from the host cell. "
    "The next step is assembly and budding with that envelope.",
    "envelope status reversed"),
   ("Exchange of gene segments",
    "Exchange of gene segments between influenza viruses from different hosts is antigenic shift, a genetic "
    "change, not a replication step. After synthesis come assembly and budding.",
    "genetic change confused with replication")],
  c(6, 7, 9)),

Q("Influenza replication", IO1,
  "Newly assembled influenza virions bud from the host cell. Where does their envelope come from?",
  ("Host cell material",
   "Correct. Finished influenza viruses are assembled and budded off the host cell with an envelope stolen from "
   "host cell envelope materials; influenza steals its envelope from the host cell as it exits. Neuraminidase "
   "assists this budding and release."),
  [("Viral capsid protein",
    "The capsid is the virus's own protein coat, not its envelope. The envelope is taken from host cell envelope "
    "materials as the finished virus buds off. The tell: the capsid is made by the virus, the envelope is borrowed from the host.",
    "capsid confused with envelope"),
   ("Airway mucus",
    "Mucus is what neuraminidase hydrolyzes, not a source of envelope. Influenza's envelope comes from host cell "
    "envelope materials taken during budding. The tell: mucus is a barrier the virus clears, not material it wears.",
    "mucus as envelope"),
   ("The host nucleus",
    "The nucleus is where the genome segments are transcribed and then translated, not where the envelope comes "
    "from. The envelope is stolen from host cell envelope materials as the virus buds off.",
    "synthesis site taken as envelope source")],
  c(6, 7)),

Q("Influenza replication", IO1,
  "Which influenza glycoprotein spike assists the budding and release of new virions from the host cell?",
  ("Neuraminidase",
   "Correct. Neuraminidase (N) hydrolyzes mucus and assists viral budding and release from host cells, the last "
   "step of the infection process, when influenza steals its envelope from the host cell as it exits."),
  [("Hemagglutinin",
    "Hemagglutinin (H) works at the start, not the end: it is the most important virulence factor because it "
    "allows binding to host cells. Budding and release are assisted by neuraminidase.",
    "the binding spike"),
   ("Reverse transcriptase",
    "Reverse transcriptase is not an influenza spike; it is encoded by the retrovirus genome. Influenza's two "
    "spikes are hemagglutinin and neuraminidase, and neuraminidase assists budding.",
    "enzyme from another family"),
   ("Capsid protein",
    "Capsid protein forms the viral coat and is not one of influenza's glycoprotein spikes. The spike that assists "
    "budding and release from host cells is neuraminidase.",
    "coat confused with spike")],
  c(5, 6, 7)),

# ---------------------------------------------------------------- Hemagglutinin and neuraminidase (2)
Q("Hemagglutinin and neuraminidase", IO3,
  "Which influenza spike is called the most important virulence factor because it allows binding to host cells?",
  ("Hemagglutinin",
   "Correct. Hemagglutinin (H), with 15 different subtypes, is the most important virulence factor because it "
   "allows binding to host cells. Neuraminidase (N), with 9 subtypes, hydrolyzes mucus and assists budding and "
   "release."),
  [("Neuraminidase",
    "Neuraminidase (N) is the other glycoprotein spike, but its job is hydrolyzing mucus and assisting budding and "
    "release. Binding to host cells, the main virulence factor, is hemagglutinin.",
    "the other spike"),
   ("The envelope",
    "The envelope is host cell material taken during budding, not a spike. The spike that binds host cells and "
    "is the most important virulence factor is hemagglutinin.",
    "envelope as virulence factor"),
   ("Reverse transcriptase",
    "Reverse transcriptase is encoded by retroviruses, not influenza, and is not a binding spike. Influenza's "
    "binding spike and chief virulence factor is hemagglutinin.",
    "enzyme from another family")],
  c(5, 7)),

Q("Hemagglutinin and neuraminidase", IO3,
  "Which influenza spike hydrolyzes mucus in the airway?",
  ("Neuraminidase",
   "Correct. Neuraminidase (N), with 9 subtypes, hydrolyzes mucus and assists viral budding and release from "
   "host cells. Hemagglutinin (H), the other spike, is the most important virulence factor because it allows "
   "binding to host cells."),
  [("Hemagglutinin",
    "Hemagglutinin (H) allows binding to host cells and is the main virulence factor, but it does not hydrolyze "
    "mucus. That is neuraminidase. The tell: H binds, N hydrolyzes mucus and helps release.",
    "the binding spike"),
   ("The capsid",
    "The capsid is the virus's protein coat, not a spike, and has no mucus-hydrolyzing role. The spike that "
    "hydrolyzes mucus and assists budding is neuraminidase.",
    "coat confused with spike"),
   ("The envelope",
    "The envelope is host cell material stolen during budding, not an enzyme. Mucus is hydrolyzed by "
    "neuraminidase, which also assists budding and release. The tell: the envelope is a borrowed membrane, the spikes are the glycoproteins.",
    "envelope as enzyme")],
  c(7)),

# ---------------------------------------------------------------- Antigenic drift and shift (8)
Q("Antigenic drift and shift", IO2,
  "Constant random mutation gradually changes the amino acids of influenza's hemagglutinin and neuraminidase. What is this called?",
  ("Antigenic drift",
   "Correct. Constant mutation by which viruses gradually change their amino acid composition is antigenic "
   "drift, random chance mutations in the genome. Both influenza A and B undergo it; the gene swap between "
   "viruses from different animal hosts is antigenic shift instead."),
  [("Antigenic shift",
    "Antigenic shift is a sudden recombination event: a gene or RNA (ribonucleic acid) strand is replaced by one "
    "from an influenza virus of a different animal host. Gradual random mutation is drift.",
    "the other mechanism"),
   ("Reverse transcription",
    "Reverse transcription belongs to the retroviruses, whose genome encodes reverse transcriptase; it is not "
    "influenza's gradual spike change. Constant random mutation of H and N is antigenic drift.",
    "retrovirus mechanism"),
   ("Viral budding",
    "Budding is the last replication step, when finished influenza viruses leave with a host-derived envelope; "
    "it changes no amino acids. Gradual random mutation of the spikes is antigenic drift.",
    "replication step")],
  c(5, 6, 9, 11)),

Q("Antigenic drift and shift", IO2,
  "An influenza virus has one gene segment replaced by a segment from an influenza virus of a different animal host. What is this called?",
  ("Antigenic shift",
   "Correct. Antigenic shift occurs when one of the genes or RNA (ribonucleic acid) strands is substituted with "
   "one from another influenza virus from a different animal host, a recombination event combining, for example, "
   "human, bird and swine flu strains. Only influenza A does this."),
  [("Antigenic drift",
    "Antigenic drift is gradual, constant random mutation within one virus's genome, not a swap with a virus from "
    "another host. A segment taken from another animal's influenza virus is antigenic shift.",
    "the other mechanism"),
   ("Viral budding",
    "Budding is how finished viruses leave the host cell with a stolen envelope; it moves no genes between "
    "viruses. Swapping a segment with another host's influenza virus is antigenic shift.",
    "replication step"),
   ("Reverse transcription",
    "Reverse transcription is the retrovirus feature, a genome that encodes reverse transcriptase. A segment "
    "exchange between influenza viruses of different animal hosts is antigenic shift.",
    "retrovirus mechanism")],
  c(5, 9, 11)),

Q("Antigenic drift and shift", IO2,
  "Which influenza type can undergo both antigenic drift and antigenic shift?",
  ("Type A",
   "Correct. Influenza A can undergo BOTH antigenic drift and antigenic shift, which is why it carries H and N "
   "subtypes and causes pandemics. Influenza B only undergoes antigenic drift, and type C generally causes minor "
   "disease and is probably not involved in epidemics."),
  [("Type B",
    "Type B undergoes antigenic drift only, random changes in the viral genome, and has no H and N subtypes. The "
    "type that can do both drift and shift is A.",
    "drift-only type"),
   ("Type C",
    "Type C generally causes minor respiratory disease and is probably not involved in epidemics; it has no H and "
    "N subtypes. The type that undergoes both drift and shift is A.",
    "minor type"),
   ("Types B and C",
    "Neither B nor C has H and N subtypes, and B is stated to undergo drift only. Both antigenic drift and "
    "antigenic shift are found in influenza A. The tell: only type A has H and N subtypes on the influenza type table.",
    "non-A types lumped together")],
  c(8, 11)),

Q("Antigenic drift and shift", IO2,
  "A child is diagnosed with influenza type B. Which genetic change can this type undergo?",
  ("Antigenic drift only",
   "Correct. Influenza B only undergoes antigenic drift, random changes in the viral genome that gradually alter "
   "amino acid composition. It has no H and N subtypes and does not undergo antigenic shift, which is limited to "
   "influenza A."),
  [("Antigenic shift only",
    "Shift, the swap of a gene with an influenza virus from a different animal host, is not described for type B "
    "at all. Type B undergoes antigenic drift only.",
    "mechanisms reversed"),
   ("Both drift and shift",
    "Doing both drift and shift is the feature of influenza A, the type with H and N subtypes and pandemics. "
    "Type B only undergoes antigenic drift. The tell: shift needs H and N subtypes from other animal hosts, which type B lacks.",
    "type A's property"),
   ("Neither drift nor shift",
    "Type B does change genetically: it undergoes antigenic drift, random changes in the viral genome. Only "
    "shift is absent, which is limited to influenza A.",
    "genetically stable type")],
  c(8, 11)),

Q("Antigenic drift and shift", IO2,
  "Influenza's hemagglutinin and neuraminidase undergo frequent genetic changes. What effect does this have?",
  ("Less effective immunity",
   "Correct. Both H (hemagglutinin) and N (neuraminidase) glycoproteins frequently undergo genetic changes, "
   "thereby decreasing the effectiveness of the host immune response. These changes are antigenic drift, "
   "constant mutation, and in influenza A also antigenic shift."),
  [("Loss of the envelope",
    "Influenza does not lose its envelope; finished viruses always bud off with an envelope stolen from the host "
    "cell. Changes in H and N decrease the effectiveness of the host immune response.",
    "structure change instead of antigen change"),
   ("Blocked nuclear entry",
    "Genetic change in the spikes does not stop the genome segments from entering the nucleus, a normal step of "
    "infection. Its effect is a less effective host immune response.",
    "replication step blocked"),
   ("Fewer H subtypes",
    "Genetic change does not reduce the subtypes; hemagglutinin has 15 different subtypes and neuraminidase 9. "
    "The effect of frequent H and N change is a less effective host immune response.",
    "subtype count confused with change")],
  c(6, 7, 9)),

Q("Antigenic drift and shift", IO2,
  "The 2009-10 influenza A pandemic strain combined swine, avian and human flu viruses. Which genetic process produced it?",
  ("Antigenic shift",
   "Correct. The 2009-10 pandemic was an H1N1 (hemagglutinin 1, neuraminidase 1) strain carrying a novel "
   "combination of swine flu, avian (bird) flu and human flu viruses. Combining strains from different animal "
   "hosts is antigenic shift, a recombination event only influenza A undergoes."),
  [("Antigenic drift",
    "Drift is gradual, constant random mutation inside one virus, which cannot bring in swine and bird genes. "
    "Mixing flu strains from different animal hosts is antigenic shift.",
    "the other mechanism"),
   ("Reverse transcription",
    "Reverse transcription is the retrovirus property of a genome that encodes reverse transcriptase, not how "
    "influenza combines strains. Combining swine, bird and human flu genes is antigenic shift.",
    "retrovirus mechanism"),
   ("Envelope theft",
    "Taking the envelope from host cell material happens at every budding and adds no new genes. A strain that "
    "combines swine, avian and human flu viruses arose by antigenic shift.",
    "replication step")],
  c(9, 11)),

Q("Antigenic drift and shift", IO2,
  "The drawing shows a duck influenza virus and a human influenza virus both infecting a pig, which then releases a human influenza virus carrying the duck hemagglutinin (HA) spike. Which process does it show?",
  ("Antigenic shift",
   "Correct. The drawing shows a gene from an influenza virus of a different animal host, the duck HA "
   "(hemagglutinin) gene, ending up in a human influenza virus after both infect a pig. Substituting a gene from "
   "another host's influenza virus is antigenic shift, a recombination event."),
  [("Antigenic drift",
    "Drift is constant random mutation inside one virus, gradually changing amino acids, with no second animal "
    "host involved. A human virus gaining the duck's HA (hemagglutinin) spike in a pig is shift.",
    "the other mechanism"),
   ("Viral budding",
    "Budding is the exit step of one virus taking a host-derived envelope; it moves no genes between duck and "
    "human viruses. The drawn gene swap in the pig is antigenic shift.",
    "replication step"),
   ("Reverse transcription",
    "Reverse transcription belongs to retroviruses, whose genome encodes reverse transcriptase, and is not drawn "
    "here. The pig mixing duck and human influenza genes shows antigenic shift.",
    "retrovirus mechanism")],
  ci(10, 9, 11), img=IMG + "/l19-fig-01.jpg",
  alt="Drawing: a duck with a blue virus and a man with a red virus, arrows into a pig, then a red virus with blue and red spikes, then a sick man",
  slide="Slide 10"),

Q("Antigenic drift and shift", IO2,
  "The drawing shows a pig that has produced a human influenza virus carrying a duck hemagglutinin (HA) spike, which then makes a person ill. Why is the person susceptible?",
  ("No recall for duck antigens",
   "Correct. The final panel states that the immune system has no recall for duck antigens. The new virus is a "
   "human influenza virus wearing the duck HA (hemagglutinin) spike, the product of antigenic shift, so the host's "
   "immune response does not recognize it."),
  [("Virus lost its spikes",
    "The new virus in the drawing still carries both spikes, labeled HA (hemagglutinin) and NA (neuraminidase); "
    "one came from the duck. The person is ill because the immune system has no recall for duck antigens.",
    "spikes thought to be lost"),
   ("Drift altered the human spike",
    "Drift, gradual random mutation, is not what the drawing shows; the spike came whole from a duck virus via a "
    "pig, which is shift. The person has no recall for those duck antigens.",
    "drift instead of shift"),
   ("Pig antigens were added",
    "The drawing labels the new spike as the duck HA (hemagglutinin); the pig is only where duck and human viruses "
    "mixed. The person is ill because the immune system has no recall for duck antigens.",
    "mixing host taken as gene source")],
  ci(10, 9), img=IMG + "/l19-fig-01.jpg",
  alt="Drawing: a duck with a blue virus and a man with a red virus, arrows into a pig, then a red virus with blue and red spikes, then a sick man",
  slide="Slide 10"),

# ---------------------------------------------------------------- Influenza diagnosis and prevention (6)
Q("Influenza diagnosis and prevention", IO6,
  "A clinician wants to detect influenza A antigens quickly in a pharyngeal specimen. Which test is used?",
  ("Rapid immunofluorescence",
   "Correct. Rapid immunofluorescence tests are used to detect influenza A antigens in a pharyngeal specimen. "
   "Serological testing is the other influenza test, used to screen for antibody titer rather than to find the "
   "virus's antigens."),
  [("Serological titer",
    "Serological testing screens for the patient's antibody titer, not for viral antigens in a throat specimen. "
    "Antigens in a pharyngeal specimen are detected with rapid immunofluorescence.",
    "antibody test confused with antigen test"),
   ("Electron microscopy",
    "Electron micrographs show virions such as the grainy arenaviruses, but they are not the test given for "
    "influenza. Influenza A antigens in a pharyngeal specimen are detected by rapid immunofluorescence.",
    "imaging as diagnosis"),
   ("Bacterial culture",
    "Bacteria matter in influenza only as secondary infections such as bacterial pneumonia; culture does not "
    "detect viral antigen. Influenza A antigens are found by rapid immunofluorescence.",
    "complication test")],
  c(12, 13, 17)),

Q("Influenza diagnosis and prevention", IO6,
  "In suspected influenza, what is serological testing used to do?",
  ("Screen antibody titer",
   "Correct. Serological testing may be used to screen for antibody titer, the host's antibody response to "
   "influenza. Detecting influenza A antigens themselves in a pharyngeal specimen is done with rapid "
   "immunofluorescence tests."),
  [("Detect viral antigen",
    "Detecting influenza A antigens in a pharyngeal specimen is the job of rapid immunofluorescence. Serology "
    "screens for the patient's antibody titer instead.",
    "antigen test confused with antibody test"),
   ("Test drug resistance",
    "Resistance is stated as a fact about influenza A, a high rate of resistance to amantadine and rimantadine, "
    "not as a serology result. Serology screens for antibody titer.",
    "resistance as a lab output"),
   ("Subtype the H spike",
    "Hemagglutinin (H) subtypes such as H1N1 and H3N2 name influenza A strains, but serology is not described "
    "as subtyping them. Serological testing screens for antibody titer.",
    "strain naming as lab output")],
  c(8, 13)),

Q("Influenza diagnosis and prevention", IO6,
  "Which specimen is tested with rapid immunofluorescence for influenza A antigens?",
  ("Pharyngeal specimen",
   "Correct. Rapid immunofluorescence tests detect influenza A antigens in a pharyngeal specimen. That fits the "
   "disease: influenza binds ciliated cells of the respiratory mucosa, its portal of entry and exit, and causes "
   "pharyngeal pain."),
  [("Stool specimen",
    "Stool suits a diarrheal virus such as rotavirus, a reovirus, not a respiratory one. Influenza A antigens "
    "are detected by rapid immunofluorescence in a pharyngeal specimen.",
    "diarrheal virus specimen"),
   ("Blood specimen",
    "Blood is the specimen for serology, which screens for antibody titer, not for viral antigen. Influenza A "
    "antigens are sought in a pharyngeal specimen by rapid immunofluorescence.",
    "serology specimen"),
   ("Urine specimen",
    "Urine figures in these viruses only as a source of spread, such as Asian bat urine for Nipah. Influenza A "
    "antigens are detected in a pharyngeal specimen. The tell: influenza binds the ciliated respiratory mucosa, so the throat is sampled.",
    "transmission source as specimen")],
  c(12, 13, 16)),

Q("Influenza diagnosis and prevention", IO3,
  "Influenza A viruses have recently developed a high rate of resistance to which antiviral drugs?",
  ("Amantadine and rimantadine",
   "Correct. Influenza treatment alleviates symptoms and uses antivirals such as amantadine, rimantadine, "
   "zanamivir and oseltamivir, BUT influenza A viruses have recently developed a high rate of resistance to both "
   "amantadine and rimantadine."),
  [("Zanamivir and oseltamivir",
    "Zanamivir (Relenza) and oseltamivir (Tamiflu) are on the influenza antiviral list without the resistance "
    "warning. The high resistance rate is to amantadine and rimantadine.",
    "the other drug pair"),
   ("Oseltamivir and amantadine",
    "Only half right: amantadine carries the resistance warning, but oseltamivir (Tamiflu) does not. The high "
    "resistance rate is to both amantadine and rimantadine.",
    "half-right pair"),
   ("Zanamivir and rimantadine",
    "Only half right: rimantadine is affected, but zanamivir (Relenza) is not named for resistance. Influenza A "
    "has a high resistance rate to amantadine and rimantadine.",
    "half-right pair")],
  c(13)),

Q("Influenza diagnosis and prevention", IO5,
  "An adult asks how often influenza vaccination is recommended. What is the answer?",
  ("Every year",
   "Correct. An annual influenza vaccine is recommended each year, with the seasonal recommendations including "
   "quadrivalent or trivalent vaccine options. Influenza's H and N glycoproteins frequently undergo genetic "
   "changes that decrease the effectiveness of the host immune response."),
  [("Once in childhood",
    "A single childhood dose is not the recommendation for influenza. An annual vaccine is recommended each year, "
    "with seasonal trivalent or quadrivalent options.",
    "lifelong immunity assumed"),
   ("Every ten years",
    "A ten-year interval is not given for influenza vaccination. An annual vaccine is recommended each year, "
    "chosen from the seasonal trivalent or quadrivalent options.",
    "booster interval of another vaccine"),
   ("Only in a pandemic",
    "Influenza A causes seasonal outbreaks as well as pandemics, and the vaccine is not reserved for pandemics. "
    "An annual vaccine is recommended each year. The tell: the word recommended for influenza vaccination is annual.",
    "pandemic-only use")],
  c(9, 12, 13)),

Q("Influenza diagnosis and prevention", IO5,
  "Which vaccine formulations are included in the seasonal influenza vaccine recommendations?",
  ("Trivalent or quadrivalent",
   "Correct. An annual influenza vaccine is recommended each year, and the seasonal recommendations include "
   "quadrivalent or trivalent influenza vaccine options. Influenza A strains this season are mainly A(H1N1) or "
   "A(H3N2)."),
  [("Monovalent only",
    "A single-strain vaccine is not among the options listed. The seasonal recommendations include quadrivalent "
    "or trivalent influenza vaccines, given annually.",
    "single strain assumed"),
   ("Oral bait vaccine",
    "An oral bait vaccine is a wildlife rabies measure, not a human influenza formulation. Seasonal influenza "
    "recommendations include quadrivalent or trivalent vaccines.",
    "rabies wildlife vaccine"),
   ("Lifelong single dose",
    "Influenza vaccination is not a single lifelong dose; an annual vaccine is recommended each year. The seasonal "
    "options are quadrivalent or trivalent vaccines.",
    "one-time vaccine")],
  c(9, 13, 36)),

# ---------------------------------------------------------------- Bunyaviruses (6)
Q("Bunyaviruses", IO3,
  "Bunyaviruses are classed as biosafety level 4 (BSL-4) viruses. What does that level mean?",
  ("Highest biosafety risk",
   "Correct. BSL-4 (biosafety level 4) is the highest level of biosafety, with the greatest risk of aerosol "
   "transmission, and there typically is no prophylaxis or effective treatment, as with Ebola or Marburg. "
   "Bunyaviruses and arenaviruses are both extremely dangerous BSL-4 viruses."),
  [("Lowest biosafety risk",
    "BSL-4 (biosafety level 4) is the top of the scale, not the bottom: the highest level of biosafety with the "
    "greatest risk of aerosol transmission. Bunyaviruses are extremely dangerous.",
    "scale reversed"),
   ("Spread by ticks only",
    "Ticks are one bunyavirus route, along with nonliving reservoirs such as rodent waste, but BSL-4 (biosafety "
    "level 4) is not a route; it means the highest level with the greatest aerosol risk.",
    "transmission confused with biosafety level"),
   ("Effective antivirals",
    "BSL-4 (biosafety level 4) viruses typically have no prophylaxis or effective treatment. The level marks the "
    "highest biosafety risk, with the greatest risk of aerosol transmission.",
    "treatment availability reversed")],
  c(14, 16)),

Q("Bunyaviruses", IO5,
  "A laboratory worker asks what prophylaxis exists for biosafety level 4 (BSL-4) viruses such as the bunyaviruses. What is typical?",
  ("Typically none",
   "Correct. BSL-4 (biosafety level 4) is the highest level of biosafety, with the greatest risk of aerosol "
   "transmission, and there typically is no prophylaxis or effective treatment (for example Ebola or Marburg). "
   "That contrasts with influenza, where an annual vaccine is recommended."),
  [("An annual vaccine",
    "An annual vaccine is the influenza recommendation, not a BSL-4 (biosafety level 4) measure. For BSL-4 "
    "viruses there typically is no prophylaxis or effective treatment.",
    "influenza prevention transferred"),
   ("Amantadine",
    "Amantadine is an influenza antiviral, and influenza A now shows a high rate of resistance to it. BSL-4 "
    "(biosafety level 4) viruses typically have no prophylaxis or effective treatment.",
    "influenza drug transferred"),
   ("Oral bait vaccine",
    "Oral bait vaccine is a wildlife rabies measure, not prophylaxis for BSL-4 (biosafety level 4) viruses, "
    "which typically have no prophylaxis or effective treatment.",
    "rabies measure transferred")],
  c(13, 14, 36)),

Q("Bunyaviruses", IO4,
  "How are bunyaviruses most often transmitted to humans?",
  ("Ticks or rodent waste",
   "Correct. Bunyaviruses are transmitted zoonotically, most often by insect vectors such as ticks or by "
   "nonliving reservoirs such as rodent waste. Sin Nombre hantavirus, the American example, spreads via airborne "
   "dried waste of deer and harvest mice."),
  [("Asian bat urine",
    "Asian bat urine is the source linked to Nipah virus, not the usual bunyavirus route. Bunyaviruses most "
    "often come from insect vectors such as ticks or nonliving reservoirs such as rodent waste.",
    "Nipah source"),
   ("Human coughs",
    "Spread between people in respiratory secretions fits influenza, a highly contagious respiratory illness. "
    "Bunyaviruses are zoonotic, most often from ticks or rodent waste.",
    "influenza route"),
   ("Contact with sick dogs",
    "Dogs carry canine influenza, a non-zoonotic type A influenza that does not pass to people. Bunyaviruses "
    "reach humans most often from ticks or rodent waste.",
    "canine influenza")],
  c(12, 14, 16)),

Q("Bunyaviruses", IO4,
  "How is Sin Nombre hantavirus transmitted to humans?",
  ("Airborne dried rodent waste",
   "Correct. Sin Nombre, an American bunyavirus (a hantavirus), has an unusual mode of transmission: it is "
   "carried by deer and harvest mice and transmitted via airborne dried animal waste. It causes high fever, lung "
   "edema and pulmonary failure."),
  [("Bite of an infected tick",
    "Ticks are a common bunyavirus vector in general, which makes this tempting, but Sin Nombre's route is the "
    "unusual one: airborne dried waste of deer and harvest mice.",
    "the usual bunyavirus vector"),
   ("Contact with bat urine",
    "Bat urine, specifically Asian bat urine, is linked to Nipah virus. Sin Nombre is carried by deer and harvest "
    "mice and spreads via their airborne dried waste.",
    "Nipah source"),
   ("Coughs of a patient",
    "Spread from coughing patients describes highly contagious influenza. Sin Nombre is acquired from the "
    "environment, via airborne dried waste of deer and harvest mice.",
    "influenza route")],
  c(14, 16)),

Q("Bunyaviruses", IO3,
  "After sweeping out a cabin full of dried mouse droppings in the United States, a man develops high fever, lung edema and pulmonary failure. Which virus is most likely?",
  ("Sin Nombre hantavirus",
   "Correct. Sin Nombre is an American bunyavirus, a hantavirus, carried by deer and harvest mice and transmitted "
   "via airborne dried animal waste. It causes high fever, lung edema and pulmonary failure, the hantavirus "
   "pulmonary syndrome."),
  [("Influenza A virus",
    "Influenza A causes fever, myalgia, sore throat and cough and spreads in seasonal outbreaks, not from dried "
    "rodent droppings. Rodent waste plus lung edema and pulmonary failure is Sin Nombre.",
    "common respiratory virus"),
   ("Lassa fever virus",
    "Lassa fever is a rodent-linked arenavirus disease, but it is located in West Africa. An American exposure to "
    "dried mouse waste with pulmonary failure is Sin Nombre hantavirus.",
    "other rodent-borne virus"),
   ("Nipah virus",
    "Nipah virus is associated with Asian bat urine, not mouse droppings in the United States. Pulmonary failure "
    "after inhaling dried mouse waste is Sin Nombre hantavirus.",
    "other zoonotic virus")],
  c(12, 14, 15, 16)),

Q("Bunyaviruses", IO3,
  "Hantavirus belongs to which RNA virus family?",
  ("Bunyaviruses",
   "Correct. Hantavirus is a bunyavirus: the RNA (ribonucleic acid) family tree lists hantavirus under the "
   "bunyaviruses, enveloped with a single-stranded segmented genome, and the American bunyavirus Sin Nombre is a "
   "hantavirus. Rift Valley fever and Korean hemorrhagic fever are other bunyavirus diseases."),
  [("Arenaviruses",
    "Arenaviruses are also rodent-linked biosafety level 4 viruses, which makes them tempting, but their diseases "
    "are Lassa fever, Argentine and Bolivian hemorrhagic fever and lymphocytic choriomeningitis. Hantavirus is a "
    "bunyavirus.",
    "sister rodent-borne family"),
   ("Filoviruses",
    "Filoviruses are the Ebola fever family, the example given for biosafety level 4, but hantavirus is not "
    "among them. Hantavirus is listed under the bunyaviruses.",
    "BSL-4 example family"),
   ("Orthomyxoviruses",
    "Orthomyxoviruses share the segmented single-stranded branch, but their member is influenza. Hantavirus is "
    "listed under the bunyaviruses. The tell: hantavirus is on the bunyavirus line of the family tree.",
    "same branch, other family")],
  c(5, 14, 16)),

# ---------------------------------------------------------------- Arenaviruses (5)
Q("Arenaviruses", IO3,
  "Lassa fever and lymphocytic choriomeningitis are caused by viruses of which family?",
  ("Arenaviruses",
   "Correct. Arenaviruses cause Lassa fever (West Africa), Argentine hemorrhagic fever, Bolivian hemorrhagic fever "
   "and lymphocytic choriomeningitis. They are zoonotic, extremely dangerous biosafety level 4 viruses closely "
   "associated with a rodent host; arena means sand."),
  [("Bunyaviruses",
    "Bunyaviruses are the other rodent- and tick-linked biosafety level 4 family, but their diseases are Rift "
    "Valley fever, Korean hemorrhagic fever and the Sin Nombre hantavirus. Lassa fever is an arenavirus.",
    "sister zoonotic family"),
   ("Paramyxoviruses",
    "Paramyxoviruses are the measles and mumps family, nonsegmented and enveloped. Lassa fever and lymphocytic "
    "choriomeningitis belong to the arenaviruses. The tell: Lassa is a rodent-linked biosafety level 4 disease, which paramyxoviruses are not.",
    "other enveloped family"),
   ("Filoviruses",
    "Filoviruses are the Ebola fever family, which is a hemorrhagic fever too, but not Lassa. Lassa fever and "
    "lymphocytic choriomeningitis are arenavirus diseases.",
    "other hemorrhagic fever family")],
  c(5, 14, 16)),

Q("Arenaviruses", IO4,
  "How do arenaviruses usually reach humans from their rodent host?",
  ("Aerosols and excreta contact",
   "Correct. Arenaviruses are transmitted zoonotically, through aerosols and direct contact with animal excreta. "
   "They are closely associated with a rodent host, and cause Lassa fever, Argentine and Bolivian hemorrhagic "
   "fever and lymphocytic choriomeningitis."),
  [("Bites of infected ticks",
    "Ticks are the insect vector named for bunyaviruses, not arenaviruses. Arenaviruses spread through aerosols "
    "and direct contact with the excreta of their rodent host.",
    "bunyavirus vector"),
   ("Contact with sick dogs",
    "Dogs carry canine influenza, a non-zoonotic type A influenza, and are not an arenavirus host. Arenaviruses "
    "come from rodents through aerosols and contact with excreta.",
    "canine influenza"),
   ("Human seasonal coughs",
    "Seasonal person-to-person respiratory spread describes influenza A. Arenaviruses are zoonotic, reaching "
    "people through aerosols and direct contact with rodent excreta.",
    "influenza route")],
  c(12, 14, 16)),

Q("Arenaviruses", IO4,
  "Nipah virus infection is associated with exposure to which source?",
  ("Asian bat urine",
   "Correct. Nipah virus is associated with Asian bat urine. It is named for a tropical palm tree and the "
   "Malaysian village where it was first identified, and it is described alongside the rodent-linked "
   "arenaviruses."),
  [("Deer mouse droppings",
    "Dried waste of deer and harvest mice is how Sin Nombre hantavirus spreads, via the air. Nipah virus is "
    "associated with Asian bat urine. The tell: Sin Nombre comes from mice, Nipah from bats.",
    "Sin Nombre source"),
   ("Infected tick bites",
    "Ticks are the insect vector named for bunyaviruses, not Nipah. Nipah virus is associated with Asian bat "
    "urine. Bunyaviruses are spread most often by insect vectors such as ticks or by rodent waste; the tell is that bats, not ticks, are tied to Nipah.",
    "bunyavirus vector"),
   ("Sick domestic dogs",
    "Dogs carry canine influenza, a non-zoonotic type A influenza. Nipah virus is associated with Asian bat "
    "urine. Canine influenza stays in dogs because it is non-zoonotic; the tell is that Nipah's source is a wild bat, not a pet.",
    "canine influenza")],
  c(12, 14, 16)),

Q("Arenaviruses", IO3,
  "A traveler returning from West Africa has a hemorrhagic fever acquired from a rodent-linked arenavirus. Which disease is most likely?",
  ("Lassa fever",
   "Correct. Lassa fever is the arenavirus disease located in West Africa. Arenaviruses are zoonotic biosafety "
   "level 4 viruses closely associated with a rodent host, spread through aerosols and direct contact with "
   "animal excreta."),
  [("Argentine hemorrhagic fever",
    "Argentine hemorrhagic fever is an arenavirus disease too, but it is named for Argentina, not West Africa. "
    "The West African arenavirus disease is Lassa fever.",
    "same family, wrong region"),
   ("Korean hemorrhagic fever",
    "Korean hemorrhagic fever is a bunyavirus disease, not an arenavirus one, and is named for Korea. The West "
    "African arenavirus disease is Lassa fever. The tell: Lassa is the only arenavirus disease tied to West Africa.",
    "bunyavirus hemorrhagic fever"),
   ("Rift Valley fever",
    "Rift Valley fever is a bunyavirus disease, a family most often spread by ticks or rodent waste, not an "
    "arenavirus. The West African arenavirus disease is Lassa fever.",
    "bunyavirus disease")],
  c(14, 16)),

Q("Arenaviruses", IO3,
  "The electron micrographs show round virions with grainy, sand-like interiors, from a rodent-linked family named for that look. Which family is it?",
  ("Arenaviruses",
   "Correct. Arena means sand, and the micrographs show the grainy interiors behind the name ('tiny grains of "
   "sand'). Arenaviruses are enveloped, single-stranded, segmented viruses closely associated with a rodent host, "
   "causing Lassa fever and lymphocytic choriomeningitis."),
  [("Bunyaviruses",
    "Bunyaviruses are also rodent- and tick-linked, but their name comes from Bunya, an area in Uganda and a "
    "region in Queensland, not from sand. The sand-named family is the arenaviruses.",
    "sister family, other name origin"),
   ("Picornaviruses",
    "Picornaviruses are nonenveloped icosahedral viruses such as polio and hepatitis A, with no rodent link. The "
    "rodent-linked family named for sand grains is the arenaviruses.",
    "nonenveloped family"),
   ("Orthomyxoviruses",
    "Orthomyxoviruses are influenza, a respiratory virus of humans with H and N spikes, not a rodent-linked "
    "family. The sand-named rodent family is the arenaviruses.",
    "segmented family, no rodent link")],
  ci(17, 5, 14, 16), img=IMG + "/l19-fig-02.jpg",
  alt="Four electron micrographs labeled A to D of round virions, some budding from a cell surface, with grainy interiors",
  slide="Slide 17"),
]

CLUSTERS_A = [
    (1, ["Which influenza virus type causes most", "Which influenza type can undergo both"]),
    (1, ["Influenza has just attached", "Which sequence gives the influenza", "Influenza genome segments have been"]),
    (1, ["Which influenza glycoprotein spike assists", "Which influenza spike hydrolyzes"]),
    (1, ["Influenza A enters through", "Which influenza spike hydrolyzes"]),
    (1, ["An influenza virus has one gene segment", "The 2009-10 influenza A pandemic strain",
         "The drawing shows a duck"]),
    (1, ["The drawing shows a duck", "The drawing shows a pig"]),
    (1, ["Which influenza type can undergo both", "A child is diagnosed with influenza type B"]),
    (1, ["A clinician wants to detect", "In suspected influenza, what is serological",
         "Which specimen is tested with rapid"]),
    (1, ["An adult asks how often", "Which vaccine formulations are included"]),
    (1, ["Bunyaviruses are classed as biosafety", "A laboratory worker asks what prophylaxis"]),
    (1, ["How is Sin Nombre hantavirus transmitted", "After sweeping out a cabin"]),
    (1, ["Lassa fever and lymphocytic", "The electron micrographs show round virions",
         "A traveler returning from West Africa"]),
    (1, ["How are bunyaviruses most often", "How do arenaviruses usually reach"]),
]
