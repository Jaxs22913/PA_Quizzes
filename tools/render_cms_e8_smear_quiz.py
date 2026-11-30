#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Render the CMS I Exam 8 (hematology) smear and biopsy picture quiz.

Jaxon asked 2026-11-29 (exam 2026-11-30): "make a picture quiz for all the
histology pictures from the ppts (answer choices like schistocytes, auer rods,
etc.)" for the CMS heme block.

Every micrograph in the five Exam 8 decks was audited (93 picture slides, 86
unique images). Sixteen pictures are used; the slide-31 "Peripheral Blood Cells"
set (one labeled, the others unkeyed), the slide-33 lettered smear (no key), the
slide-55 disseminated intravascular coagulation smear (no caption, low power)
and every diagram, table and clinical photograph were left out: a picture item
exists only when the slide says what the picture shows. Slide 75's two smears are
left out: the slide labels them only A and B, and review held a spherocyte item
built on panel A as unsupported by the slide.

Quiz copies carry numbered names (quiz_image_filenames rule); the guide keeps
its descriptive copies in cms-e8-images/.
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(HERE, "quiz-template"))
from render import render  # noqa: E402

OUT = os.path.join(ROOT, "Clinical Medicine and Surgery I Exam 8",
                   "cms-exam-8-smear-picture-quiz.html")
IMGDIR = "cms-e8-picture-quiz-images"

L46 = "Cytopenias_Hemochromatosis_Objectives_Enhanced.pptx"
L48 = "CMS I - Disorders of Hemostasis & Thrombosis - Shah Fall 2024sv (1).pptx"
L49 = "49. Hematologic Malignancies Part I - Gannon.pptx"
L50 = "50. Hematologic Malignancies Part II - Gannon.pptx"

RBC = "Category: Red cell findings"
MYE = "Category: Leukemias and myeloid neoplasms"
LYM = "Category: Lymphomas"

