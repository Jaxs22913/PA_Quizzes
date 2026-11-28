#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Pull the Lecture 12 (Hematologic Medications) figures for the Pharmacology I Exam 3 guide.

Deck: "Hematologic Medications.pptx" (67 slides; Adam Wood, Pharm.D., DABAT). Every slide was rendered at 1920 px
(Keynote PDF export, PyMuPDF) and viewed, and every picture in the deck was looked at full size. Slide images are
cleared for use provided the slide is cited. File names are numbered (l12-fig-NN.jpg) and never state an answer.

TAKEN (file, slide, why):
  l12-fig-01.jpg   5    the four steps of hemostasis (vasospasm, platelet plug, fibrin clot, fibrinolysis).
  l12-fig-02.jpg   10   platelet adhesion, activation and aggregation (von Willebrand factor, glycoprotein IIb/IIIa,
                        fibrinogen bridges).
  l12-fig-03.jpg   13   the platelet agonists and where aspirin, clopidogrel and the glycoprotein IIb/IIIa receptor
                        antagonists act (the original picture; the slide's added text labels are in the caption).
  l12-fig-04.jpg   14   platelets before and after activation (two micrographs, side by side).
  l12-fig-05.jpg   17   the cyclooxygenase pathway (embedded drawing, a vector EMF: drawn with tools/emf_render.py).
  l12-fig-06.jpg   31   the coagulation cascade with the natural anticoagulants (EMF; slide 30 is the same cascade
                        without them, so it is shown once).
  l12-fig-07.jpg   34+40 unfractionated heparin beside low molecular weight heparin (two slides, joined).
  l12-fig-08.jpg   45   the vitamin K cycle and the step warfarin blocks.
  l12-fig-09.jpg   49   the vitamin K food list (patient education).

LEFT OUT: slide 9 (a stock micrograph of a clot: decorative), slide 16 (duplicate of 13), slides 23, 27, 28, 32 and
44 (chemical structures), slide 30 (shown as 31). No picture in this deck shows a dose (the 160 mg aspirin figure on
slide 15 is slide text, left out of the guide).

    python3 tools/extract_pharm_e3_l12_figures.py
"""
import os, sys
from pptx import Presentation

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from extract_pharm_e3_l9_figures import INBOX, slide_blobs, slide_ole_emf, picture, side_by_side, save  # noqa: E402

DECK = os.path.join(INBOX, "Hematologic Medications.pptx")


def main():
    from emf_render import emf_to_image
    assert os.path.exists(DECK), "deck not found: %s" % DECK
    prs = Presentation(DECK)

    def pics(n, count):
        p = slide_blobs(prs, n)
        assert len(p) == count, "slide %d: expected %d pictures, found %d" % (n, count, len(p))
        return [picture(b, s) for b, _, s in p]

    save(pics(5, 1)[0], "l12-fig-01.jpg")
    save(pics(10, 1)[0], "l12-fig-02.jpg", 90)
    save(pics(13, 1)[0], "l12-fig-03.jpg", 90)
    save(side_by_side(pics(14, 2)), "l12-fig-04.jpg", 84)
    save(emf_to_image(slide_ole_emf(DECK, 17), 1400), "l12-fig-05.jpg", 90)
    save(emf_to_image(slide_ole_emf(DECK, 31), 1200), "l12-fig-06.jpg", 90)
    save(side_by_side([pics(34, 1)[0], pics(40, 1)[0]]), "l12-fig-07.jpg", 86)
    im = pics(45, 1)[0]
    save(im.resize((im.width * 2, im.height * 2)), "l12-fig-08.jpg", 90)
    save(pics(49, 1)[0], "l12-fig-09.jpg", 90)


if __name__ == "__main__":
    main()
