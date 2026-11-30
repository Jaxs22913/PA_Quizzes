#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""PDM I Exam 4 "blocked label" image quizzes (Jaxon, 2026-11-30: "Make image quizzes
blocking out stuff for the PDM test tmr, like chest xray, etc.").

Every labeled picture in the Pulmonary Imaging, POCUS and Pulmonary Function Testing
decks was rendered (Keynote PDF export, PyMuPDF 1920 px) and its burned-in or overlaid
label text located with macOS Vision OCR. For each image chosen below, EVERY label is
covered with a gray block and ONE block is highlighted yellow with a "?": the question
asks which label it hides. The leader lines and arrows stay visible, so the picture
itself has to be read. The key is the slide's own label text (spelling normalised to
US spelling and abbreviations expanded); distractors are other labels from the same
picture, chosen closest in length to the key.

Inputs (outside the repo, the decks are not public): --work DIR holding
  png/<deck>-sNNN.png   slide renders     ocr.json   Vision OCR lines per slide
Outputs: three quiz pages + numbered images in pdm-exam-4-label-quiz-images/.

Left out on purpose: slides whose labels are a numbered legend (imaging 38, 58),
diagrams with unreadably small labels (imaging 42 diagram, 71), slide 80 (captions
under the films, not on them), and duplicate views (POCUS 35 = 54).
"""
import argparse
import json
import os
import sys

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(HERE, "quiz-template"))
from render import render  # noqa: E402

FOLDER = os.path.join(ROOT, "Principles of Diagnostic Medicine I Exam 4")
IMGDIR = "pdm-exam-4-label-quiz-images"
DECK = {"imaging": "17. Pulmonary Imaging - Prof. Fowler (GUEST).pptx",
        "pocus": "POCUS basics 2026.pptx",
        "pft": "Pulmonary Function Testing - Prof. Fowler.pptx"}

# slide key -> picture description, labels {name: [OCR line indices]}, ask [names],
# also [extra OCR line indices to hide], extra_boxes [(x0,y0,x1,y1) fractions of the
# slide] for text OCR missed.
SLIDES = {
    # ---------------- Pulmonary Imaging ----------------
    "imaging-s041": dict(desc="PA chest radiograph", labels={
        "Apex of lung": [0], "First rib": [1], "Trachea": [2], "Tracheal bifurcation": [3],
        "Superior vena cava": [4], "Thoracic vertebrae": [5], "Right atrium border": [6],
        "Right cardiophrenic angle": [7, 8], "Inferior vena cava": [9],
        "Right hemidiaphragm": [10], "Right costophrenic angle": [11, 12], "Clavicle": [14],
        "Aortic arch": [15], "Descending aorta": [16], "Pulmonary trunk": [17],
        "Pulmonary markings": [18], "Left atrium border": [19], "Heart": [20],
        "Left ventricle border": [21], "Left cardiophrenic angle": [22, 23],
        "Left hemidiaphragm": [24], "Left costophrenic angle": [25, 26],
        "Gas in stomach": [27]},
        ask=["Apex of lung", "Trachea", "Tracheal bifurcation", "Superior vena cava",
             "Right atrium border", "Right costophrenic angle", "Aortic arch",
             "Pulmonary trunk", "Left atrium border", "Left ventricle border",
             "Left hemidiaphragm", "Gas in stomach", "Clavicle", "Inferior vena cava"]),
    "imaging-s040": dict(desc="PA chest radiograph (hand-labeled)", labels={
        "Clavicle": [0], "Anterior ribs": [2, 3], "Right hilum": [5], "Posterior ribs": [6, 7],
        "Cardiophrenic angle": [8], "Right hemidiaphragm": [9], "Liver": [10],
        "Spinous processes": [12, 13], "Trachea": [14], "Aortic knob": [15],
        "Carina": [17], "Pulmonary artery": [18, 19], "Left hilum": [20], "Right atrium": [21],
        "Left atrium": [22], "Para-aortic line": [23, 24], "Right ventricle": [25],
        "Left ventricle": [26], "Costophrenic angle": [27, 28], "Left hemidiaphragm": [29],
        "Gastric bubble": [30, 31]},
        ask=["Aortic knob", "Carina", "Right hilum", "Left hilum", "Para-aortic line",
             "Gastric bubble", "Spinous processes", "Anterior ribs", "Posterior ribs"],
        also=[16], extra_boxes=[]),
    "imaging-s039": dict(desc="lateral chest radiograph", labels={
        "Pulmonary artery": [0, 1], "Right ventricle": [2, 3], "Trachea": [5],
        "Aortic arch": [6], "Left ventricle": [7, 8]},
        ask=["Pulmonary artery", "Right ventricle", "Trachea", "Aortic arch", "Left ventricle"]),
    "imaging-s027": dict(desc="PA chest radiograph with the outlines drawn", labels={
        "Manubrium": [0], "Superior vena cava": [1], "Aortic arch": [2],
        "Right main bronchus": [3, 4], "Horizontal fissure": [5, 6], "Right atrium": [7],
        "Right oblique fissure": [8, 9], "Inferior vena cava": [10, 11],
        "Pulmonary trunk": [12, 13], "Left main bronchus": [14, 15], "Left atrium": [16],
        "Left ventricle": [17, 18], "Left oblique fissure": [19, 20],
        "Diaphragm / liver": [21, 22], "Gastric bubble": [23], "Diaphragm": [24],
        "Left costophrenic angle": [25, 26]},
        ask=["Manubrium", "Right main bronchus", "Horizontal fissure", "Left oblique fissure",
             "Pulmonary trunk", "Left main bronchus", "Left atrium", "Inferior vena cava"]),
    "imaging-s082": dict(desc="chest radiograph in heart failure", labels={
        "Pleural effusion": [0, 1], "Cephalization of vessels": [2, 3],
        "Kerley B lines": [4], "Increased cardiothoracic ratio": [5]},
        ask=["Pleural effusion", "Cephalization of vessels", "Kerley B lines",
             "Increased cardiothoracic ratio"]),
    "imaging-s068": dict(desc="axial chest magnetic resonance image", labels={
        "Body of sternum": [0], "Superior vena cava": [1], "Pectoralis major muscle": [2],
        "Ascending aorta": [3], "Pulmonary trunk": [4], "Left lung": [5], "Ribs": [6, 13],
        "Latissimus dorsi": [7], "Right main bronchus": [8], "Right pulmonary artery": [9],
        "Azygos vein": [10], "Spinal cord": [11], "Vertebral body": [12],
        "Serratus anterior muscle": [14], "Left main bronchus": [15], "Descending aorta": [16],
        "Esophagus": [17]},
        ask=["Ascending aorta", "Pulmonary trunk", "Descending aorta", "Right main bronchus",
             "Left main bronchus", "Azygos vein", "Superior vena cava", "Esophagus",
             "Right pulmonary artery"]),
    "imaging-s069": dict(desc="axial chest magnetic resonance image", labels={
        "Superior vena cava": [0], "Pectoralis minor muscle": [1], "Pectoralis major muscle": [2],
        "Body of sternum": [3], "Arch of aorta": [4], "Left lung": [5], "Axillary vein": [6],
        "Humerus": [7], "Latissimus dorsi": [8], "Scapula": [9], "Infraspinatus muscle": [10],
        "Subscapularis muscle": [11], "Trachea": [12], "Spinal cord": [13],
        "Trapezius muscle": [14], "Ribs": [15], "Left subclavian artery": [16],
        "Esophagus": [17], "Intervertebral disc": [18]},
        ask=["Arch of aorta", "Trachea", "Esophagus", "Left subclavian artery", "Scapula"]),
    "imaging-s074": dict(desc="axial computed tomography of the pulmonary arteries", labels={
        "Left pulmonary artery": [2, 6], "Main pulmonary artery": [3, 4, 5],
        "Descending aorta": [7], "Ascending aorta": [12], "Right pulmonary artery": [13, 14],
        "Right bronchus": [15]},
        ask=["Left pulmonary artery", "Main pulmonary artery", "Descending aorta",
             "Ascending aorta", "Right pulmonary artery", "Right bronchus"]),
    "imaging-s059": dict(desc="axial computed tomography at the lung apices", labels={
        "Right subclavian artery": [0, 1, 2], "Right common carotid artery": [3, 4, 5],
        "Left common carotid artery": [6, 7, 8], "Left subclavian artery": [9, 10, 11],
        "Right lung apex": [12, 13], "Left lung apex": [14, 15], "Esophagus": [16],
        "Trachea": [17]},
        ask=["Right subclavian artery", "Right common carotid artery", "Left common carotid artery",
             "Left subclavian artery", "Right lung apex", "Esophagus", "Trachea"], also=[0, 9],
        extra_boxes=[(0.684, 0.356, 0.705, 0.390), (0.752, 0.350, 0.773, 0.382)]),
    "imaging-s015": dict(desc="frontal skull radiograph", labels={
        "Frontal sinus": [1, 2], "Ethmoid sinuses": [3, 4], "Maxillary sinus": [5, 6],
        "Sphenoid sinus": [7], "Mastoid air cells": [8, 9]},
        ask=["Frontal sinus", "Ethmoid sinuses", "Maxillary sinus", "Sphenoid sinus",
             "Mastoid air cells"], ask_box={"Frontal sinus": 1, "Ethmoid sinuses": 3,
                                            "Maxillary sinus": 5, "Mastoid air cells": 8}),
    "imaging-s020": dict(desc="laryngoscopy view", labels={
        "Epiglottis": [0], "Arytenoid cartilages": [1, 2], "Vallecula": [3],
        "Vocal cords": [4, 5], "Aryepiglottic fold": [6, 7]},
        ask=["Epiglottis", "Arytenoid cartilages", "Vallecula", "Vocal cords",
             "Aryepiglottic fold"]),
    "imaging-s047": dict(desc="lung ultrasound between two ribs", labels={
        "Rib": [0, 6], "Acoustic shadow": [1, 7], "Subcutaneous tissue": [2],
        "Chest wall musculature": [3], "Pleural line": [4], "Lung parenchyma": [5]},
        ask=["Rib", "Acoustic shadow", "Subcutaneous tissue", "Chest wall musculature",
             "Pleural line", "Lung parenchyma"], ask_box={"Rib": 0, "Acoustic shadow": 1}),
    # ---------------- POCUS ----------------
    "pocus-s014": dict(desc="ultrasound", labels={
        "Rib": [0], "Free fluid in Morison's pouch": [1, 2, 3], "Pleural line": [4, 5],
        "Liver": [6], "A lines": [7], "Kidney": [8]},
        ask=["Rib", "Free fluid in Morison's pouch", "Pleural line", "Liver", "A lines", "Kidney"],
        also=[9]),
    "pocus-s022": dict(desc="normal lung ultrasound", labels={
        "Skin and muscle": [1], "Rib": [2], "Pleura": [3], "A lines": [4],
        "Acoustic shadow": [5]},
        ask=["Skin and muscle", "Rib", "Pleura", "A lines", "Acoustic shadow"], also=[0]),
    "pocus-s026": dict(desc="lung ultrasound in B-mode and M-mode", labels={
        "Ocean": [15], "Pleural line": [16], "Sand on the beach": [19, 20],
        "Skin": [13], "Muscle": [14], "Lung artifact": [18]},
        ask=["Ocean", "Pleural line", "Sand on the beach"],
        also=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10]),
    "pocus-s030": dict(desc="parasternal long axis cardiac ultrasound", labels={
        "Left ventricle": [6], "Right ventricular outflow tract": [7], "Aorta": [8],
        "Left atrium": [9]},
        ask=["Left ventricle", "Right ventricular outflow tract", "Aorta", "Left atrium"],
        pic_of=6, crop_frac=(0.0, 0.0, 0.5, 0.47)),
    "pocus-s054": dict(desc="subxiphoid cardiac ultrasound", labels={
        "Liver": [0], "Right ventricle": [1], "Right atrium": [2], "Left atrium": [3],
        "Left ventricle": [4], "Lung": [5]},
        ask=["Liver", "Right ventricle", "Right atrium", "Left atrium", "Left ventricle", "Lung"]),
    "pocus-s036": dict(desc="apical four-chamber cardiac ultrasound", labels={
        "Right ventricle": [5], "Septum": [6], "Left ventricle": [7], "Right atrium": [8],
        "Left atrium": [9]},
        ask=["Right ventricle", "Septum", "Left ventricle", "Right atrium", "Left atrium"],
        pic_of=5),
    "pocus-s044": dict(desc="gallbladder ultrasound", labels={
        "Gallstone (calculus)": [8, 6], "Liver": [7], "Gallbladder": [9],
        "Posterior acoustic shadow": [12], "Pericholecystic fluid": [17, 24], "Bowel": [18],
        "Shadow from bowel": [21, 22, 23], "Inferior vena cava": [25]},
        ask=["Gallstone (calculus)", "Liver", "Gallbladder", "Posterior acoustic shadow",
             "Pericholecystic fluid", "Bowel"], also=[24], grow_down={24: 1.4},
        ask_box={"Gallstone (calculus)": 8, "Pericholecystic fluid": 17}),
    "pocus-s046": dict(desc="transverse abdominal ultrasound", labels={
        "Gallbladder": [4], "Aorta": [5], "Inferior vena cava": [6],
        "Vertebral body shadow": [7, 8, 9]},
        ask=["Gallbladder", "Aorta", "Inferior vena cava", "Vertebral body shadow"]),
    "pocus-s050": dict(desc="FAST examination probe positions", labels={
        "Right anterior chest": [0], "Left anterior chest": [3], "Right upper quadrant": [5],
        "Left upper quadrant": [9], "Subxiphoid / parasternal long": [12], "Suprapubic": [15]},
        ask=["Right anterior chest", "Left anterior chest", "Right upper quadrant",
             "Left upper quadrant", "Subxiphoid / parasternal long", "Suprapubic"],
        also=[1, 4, 6, 7, 10, 11, 13, 14, 16]),
    "pocus-s052": dict(desc="left upper quadrant ultrasound", labels={
        "Diaphragm": [1], "Lung (mirror artifact)": [3, 4], "Spleen": [6, 10], "Left kidney": [7, 12],
        "Free fluid": [11]},
        ask=["Diaphragm", "Lung (mirror artifact)", "Spleen", "Left kidney", "Free fluid"],
        ask_box={"Spleen": 6, "Left kidney": 7}),
    "pocus-s053": dict(desc="pelvic ultrasound", labels={
        "Bladder": [0, 3], "Uterus": [1], "Rectum": [2, 5], "Prostate": [4]},
        ask=["Bladder", "Uterus", "Rectum", "Prostate"], ask_box={"Bladder": 0, "Rectum": 2}),
    # ---------------- PFT ----------------
    "pft-s020": dict(desc="spirogram of lung volumes and capacities", labels={
        "Inspiratory reserve volume": [2, 3, 4, 5], "Tidal volume": [6, 7, 8],
        "Expiratory reserve volume": [9, 10, 11, 12], "Residual volume": [13, 14, 15, 26, 27, 28],
        "Inspiratory capacity": [16, 17, 18], "Functional residual capacity": [19, 20, 21, 22],
        "Vital capacity": [23, 24, 25], "Total lung capacity": [29, 30, 31, 32]},
        ask=["Inspiratory reserve volume", "Tidal volume", "Expiratory reserve volume",
             "Residual volume", "Inspiratory capacity", "Functional residual capacity",
             "Vital capacity", "Total lung capacity"], ask_box={"Residual volume": 13}),
    "pft-s029": dict(desc="volume-time spirogram", labels={
        "Forced vital capacity": [0], "Peak expiratory flow rate": [1],
        "Forced expiratory volume in 1 second": [5]},
        ask=["Forced vital capacity", "Peak expiratory flow rate",
             "Forced expiratory volume in 1 second"]),
    "pft-s030": dict(desc="flow-volume loop", labels={
        "Peak expiratory flow": [0], "Exhalation": [1], "Forced expiratory volume in 1 second": [4],
        "Inhalation": [9]},
        ask=["Peak expiratory flow", "Exhalation", "Forced expiratory volume in 1 second",
             "Inhalation"], crop_frac=(0.0, 0.0, 1.0, 0.58)),
    "pft-s045": dict(desc="volume-time and flow-volume patterns", labels={
        "Normal": [28], "Mild obstruction": [29, 30], "Severe obstruction": [31, 32],
        "Restriction": [33]},
        ask=["Normal", "Mild obstruction", "Severe obstruction", "Restriction"],
        also=[2, 3, 5, 6, 8, 9, 16, 17, 18, 21, 22, 23, 24, 25]),
    "pft-s044": dict(desc="flow-volume loops", labels={
        "Normal": [4], "Obstructive": [5], "Restrictive": [7]},
        ask=["Normal", "Obstructive", "Restrictive"], pool_extra=["Mixed"]),
}
LECTURE = {"imaging": ("Pulmonary Imaging", "pulmonary-imaging-label-quiz.html"),
           "pocus": ("Point-of-Care Ultrasound", "point-of-care-ultrasound-label-quiz.html"),
           "pft": ("Pulmonary Function Testing", "pulmonary-function-testing-label-quiz.html")}
EXTRA_POOL = {"pft-s029": ["Residual volume"]}


def frac_box(l):
    return (l["x"], l["y"], l["x"] + l["w"], l["y"] + l["h"])


def where(a, b):
    """Plain-words position of box b relative to box a (image directions)."""
    ax, ay = (a[0] + a[2]) / 2, (a[1] + a[3]) / 2
    bx, by = (b[0] + b[2]) / 2, (b[1] + b[3]) / 2
    v = "higher" if by < ay - 0.03 else "lower" if by > ay + 0.03 else ""
    h = "further left" if bx < ax - 0.03 else "further right" if bx > ax + 0.03 else ""
    parts = [p for p in (v, h) if p]
    return (" and ".join(parts) + " than the highlighted block") if parts else "right next to the highlighted block"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--work", required=True)
    a = ap.parse_args()
    ocr = json.load(open(os.path.join(a.work, "ocr.json")))
    os.makedirs(os.path.join(FOLDER, IMGDIR), exist_ok=True)
    font = ImageFont.truetype("/System/Library/Fonts/Supplemental/Arial Bold.ttf", 34)
    per_lec = {k: [] for k in LECTURE}
    n_img = 0
    for key, spec in SLIDES.items():
        lec, snum = key.split("-s")
        snum = int(snum)
        rec = ocr[key]
        lines = rec["labels"]
        im0 = Image.open(os.path.join(a.work, "png", key + ".png")).convert("RGB")
        W, H = im0.size
        pics = rec["pics"]

        def pic_index(fb):
            cx, cy = (fb[0] + fb[2]) / 2, (fb[1] + fb[3]) / 2
            for i, (px, py, pw, ph) in enumerate(pics):
                if px <= cx <= px + pw and py <= cy <= py + ph:
                    return i
            return 0

        label_boxes = {}
        for name, idx in spec["labels"].items():
            label_boxes[name] = [frac_box(lines[i]) for i in idx]
        hide = [frac_box(lines[i]) for idx in spec["labels"].values() for i in idx]
        for i in spec.get("also", []):
            b = frac_box(lines[i])
            g = spec.get("grow_down", {}).get(i, 0)
            hide.append((b[0], b[1], b[2], b[3] + g * (b[3] - b[1])))
        hide += list(spec.get("extra_boxes", []))
        for name in spec["ask"]:
            boxes = label_boxes[name]
            pick = spec.get("ask_box", {}).get(name)
            if pick is not None:
                tgt_lines = [frac_box(lines[pick])]
            else:
                tgt_lines = boxes
            tgt = (min(b[0] for b in tgt_lines), min(b[1] for b in tgt_lines),
                   max(b[2] for b in tgt_lines), max(b[3] for b in tgt_lines))
            pi = pic_index(tgt) if "pic_of" not in spec else pic_index(frac_box(lines[spec["pic_of"]]))
            px, py, pw, ph = pics[pi]
            # crop: the picture, grown to include every hidden box that touches it
            x0, y0, x1, y1 = px, py, px + pw, py + ph
            if "crop_frac" in spec:
                cf = spec["crop_frac"]
                x0, y0, x1, y1 = px + cf[0] * pw, py + cf[1] * ph, px + cf[2] * pw, py + cf[3] * ph
            else:
                for b in hide:
                    cx, cy = (b[0] + b[2]) / 2, (b[1] + b[3]) / 2
                    if x0 <= cx <= x1 and y0 <= cy <= y1:
                        x0, y0, x1, y1 = min(x0, b[0]), min(y0, b[1]), max(x1, b[2]), max(y1, b[3])
            im = im0.copy()
            dr = ImageDraw.Draw(im)
            pad = 6
            for b in hide:
                dr.rounded_rectangle((b[0] * W - pad, b[1] * H - pad, b[2] * W + pad, b[3] * H + pad),
                                     radius=6, fill=(120, 124, 130), outline=(70, 70, 74), width=2)
            tb = (tgt[0] * W - pad, tgt[1] * H - pad, tgt[2] * W + pad, tgt[3] * H + pad)
            dr.rounded_rectangle(tb, radius=6, fill=(255, 214, 10), outline=(200, 30, 30), width=5)
            q = "?"
            tw = dr.textlength(q, font=font)
            dr.text(((tb[0] + tb[2]) / 2 - tw / 2, (tb[1] + tb[3]) / 2 - 20), q, fill=(0, 0, 0), font=font)
            crop = im.crop((max(0, int(x0 * W) - 14), max(0, int(y0 * H) - 14),
                            min(W, int(x1 * W) + 14), min(H, int(y1 * H) + 14)))
            if crop.width > 1400:
                crop.thumbnail((1400, 1400))
            n_img += 1
            fn = "lbl-%03d.jpg" % n_img
            crop.save(os.path.join(FOLDER, IMGDIR, fn), quality=86)
            # distractors: other labels on the same picture, closest in length to the key
            same = [nm for nm, bs in label_boxes.items() if nm != name and
                    any(pic_index(b) == pi for b in bs)]
            others = [nm for nm in label_boxes if nm != name and nm not in same]
            pool = sorted(same, key=lambda s: abs(len(s) - len(name)))
            pool += sorted(others, key=lambda s: abs(len(s) - len(name)))
            pool += spec.get("pool_extra", []) + EXTRA_POOL.get(key, [])
            wrong = [w for w in pool if w.lower() != name.lower()][:3]
            assert len(wrong) == 3, (key, name, wrong)
            exp_ok = ("Correct. The highlighted block covers the “%s” label on this %s; "
                      "follow its leader line or arrow, or where the label sits, to the structure it names." % (name, spec["desc"]))
            opts = []
            for w in wrong:
                onpic = [b for b in label_boxes.get(w, []) if pic_index(b) == pi]
                if onpic:
                    wb = min(onpic, key=lambda b: (((b[0] + b[2]) - (tgt[0] + tgt[2])) * W) ** 2 + (((b[1] + b[3]) - (tgt[1] + tgt[3])) * H) ** 2)
                    pos = where(tgt, wb)
                    if len(onpic) > 1:
                        pos = "its nearest copy sitting " + pos
                    txt = ("“%s” is a different label on this %s, %s; "
                           "the highlighted block is “%s”." % (w, spec["desc"], pos, name))
                else:
                    txt = ("“%s” is not one of the labels on this %s; the highlighted block "
                           "is \u201c%s\u201d." % (w, spec["desc"], name))
                opts.append([w, txt])
            slot = (n_img * 7 + snum) % 4
            opts.insert(slot, [name, exp_ok])
            alt = "%s with every label covered; one covered label is highlighted yellow with a question mark" % (spec["desc"][0].upper() + spec["desc"][1:])
            per_lec[lec].append({
                "topic": name,
                "io": "Topic: " + spec["desc"][0].upper() + spec["desc"][1:],
                "q": "Blocked label %d of %d: on this %s, which label is hidden under the highlighted yellow block?" % (spec["ask"].index(name) + 1, len(spec["ask"]), spec["desc"]),
                "img": IMGDIR + "/" + fn, "alt": alt, "slide": "Slide %d" % snum,
                "opts": opts, "c": slot, "cite": "%s, Slide %d" % (DECK[lec], snum),
            })
    for lec, (title, out) in LECTURE.items():
        qs = per_lec[lec]
        # rebalance key positions A-D evenly
        for i, q in enumerate(qs):
            k = q["opts"].pop(q["c"])
            slot = i % 4
            q["opts"].insert(slot, k)
            q["c"] = slot
        chips = []
        for q in qs:
            c = q["io"].replace("Topic: ", "")
            if c not in chips:
                chips.append(c)
        html = render(
            title="%s: Label the Image | PDM I Exam 4" % title,
            h1="%s: Label the Image" % title,
            sub="Principles of Diagnostic Medicine I &middot; Exam 4",
            pill="%d blocked labels" % len(qs),
            chips=chips[:6],
            intro="Every label on the deck's pictures is blocked out in gray. One block is yellow "
                  "with a question mark: name the label hiding under it. Leader lines and arrows "
                  "stay visible. Tap any picture to enlarge it.",
            questions=qs, already_converted=True,
            navy="#1c2733", indigo="#3a6797", gold="#c9873a", ice="#eef2f7",
        )
        open(os.path.join(FOLDER, out), "w", encoding="utf-8").write(html)
        print("wrote %s (%d questions)" % (out, len(qs)))


if __name__ == "__main__":
    main()