# Each item: fig, slide, deck, io, alt, q, key (text, why), wrong [(text, why)]
ITEMS = [
    dict(fig=1, slide=68, deck=L46, io=RBC,
         alt="Blood smear (Wright stain, 1000x): round red cells with small, irregular, pointed pieces scattered between them",
         q="What are the small, irregular, pointed cells scattered among the round red cells?",
         key=("Schistocytes", "Schistocytes are red blood cell fragments: the small jagged pieces here. Their presence is the hallmark finding of hemolysis, so a smear is ordered on any patient with suspected hemolytic anemia."),
         wrong=[("Spherocytes", "Spherocytes are whole cells, small and round without central pallor (the membrane defect of hereditary spherocytosis); the cells here are torn, pointed fragments."),
                ("Elliptocytes", "Elliptocytes are whole oval, elongated cells (the membrane defect elliptocytosis); these are jagged pieces of cells, not intact ovals."),
                ("Bite cells", "Bite cells are round cells with one smooth chunk taken out where splenic macrophages removed a Heinz body (G6PD deficiency); these are fragments with points.")]),
    dict(fig=1, slide=68, deck=L46, io=RBC,
         alt="Blood smear (Wright stain, 1000x): round red cells with small, irregular, pointed pieces scattered between them",
         q="The finding in this smear is the hallmark of which process?",
         key=("Hemolysis", "Schistocytes (red cell fragments) are the hallmark finding of hemolysis, the premature destruction of circulating red cells."),
         wrong=[("Iron deficiency", "Iron deficiency gives a microcytic, hypochromic anemia with small pale whole cells; fragments mean red cells are being destroyed, which is hemolysis."),
                ("Lead poisoning", "Lead poisoning shows basophilic stippling (dots of nucleic acid inside whole red cells) on a microcytic smear; fragments point to hemolysis instead."),
                ("Folate deficiency", "Folate deficiency is megaloblastic: macro-ovalocytes and hypersegmented neutrophils, not fragments; red cell fragments are the hallmark of hemolysis.")]),
    dict(fig=2, slide=40, deck=L46, io=RBC,
         alt="Blood smear: large oval red cells of varied size around a white cell whose nucleus is split into many lobes",
         q="What is the large white cell at the upper left of this smear?",
         key=("Hypersegmented neutrophil", "Its nucleus is split into too many lobes: a hypersegmented neutrophil. With the large oval red cells (macro-ovalocytes) around it, this is the smear of megaloblastic anemia, where impaired DNA synthesis also affects the granulocytes."),
         wrong=[("Myeloblast with Auer rods", "A myeloblast is a large immature cell with one round nucleus and fine chromatin, and Auer rods are needle-shaped rods in its cytoplasm (acute myeloid leukemia); this nucleus is mature and multilobed."),
                ("Reed-Sternberg cell", "A Reed-Sternberg cell is a large binucleated neoplastic B cell seen in a lymph node biopsy (Hodgkin lymphoma), not a multilobed neutrophil on a blood smear."),
                ("Small mature lymphocyte", "A small mature lymphocyte has one round, dense nucleus with scant cytoplasm (sheets of them are chronic lymphocytic leukemia); this cell's nucleus has many lobes.")]),
    dict(fig=3, slide=40, deck=L46, io=RBC,
         alt="Blood smear: an arrowhead marks a white cell with a many-lobed nucleus; small arrows mark large oval red cells",
         q="The small arrows point to which red cell finding?",
         key=("Macro-ovalocytes", "The arrows mark macro-ovalocytes: large, oval red cells. Megaloblastic anemia is a macrocytic anemia characterized by macro-ovalocytes and hypersegmented neutrophils (the arrowhead cell)."),
         wrong=[("Spherocytes", "Spherocytes are small, round and dense without central pallor; the arrowed cells are large and oval, the macro-ovalocytes of megaloblastic anemia."),
                ("Schistocytes", "Schistocytes are small jagged fragments of red cells (the hallmark of hemolysis); the arrowed cells are whole, large and oval."),
                ("Basophilic stippling", "Basophilic stippling is fine blue dots of nucleic acid inside red cells (lead poisoning); the arrowed cells are large, intact ovals with no dots.")]),
    dict(fig=3, slide=39, deck=L46, io=RBC,
         alt="Blood smear: an arrowhead marks a white cell with a many-lobed nucleus; small arrows mark large oval red cells",
         q="The arrowhead cell and the arrowed red cells together point to which anemia?",
         key=("Megaloblastic anemia", "A hypersegmented neutrophil (arrowhead) plus macro-ovalocytes (arrows) define megaloblastic anemia: a macrocytic anemia with megaloblasts, from impaired DNA synthesis causing nuclear-cytoplasmic asynchrony."),
         wrong=[("Iron deficiency anemia", "Iron deficiency anemia is microcytic and hypochromic, with small pale cells; large oval cells and a hypersegmented neutrophil mean megaloblastic anemia."),
                ("Sideroblastic anemia", "Sideroblastic anemia is diagnosed from iron-loaded red cell precursors in the marrow, not from this pairing; macro-ovalocytes with a hypersegmented neutrophil mean megaloblastic anemia."),
                ("Anemia of lead poisoning", "Lead poisoning gives a microcytic, hypochromic anemia with basophilic stippling; this smear's large oval cells and hypersegmented neutrophil are megaloblastic.")]),
    dict(fig=6, slide=78, deck=L46, io=RBC,
         alt="Blood smear: arrows point to round red cells, each with one smooth notch missing from its edge",
         q="What do the arrows point to?",
         key=("Bite cells", "Each arrowed cell has a chunk taken out: bite cells. In G6PD deficiency, splenic macrophages try to remove Heinz bodies by taking out a chunk of the cell."),
         wrong=[("Schistocytes", "Schistocytes are small jagged fragments (the hallmark of hemolysis); these cells are nearly whole, with one smooth bite missing."),
                ("Spherocytes", "Spherocytes are small round cells without central pallor (hereditary spherocytosis), with no piece missing; each arrowed cell has a notch."),
                ("Heinz bodies", "Heinz bodies are dark dots inside red cells, seen on a supravital stain; the arrows here mark cells with a piece removed, which is what the spleen does to them.")]),
    dict(fig=6, slide=77, deck=L46, io=RBC,
         alt="Blood smear: arrows point to round red cells, each with one smooth notch missing from its edge",
         q="Why is a piece missing from each arrowed cell?",
         key=("Splenic macrophages removed a Heinz body", "In G6PD deficiency, oxidative damage forms Heinz bodies inside the red cell; macrophages in the spleen try to remove them by taking out a chunk of the cell, leaving bite cells."),
         wrong=[("Mechanical stress in small vessels tore it", "Mechanical tearing in narrow vessels makes schistocytes, jagged fragments; a single smooth bite is the spleen removing a Heinz body."),
                ("Antibody coating led to its agglutination", "Antibody coating is immune hemolysis, shown by agglutination in the Coombs test; a smooth bite is the spleen removing a Heinz body."),
                ("A membrane defect shed the cell's surface", "A membrane defect makes spherocytes, small round cells; a smooth bite out of one side is the spleen removing a Heinz body (G6PD deficiency).")]),
    dict(fig=7, slide=78, deck=L46, io=RBC,
         alt="Supravital-stained smear (pale blue-green cells): arrows point to small dark dots inside many red cells",
         q="On this supravital stain, what are the dark dots the arrows mark inside the red cells?",
         key=("Heinz bodies", "These are Heinz bodies. In G6PD deficiency, the absence of reduced glutathione leaves the red cell open to oxidative damage, which forms Heinz bodies inside it."),
         wrong=[("Basophilic stippling", "Basophilic stippling is many fine blue dots of nucleic acid through red cells on a routine smear (lead poisoning); these are single dark inclusions on a supravital stain."),
                ("Auer rods", "Auer rods are thin needle-shaped rods in the cytoplasm of myeloblasts (acute myeloid leukemia), not dots inside red cells."),
                ("Schistocytes", "Schistocytes are fragments of red cells, not dots inside them; the dots are Heinz bodies from oxidative damage.")]),
    dict(fig=7, slide=77, deck=L46, io=RBC,
         alt="Supravital-stained smear (pale blue-green cells): arrows point to small dark dots inside many red cells",
         q="Which disorder produces the finding the arrows mark?",
         key=("G6PD deficiency", "Glucose-6-phosphate dehydrogenase (G6PD) deficiency: without reduced glutathione the red cell is damaged by oxidative stress, forming Heinz bodies, and the hemolysis is both intravascular and extravascular. It is X-linked recessive and usually triggered by oxidant drugs."),
         wrong=[("Hereditary spherocytosis", "Hereditary spherocytosis is a membrane defect that makes small round spherocytes, not inclusions; Heinz bodies come from oxidative damage in G6PD deficiency."),
                ("Lead poisoning", "Lead poisoning gives basophilic stippling, fine dots of nucleic acid on a routine smear; Heinz bodies on a supravital stain mean G6PD deficiency."),
                ("Sickle cell anemia", "Sickle cell anemia is a hemoglobinopathy whose cells deform into sickles; Heinz bodies are oxidative inclusions of G6PD deficiency.")]),
    dict(fig=8, slide="18, 31, 45, 56", deck=L49, io=MYE,
         alt="Marrow or blood smear packed with sheets of small to medium purple cells with round nuclei and very little cytoplasm",
         q="Which leukemia does this smear show?",
         key=("Acute lymphoblastic leukemia", "Sheets of very immature cells with little cytoplasm: lymphoblasts. Acute lymphoblastic leukemia arises from lymphoid progenitor/stem cells; it is bimodal and the most common malignancy under 15."),
         wrong=[("Acute myeloid leukemia", "Acute myeloid leukemia arises from myeloid progenitor/stem cells, and Auer rods are pathognomonic for it; these very immature cells are lymphoblasts."),
                ("Myelodysplastic syndrome", "Myelodysplastic syndrome is defined by dysplastic (abnormal-appearing) myeloid cells; these very immature cells are the lymphoblasts of acute lymphoblastic leukemia."),
                ("Chronic myelogenous leukemia", "Chronic myelogenous leukemia produces increased numbers of granulocytes, more mature than blasts; these are very immature lymphoid cells.")]),
    dict(fig=9, slide=31, deck=L49, io=MYE,
         alt="Smear of large blasts with round nuclei and gray-blue cytoplasm; a red circle marks a thin pink line in one cell's cytoplasm",
         q="What is the circled structure?",
         key=("Auer rod", "A thin, needle-shaped rod in a blast's cytoplasm is an Auer rod (fused lysosomes). Auer rods are pathognomonic for acute myeloid leukemia."),
         wrong=[("Heinz body", "A Heinz body is a dark dot inside a red cell from oxidative damage (G6PD deficiency), seen on a supravital stain; this is a rod in a blast."),
                ("Basophilic stippling", "Basophilic stippling is many fine dots in red cells (lead poisoning); the circle marks one rod inside a myeloblast."),
                ("Bite cell", "A bite cell is a red cell with a chunk removed by the spleen (G6PD deficiency); the circle is inside a large blast, not a red cell.")]),
    dict(fig=10, slide="31, 36", deck=L49, io=MYE,
         alt="Smear: arrows point to thin rods in the cytoplasm of two large immature cells",
         q="The thin rod marked by the upper-left arrow is pathognomonic for which disease?",
         key=("Acute myeloid leukemia", "The upper-left arrow marks Auer rods, which are pathognomonic for acute myeloid leukemia; morphology showing Auer rods confirms a myeloid cause."),
         wrong=[("Acute lymphoblastic leukemia", "Acute lymphoblastic leukemia is a leukemia of lymphoblasts, which do not contain Auer rods; Auer rods confirm a myeloid leukemia."),
                ("Chronic myelogenous leukemia", "Chronic myelogenous leukemia makes granulocytes more mature than blasts and is defined by BCR-ABL (Philadelphia chromosome); Auer rods mean acute myeloid leukemia."),
                ("Myelodysplastic syndrome", "Myelodysplastic syndrome is defined by dysplastic (abnormal-appearing) myeloid cells with cytopenias; Auer rods are pathognomonic for acute myeloid leukemia.")]),
    dict(fig=11, slide=45, deck=L49, io=MYE,
         alt="Crowded marrow of myeloid cells; a red circle marks one cell with an irregular, abnormal-looking nucleus",
         q="An older adult has anemia and infections. In this marrow, the circled myeloid cell looks abnormal. Which disorder is defined by this?",
         key=("Myelodysplastic syndrome", "Myelodysplastic syndromes are myeloid malignancies defined by dysplasia (abnormal appearance) of myeloid cells, presenting as cytopenias, frequently anemia, with fatigue, infections and bleeding."),
         wrong=[("Polycythemia vera", "Polycythemia vera overproduces red cells (JAK2 mutation) and raises viscosity; it is not defined by dysplastic cells or cytopenias."),
                ("Essential thrombocythemia", "Essential thrombocythemia overproduces platelets; dysplastic myeloid cells with cytopenias define myelodysplastic syndrome."),
                ("Chronic lymphocytic leukemia", "Chronic lymphocytic leukemia is a clone of mature B lymphocytes, not dysplastic myeloid cells.")]),
    dict(fig=12, slide=52, deck=L49, io=MYE,
         alt="Blood smear crowded with red cells, with only two white cells",
         q="This smear comes from the myeloproliferative neoplasm that overproduces red cells. Which neoplasm is it?",
         key=("Polycythemia vera", "Polycythemia vera is the myeloproliferative neoplasm that overproduces red cells, raising blood viscosity, commonly from a JAK2 mutation, classically with itching after warm baths."),
         wrong=[("Essential thrombocythemia", "Essential thrombocythemia overproduces platelets; the neoplasm that overproduces red cells is polycythemia vera."),
                ("Chronic myelogenous leukemia", "Chronic myelogenous leukemia overproduces granulocytes, seen at many stages on the smear; red cell overproduction is polycythemia vera."),
                ("Primary myelofibrosis", "Myelofibrosis overproduces mature myeloid cell lines; the neoplasm that overproduces red cells is polycythemia vera.")]),
    dict(fig=13, slide=56, deck=L49, io=MYE,
         alt="Blood smear crowded with many white cells of different sizes and maturity, with scattered red cells",
         q="This smear comes from a leukemia. Which one?",
         key=("Chronic myelogenous leukemia", "A smear crowded with granulocytes at many stages of maturation (more mature than blasts) is chronic myelogenous leukemia, defined by BCR-ABL from the 9;22 (Philadelphia chromosome) fusion."),
         wrong=[("Acute myeloid leukemia", "Acute myeloid leukemia is a sheet of immature blasts, with Auer rods pathognomonic; this smear shows granulocytes at every stage."),
                ("Acute lymphoblastic leukemia", "Acute lymphoblastic leukemia is uniform sheets of lymphoblasts; this smear has mixed, maturing granulocytes."),
                ("Chronic lymphocytic leukemia", "Chronic lymphocytic leukemia is uniform small mature lymphocytes; this smear's cells vary in size and maturity like granulocytes.")]),
    dict(fig=14, slide=4, deck=L50, io=MYE,
         alt="Smear packed with uniform small round cells with dense dark nuclei and scant cytoplasm",
         q="Which leukemia produced this smear?",
         key=("Chronic lymphocytic leukemia", "Sheets of small, mature-looking lymphocytes: chronic lymphocytic leukemia, a proliferative leukemia of mature B lymphocytes in blood, marrow, nodes and spleen, with a median age at diagnosis of 70."),
         wrong=[("Acute lymphoblastic leukemia", "Acute lymphoblastic leukemia is sheets of immature lymphoblasts, larger with finer chromatin; these cells are small and mature."),
                ("Chronic myelogenous leukemia", "Chronic myelogenous leukemia shows granulocytes at many stages; these are uniform small lymphocytes."),
                ("Acute myeloid leukemia", "Acute myeloid leukemia is sheets of myeloblasts, sometimes with Auer rods; these are small mature lymphocytes.")]),
    dict(fig=15, slide=32, deck=L50, io=LYM,
         alt="Lymph node biopsy: dense dark sheets of small cells with scattered pale, clear cells dotted evenly through them",
         q="What is the name of this lymph node pattern?",
         key=("Starry sky", "Dark sheets of lymphoma (the sky) with pale benign macrophages (the stars) clearing out dying lymphoma cells: the starry sky appearance of Burkitt lymphoma."),
         wrong=[("Reed-Sternberg cells", "Reed-Sternberg cells are a few large binucleated cells among many immune cells (Hodgkin lymphoma); the pale spots here are macrophages in a sheet of lymphoma."),
                ("Sheets of lymphoblasts", "Sheets of lymphoblasts describe the acute lymphoblastic leukemia smear; the named pattern, dark sheets dotted with pale macrophages, is the starry sky."),
                ("Auer rods", "Auer rods are needle-shaped rods in myeloblasts (acute myeloid leukemia), not a tissue pattern.")]),
    dict(fig=15, slide=32, deck=L50, io=LYM,
         alt="Lymph node biopsy: dense dark sheets of small cells with scattered pale, clear cells dotted evenly through them",
         q="This lymph node pattern means which lymphoma?",
         key=("Burkitt lymphoma", "The starry sky appearance means Burkitt lymphoma. Its endemic form is seen largely in sub-Saharan Africa and New Guinea and is strongly associated with Epstein-Barr virus."),
         wrong=[("Hodgkin lymphoma", "Hodgkin lymphoma is a different lymphoma; the starry sky (sheets of lymphoma with benign macrophages clearing dying cells) means Burkitt lymphoma."),
                ("Follicular lymphoma", "Follicular lymphoma is a different lymphoma; the starry sky appearance is the pathology of Burkitt lymphoma."),
                ("Diffuse large B-cell lymphoma", "Diffuse large B-cell lymphoma is a different lymphoma; the starry sky is the named pathology of Burkitt lymphoma.")]),
    dict(fig=16, slide=36, deck=L50, io=LYM,
         alt="Lymph node biopsy: a red arrow points to a large cell with two nuclei, among many small round immune cells",
         q="What is the cell the red arrow points to?",
         key=("Reed-Sternberg cell", "A large binucleated neoplastic B cell, few in number among many immune effector cells: a Reed-Sternberg cell, the mark of Hodgkin lymphoma."),
         wrong=[("Hypersegmented neutrophil", "A hypersegmented neutrophil has one nucleus split into many lobes, on a blood smear (megaloblastic anemia); this is a large two-nucleus cell in a lymph node."),
                ("Myeloblast with Auer rods", "A myeloblast is an immature cell with Auer rods in its cytoplasm (acute myeloid leukemia); this is a large binucleated cell in a lymph node."),
                ("Malignant plasma cell", "Malignant plasma cells fill the marrow in multiple myeloma; a binucleated cell among immune cells in a node is a Reed-Sternberg cell.")]),
    dict(fig=16, slide=36, deck=L50, io=LYM,
         alt="Lymph node biopsy: a red arrow points to a large cell with two nuclei, among many small round immune cells",
         q="Finding the arrowed cell on biopsy means which diagnosis?",
         key=("Hodgkin lymphoma", "Reed-Sternberg cells mean Hodgkin lymphoma: a B-cell lymphoma with few malignant cells among numerous immune effector cells, spreading through lymph nodes in a contiguous, orderly fashion."),
         wrong=[("Burkitt lymphoma", "Burkitt lymphoma shows the starry sky, sheets of lymphoma with pale macrophages; Reed-Sternberg cells mean Hodgkin lymphoma."),
                ("Multiple myeloma", "Multiple myeloma is a plasma cell malignancy of the marrow (CRAB: calcium, renal, anemia, bone); Reed-Sternberg cells mean Hodgkin lymphoma."),
                ("Chronic lymphocytic leukemia", "Chronic lymphocytic leukemia is sheets of small mature lymphocytes; a binucleated Reed-Sternberg cell means Hodgkin lymphoma.")]),
]

