#!/usr/bin/env python3
"""Write the Lecture 19 (RNA Viruses of Medical Importance, Dr. Fair) QUIZ pictures into
"Microbiology Exam 3/micro-exam-3-quiz-images/".

Quiz pictures get NEUTRAL, numbered file names (l19-fig-01.jpg ...; memory quiz_image_filenames): a picture opened
on its own must never name its answer. Numbers follow slide order and are fixed here. The study guide keeps its own
descriptive copies (micro-exam-3-study-guide-images/). Same machinery as tools/extract_micro_l18_quiz_images.py.

QUIZ images carry NO label that names the answer, so each is the whole picture when it has no such text, or a crop:
    slide  10  the antigenic-shift drawing (duck and human viruses into a pig); the copyright line cropped off; the
               drawing's own labels (duck / human influenza virus, HA, NA) stay, the slide's title does not
    slide  17  the four electron micrographs, A-D (letters and a scale bar only)
    slide  20  panel (a), the multinucleate giant cell micrograph; the "Nuclei" / "Giant cell" labels cropped off
               (leader lines remain)
    slide  23  the child with swollen cheeks; the copyright and credit lines cropped off
    slide  26  panel (a), the inside of the cheek; the "Koplik's spots" label cropped off (arrows remain)
    slide  26  panel (b), the red rash on the back; the credit line cropped off
    slide  32  panel (a), the false-color micrograph of one virion; the copyright line cropped off
    slide  32  panel (b), the drawing of the bullet-shaped virion (labels: glycoprotein spikes, matrix protein,
               nucleocapsid)
    slide  40  the coronavirus drawing; the "SARS-CoV-2" title under it cropped off (part labels stay)
    slide  68  panel (a) and (b), the icosahedral capsid drawing (labels: capsid, RNA core) and the micrograph; the
               copyright and credit lines cropped off
    slide  84  panel (b), the brain tissue with vacuoles; the "Spongiform lesions" / "Neuron" / "Glial cells" labels
               cropped off (leader-line tips remain)
Each crop box was read off the original pixels (a 50-pixel grid laid over each picture) and the result viewed.

    python3 tools/extract_micro_l19_quiz_images.py --all   # BEFORE partitioning: the partition checks every pool picture
    python3 tools/extract_micro_l19_quiz_images.py         # AFTER rendering: writes the shipped pictures, prunes the rest
"""
import io, os
from pptx import Presentation
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
DECK = os.path.expanduser("~/Desktop/PA Quizzes/Semester 2/Microbiology Inbox/Exam 3/"
                          "PAJ5200.RNA viruses of Medical importance.pptx")
OUT = os.path.join(ROOT, "Microbiology Exam 3", "micro-exam-3-quiz-images")

# (slide, picture number on the slide in shape-tree order counting group members and placeholders,
#  crop box on the original pixels or None, name)
JOBS = [
    (10, 1, (0, 14, 346, 600), "l19-fig-01.jpg"),
    (17, 1, None, "l19-fig-02.jpg"),
    (20, 1, (0, 60, 345, 525), "l19-fig-03.jpg"),
    (23, 1, (0, 26, 592, 872), "l19-fig-04.jpg"),
    (26, 1, (55, 20, 300, 335), "l19-fig-05.jpg"),
    (26, 1, (58, 390, 372, 862), "l19-fig-06.jpg"),
    (32, 1, (0, 14, 405, 548), "l19-fig-07.jpg"),
    (32, 1, (425, 12, 800, 545), "l19-fig-08.jpg"),
    (40, 1, (0, 0, 1800, 1125), "l19-fig-09.jpg"),
    (68, 1, (0, 12, 401, 560), "l19-fig-10.jpg"),
    (84, 1, (622, 72, 1196, 378), "l19-fig-11.jpg"),
]
MAXW = 600


def pictures(shapes):
    """Pictures, picture placeholders and grouped pictures, in shape-tree order."""
    from pptx.enum.shapes import MSO_SHAPE_TYPE
    for sh in shapes:
        if sh.shape_type == MSO_SHAPE_TYPE.GROUP:
            yield from pictures(sh.shapes)
            continue
        try:
            sh.image
        except Exception:
            continue
        yield sh


def main(out=OUT, only=None):
    prs = Presentation(DECK)
    os.makedirs(out, exist_ok=True)
    for n, k, box, name in JOBS:
        if only and name not in only:
            continue
        pics = list(pictures(prs.slides[n - 1].shapes))
        assert len(pics) >= k, "slide %d has %d picture(s)" % (n, len(pics))
        im = Image.open(io.BytesIO(pics[k - 1].image.blob)).convert("RGB")
        if box:
            im = im.crop(box)
        if im.width > MAXW:
            im = im.resize((MAXW, round(im.height * MAXW / im.width)), Image.LANCZOS)
        im.save(os.path.join(out, name), quality=85)
        print("wrote %-15s %dx%d  (slide %d, picture %d)" % (name, im.width, im.height, n, k))


def shipped():
    """The picture files the shipped Set 2 uses (tools/micro_l19_sets.json); the other numbers stay reserved for the
    held masters, so a plain run writes only what the quizzes show."""
    import json
    sets = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "micro_l19_sets.json")))
    keep = {os.path.basename(q["img"]) for qs in sets.values() for q in qs if q.get("img")}
    # the Exam 3 master exams (tools/micro_e3_masters_partition.py) may show a reserved picture too
    m = os.path.join(ROOT, "Microbiology Exam 3", "master-exams.json")
    if os.path.exists(m):
        keep |= {os.path.basename(q["img"]) for qs in json.load(open(m)).values() for q in qs
                 if q.get("img") and os.path.basename(q["img"]).startswith("l19-fig-")}
    return keep


if __name__ == "__main__":
    import sys
    if "--all" in sys.argv:          # every candidate picture (for the masters' partition)
        main(OUT)
    else:
        out = sys.argv[1] if len(sys.argv) > 1 else OUT
        keep = shipped()
        main(out, only=keep)
        for f in sorted(os.listdir(out)):        # prune the --all extras, so the public repo holds only shown pictures
            if f.startswith("l19-fig-") and f not in keep:
                os.remove(os.path.join(out, f))
                print("removed", f, "(not in the shipped sets)")
