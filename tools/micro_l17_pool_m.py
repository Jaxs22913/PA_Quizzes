# -*- coding: utf-8 -*-
# Microbiology Exam 3, Lecture 17 — Parasites of Medical Importance (Dr. Webster; her deck file is "Lecture 16 Dr.
# Webster Parasites of Medical Importance.pptx"), pool M: questions written for the Exam 3 Master Exams only. No
# topic quiz ships them.
#
# Why: in her Exam 3 review Dr. Webster put these items at "Know cold" (tools/build_micro_e3_webster_review.py), and
# every master form carries at least one question on each. Pools A-E plus the Webster Review pool do not hold five
# distinct questions for them, so this pool fills the gap with DIFFERENT facts:
#   2.13 Enterobius vermicularis (4): why the itching, the other common name (seatworm), self-inoculation, where
#        swallowed eggs hatch. Slide 94; distractor facts slides 79-83, 85, 93, 96, 101, 112, 116.
#   2.4  Giardia lamblia (2): where trophozoites feed and multiply (jejunum), and PCR diagnosis. Slide 41;
#        distractor facts slides 16-18, 38, 42, 94, 116.
#   2.5  Trichomonas vaginalis (2): the male presentation, and its structures (flagella, undulating membrane).
#        Slides 36-37; distractor facts slides 16, 33-34, 39, 41, 94.
#   2.7  Trypanosoma cruzi (2): transfusion as a non-bug route, and the name American trypanosomiasis.
#        Slides 48-49; distractor facts slides 21, 28, 44-45, 52, 112.
#   2.14 Trichinella spiralis (2): life cycle entirely within mammals, and gastric passage freeing the larvae.
#        Slides 82, 101; distractor facts slides 80-81, 83, 107, 112.
#   2.18 Why so few drugs for parasites (3, topic "Parasitology overview", slide 14's own topic in pool A): acting
#        on eukaryotic cells means acting on cells like the host's; the toxicity that follows; and that both
#        protozoa and helminths are eukaryotic. Slides 9, 12, 14, 38, 86. No drug is named.
#   2.12 What damage worms do (2, topic "Helminth pathology & diagnosis"): toxic worm secretions, and the
#        tissue-hydrolyzing enzymes behind feeding damage. Slide 85; distractor fact slide 58.
# Not asked (her standing rules): drug names, numbers, the hemoflagellate stage names.
from micro_l17_pool_a import SRC, c, ci, IO1, IO2, Q

ENT = "Enterobius vermicularis"
GIA = "Giardia lamblia"
TRV = "Trichomonas vaginalis"
TCR = "Trypanosoma cruzi"
TRI = "Trichinella spiralis"
OVR = "Parasitology overview"
PATH = "Helminth pathology & diagnosis"

