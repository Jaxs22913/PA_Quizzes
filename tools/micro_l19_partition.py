#!/usr/bin/env python3
"""Split and guard the Microbiology Lecture 19 pool into 2 x 30.

RNA Viruses of Medical Importance (Dr. Fair, 20 November 2026; Exam 3). Deck "PAJ5200.RNA viruses of Medical
importance.pptx", 85 slides. Four pools, by slide range:
  A tools/micro_l19_pool_a.py  slides 1-17   RNA virus groups, influenza (replication, H and N, drift and shift,
                                             disease, diagnosis and vaccine), bunyaviruses, arenaviruses
  B tools/micro_l19_pool_b.py  slides 18-42  paramyxoviruses, parainfluenza, mumps, measles, respiratory syncytial
                                             virus, rabies, coronaviruses, rubella
  C tools/micro_l19_pool_c.py  slides 43-64  hepatitis C, arboviruses and hemorrhagic fevers, HIV and AIDS
  D tools/micro_l19_pool_d.py  slides 65-84  picornaviruses (polio, enteroviruses, hepatitis A, rhinovirus),
                                             caliciviruses, reoviruses, prions

SIX NUMBERED OBJECTIVES; every set carries every one (minimums below).

WEIGHTS ARE MINUTES SPOKEN (recording of 20 November 2026, two parts, 45:09 + 33:19; inbox flags file
micro-l19-rna-viruses-2026-11-20.flags.md; transcript_emphasis_measurement). Slides 1-7 were not recorded (the RNA
virus groups, influenza replication, the H and N subtypes). About 56 content minutes, stories out: HIV 6.9, prions
5.9, AIDS 4.7, rabies 3.8 (of 10.4 in the room), polio 3.8, coronaviruses 3.1, arboviruses 2.4, paramyxoviruses and
syncytia 2.2, arenaviruses 1.9, rubella 1.8, drift and shift 1.7, bunyaviruses 1.7, hepatitis C 1.7, rhinovirus 1.6,
caliciviruses 1.4, respiratory syncytial virus 1.3, arboviral encephalitis 1.2, hepatitis A 1.1, reoviruses 1.1,
measles 1.0 (of 5.8 in the room), influenza diagnosis 1.0, hemorrhagic fevers 0.9, the rest under 1. Scaled to 60,
every topic kept at 1 or more, and the unrecorded objective-1 and -2 slides (influenza replication, drift and
shift) held at 2 so the objectives stay in both sets. She gave no hard test signpost ("on the exam" never said);
her soft ones are starred in the guide: syncytia (paramyxoviruses 1 -> 2), the measles, mumps and rubella vaccine
(measles 1 -> 2), the CD4 count of 200 for AIDS (said twice), the Western blot, polio as a naked virus.

Every pool item was blind-reviewed and audited before partitioning (tools/blind_review.json); REVIEW_FAILED holds
the items that did not pass and were not repaired, so they never ship.

Engine: tools/micro_l15_l16_partition_lib.py (selection, rotation, guards).
"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from micro_l19_pool_a import POOL_A, CLUSTERS_A
from micro_l19_pool_b import POOL_B, CLUSTERS_B
from micro_l19_pool_c import POOL_C, CLUSTERS_C
from micro_l19_pool_d import POOL_D, CLUSTERS_D
from micro_l15_l16_partition_lib import partition, shipped

EXCLUDE = (
    # keys an inference: no slide says the vaccine-derived case came from the oral (Sabin) vaccine
    "A single case of vaccine-derived poliovirus is found in a state that has not used the oral polio vaccine in "
    "decades. Which explanation is most likely?",
    # After the recording: she named none of the influenza antivirals ("some antiviral remedies") and said of the
    # hepatitis C drugs "don't worry about the names" [part 1 4:46, 38:17]: no item keys a drug name.
    'Influenza A viruses have recently developed a high rate of resistance to which antiviral drugs?',
    'Which drug pair is used to lessen liver damage in chronic hepatitis C virus infection?',
    # "don't dig down into the details" of the rabies clinical phases [part 1 29:01]: the two phase-naming items out
    'A patient with rabies has agitation, disorientation, seizures, twitching and fear of water. Which clinical phase is this?',
    'A patient with rabies, after a period of agitation and seizures, is now paralyzed and disoriented but not yet comatose. Which clinical phase is this?',
)
REVIEW_FAILED = (
    # one repair already spent (audit revise twice): dropped, per WRITER.md
    "Human immunodeficiency virus is placed in which group of RNA (ribonucleic acid) viruses?",
    "A patient is suspected of having a prion disease. Which examination is required to diagnose it?",
)
ALL = POOL_A + POOL_B + POOL_C + POOL_D
EXCLUDE = EXCLUDE + REVIEW_FAILED          # tools/micro_e3_masters_partition.py reads EXCLUDE too
POOL = [q for q in ALL if q["q"] not in EXCLUDE]
FOLDER = "Microbiology Exam 3"
N_IMG = 8          # picture questions in Set 2 (Set 1 has none, so it stays in Group Study)

TARGET = {
    "RNA virus groups": 1, "Influenza replication": 2, "Antigenic drift and shift": 2,
    "Hemagglutinin and neuraminidase": 1, "Influenza": 1, "Influenza diagnosis and prevention": 1,
    "Bunyaviruses": 2, "Arenaviruses": 2,
    "Paramyxoviruses and syncytia": 2, "Parainfluenza": 1, "Mumps": 1, "Measles": 2,
    "Respiratory syncytial virus": 1, "Rabies": 4, "Coronaviruses": 3, "Rubella": 2,
    "Hepatitis C": 2, "Arboviruses": 2, "Arboviral encephalitis": 1, "Hemorrhagic fevers": 1,
    "Human immunodeficiency virus": 6, "Acquired immunodeficiency syndrome": 5,
    "Picornaviruses": 1, "Poliovirus": 4, "Nonpolio enteroviruses": 1, "Hepatitis A": 1, "Rhinovirus": 1,
    "Caliciviruses": 1, "Reoviruses": 1, "Prions": 5,
}
assert sum(TARGET.values()) == 60, sum(TARGET.values())


def stem(p):
    ids = [i for i, q in enumerate(POOL) if q["q"].startswith(p)]
    assert len(ids) <= 1, "stem prefix matches %d items: %s" % (len(ids), p)
    return ids


def S(*prefixes):
    return [i for p in prefixes for i in stem(p)]


CLUSTERS = [(n, S(*ps)) for n, ps in CLUSTERS_A + CLUSTERS_B + CLUSTERS_C + CLUSTERS_D]
CLUSTERS = [(n, ids) for n, ids in CLUSTERS if len(ids) > 1]
MUST_EACH = []
MUST_ANY = [[i for i, q in enumerate(POOL) if q["topic"] == t] for t, n in TARGET.items() if n == 1]

if __name__ == "__main__":
    out = os.path.join(HERE, "micro_l19_sets.json")
    partition(POOL, TARGET, CLUSTERS, MUST_EACH, MUST_ANY, {"1 ": 2, "2 ": 2, "4 ": 3, "5 ": 2, "6 ": 2}, N_IMG,
              20261120, out, os.path.dirname(HERE), FOLDER, keep=shipped(POOL, out) if os.path.exists(out) else None)
