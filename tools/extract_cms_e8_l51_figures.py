#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Pull the Lecture 51 (Transfusion Therapy, Dr. Matt Ward) figures for the CMS I Exam 8 study guide.

    python3 tools/extract_cms_e8_l51_figures.py

Deck: "Transfusion_Therapy.pptx" (51 slides), the plain deck. The narrated deck cited in the guide
("Transfusion_Therapy_110_Minutes_With_Speaker_Notes.pptx", 52 slides) is the same deck with a webcam video of the
presenter on every slide but 2, 3, 6 and 19; its slides 1-49 are the plain deck's slides 1-49, so the figures are
taken from the plain deck's picture blobs. The presenter thumbnail is a video object, not a picture, so no blob here
contains it. Slide images are cleared for use provided the slide is cited; every figure in
tools/cms_e8_guide/l51.html carries its slide number (narrated-deck numbering). Every slide was viewed at 1920 px
before choosing. Pictures are the deck's own picture blobs, cropped as the slide crops them, transparency flattened
onto white.

Taken:
  slide 4   centrifuged blood tube: plasma, buffy coat (leukocytes and platelets), erythrocytes (also the corner
            picture on slide 20, same blob)
  slide 8   packed red blood cell unit in a hand
  slide 20  platelet unit (yellow bag)
  slide 25  fresh frozen plasma unit
  slide 29  production of cryoprecipitate: centrifuge, extract plasma, satellite bag, snap freeze, the bag diagrams
  slide 49  two chest radiographs (A) and (B) of transfusion-related acute lung injury; the slide crops the printed
            caption off the bottom and so does this

Held as HTML tables in the guide (text on the slide): 16 (blood types), 33 (indications and cautions), 48 (reaction
clues), 51 (risk and prognosis); the slide-22 and slide-9 thresholds and the slide-35 definition are bullets.

Left out:
  slides 1-3, 6, 7, 19, 24, 28, 34, 39, 52  title, objective and divider slides
  slide 4   second picture (a stock advertisement banner for centrifuged blood, text "GOOD WORK PERFORMANCE")
  slide 16  background photograph behind the blood-type table
  slide 30  Indonesian-labeled component picture ("Komponen darah dan kegunaan"); slide 29 says the same in English
  slide 47  background photograph behind the TRALI text
"""
import io, os
from PIL import Image
from pptx import Presentation
from pptx.enum.shapes import MSO_SHAPE_TYPE

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
DECK = os.path.expanduser("~/Desktop/PA Quizzes/Semester 2/Clinical Medicine and Surgery I Inbox/Exam 8/"
                          "Transfusion_Therapy.pptx")
OUT = os.path.join(ROOT, "Clinical Medicine and Surgery I Exam 8", "cms-e8-images")
MAXW = 1400
MAXH = 1100

# (slide, picture shape id, output name, extra crop box in blob pixels or None)
FIGS = [
    (4, 1026, "l51-s004-centrifuged-blood-tube.jpg", None),
    (8, 7, "l51-s008-red-cell-unit.jpg", None),
    (20, 7, "l51-s020-platelet-unit.jpg", None),
    (25, 7, "l51-s025-plasma-unit.jpg", None),
    (29, 2050, "l51-s029-cryoprecipitate-production.jpg", None),
    (49, 5, "l51-s049-chest-radiographs.jpg", None),
]


def walk(shapes):
    for sh in shapes:
        if sh.shape_type == MSO_SHAPE_TYPE.GROUP:
            yield from walk(sh.shapes)
        else:
            yield sh


def flatten(im):
    if im.mode in ("RGBA", "LA", "P"):
        im = im.convert("RGBA")
        bg = Image.new("RGB", im.size, (255, 255, 255))
        bg.paste(im, mask=im.split()[3])
        return bg
    return im.convert("RGB")


def picture(slide, n, shape_id):
    for sh in walk(slide.shapes):
        if sh.shape_id == shape_id:
            im = flatten(Image.open(io.BytesIO(sh.image.blob)))
            w, h = im.size
            cl, ct = max(sh.crop_left, 0), max(sh.crop_top, 0)
            cr, cb = max(sh.crop_right, 0), max(sh.crop_bottom, 0)
            return im.crop((round(cl * w), round(ct * h), w - round(cr * w), h - round(cb * h)))
    raise SystemExit("slide %d: no picture with shape id %s" % (n, shape_id))


def save(im, name):
    if im.width > MAXW:
        im = im.resize((MAXW, round(im.height * MAXW / im.width)), Image.LANCZOS)
    if im.height > MAXH:
        im = im.resize((round(im.width * MAXH / im.height), MAXH), Image.LANCZOS)
    path = os.path.join(OUT, name)
    if name.endswith(".png"):
        im.save(path, optimize=True)
    else:
        im.save(path, quality=88, optimize=True, progressive=True)
    print("%-44s %4dx%-4d %6.1f KB" % (name, im.width, im.height, os.path.getsize(path) / 1024))


def main():
    os.makedirs(OUT, exist_ok=True)
    slides = list(Presentation(DECK).slides)
    for n, sid, name, box in FIGS:
        im = picture(slides[n - 1], n, sid)
        if box:
            im = im.crop(box)
        save(im, name)


if __name__ == "__main__":
    main()
