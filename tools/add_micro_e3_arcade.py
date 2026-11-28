#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Add the Microbiology Exam 3 Arcade decks -- Lectures 14-19, the full Exam 3 block.

One deck per lecture (arcade_content_policy), authored from the deck's slides by way of the Exam 3 study guide:
`cards` (Study/Learn/Sprint, one atomic fact each) and `matchCards` (Match: term -> short tag). Which-antibiotic
facts are left out, as in the quizzes. Cards live in tools/micro_e3/lN_cards.json, keyed by deck id, each
{"cards": [...], "matchCards": [...]}.

ATOMIC FACTS ONLY. Idempotent: fenced between markers, re-runnable.

    python3 tools/add_micro_e3_arcade.py
"""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from _arcade_add import apply, ARCADE

# a rod with one polar flagellum
GNR_ICON = ('<rect x="3" y="9" width="12" height="6" rx="3"/>'
            '<path d="M15 12c1.5-2 3-2 4 0s2 2 2 0"/>')

# a mushroom (Lecture 15, fungi)
FUNGI_ICON = ('<path d="M4 12a8 6 0 0 1 16 0z"/>'
              '<path d="M10 12v7h4v-7"/>')
# a fork and a plate (Lecture 16, food safety)
FOOD_ICON = ('<circle cx="14" cy="12" r="6"/>'
             '<path d="M5 4v16M3 4v4a2 2 0 0 0 4 0V4"/>')
# an icosahedral capsid (Lecture 18, DNA viruses)
VIRUS_ICON = ('<path d="M12 3l8 4.5v9L12 21l-8-4.5v-9z"/>'
              '<path d="M12 3v18M4 7.5l16 9M20 7.5l-16 9"/>')
# a round enveloped virion with spikes (Lecture 19, RNA viruses)
RNA_VIRUS_ICON = ('<circle cx="12" cy="12" r="6"/>'
                  '<path d="M12 2v4M12 18v4M2 12h4M18 12h4M5 5l2.8 2.8M16.2 16.2L19 19M19 5l-2.8 2.8M7.8 16.2L5 19"/>')
# a worm (Lecture 17, parasites)
PARASITE_ICON = ('<path d="M4 16c2-4 4-4 6 0s4 4 6 0 3-6 4-8"/>'
                 '<circle cx="20" cy="7" r="1.2"/>')

C = {}
for frag in ("l14_cards.json", "l15_cards.json", "l16_cards.json", "l17_cards.json", "l18_cards.json", "l19_cards.json"):
    C.update(json.load(open(os.path.join(HERE, "micro_e3", frag), encoding="utf-8")))


def deck(did, name, colour, icon):
    d = C[did]
    return (did, name, colour, icon, [tuple(x) for x in d["cards"]], [tuple(x) for x in d["matchCards"]])


DECKS = [
    deck("micro-gram-negative-bacilli", "Gram-Negative Bacilli", "accent3", GNR_ICON),
    deck("micro-fungi", "Fungi of Medical Importance", "accent2", FUNGI_ICON),
    deck("micro-food-safety", "Food Safety", "accent4", FOOD_ICON),
    deck("micro-parasites", "Parasites of Medical Importance", "accent1", PARASITE_ICON),
    deck("micro-dna-viruses", "DNA Viruses of Medical Importance", "accent3", VIRUS_ICON),
    deck("micro-rna-viruses", "RNA Viruses of Medical Importance", "accent2", RNA_VIRUS_ICON),
]

if __name__ == "__main__":
    apply("MICROE3", DECKS, "microbiology", "Microbiology", "exam3", "Exam 3")
    src = open(ARCADE, encoding="utf-8").read()
    g = src[src.index('{ id: "microbiology", name: "'):]
    g = g[:g.index("\n  ]},")]
    for d in DECKS:
        assert src.count('id: "%s"' % d[0]) == 1, d[0] + " defined more than once (or not at all)"
        assert '"%s"' % d[0] in g[g.index('id: "exam3"'):], d[0] + " not grouped under Microbiology Exam 3"
    print("deck defined once and grouped under Microbiology / Exam 3")
