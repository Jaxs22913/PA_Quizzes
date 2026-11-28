#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Assemble the five Pharmacology I Exam 3 Master Exams, 5 x 60 (shape and review gate from pdm_e4_masters_partition.py,
Pharmacology weighting from build_pharm_e2_masters.py).

    python3 tools/pharm_e3_masters_partition.py --draft --need-review OUT.txt   # pick, list the chosen unreviewed ids
    python3 tools/pharm_e3_masters_partition.py                                  # FINAL: clean blind + audit records only
    python3 tools/pharm_e3_masters_partition.py --dry-run                        # build and report, write nothing

Then tools/render_pharm_e3_masters.py renders the five pages and tools/add_stable_qids.py gives them their ids.

BLOCK. Exam 3 (Thu 2026-12-03 10 AM) covers Lectures 9-13 (Dr. Wood): L9 Diuretics and Heart Failure Drugs,
L10 Antiarrhythmic Drugs, L11 Drugs for Pulmonary Infections, Asthma and COPD, L12 Hematologic Drugs, L13 Oncology Drugs.

ALLOCATION: WEIGHTED BY SCHEDULED LECTURE HOURS (timetable_weighted_exams). calendar-data.js lines 171, 192, 218, 269,
276: L9 Wed 9/30 4-5 PM (1 h), L10 Mon 10/12 3-4 PM (1 h), L11 Mon 10/26 3-5 PM (2 h), L12 Tue 11/17 3-5 PM (2 h), L13
Thu 11/19 1-3 PM (2 h) = 8 hours. 60 x 1/8 = 7.5 and 60 x 2/8 = 15, so every form carries 15 / 15 / 15 for Lectures
11-13, and the two one-hour lectures share 15: Forms A, C and E carry 8 from Lecture 9 and 7 from Lecture 10, Forms B
and D 7 and 8 (over five forms 38 / 37 / 75 / 75 / 75). (8 hours x 5 per hour = 40 on the real paper; the 60 is
apportioned over the same hours, not invented.)

WHERE THE QUESTIONS COME FROM. The shipped topic-quiz sets (tools/pharm_e3_sets/<key>.json) and the clinical vignette
pairs of each lecture, reused VERBATIM (text, explanations, cites). The rapid drills are not used (one-drug-per-choice
format), as in Exam 2.

REVIEW GATE (as PDM Exam 4 / CMS Exam 8): FINAL draws ONLY from items whose record in tools/blind_review.json has a
blind pick equal to the key AND a current audit PASS, hashed as the master page reads the item. --draft admits
unreviewed (never flagged) items at a cost so the search uses as few as possible; those are exported, judged blind
then audited, and FINAL is re-run.

EXCLUDED: any item whose KEY states a dose, frequency or regimen (Dr. Wood does not test doses) and any gameable item
(key longest by 8+ characters and 18%+), so every form is 0 percent gameable by construction.

WEIGHTING (Dr. McInnis, pharmacology_exam_spec): in every form, mechanism + physiology may not outnumber indications,
drug choice, safety and education combined; mechanism is held near a fifth of each lecture's draw by cost.

STRATIFICATION (cms_ophtho_masters): every (lecture, cell) and (lecture, topic) is spread across the five forms within
one of even where the counts allow; seeded simulated annealing over swaps INSIDE a lecture also keeps out of one form
two questions where one's KEY appears in the other's stem, the same key twice and near-identical stems.

