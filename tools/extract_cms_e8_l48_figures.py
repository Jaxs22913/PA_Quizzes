#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Pull the Lecture 48 (Disorders of Hemostasis and Thrombosis) figures for the CMS I Exam 8 study guide.

    python3 tools/extract_cms_e8_l48_figures.py

Deck: "CMS I - Disorders of Hemostasis & Thrombosis - Shah Fall 2024sv (1).pptx" (110 slides; the file name carries
Prof. Shah's name, slide 1 says "Lecture reviewed by Luis Feliciano, MS, MPAS, PA-C"). There is NO recording.
Every slide was viewed at 1920 px before choosing. Slide images are cleared for use provided the slide is cited
(memory media_asset_licensing); every figure in tools/cms_e8_guide/l48.html carries its slide number. All figures
are the deck's own picture blobs (cropped as the slide crops them, transparency flattened onto white). File
names are numbered by slide and never state what the picture shows as an answer.

Taken:
  slides 7, 8  the secondary hemostasis (clotting cascade) diagram: intrinsic, extrinsic and common pathways, with the
               coagulation-disorder key (hemophilia A, B, C, von Willebrand disease, vitamin K deficiency). The same
               picture blob is on both slides (slide 7 crops its top), so one file, taken from slide 8 (the full view)
  slide 23     the immune thrombocytopenia treatment algorithm (picture; it prints doses and schedules, which the
               guide's text and the questions do not use: agent names only)
  slide 31     four peripheral blood smear pictures. The slide's only caption is "Peripheral Blood Cells"; the first
               has its own cell labels, the other three carry no labels on the slide (the last has red and black
               arrows with no key)
  slide 33     smear with four cells lettered a to d (slide title: "Polychromasia, Reticulocyte, and Nucleated Red
               Blood Cells"; the slide gives no key for the letters)
  slide 41     the heparin-induced thrombocytopenia 4 T's score table (a picture on the slide; also an HTML table)
  slide 55     the smear on the DIC diagnosis slide (no caption on the slide)
  slide 71     two knees, under the bullet "Hemarthroses"
  slide 72     a swollen knee (no caption on the slide)
  slide 74     the three-pathway coagulation diagram with its factor key (hemophilia laboratory slide)
  slide 87     the factor V Leiden overview diagram: contact activation, tissue factor and common pathways with active
               protein C, protein S, thrombomodulin, antithrombin and tissue factor pathway inhibitor

Left out:
  slides 1-4, 20, 24, 37, 46, 58, 64, 69, 79, 84, 86, 92, 97, 100, 105, 110  title, objective, divider and reference slides
  slide 1   stock picture on the title slide
  slide 13  the complete blood count "fishbone" (WBC, Hbg, HCT, Plt) shorthand diagram; nothing it adds
  slide 45  cartoon picture on the heparin-induced thrombocytopenia section (copyrighted cartoon; adds nothing)
"""
import io, os
from PIL import Image
from pptx import Presentation
from pptx.enum.shapes import MSO_SHAPE_TYPE

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
DECK = os.path.expanduser("~/Desktop/PA Quizzes/Semester 2/Clinical Medicine and Surgery I Inbox/Exam 8/"
                          "CMS I - Disorders of Hemostasis & Thrombosis - Shah Fall 2024sv (1).pptx")
OUT = os.path.join(ROOT, "Clinical Medicine and Surgery I Exam 8", "cms-e8-images")
MAXW = 1400
MAXH = 1100

# (slide, picture shape id, output name)
FIGS = [
    (8, 6, "l48-s008-clotting-cascade.png"),
    (23, 4, "l48-s023-itp-treatment-algorithm.png"),
    (31, 4, "l48-s031-smear-1-labeled-cells.jpg"),
    (31, 5, "l48-s031-smear-2.jpg"),
    (31, 6, "l48-s031-smear-3.jpg"),
    (31, 7, "l48-s031-smear-4-arrows.jpg"),
    (33, 4, "l48-s033-smear-lettered-cells.jpg"),
    (41, 6, "l48-s041-4ts-score-table.png"),
    (55, 4, "l48-s055-diagnosis-smear.jpg"),
    (71, 4, "l48-s071-knees.jpg"),
    (72, 2, "l48-s072-swollen-knee.jpg"),
    (74, 6, "l48-s074-three-pathways.png"),
    (87, 4, "l48-s087-factor-v-pathways.png"),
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
            l, t = round(sh.crop_left * w), round(sh.crop_top * h)
            r, b = w - round(sh.crop_right * w), h - round(sh.crop_bottom * h)
            return im.crop((max(l, 0), max(t, 0), min(r, w), min(b, h)))
    raise SystemExit("slide %d: no picture with shape id %s" % (n, shape_id))


def save(im, name):
    if im.width > MAXW:
        im = im.resize((MAXW, round(im.height * MAXW / im.width)), Image.LANCZOS)
    if im.height > MAXH:
        im = im.resize((round(im.width * MAXH / im.height), MAXH), Image.LANCZOS)
    path = os.path.join(OUT, name)
    if name.endswith(".png"):  # line art and tables: a 128-color palette keeps it small and sharp
        im.convert("P", palette=Image.ADAPTIVE, colors=128).save(path, optimize=True)
    else:
        im.save(path, quality=85, optimize=True, progressive=True)
    print("%-44s %4dx%-4d %6.1f KB" % (name, im.width, im.height, os.path.getsize(path) / 1024))
    return im.size


def main():
    os.makedirs(OUT, exist_ok=True)
    slides = list(Presentation(DECK).slides)
    for n, sid, name in FIGS:
        save(picture(slides[n - 1], n, sid), name)


if __name__ == "__main__":
    main()
