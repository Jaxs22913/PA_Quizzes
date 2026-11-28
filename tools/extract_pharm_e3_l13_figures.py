#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Pull the Lecture 13 (Oncology) figures for the Pharmacology I Exam 3 guide.

Deck: "Oncology Jax Pharmacology.pptx" (85 slides; Adam Wood, Pharm.D., DABAT). Every slide was rendered at 1920 px
(Keynote PDF export, PyMuPDF) and viewed. Slide images are cleared for use provided the slide is cited. File names are
numbered (l13-fig-NN.jpg) so a name never states what the picture teaches.

TAKEN (file in "Pharmacology I Exam 3/pharm-e3-images/", slide, why):
  l13-fig-01.jpg   6   the functional capabilities (hallmarks) of cancerous cells.
  l13-fig-02.jpg   12  Gompertzian growth with surgery and repeated chemotherapy cycles (the same graph as slides 9 and 10,
                       shown once at its largest).
  l13-fig-03.jpg   15  the cell cycle with the drug classes placed in their phases (and the phase-nonspecific list).
  l13-fig-04.jpg   21  targeted therapy: growth factor receptors, tyrosine kinase inhibitors and the signaling pathway.
  l13-fig-05.jpg   27  where each antineoplastic group acts, from purine synthesis to microtubules.
  l13-fig-06.jpg   31  the folate cycle: methotrexate blocks dihydrofolate reductase, fluorouracil thymidylate synthetase.
  l13-fig-07.jpg   38  microtubule binding sites (vinblastine, colchicine, paclitaxel).
  l13-fig-08.jpg   39  topoisomerase I and II, the drug-trapped complex and cell death.
  l13-fig-09.jpg   41  doxorubicin intercalating into DNA (only this picture of the slide's three).
  l13-fig-10.jpg   47  platinum inter-strand cross-links and intra-strand adducts at N7-guanine.
  l13-fig-11.jpg   64  receptor tyrosine kinase activation (dimerization, phosphorylation, relay proteins).
  l13-fig-12.jpg   81  hematopoiesis and the growth factors behind each line (why counts fall at different times).

LEFT OUT: slide 20 (a chemotherapy protocol sheet printed with doses) and slide 83 (the emetogenic table, printed with
doses); slide 46 (the Gliadel wafer label prints a dose; the surgical photograph adds nothing); slide 41's daunorubicin
vial (its label prints a strength) and chemical structure; slide 44 (the mustard gas poster: history, described in text);
slides 9 and 10 (duplicates of 12); slide 65 (the epidermal growth factor receptor cascade, a journal figure dense with
pathway names nobody is asked); the chemical structures (29, 30, 32, 33, 36 and the hormonal drug slides) and the plant
photographs (36, 37, 40). NO DOSES appear in any picture taken.

    python3 tools/extract_pharm_e3_l13_figures.py
"""
import os, sys
from pptx import Presentation

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from extract_pharm_e3_l9_figures import INBOX, slide_blobs, picture, save  # noqa: E402

DECK = os.path.join(INBOX, "Oncology Jax Pharmacology.pptx")


def main():
    assert os.path.exists(DECK), "deck not found: %s" % DECK
    prs = Presentation(DECK)

    def one(n, size=None):
        p = slide_blobs(prs, n)
        if size:
            p = [t for t in p if t[2].image.size == size]
        assert len(p) == 1, "slide %d: expected one picture, found %d" % (n, len(p))
        b, _, s = p[0]
        return picture(b, s)

    save(one(6), "l13-fig-01.jpg", 92)
    save(one(12), "l13-fig-02.jpg")
    save(one(15), "l13-fig-03.jpg", 92)
    save(one(21), "l13-fig-04.jpg", 92)
    save(one(27), "l13-fig-05.jpg", 92)
    save(one(31), "l13-fig-06.jpg")
    save(one(38), "l13-fig-07.jpg")
    save(one(39), "l13-fig-08.jpg", 84)
    save(one(41, (500, 188)), "l13-fig-09.jpg", 92)
    save(one(47), "l13-fig-10.jpg")
    save(one(64), "l13-fig-11.jpg", 92)
    save(one(81), "l13-fig-12.jpg", 92)


if __name__ == "__main__":
    main()