POOL_M = [

# ============================================================== ENTEROBIUS (slide 94)
Q(ENT, IO1,
  "What causes the anal itching of pinworm infection?",
  ("Females emerging to lay eggs",
   "Correct. In pinworm infection, swallowed eggs hatch in the small intestine and develop into adults; the anal "
   "itching occurs when mature females emerge from the intestine to release their eggs."),
  [("Larvae burrowing into skin",
    "Larvae burrowing into the skin is how hookworms enter, through bare feet, before travelling to the lungs. "
    "Pinworm eggs are swallowed, and the itching comes from females emerging at the anus to lay eggs.",
    "hookworm skin entry borrowed"),
   ("Larvae encysting in muscle",
    "Larvae encysting in muscle, heart and brain is Trichinella spiralis, acquired from undercooked pork. Pinworm "
    "adults stay in the intestine, and the itching comes from females emerging to release eggs.",
    "Trichinella borrowed"),
   ("Worm masses blocking the bowel",
    "Accumulation of worms in an organ causes blockage, one general mechanism of worm pathology, but it does not "
    "explain anal itching; that comes from pinworm females emerging from the intestine to lay eggs.",
    "general pathology mechanism misapplied")],
  c(81, 85, 94, 101)),

Q(ENT, IO1,
  "Besides pinworm, what is another common name for Enterobius vermicularis?",
  ("Seatworm",
   "Correct. Enterobius vermicularis is the pinworm or seatworm, and enterobiasis is the most common worm disease "
   "of children in temperate zones, diagnosed with the tape test."),
  [("Whipworm",
    "Whipworm is Trichuris trichiura, which pierces capillaries and can cause localized hemorrhage. Enterobius "
    "vermicularis is the pinworm, also called the seatworm.",
    "Trichuris name"),
   ("Hookworm",
    "Hookworms are Necator americanus and Ancylostoma duodenale, with curved ends and hooked mouths. Enterobius "
    "vermicularis is the pinworm, or seatworm.",
    "hookworm name"),
   ("Roundworm",
    "Roundworm is the common name given to Ascaris lumbricoides. Enterobius vermicularis goes by pinworm or "
    "seatworm, the intestinal worm that causes anal itching.",
    "Ascaris name")],
  c(88, 93, 94, 96)),

Q(ENT, IO2,
  "Why does pinworm infection so readily keep itself going in one child?",
  ("Self-inoculation is common",
   "Correct. Pinworm females emerge at the anus to release eggs, causing itching, and self-inoculation is common, "
   "so eggs are swallowed again and grow into adults in the small intestine."),
  [("Larvae wait in the soil",
    "Infective larvae waiting in soil belong to the cycle in which larvae penetrate the skin, as in hookworms. "
    "Pinworm eggs are swallowed, and the child commonly reinfects itself by self-inoculation.",
    "soil cycle borrowed"),
   ("Encysted larvae resist cure",
    "No cure once larvae have encysted is the problem with Trichinella spiralis in muscle. Pinworms do not "
    "encyst; they persist because self-inoculation with their eggs is common.",
    "Trichinella borrowed"),
   ("A snail host releases larvae",
    "A freshwater snail releasing larvae into water is the Schistosoma cycle. The pinworm needs no snail; eggs are "
    "swallowed, and self-inoculation keeps the infection going.",
    "Schistosoma cycle borrowed")],
  c(81, 94, 101, 112)),

Q(ENT, IO1,
  "Where do swallowed pinworm eggs hatch?",
  ("The small intestine",
   "Correct. Pinworm eggs are picked up from the surroundings and swallowed, hatch in the small intestine and "
   "develop into adults; mature females later emerge from the intestine to release eggs at the anus."),
  [("The bile duct",
    "Larvae crawling into the bile duct is Opisthorchis sinensis, the Chinese liver fluke, eaten in poorly cooked "
    "fish. Pinworm eggs hatch in the small intestine.",
    "liver fluke site borrowed"),
   ("Skeletal muscle",
    "Muscle is where Trichinella spiralis larvae form cysts after migrating from the intestine. Swallowed pinworm "
    "eggs hatch in the small intestine and the worms stay in the gut.",
    "Trichinella site borrowed"),
   ("The lungs",
    "Passing through the lungs and pharynx belongs to worms whose larvae migrate through tissue before being "
    "swallowed again. Pinworm eggs hatch in the small intestine with no lung stage.",
    "migratory cycle borrowed")],
  c(80, 94, 101, 116)),

# ============================================================== GIARDIA (slide 41)
Q(GIA, IO1,
  "After Giardia lamblia cysts germinate in the duodenum, where do the trophozoites feed and multiply?",
  ("The jejunum",
   "Correct. Giardia cysts enter the duodenum, germinate, and travel to the jejunum to feed and multiply, causing "
   "giardiasis, with diarrhea and abdominal pain."),
  [("The large intestine",
    "The large intestine is where Entamoeba histolytica encysts before cysts leave in feces. Giardia trophozoites "
    "feed and multiply higher up, in the jejunum.",
    "Entamoeba site borrowed"),
   ("The bloodstream",
    "Living in blood and tissues describes the hemoflagellates, spread by blood-sucking insects. Giardia is an "
    "intestinal flagellate that feeds and multiplies in the jejunum.",
    "hemoflagellate site borrowed"),
   ("The bile duct",
    "The bile duct is where the Chinese liver fluke's larvae crawl after poorly cooked fish is eaten. Giardia "
    "trophozoites feed and multiply in the jejunum.",
    "liver fluke site borrowed")],
  ci(18, 41, 42, 116)),

Q(GIA, IO1,
  "Giardia lamblia is shed in feces only intermittently. Which test can help diagnose it?",
  ("Polymerase chain reaction",
   "Correct. Microscopic diagnosis of giardiasis is difficult because the organism is shed in feces "
   "intermittently, so polymerase chain reaction (PCR) analysis is used to detect it."),
  [("A blood smear for flagellates",
    "Seeing flagellates in a blood smear diagnoses trypanosomes, which live in blood. Giardia stays in the "
    "intestine, and polymerase chain reaction analysis helps when stool microscopy misses it.",
    "hemoflagellate test borrowed"),
   ("A tape test of the anal skin",
    "The tape test collects pinworm eggs laid at the anus. Giardia is an intestinal flagellate, diagnosed by "
    "polymerase chain reaction analysis when its intermittent shedding defeats microscopy.",
    "pinworm test borrowed"),
   ("A vaginal smear",
    "Microscopy of a vaginal smear diagnoses Trichomonas vaginalis. Giardia causes diarrhea and abdominal pain, "
    "and polymerase chain reaction analysis helps detect it.",
    "Trichomonas test borrowed")],
  c(38, 41, 47, 94)),

# ============================================================== TRICHOMONAS (slides 36-37)
Q(TRV, IO1,
  "The male partner of a woman with trichomoniasis develops symptoms. Which finding fits his infection?",
  ("Urethritis, thin milky discharge",
   "Correct. In men, Trichomonas vaginalis causes urethritis with a thin, milky discharge and occasionally "
   "prostate infection; the foul-smelling, green-to-yellow discharge is the female picture."),
  [("Foul green-yellow discharge",
    "A foul-smelling, green-to-yellow discharge with vulvitis and cervicitis is how trichomoniasis presents in "
    "women. In men it causes urethritis with a thin, milky discharge.",
    "female presentation applied to a man"),
   ("Itching around the anus",
    "Anal itching is the pinworm, Enterobius vermicularis, when females emerge to lay eggs. Trichomoniasis in a "
    "man causes urethritis with a thin, milky discharge.",
    "pinworm symptom"),
   ("Diarrhea and abdominal pain",
    "Diarrhea and abdominal pain are giardiasis, from Giardia in the jejunum. Trichomonas vaginalis lives in the "
    "urogenital tract and causes urethritis with a thin, milky discharge in men.",
    "Giardia symptom")],
  c(37, 41, 94)),

Q(TRV, IO1,
  "Which structures does the Trichomonas vaginalis trophozoite have?",
  ("Flagella, undulating membrane",
   "Correct. Trichomonads are small and pear-shaped, with 4 anterior flagella and an undulating membrane, and "
   "they exist only as trophozoites, with no cyst."),
  [("Pseudopods for crawling",
    "Pseudopods move the trophozoite of Entamoeba histolytica, an ameba. Trichomonas is a flagellate, moving by "
    "anterior flagella and an undulating membrane.",
    "ameba motility borrowed"),
   ("Cilia covering the cell",
    "Cilia mark Balantidium coli, the intestinal ciliate of pigs and cattle. Trichomonas vaginalis is a "
    "flagellate with anterior flagella and an undulating membrane.",
    "ciliate borrowed"),
   ("A suction-cup ventral face",
    "A concave ventral surface that acts like a suction cup belongs to Giardia lamblia. Trichomonas vaginalis "
    "instead has anterior flagella and an undulating membrane.",
    "Giardia structure borrowed")],
  ci(34, 16, 33, 36, 39)),

# ============================================================== TRYPANOSOMA CRUZI (slides 48-49)
Q(TCR, IO2,
  "Apart from the kissing bug, by which route can a person acquire Trypanosoma cruzi?",
  ("Blood transfusion",
   "Correct. Trypanosoma cruzi is usually acquired when reduviid (kissing) bug feces are inoculated into a "
   "cutaneous portal, but it may also pass congenitally, through transfusions and organ transplants, or in "
   "contaminated food."),
  [("Tsetse fly bite",
    "The tsetse fly spreads Trypanosoma brucei, the cause of African sleeping sickness. Trypanosoma cruzi's other "
    "routes besides the bug are congenital, transfusion, transplant and food.",
    "Trypanosoma brucei vector"),
   ("Female sand fly bite",
    "Female sand flies transmit Leishmania, with dogs as alternate hosts. Besides the kissing bug, Trypanosoma "
    "cruzi passes by transfusion, transplant, congenitally or in contaminated food.",
    "Leishmania vector"),
   ("Swimming in warm lakes",
    "Freshwater lakes are the source of Naegleria fowleri, which enters through the nose. Trypanosoma cruzi is "
    "acquired from bug feces, or by transfusion, transplant, congenitally or in food.",
    "Naegleria route")],
  c(28, 45, 49, 52)),

Q(TCR, IO1,
  "Chagas disease, caused by Trypanosoma cruzi, is also known by which name?",
  ("American trypanosomiasis",
   "Correct. Trypanosoma cruzi causes Chagas disease, or American trypanosomiasis, with millions of cases in Latin "
   "America and a growing presence in the southern United States as its vector migrates."),
  [("African sleeping sickness",
    "African sleeping sickness is caused by Trypanosoma brucei, spread by tsetse flies in West and East Africa. "
    "Chagas disease is American trypanosomiasis.",
    "the other trypanosome disease"),
   ("Leishmaniasis",
    "Leishmaniasis is the zoonosis of Leishmania species, carried by female sand flies. Chagas disease, from "
    "Trypanosoma cruzi, is American trypanosomiasis.",
    "Leishmania disease"),
   ("Schistosomiasis",
    "Schistosomiasis is the blood fluke disease, with larvae from freshwater snails penetrating the skin. Chagas "
    "disease is American trypanosomiasis.",
    "blood fluke disease")],
  c(44, 45, 48, 52, 112)),

# ============================================================== TRICHINELLA (slides 82, 101)
Q(TRI, IO2,
  "Which statement describes the life cycle of Trichinella spiralis?",
  ("Entirely within mammals",
   "Correct. The Trichinella spiralis life cycle is entirely within mammalian hosts: a person eats an encysted "
   "worm in undercooked pork or bear meat, and larvae later encyst in muscle, heart and brain."),
  [("Through a freshwater snail",
    "A freshwater snail is the intermediate host of Schistosoma, whose larvae penetrate human skin. Trichinella "
    "needs no snail; its whole cycle runs within mammals.",
    "Schistosoma cycle borrowed"),
   ("Through a biting fly",
    "A biting fly carries Loa loa, the eye worm, a cycle with an insect intermediate host. Trichinella spiralis "
    "passes between mammals when encysted meat is eaten.",
    "insect-borne cycle borrowed"),
   ("Via larvae in soil",
    "Infective larvae waiting in soil and penetrating skin is the hookworm cycle. Trichinella spiralis is "
    "acquired by eating encysted larvae in meat, a cycle entirely within mammals.",
    "soil cycle borrowed")],
  c(81, 82, 101, 107, 112)),

Q(TRI, IO1,
  "Undercooked pork containing Trichinella spiralis cysts is eaten. What frees the larvae from the cysts?",
  ("Passage through the stomach",
   "Correct. In this cycle a person consumes an encysted worm in undercooked meat, and gastric passage releases "
   "the larva from the cyst; the worms then mature in the intestine before larvae migrate to muscle."),
  [("Hatching in the soil",
    "Hatching in soil belongs to worms whose eggs pass in feces and whose larvae then penetrate the skin. "
    "Trichinella larvae are freed from their cysts by passage through the stomach.",
    "soil cycle borrowed"),
   ("Migration through lungs",
    "Migration through the lungs and pharynx is a route of larvae that burrow through tissue after hatching. "
    "Trichinella larvae are released from the cyst by gastric passage.",
    "migratory cycle borrowed"),
   ("Release from a snail",
    "Larvae released from a freshwater snail are the Schistosoma cercariae, which penetrate skin. Trichinella "
    "larvae are freed from their cyst by passage through the stomach.",
    "Schistosoma cycle borrowed")],
  c(80, 81, 82, 101, 112)),

# ============================================================== WHY SO FEW DRUGS (slides 9, 14, 86)
Q(OVR, IO1,
  "Antiprotozoan drugs work against eukaryotic cells. Why does that bring toxicity problems?",
  ("They can also act on host cells",
   "Correct. Protozoa are eukaryotic parasites, so antiprotozoan drugs must work against eukaryotic cells, and "
   "cells of that kind are the host's own too; hence toxicity problems and severe side effects, and relatively "
   "few drugs compared with antibacterial agents."),
  [("They also kill the gut flora",
    "Toxicity here is not about the normal flora. The problem stated for these drugs is that they work against "
    "eukaryotic cells, the kind the host is made of, causing toxicity and severe side effects.",
    "toxicity blamed on lost flora"),
   ("Cysts shield the protozoa",
    "Many protozoa form cysts, but a protective cyst explains why a parasite survives, not why a drug harms the "
    "patient. The harm comes from acting against eukaryotic cells like the host's.",
    "resistance confused with toxicity"),
   ("Protozoa outnumber bacteria",
    "The number of species has nothing to do with drug toxicity. Antiprotozoan drugs are toxic because they work "
    "against eukaryotic cells, the cell type shared with the host.",
    "irrelevant count")],
  c(9, 12, 14)),

Q(OVR, IO1,
  "A candidate drug kills a protozoan but also blocks a process human cells use. What problem is most likely?",
  ("Toxic side effects",
   "Correct. A drug that works against a eukaryotic process shared with human cells brings toxicity problems and "
   "severe side effects, which is why useful antiparasitic drugs target a process the parasite uses and the host "
   "does not."),
  [("Drug resistance",
    "Resistance does occur, for example in some Trichomonas, but it comes from the parasite, not from the drug "
    "hitting human cells. Blocking a shared process means toxic side effects.",
    "resistance confused with toxicity"),
   ("No antiparasitic effect",
    "The drug already kills the protozoan, so the trouble is not a lack of effect. Blocking a process human cells "
    "share is what brings toxicity and severe side effects.",
    "contradicts the stated finding"),
   ("Effect on worms only",
    "Nothing restricts such a drug to worms; it kills the protozoan. The problem is that it also acts on the "
    "host's cells, giving toxic side effects.",
    "wrong parasite group")],
  c(14, 38, 86)),

Q(OVR, IO1,
  "Drugs against parasites risk toxicity because the parasites are eukaryotic. Which groups does that include?",
  ("Protozoa and helminths",
   "Correct. Parasitology is the study of eukaryotic parasites, protozoa and helminths; antiprotozoan drugs work "
   "against eukaryotic cells with toxicity problems, and many antihelminthic drugs have toxic side effects too."),
  [("Protozoa but not worms",
    "Protozoa are eukaryotic, but so are helminths; both are the eukaryotic parasites of parasitology, and many "
    "antihelminthic drugs also have toxic side effects.",
    "helminths left out"),
   ("Worms but not protozoa",
    "Helminths are eukaryotic, but protozoa are too; antiprotozoan drugs work against eukaryotic cells and bring "
    "toxicity problems and severe side effects.",
    "protozoa left out"),
   ("Bacteria and protozoa",
    "Bacteria are not the eukaryotic parasites of parasitology, and antibacterial agents far outnumber "
    "antiprotozoan drugs. The eukaryotic parasites are protozoa and helminths.",
    "bacteria counted as eukaryotic")],
  c(9, 14, 86)),

# ============================================================== WORM DAMAGE (slide 85)
Q(PATH, IO1,
  "Apart from feeding, migration and blockage, which mechanism of helminth pathology harms the host?",
  ("Toxic worm secretions",
   "Correct. Helminth pathology arises from worms feeding on and migrating through tissues, from worms "
   "accumulating in organs and causing blockages, and from toxic worm secretions, with organ swelling, "
   "hemorrhage, weight loss and anemia."),
  [("Its protective cuticle",
    "The cuticle is an adaptation that protects the worm against immune defense; it is not a source of damage. "
    "The third mechanism of worm pathology is toxic worm secretions.",
    "adaptation read as pathology"),
   ("Reduced organ systems",
    "Reduction of organ systems is an adaptation of the worm to parasitism, not harm to the host. Besides feeding, "
    "migration and blockage, worms damage the host through toxic secretions.",
    "adaptation read as pathology"),
   ("Bursting red blood cells",
    "Bursting red blood cells is the malaria mechanism: merozoites enter red cells, multiply and burst them. Worms "
    "harm the host by feeding, migration, blockage and toxic secretions.",
    "Plasmodium mechanism borrowed")],
  c(58, 85)),

Q(PATH, IO1,
  "Which helminth adaptation lets worms break down the host tissue they feed on?",
  ("Enzymes that hydrolyze tissue",
   "Correct. Among the helminths' adaptations to parasitism are enzymes to hydrolyze tissue, and worms feeding on "
   "and migrating through tissues is one of the sources of helminth pathology."),
  [("Mouthparts for attachment",
    "Specialized mouthparts let a worm attach to the host, but attachment is not digestion; breaking down tissue "
    "is the job of the worm's tissue-hydrolyzing enzymes.",
    "attachment confused with digestion"),
   ("A protective cuticle",
    "The cuticle protects the worm against immune defense; it does not break down host tissue. That is done by "
    "enzymes that hydrolyze tissue.",
    "defense confused with feeding"),
   ("Reduced organ systems",
    "Reduction of organ systems is a simplification of the worm's own body, not a way to digest the host. Host "
    "tissue is broken down by enzymes that hydrolyze it.",
    "simplification confused with feeding")],
  c(85)),
]

# Items that answer each other or an existing pool item: at most one of each group per set.
CLUSTERS_M = [
    (1, ["Giardia lamblia is shed in feces only intermittently", "Why is microscopic diagnosis of giardiasis"]),
    (1, ["Antiprotozoan drugs work against eukaryotic cells", "Which drawback do antiprotozoan drugs share"]),
    (1, ["A candidate drug kills a protozoan", "Which drawback do antiprotozoan drugs share"]),
    (1, ["Antiprotozoan drugs work against eukaryotic cells", "A candidate drug kills a protozoan",
         "Drugs against parasites risk toxicity"]),
    (1, ["Apart from feeding, migration and blockage", "Which is one way helminths cause disease"]),
    (1, ["Which helminth adaptation lets worms", "Which is one way helminths cause disease"]),
    (1, ["Undercooked pork containing Trichinella", "Which statement describes the life cycle of Trichinella"]),
    (1, ["Where do swallowed pinworm eggs hatch", "What causes the anal itching of pinworm"]),
]