# Key positions: a fixed shuffled sequence, balanced across A-D, with no long runs.
POSITIONS = [1, 3, 0, 2, 2, 0, 3, 1, 3, 1, 0, 2, 0, 2, 1, 3, 2, 3, 1, 0, 3, 1, 0]


def build():
    assert len(POSITIONS) >= len(ITEMS)
    qs = []
    for n, it in enumerate(ITEMS):
        img = "fig-%02d.jpg" % it["fig"]
        assert os.path.exists(os.path.join(os.path.dirname(OUT), IMGDIR, img)), img
        opts = [[w, r] for w, r in it["wrong"]]
        slot = POSITIONS[n]
        opts.insert(slot, [it["key"][0], "Correct. " + it["key"][1]])
        qs.append({
            "topic": it["key"][0] if n % 2 == 0 else it["key"][0],
            "io": it["io"],
            "q": it["q"],
            "img": IMGDIR + "/" + img,
            "alt": it["alt"],
            "slide": ("Slides %s" if isinstance(it["slide"], str) else "Slide %d") % it["slide"],
            "opts": opts,
            "c": slot,
            "cite": ("%s, Slides %s" if isinstance(it["slide"], str) else "%s, Slide %d") % (it["deck"], it["slide"]),
        })
    return qs


def main():
    qs = build()
    html = render(
        title="Smear &amp; Biopsy Picture Quiz | CMS I Exam 8",
        h1="Smear &amp; Biopsy Picture Quiz",
        sub="Clinical Medicine and Surgery I &middot; Exam 8 &middot; Hematology",
        pill="%d questions &middot; 14 pictures" % len(qs),
        chips=["Red cell findings", "Leukemias &amp; myeloid neoplasms", "Lymphomas"],
        intro="The smear and biopsy pictures from the hematology decks, one at a time. "
              "Name the finding (schistocytes, Auer rods, Reed-Sternberg cells and the rest), "
              "then what it points to. Tap any picture to enlarge it.",
        questions=qs,
        already_converted=True,
        navy="#46491c", indigo="#717533", gold="#c9962a", ice="#f8f8ee",
    )
    open(OUT, "w", encoding="utf-8").write(html)
    pos = [0] * 4
    for q in qs:
        pos[q["c"]] += 1
    print("wrote %s: %d questions; key positions A/B/C/D %s"
          % (os.path.basename(OUT), len(qs), "/".join(map(str, pos))))
    # length check: key vs mean distractor length
    for i, q in enumerate(qs):
        k = len(q["opts"][q["c"]][0])
        others = [len(o[0]) for j, o in enumerate(q["opts"]) if j != q["c"]]
        if k > max(others) and k > 1.3 * (sum(others) / 3):
            print("  longest-key warning Q%d: %s" % (i + 1, q["opts"][q["c"]][0]))


if __name__ == "__main__":
    main()
