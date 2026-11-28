#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Build 'Pharmacology I Exam 3: Most Likely 40 (Version 2)': the NEXT-most-likely forty, eight per lecture.

SAME METHOD AS VERSION 1 (tools/build_pharm_e3_most_likely_40.py holds the ranked lists, the evidence and the gate):
Version 2 continues down each lecture's ranked list after Version 1's picks.

NO OVERLAP WITH VERSION 1 (Jaxon's Exam 2 rule: "Only ask again if he said it will def be on the exam"):
  * no question appears in both versions (stem text, read from the shipped Version 1 sets file);
  * no FACT that Version 1 asks is asked again, EXCEPT a fact in V1.DEFINITE, which Wood promised outright ("There
    will be a question like this on the test" for the nosocomial/ventilator regimen; "There's one specific case where
    I will" quiz a route, the vinca alkaloids intrathecally). Such a fact is re-asked as a different question.
    'Very likely', 'important', 'know this', 'commit to memory' and 'there might be a question' do not count
    (V1.NOT_DEFINITE_NOTE).

    python3 tools/build_pharm_e3_most_likely_40_v2.py   # needs the Version 1 report; writes ..._v2_sets.json + _v2_report.json
    python3 tools/render_pharm_e3_most_likely_40_v2.py
"""
import json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import build_pharm_e3_most_likely_40 as V1   # noqa: E402
import blind_review as BR                     # noqa: E402

OUT = os.path.join(HERE, "pharm_e3_most_likely_40_v2_sets.json")
REPORT = os.path.join(HERE, "pharm_e3_most_likely_40_v2_report.json")
SEED = 20261204


def main():
    v1rep = json.load(open(V1.REPORT, encoding="utf-8"))
    v1sets = json.load(open(V1.OUT, encoding="utf-8"))["set1"]
    v1_facts = {p["fact"] for p in v1rep["picks"]}
    v1_stems = {V1.norm(q["q"]) for q in v1sets}
    uni = V1.load_universe()
    rec = BR.load_records()
    chosen, skipped = {}, {}
    for l in V1.LECS:
        chosen[l], skipped[l] = V1.select(uni, rec, l, V1.RANK[l], V1.PER_LEC, banned_facts=v1_facts, banned_stems=v1_stems)
    V1.print_selection(chosen, skipped)
    if "--need-review" in sys.argv:
        V1.write_need(skipped, sys.argv[sys.argv.index("--need-review") + 1], chosen)
    repeats = [dict(lecture=l, fact=c["pick"]["fact"], ref=c["ref"], promise=V1.DEFINITE[c["pick"]["fact"]])
               for l in V1.LECS for c in chosen[l] if c["pick"]["fact"] in v1_facts]
    for r in repeats:
        print("V1 fact re-asked on a definite promise: %s (%s)" % (r["fact"], r["ref"]))
    ok = V1.finish(chosen, SEED, OUT, REPORT, "Version 2: next most likely, no Version 1 fact repeated",
                   extra_report={"v1_facts": sorted(v1_facts), "v1_facts_reasked_on_definite_promise": repeats,
                                 "definite_promises": V1.DEFINITE, "not_definite": V1.NOT_DEFINITE_NOTE,
                                 "skipped_above_the_cut": skipped})
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