POSITIONS: permuted PER FORM onto an exact 15/15/15/15 A-D split, each lecture's keys spread as evenly as its count
allows; numeric option sets keep their ascending order (the key sits where its value falls). Question order is
shuffled with no answer letter and no lecture more than three in a row.
"""
import sys, os, json, random, re, copy, math
from collections import Counter, defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import blind_review as BR                                   # noqa: E402
from _option_order import ordered_kind, is_monotonic, order_options          # noqa: E402

FOLDER = "Pharmacology I Exam 3"
FORMS = ["A", "B", "C", "D", "E"]
LECS = ["L9", "L10", "L11", "L12", "L13"]
LEC_NAME = {"L9": "L9 Diuretics and Heart Failure Drugs", "L10": "L10 Antiarrhythmic Drugs",
            "L11": "L11 Pulmonary Infections, Asthma and COPD", "L12": "L12 Hematologic Drugs", "L13": "L13 Oncology Drugs"}
HOURS = {"L9": 1, "L10": 1, "L11": 2, "L12": 2, "L13": 2}
ALLOC_F = {"A": {"L9": 8, "L10": 7, "L11": 15, "L12": 15, "L13": 15},
           "B": {"L9": 7, "L10": 8, "L11": 15, "L12": 15, "L13": 15},
           "C": {"L9": 8, "L10": 7, "L11": 15, "L12": 15, "L13": 15},
           "D": {"L9": 7, "L10": 8, "L11": 15, "L12": 15, "L13": 15},
           "E": {"L9": 8, "L10": 7, "L11": 15, "L12": 15, "L13": 15}}
TOPIC_KEYS = {"L9": ["loops", "thiazides", "ksparing", "hfcore", "digoxin", "inotropes"],
              "L10": ["aa1a", "aa1bc", "aa24", "aa3", "aamisc"],
              "L11": ["pucap", "puhap", "putb", "puana", "pubd", "puctl", "puinh", "pucopd"],
              "L12": ["hmplt", "hmadp", "hmhep", "hmwarf", "hmdoac", "hmanem"],
              "L13": ["onprin", "onanti", "onmito", "onalk", "onhorm", "onbio", "onsupp"]}
VIGNETTES = {"L9": "pharm_e3_vignette_sets.json", "L10": "pharm_e3_l10_vignette_sets.json",
             "L11": "pharm_e3_l11_vignette_sets.json", "L12": "pharm_e3_l12_vignette_sets.json",
             "L13": "pharm_e3_l13_vignette_sets.json"}
PER_FORM = 60
SEED = int(os.environ.get("PHARM_E3_MASTERS_SEED", "20261203"))
DRAFT = "--draft" in sys.argv
MARGIN_CHARS, MARGIN_FRAC = 8, 0.18
EXCLUDE = []        # stems (prefixes) kept out of the masters

CELL_OF = {}
for s in ("mechanism", "physiology"):
    CELL_OF[s] = "mechanism"
for s in ("indication", "drug choice", "class"):
    CELL_OF[s] = "indication"
for s in ("adverse effect", "contraindication", "interaction"):
    CELL_OF[s] = "safety"
for s in ("education", "monitoring", "protocol"):
    CELL_OF[s] = "education"
BREADTH_CELLS = {"indication", "safety", "education"}
MECH_SHARE = 0.20

CITES = re.compile(r"(?i)\b(lecture|lecturer|slides?|deck|professor|this course|in class|syllabus|dr\. wood)\b")
DOSE_KEY = re.compile(r"(?i)\bdos(e|es|ing|age)\b|\bonce daily\b|\btwice\b|\b\d+(\.\d+)?\s*(mg|mcg|microgram|units?)\b|\bregimen")


def alloc_check():
    H = sum(HOURS.values())
    for f in FORMS:
        assert sum(ALLOC_F[f].values()) == PER_FORM, f
        for l in LECS:
            assert abs(ALLOC_F[f][l] - PER_FORM * HOURS[l] / H) < 1, (f, l)
    for l in LECS:
        tot = sum(ALLOC_F[f][l] for f in FORMS)
        assert abs(tot - len(FORMS) * PER_FORM * HOURS[l] / H) <= 0.5, (l, tot)


def gameable(opts, c):
    L = [len(re.sub(r"<[^>]+>", "", o[0])) for o in opts]
    r = max(L[:c] + L[c + 1:])
    return L[c] > r and (L[c] - r) >= MARGIN_CHARS and L[c] >= r * (1 + MARGIN_FRAC)


def key_longest(opts, c):
    return len(opts[c][0]) > max(len(o[0]) for j, o in enumerate(opts) if j != c)


def _norm(t):
    t = t.lower(); t = re.sub(r"\([^)]*\)", "", t); t = re.sub(r"[^a-z0-9 ]", " ", t)
    t = re.sub(r"\b(a|an|the|of|in|and|or|to|is|are|it|its|which|what|with)\b", " ", t)
    return re.sub(r"\s+", " ", t).strip()


def is_fixed(q):
    return bool(ordered_kind([o[0] for o in q["opts"]]))


def check_rules(q):
    w = q["q"][:60]
    assert len(q["opts"]) == 4, w
    assert 0 <= q["c"] < 4, w
    assert q["q"].rstrip().endswith("?"), "%s: stem asks nothing" % w
    assert not CITES.search(q["q"]), "%s: stem cites the course" % w
    assert len({o[0] for o in q["opts"]}) == 4, "%s: duplicate option" % w
    assert q["opts"][q["c"]][1].startswith("Correct"), "%s: key explanation" % w
    for j, o in enumerate(q["opts"]):
        assert len(o[1]) >= 60, "%s: explanation under 60 characters" % w
        if j != q["c"]:
            assert not o[1].startswith("Correct"), "%s: distractor opens Correct" % w
    assert q.get("cite"), w
    if ordered_kind([o[0] for o in q["opts"]]):
        assert is_monotonic([o[0] for o in q["opts"]]), "%s: numeric options out of order" % w


def page_q(q):
    """The question exactly as its master page carries it (no mis, no build-only fields)."""
    r = {k: v for k, v in q.items() if not k.startswith("_") and k not in ("mis", "slot", "ordered", "lead")}
    r["opts"] = [list(o[:2]) for o in q["opts"]]
    return r


def review_state(rec, q):
    bq = BR.attach_sources([BR.Q(FOLDER, "pool", 0, page_q(q))])[0]
    b = BR.blind_of(rec, bq.h)
    if not b:
        return "none", bq.h
    if BR.norm(b.get("pick_text") or "") != BR.norm(bq.opts[bq.key][0]):
        return "flagged", bq.h
    a = BR.audit_current(rec, bq)
    if not a:
        old = (rec.get(bq.h) or {}).get("passes", {}).get("audit")
        return ("flagged" if old and old.get("verdict") != "pass" and old.get("ah") == bq.ah else "none"), bq.h
    return ("clean" if a["verdict"] == "pass" else "flagged"), bq.h


def load():
    out, dropped = {}, defaultdict(list)
    for l in LECS:
        raw = []
        for k in TOPIC_KEYS[l]:
            d = json.load(open(os.path.join(HERE, "pharm_e3_sets", k + ".json"), encoding="utf-8"))
            for sk in sorted(d):
                raw += [(sk, q) for q in d[sk]]
        v = json.load(open(os.path.join(HERE, VIGNETTES[l]), encoding="utf-8"))
        for sk in sorted(v):
            raw += [("v-" + sk, q) for q in v[sk]]
        seen, qs = set(), []
        for sk, s in raw:
            if s["q"] in seen:          # the same stem in two topic pools: a form may carry it once
                dropped["duplicate stem"].append((l, s["q"])); continue
            seen.add(s["q"])
            if any(s["q"].startswith(x) for x in EXCLUDE):
                dropped["excluded"].append((l, s["q"])); continue
            q = order_options(copy.deepcopy(s))   # numeric options ascend on a master form
            if DOSE_KEY.search(q["opts"][q["c"]][0]):
                dropped["dose"].append((l, q["q"])); continue
            if gameable(q["opts"], q["c"]):
                dropped["gameable"].append((l, q["q"])); continue
            assert q.get("slot") in CELL_OF, "%s: unmapped slot %r (%s)" % (l, q.get("slot"), q["q"][:50])
            q["_fixed"] = is_fixed(q)
            if not q["_fixed"]:
                key = q["opts"][q["c"]]
                q["opts"] = [key] + [o for i, o in enumerate(q["opts"]) if i != q["c"]]
                q["c"] = 0
            q["_lec"] = l
            q["_set"] = sk
            q["_cell"] = CELL_OF[q["slot"]]
            check_rules(q)
            qs.append(q)
        out[l] = qs
    return out, dropped


def pair_weights(items):
    W = defaultdict(dict)

    def add(i, j, w):
        if i != j:
            W[i][j] = W[j][i] = max(W[i].get(j, 0), w)
    keys = [_norm(re.sub(r"<[^>]+>", "", q["opts"][q["c"]][0])) for q in items]
    stems = [_norm(q["q"]) for q in items]
    toks = [set(s.split()) for s in stems]
    for i, k in enumerate(keys):
        if len(k) < 6:
            continue
        pat = re.compile(r"(?<![a-z0-9])" + re.escape(k) + r"(?![a-z0-9])")
        for j, st in enumerate(stems):
            if i != j and pat.search(st):
                add(i, j, 6 if " " in k else 2)
    for i in range(len(items)):
        for j in range(i + 1, len(items)):
            if keys[i] == keys[j]:
                add(i, j, 3)
            if items[i]["_lec"] == items[j]["_lec"]:
                jac = len(toks[i] & toks[j]) / max(1, len(toks[i] | toks[j]))
                if jac >= 0.6:
                    add(i, j, 3)
    return W


def build(dry=False, need_out=None):
    rng = random.Random(SEED)
    alloc_check()
    rec = BR.load_records()
    data, dropped = load()
    items, states, hashes = [], [], []
    for l in LECS:
        for q in data[l]:
            st, h = review_state(rec, q)
            items.append(q); states.append(st); hashes.append(h)
    hasblind_all = [bool(BR.blind_of(rec, h)) for h in hashes]
    print("review records over %d candidates: %s" % (len(items), dict(Counter(states))))
    need = {l: sum(ALLOC_F[f][l] for f in FORMS) for l in LECS}
    for l in LECS:
        c = Counter(s for q, s in zip(items, states) if q["_lec"] == l)
        print("   %-44s %s (need %d)" % (LEC_NAME[l], dict(c), need[l]))
    keep = [i for i, s in enumerate(states) if (s != "flagged" if DRAFT else s == "clean")]
    items = [items[i] for i in keep]; states = [states[i] for i in keep]; hashes = [hashes[i] for i in keep]
    hasblind = [hasblind_all[i] for i in keep]
    for l in LECS:
        n = sum(1 for q in items if q["_lec"] == l)
        assert n >= need[l], "%s: only %d usable candidates for %d slots (%s)" % (
            l, n, need[l], "DRAFT" if DRAFT else "FINAL: review more items")
    W = pair_weights(items)
    NF, UNUSED = len(FORMS), len(FORMS)
    idx_by_lec = {l: [i for i, q in enumerate(items) if q["_lec"] == l] for l in LECS}

    bucket = [None] * len(items)
    for l in LECS:
        ids = idx_by_lec[l][:]
        rng.shuffle(ids)
        ids.sort(key=lambda i: (states[i] != "clean", items[i]["_cell"] == "mechanism"))
        slots = [b for b in range(NF) for _ in range(ALLOC_F[FORMS[b]][l])]
        for k, i in enumerate(ids):
            bucket[i] = slots[k] if k < len(slots) else UNUSED

    def form_cost(ids):
        c = 0.0
        s = set(ids)
        c += sum(w for i in ids for j, w in W[i].items() if j in s) / 2
        top = Counter((items[i]["_lec"], items[i]["topic"]) for i in ids)
        c += sum(max(0, v - 3) for v in top.values()) * 1.5
        lg = sum(key_longest(items[i]["opts"], items[i]["c"]) for i in ids)
        c += max(0, lg - 18) * 1.0
        mech = sum(1 for i in ids if items[i]["_cell"] == "mechanism")
        c += max(0, mech - 0.22 * len(ids)) * 4
        c += sum(2 if hasblind[i] else 6 for i in ids if states[i] != "clean")   # DRAFT only
        return c

    def lec_cost(l):
        per = [[i for i in idx_by_lec[l] if bucket[i] == b] for b in range(NF)]
        c = 0.0
        for field, wgt in (("_cell", 3), ("topic", 1.0), ("_set", 0.3)):
            vals = {items[i][field] for i in idx_by_lec[l] if bucket[i] != UNUSED}
            for v in vals:
                cnt = [sum(1 for i in p if items[i][field] == v) for p in per]
                c += max(0, max(cnt) - min(cnt) - 1) * wgt
        for b, p in enumerate(per):
            n = len(p)
            mech = sum(1 for i in p if items[i]["_cell"] == "mechanism")
            c += max(0, mech - math.ceil(MECH_SHARE * n)) * 2
        return c

    forms_ids = [[i for i in range(len(items)) if bucket[i] == b] for b in range(NF)]
    fcost = [form_cost(f) for f in forms_ids]
    lcost = {l: lec_cost(l) for l in LECS}
    cur = sum(fcost) + sum(lcost.values())
    best = (cur, bucket[:])
    steps = 120000
    for it in range(steps):
        T = 3.0 * (1 - it / steps) + 0.02
        l = LECS[rng.randrange(len(LECS))]
        i, j = rng.sample(idx_by_lec[l], 2)
        bi, bj = bucket[i], bucket[j]
        if bi == bj:
            continue
        touched = {b for b in (bi, bj) if b != UNUSED}
        old = sum(fcost[b] for b in touched) + lcost[l]
        bucket[i], bucket[j] = bj, bi
        newf = {}
        for b in touched:
            ids = [x for x in forms_ids[b] if x not in (i, j)] + [x for x in (i, j) if bucket[x] == b]
            newf[b] = (ids, form_cost(ids))
        nl = lec_cost(l)
        d = sum(v[1] for v in newf.values()) + nl - old
        if d <= 0 or rng.random() < math.exp(-d / T):
            for b, (ids, cst) in newf.items():
                forms_ids[b] = ids; fcost[b] = cst
            lcost[l] = nl
            cur += d
            if cur < best[0] - 1e-9:
                best = (cur, bucket[:])
        else:
            bucket[i], bucket[j] = bi, bj
    cur, bucket = best
    forms_ids = [[i for i in range(len(items)) if bucket[i] == b] for b in range(NF)]
    print("search cost %.2f: forms %s, lectures %s"
          % (cur, [round(form_cost(f), 1) for f in forms_ids], {l: round(lec_cost(l), 1) for l in LECS}))

    chosen_unreviewed = sorted({hashes[i] for f in forms_ids for i in f if states[i] != "clean"})
    if DRAFT:
        spare = []
        for l in LECS:
            sp = [i for i in idx_by_lec[l] if bucket[i] == UNUSED and states[i] == "none"]
            rng.shuffle(sp)
            spare += [hashes[i] for i in sp[:4]]
        print("DRAFT: %d chosen items need review (+%d spares): %s" % (
            len(chosen_unreviewed), len(spare),
            dict(Counter(items[i]["_lec"] for f in forms_ids for i in f if states[i] != "clean"))))
        if need_out:
            open(need_out, "w").write("\n".join(chosen_unreviewed + spare) + "\n")
            print("wrote", need_out)
    else:
        assert not chosen_unreviewed, "FINAL picked an item without a clean record"

    for fi, ids in enumerate(forms_ids):
        assert len(ids) == PER_FORM, (fi, len(ids))
        lc = Counter(items[i]["_lec"] for i in ids)
        assert all(lc[l] == ALLOC_F[FORMS[fi]][l] for l in LECS), (fi, lc)
        cc = Counter(items[i]["_cell"] for i in ids)
        assert cc["mechanism"] <= sum(cc[c] for c in BREADTH_CELLS), (FORMS[fi], "mechanism outweighs breadth", cc)

    result = {}
    for fi, name in enumerate(FORMS):
        mine = [copy.deepcopy(items[i]) for i in forms_ids[fi]]
        fixed = [q for q in mine if q["_fixed"]]
        free = [q for q in mine if not q["_fixed"]]
        letters = {id(q): q["c"] for q in fixed}
        for li, l in enumerate(LECS):
            fl = sorted([q for q in free if q["_lec"] == l], key=lambda q: (q["_cell"], q["topic"], q["q"]))
            start = (li + fi) % 4
            for k, q in enumerate(fl):
                letters[id(q)] = (start + k) % 4

        def pcost():
            c = 0.0
            tot = Counter(letters[id(q)] for q in mine)
            c += sum((tot[x] - 15) ** 2 for x in range(4)) * 100
            for l in LECS:
                cc = Counter(letters[id(q)] for q in mine if q["_lec"] == l)
                n = ALLOC_F[name][l]
                c += sum(max(0, cc[x] - math.ceil(n / 4)) + max(0, math.floor(n / 4) - cc[x]) for x in range(4)) * 20
            for cl in {q["_cell"] for q in mine}:
                cc = Counter(letters[id(q)] for q in mine if q["_cell"] == cl)
                n = sum(cc.values())
                c += 0.5 * sum((cc[x] - n / 4) ** 2 for x in range(4))
            return c
        pc = pcost()
        for it in range(20000):
            if rng.random() < 0.5:
                a, b = rng.sample(free, 2)
                if letters[id(a)] == letters[id(b)]:
                    continue
                letters[id(a)], letters[id(b)] = letters[id(b)], letters[id(a)]
                nc = pcost()
                if nc <= pc:
                    pc = nc
                else:
                    letters[id(a)], letters[id(b)] = letters[id(b)], letters[id(a)]
            else:
                a = rng.choice(free)
                old = letters[id(a)]
                letters[id(a)] = rng.choice([x for x in range(4) if x != old])
                nc = pcost()
                if nc <= pc:
                    pc = nc
                else:
                    letters[id(a)] = old
        tot = Counter(letters[id(q)] for q in mine)
        assert [tot[x] for x in range(4)] == [15, 15, 15, 15], (name, tot)
        out = []
        for q in mine:
            want = letters[id(q)]
            if not q["_fixed"]:
                o = list(q["opts"]); key = o.pop(0); o.insert(want, key)
                q["opts"] = o; q["c"] = want
            assert q["c"] == want
            out.append(q)
        for _ in range(20000):
            rng.shuffle(out)
            run = mx = 1; runl = mxl = 1
            for a, b in zip(out, out[1:]):
                run = run + 1 if a["c"] == b["c"] else 1
                runl = runl + 1 if a["_lec"] == b["_lec"] else 1
                mx = max(mx, run); mxl = max(mxl, runl)
            if mx <= 3 and mxl <= 3:
                break
        assert mx <= 3 and mxl <= 3, (name, mx, mxl)
        result[name] = out

    stems = [q["q"] for n in FORMS for q in result[n]]
    assert len(stems) == len(set(stems)) == PER_FORM * NF, "a question appears in more than one form"
    for n in FORMS:
        for q in result[n]:
            check_rules(q)

    report = {"hours": HOURS, "alloc_per_form": ALLOC_F, "forms": {},
              "dropped": {k: len(v) for k, v in dropped.items()}, "dropped_detail": dropped}
    for fi, name in enumerate(FORMS):
        f = result[name]
        pos = Counter(q["c"] for q in f)
        gm = sum(gameable(q["opts"], q["c"]) for q in f)
        lg = sum(key_longest(q["opts"], q["c"]) for q in f)
        s = set(forms_ids[fi])
        leaks = sum(1 for i in forms_ids[fi] for j in W[i] if j in s) // 2
        lp = {l: dict(sorted(Counter("ABCD"[q["c"]] for q in f if q["_lec"] == l).items())) for l in LECS}
        cells = dict(Counter(q["_cell"] for q in f))
        vig = sum(1 for q in f if q["_set"].startswith("v-"))
        print("Form %s: 60 q | lectures %s | A/B/C/D %d/%d/%d/%d | gameable %d | key longest %d (%.0f%%) | cells %s | vignettes %d | pair flags %d"
              % (name, dict(Counter(q["_lec"] for q in f)), pos[0], pos[1], pos[2], pos[3], gm, lg, lg / 60 * 100,
                 cells, vig, leaks))
        print("        positions per lecture:", lp)
        report["forms"][name] = dict(lectures=dict(Counter(q["_lec"] for q in f)), gameable=gm, key_longest=lg,
                                     positions={"ABCD"[k]: v for k, v in sorted(pos.items())},
                                     lecture_positions=lp, cells=cells, vignettes=vig, residual_pair_flags=leaks)
    for field in ("_cell", "topic"):
        cell = defaultdict(lambda: [0] * NF)
        for fi, name in enumerate(FORMS):
            for q in result[name]:
                cell[(q["_lec"], q[field])][fi] += 1
        worst = max(max(v) - min(v) for v in cell.values())
        print("(lecture, %s) cells: %d, widest spread across forms = %d" % (field.strip("_"), len(cell), worst))
        report["widest_spread_" + field.strip("_")] = worst
    if dry or DRAFT:
        if DRAFT and not dry:
            path = os.path.join(ROOT, FOLDER, "master-exams.json")
            json.dump({n: [page_q(q) for q in result[n]] for n in FORMS}, open(path, "w", encoding="utf-8"), ensure_ascii=False)
            print("DRAFT written to", os.path.relpath(path, ROOT), "(for review export only; re-run FINAL before shipping)")
        return
    path = os.path.join(ROOT, FOLDER, "master-exams.json")
    json.dump({n: [page_q(q) for q in result[n]] for n in FORMS}, open(path, "w", encoding="utf-8"), ensure_ascii=False)
    rep = os.path.join(HERE, "pharm_e3_masters_report.json")
    json.dump(report, open(rep, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    print("wrote", os.path.relpath(path, ROOT), "and", os.path.basename(rep))


if __name__ == "__main__":
    need = None
    if "--need-review" in sys.argv:
        need = sys.argv[sys.argv.index("--need-review") + 1]
    build(dry="--dry-run" in sys.argv, need_out=need)
