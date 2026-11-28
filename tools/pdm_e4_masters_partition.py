#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Assemble the five PDM I Exam 4 Master Exams, 5 x 60 (shape from pdm_e3_masters_partition.py, review gate
from cms_e8_masters_partition.py).

    python3 tools/pdm_e4_masters_partition.py --draft     # every candidate not already flagged (to find what needs review)
    python3 tools/pdm_e4_masters_partition.py             # FINAL: only items with a clean blind + audit record
    python3 tools/pdm_e4_masters_partition.py --dry-run   # build and report, write nothing
    python3 tools/pdm_e4_masters_partition.py --need-review OUT.txt   # with --draft: write the chosen unreviewed ids

Then tools/render_pdm_e4_masters.py renders the five pages and tools/add_stable_qids.py gives them their ids.

BLOCK. Exam 4 (Tue 2026-12-01 10 AM) covers Lectures 17-21. Jaxon, 2026-11-27: "PDM labs not tested", so the forms
are the five lectures and nothing else: L17 Pulmonary Imaging, L18 Pulmonary Function Testing and Oxygenation (the
calendar row reads "#20"; files l20), L19 Acid-Base and Blood Gas Interpretation, L20 Point-of-Care Ultrasound
(files pocus), L21 Transfusion Medicine and Blood Banking Fundamentals.

ALLOCATION: WEIGHTED BY SCHEDULED LECTURE HOURS (timetable_weighted_exams). calendar-data.js: L17 Tue 10/20 1-3,
PFT Mon 10/26 1-3, L19 Tue 10/27 9-11, POCUS Tue 11/17 1-3 (two hours each), L21 Thu 11/19 9-10 (one hour) = 9 hours.
60 x 2/9 = 13.3 and 60 x 1/9 = 6.7, so every form is 13 / 13 / 14 / 13 / 7 (L17 / PFT / L19 / POCUS / L21): the
one-hour lecture rounds up to 7, and the one remaining slot goes to Lecture 19, the block's largest objective list
(seven objectives, the interpretation core of the exam). Per lecture over five forms: 65 / 65 / 70 / 65 / 35.

WHERE THE QUESTIONS COME FROM. Each lecture's shipped topic-quiz items (tools/pdm_<l>_sets.json, verbatim) plus the
held-back items of the same pools (tools/pdm_<l>_pool_a/b.py) -- the 2x30 topic quizzes leave 18 to 56 per lecture
held for these forms. Held items were written under the same rules and partition asserts as the shipped ones.

REVIEW GATE (as CMS Exam 8): FINAL draws ONLY from items whose record in tools/blind_review.json has a blind pick equal
to the key AND a current audit PASS, hashed AS THE MASTER PAGE WILL READ IT (a held item no sets file holds carries
no `mis`); every chosen item is asserted clean. --draft admits unreviewed (never flagged) items at a cost, so the
search uses as few as possible; those are exported, judged blind then audited, and FINAL is re-run.

NOT REUSED: the acid-base Case Chains (tools/abchain_pdm_e4.py) are generated arithmetic steps, not pool items; no
chain vignette text appears in any master stem (asserted).

PICTURES. Films, scans, loops and ultrasound clips from the decks (numbered filenames that never state the answer).
One picture appears at most once per form (two questions on one picture would let the first answer the second).
Every alt text is re-checked against its key. Pictures are spread evenly over the forms per lecture.

STRATIFICATION (cms_ophtho_masters): every (lecture, objective) and (lecture, lead-in) cell is spread across the five
forms within one of even where the counts allow. Seeded simulated annealing over swaps INSIDE a lecture also keeps out
of one form: the lecture partitions' near-twin CLUSTERS (at most N per form, as per set), two questions where one's
KEY appears in the other's stem (across lectures too), the same key twice, near-identical stems, and topic repeats.

POSITIONS: permuted PER FORM onto an exact 15/15/15/15 A-D split, each lecture's keys spread as evenly as its count
allows. Fixed-order items keep their key where it falls (the Lecture 17 authored-order items and the Lecture 19
anion gap values, sorted ascending; WRITER.md rule 8). The key moves; distractors keep their order. Question order is
shuffled with no answer letter and no lecture more than three in a row.
"""
import sys, os, json, random, re, importlib, copy, math
from collections import Counter, defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import blind_review as BR                                   # noqa: E402
from _option_order import ordered_kind, order_options, is_monotonic   # noqa: E402

FOLDER = "Principles of Diagnostic Medicine I Exam 4"
FORMS = ["A", "B", "C", "D", "E"]
LECS = ["l17", "l20", "l19", "pocus", "l21"]
LEC_NAME = {"l17": "L17 Pulmonary Imaging", "l20": "L18 Pulmonary Function Testing",
            "l19": "L19 Acid-Base and Blood Gas", "pocus": "L20 Point-of-Care Ultrasound",
            "l21": "L21 Transfusion Medicine"}
HOURS = {"l17": 2, "l20": 2, "l19": 2, "pocus": 2, "l21": 1}       # calendar-data.js lines 209, 217, 220, 268, 274
ALLOC = {"l17": 13, "l20": 13, "l19": 14, "pocus": 13, "l21": 7}  # see ALLOCATION above
PER_FORM = 60
SEED = int(os.environ.get("PDM_E4_MASTERS_SEED", "20261127"))
DRAFT = "--draft" in sys.argv
MARGIN_CHARS, MARGIN_FRAC = 8, 0.18
EXCLUDE = []        # stems (prefixes) kept out of the masters

CITES = re.compile(r"(?i)\b(lecture|lecturer|slides?|deck|professor|this course|in class|syllabus|fowler|finck|reynolds)\b")
# Lecture 20 (ultrasound) teaches probe movements ("slide the probe"), so options and explanations are checked with
# "slide" only as a citation ("slide 12", "the slides"), as its own partition does.
CITES_OPT = re.compile(r"(?i)\b(lecture|lecturer|slides? \d|the slides?\b|on the slide|deck|professor|this course|in class|syllabus|fowler|finck|reynolds)\b")


def alloc_check():
    H = sum(HOURS.values())
    for l in LECS:
        assert abs(ALLOC[l] - PER_FORM * HOURS[l] / H) < 1, (l, ALLOC[l])
    assert sum(ALLOC.values()) == PER_FORM


def gameable(opts, c):
    L = [len(o[0]) for o in opts]
    r = max(L[:c] + L[c + 1:])
    return L[c] > r and (L[c] - r) >= MARGIN_CHARS and L[c] >= r * (1 + MARGIN_FRAC)


def key_longest(opts, c):
    return len(opts[c][0]) > max(len(o[0]) for j, o in enumerate(opts) if j != c)


def lead_in(q):
    """Coarse lead-in type of the question's own asking sentence (stratification only)."""
    last = re.split(r"(?<=[.!?;])\s+", q["q"].strip())[-1].lower()
    if re.search(r"\b(next step|next test|most appropriate|should be (ordered|requested|done|used)|which (initial |next |best |first )?(test|study|studies|imaging|modality|view|probe|scan|product|component)\b)", last):
        return "test"
    if re.search(r"\b(disorder|diagnosis|condition|pattern|finding|shows?|interpretation|explains?|fits?|most likely|likely cause|cause)\b", last):
        return "interpret"
    if re.match(r"(why|how|what happens|what causes|by what|what mechanism|what separates)", last):
        return "mechanism"
    if re.search(r"\b(value|gap|level|range|threshold|percent|rate)\b", last):
        return "value"
    return "identify"


def _norm(t):
    t = t.lower(); t = re.sub(r"\([^)]*\)", "", t); t = re.sub(r"[^a-z0-9 ]", " ", t)
    t = re.sub(r"\b(a|an|the|of|in|and|or|to|is|are|it|its)\b", " ", t)
    return re.sub(r"\s+", " ", t).strip()


def is_fixed(q):
    return bool(q.get("ordered")) or bool(ordered_kind([o[0] for o in q["opts"]]))


def check_rules(q):
    """The standing content rules, re-asserted on every master question."""
    w = q["q"][:60]
    assert len(q["opts"]) == 4, w
    assert 0 <= q["c"] < 4, w
    assert q["q"].rstrip().endswith("?") and q["q"].count("?") == 1, "%s: one ask per stem" % w
    assert not CITES.search(q["q"]), "%s: stem cites the course" % w
    assert len({o[0] for o in q["opts"]}) == 4, "%s: duplicate option" % w
    assert q["opts"][q["c"]][1].startswith("Correct"), "%s: key explanation" % w
    for j, o in enumerate(q["opts"]):
        t, e = o[0], o[1]
        assert len(e) >= 60, "%s: explanation under 60 characters" % w
        assert not CITES_OPT.search(t) and not CITES_OPT.search(e), "%s: option cites the course" % w
        if j != q["c"]:
            assert not e.startswith("Correct"), "%s: distractor opens Correct" % w
    assert q.get("cite"), w
    if ordered_kind([o[0] for o in q["opts"]]):
        assert is_monotonic([o[0] for o in q["opts"]]), "%s: numeric options out of order" % w
    if q.get("img"):
        assert q.get("alt") and q.get("slide"), "%s: picture without alt or slide" % w
        assert os.path.exists(os.path.join(ROOT, FOLDER, q["img"])), "%s: missing %s" % (w, q["img"])
        assert re.search(r"-fig-\d+\.(jpg|png|webp|gif)$", q["img"]), "%s: picture name is not a number" % w
        assert q["opts"][q["c"]][0].lower() not in q["alt"].lower(), "%s: alt names the answer" % w


def page_q(q):
    """The question exactly as its master page will carry it (no mis, no build-only fields)."""
    r = {k: v for k, v in q.items() if not k.startswith("_") and k not in ("mis", "slot", "ordered")}
    r["opts"] = [list(o[:2]) for o in q["opts"]]
    return r


def review_state(rec, q):
    """'clean' / 'flagged' / 'none', hashed as the master page reads the item (blind_review check's own join)."""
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


def chain_vignettes():
    import abchain_pdm_e4 as C
    out = []
    for case in getattr(C, "CASES", []):
        v = case.get("vignette") if isinstance(case, dict) else None
        if v:
            out.append(_norm(v)[:80])
    return out


def load():
    """{lecture: [candidate, with _ fields]}, plus the cluster limits as (max, [candidate stems])."""
    out, clusters = {}, []
    for l in LECS:
        part = importlib.import_module("pdm_%s_partition" % l)
        sets = json.load(open(os.path.join(HERE, "pdm_%s_sets.json" % l), encoding="utf-8"))
        shipped = {s["q"]: (k, s) for k in sorted(sets) for s in sets[k]}
        pool = list(part.POOL)
        for mx, ids in getattr(part, "CLUSTERS", []):
            clusters.append((mx, l, [pool[i]["q"] for i in ids]))
        seen = set()
        qs = []
        for p in pool:
            assert p["q"] not in seen, "duplicate pool stem " + p["q"][:60]
            seen.add(p["q"])
            if any(p["q"].startswith(x) for x in EXCLUDE):
                continue
            if p["q"] in shipped:
                k, s = shipped[p["q"]]
                s = copy.deepcopy(s)
                assert sorted(o[0] for o in s["opts"]) == sorted(o[0] for o in p["opts"]), "%s: shipped drifted" % p["q"][:60]
                q = dict(p, opts=s["opts"], c=s["c"])       # shipped option text, explanations and order
                for f in ("img", "alt", "slide", "cite"):
                    if f in s:
                        q[f] = s[f]
                q["_set"] = k
            else:
                q = copy.deepcopy(p)
                if ordered_kind([o[0] for o in q["opts"]]):
                    q = order_options(q)
                q["_set"] = None
            q["_fixed"] = is_fixed(q)
            if not q["_fixed"]:                             # key first; the form decides its letter
                key = q["opts"][q["c"]]
                q["opts"] = [key] + [o for i, o in enumerate(q["opts"]) if i != q["c"]]
                q["c"] = 0
            q["_lec"] = l
            q["_lead"] = lead_in(q)
            check_rules(q)
            qs.append(q)
        assert sum(1 for q in qs if q["_set"]) == 60 - sum(1 for s in shipped if any(s.startswith(x) for x in EXCLUDE)), l
        out[l] = qs
    return out, clusters


def pair_weights(items):
    W = defaultdict(dict)

    def add(i, j, w):
        if i != j:
            W[i][j] = W[j][i] = max(W[i].get(j, 0), w)
    keys = [_norm(q["opts"][q["c"]][0]) for q in items]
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
    data, clusters = load()
    items, states, hashes = [], [], []
    for l in LECS:
        for q in data[l]:
            st, h = review_state(rec, q)
            items.append(q); states.append(st); hashes.append(h)
    hasblind_all = [bool(BR.blind_of(rec, h)) for h in hashes]
    print("review records over %d candidates: %s" % (len(items), dict(Counter(states))))
    for l in LECS:
        c = Counter(s for q, s in zip(items, states) if q["_lec"] == l)
        print("   %-34s %s (need %d)" % (LEC_NAME[l], dict(c), ALLOC[l] * 5))
    keep = [i for i, s in enumerate(states) if (s != "flagged" if DRAFT else s == "clean")]
    items = [items[i] for i in keep]; states = [states[i] for i in keep]; hashes = [hashes[i] for i in keep]
    hasblind = [hasblind_all[i] for i in keep]
    for l in LECS:
        n = sum(1 for q in items if q["_lec"] == l)
        assert n >= ALLOC[l] * 5, "%s: only %d usable candidates for %d slots (%s)" % (
            l, n, ALLOC[l] * 5, "DRAFT" if DRAFT else "FINAL: review more held items or write new ones")
    stem_idx = defaultdict(list)
    for i, q in enumerate(items):
        stem_idx[q["q"]].append(i)
    CL = []
    for mx, l, sts in clusters:
        ids = [i for s in sts for i in stem_idx.get(s, []) if items[i]["_lec"] == l]
        if len(ids) > mx:
            CL.append((mx, set(ids)))
    W = pair_weights(items)
    NF, UNUSED = len(FORMS), len(FORMS)
    idx_by_lec = {l: [i for i, q in enumerate(items) if q["_lec"] == l] for l in LECS}
    n_io = {l: len({items[i]["io"] for i in idx_by_lec[l]}) for l in LECS}

    bucket = [None] * len(items)
    for l in LECS:
        ids = idx_by_lec[l][:]
        rng.shuffle(ids)
        ids.sort(key=lambda i: (states[i] != "clean", 0 if items[i].get("img") else 1))
        keep_n = ALLOC[l] * NF
        for k, i in enumerate(ids[:keep_n]):
            bucket[i] = k % NF
        for i in ids[keep_n:]:
            bucket[i] = UNUSED

    def form_cost(ids):
        c = 0.0
        s = set(ids)
        pics = Counter(items[i]["img"] for i in ids if items[i].get("img"))
        c += sum(v - 1 for v in pics.values()) * 50
        c += sum(w for i in ids for j, w in W[i].items() if j in s) / 2
        for mx, cl in CL:
            c += max(0, len(cl & s) - mx) * 8
        top = Counter((items[i]["_lec"], items[i]["topic"]) for i in ids)
        c += sum(max(0, v - 3) for v in top.values()) * 1.5
        lg = sum(key_longest(items[i]["opts"], items[i]["c"]) for i in ids)
        c += max(0, lg - 18) * 1.0
        c += sum(gameable(items[i]["opts"], items[i]["c"]) for i in ids) * 10
        c += sum(2 if hasblind[i] else 6 for i in ids if states[i] != "clean")   # DRAFT only: as few unreviewed as possible
        return c

    def lec_cost(l):
        per = [[i for i in idx_by_lec[l] if bucket[i] == b] for b in range(NF)]
        c = 0.0
        for field, wgt in (("_lead", 3), ("io", 3), ("topic", 0.5)):
            vals = {items[i][field] for i in idx_by_lec[l] if bucket[i] != UNUSED}
            for v in vals:
                cnt = [sum(1 for i in p if items[i][field] == v) for p in per]
                c += max(0, max(cnt) - min(cnt) - 1) * wgt
        img = [sum(1 for i in p if items[i].get("img")) for p in per]
        c += max(0, max(img) - min(img) - 1) * 6
        c += sum(1 for i in idx_by_lec[l] if bucket[i] == UNUSED and items[i].get("img") and states[i] == "clean") * 0.4
        c += sum(max(0, min(n_io[l], ALLOC[l]) - len({items[i]["io"] for i in p})) for p in per) * 2.0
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
        for l in LECS:     # three unused unreviewed spares per lecture in case a chosen one fails review
            sp = [i for i in idx_by_lec[l] if bucket[i] == UNUSED and states[i] == "none"]
            rng.shuffle(sp)
            spare += [hashes[i] for i in sp[:3]]
        print("DRAFT: %d chosen items need review (+%d spares): %s" % (
            len(chosen_unreviewed), len(spare),
            dict(Counter(items[i]["_lec"] for f in forms_ids for i in f if states[i] != "clean"))))
        if need_out:
            open(need_out, "w").write("\n".join(chosen_unreviewed + spare) + "\n")
            print("wrote", need_out)
    else:
        assert not chosen_unreviewed, "FINAL picked an item without a clean record"

    # ---- hard assertions on the selection
    for fi, ids in enumerate(forms_ids):
        assert len(ids) == PER_FORM, (fi, len(ids))
        lc = Counter(items[i]["_lec"] for i in ids)
        assert all(lc[l] == ALLOC[l] for l in LECS), (fi, lc)
        pics = Counter(items[i]["img"] for i in ids if items[i].get("img"))
        assert all(v == 1 for v in pics.values()), "Form %s repeats a picture" % FORMS[fi]

    # ---- positions, per form
    result = {}
    for fi, name in enumerate(FORMS):
        mine = [copy.deepcopy(items[i]) for i in forms_ids[fi]]
        fixed = [q for q in mine if q["_fixed"]]
        free = [q for q in mine if not q["_fixed"]]
        letters = {id(q): q["c"] for q in fixed}
        # initial: per lecture cycle from a rotating start
        for li, l in enumerate(LECS):
            fl = sorted([q for q in free if q["_lec"] == l], key=lambda q: (0 if q.get("img") else 1, q["_lead"], q["io"], q["q"]))
            start = (li + fi) % 4
            for k, q in enumerate(fl):
                letters[id(q)] = (start + k) % 4

        def pcost():
            c = 0.0
            tot = Counter(letters[id(q)] for q in mine)
            c += sum((tot[x] - 15) ** 2 for x in range(4)) * 100
            for l in LECS:
                cc = Counter(letters[id(q)] for q in mine if q["_lec"] == l)
                n = ALLOC[l]
                c += sum(max(0, cc[x] - math.ceil(n / 4)) + max(0, math.floor(n / 4) - cc[x]) for x in range(4)) * 20
            pic = Counter(letters[id(q)] for q in mine if q.get("img"))
            npic = sum(pic.values())
            c += sum((pic[x] - npic / 4) ** 2 for x in range(4))
            for ld in {q["_lead"] for q in mine}:
                cc = Counter(letters[id(q)] for q in mine if q["_lead"] == ld)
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
    cv = chain_vignettes()
    for n in FORMS:
        for q in result[n]:
            check_rules(q)
            assert not any(v and v in _norm(q["q"]) for v in cv), "%s: reuses a Case Chain vignette" % q["q"][:60]

    # ---- report
    print("ALLOCATION per form (hours %s of 9): %s" % (HOURS, {LEC_NAME[l]: ALLOC[l] for l in LECS}))
    report = {"alloc": ALLOC, "hours": HOURS, "forms": {}}
    for fi, name in enumerate(FORMS):
        f = result[name]
        pos = Counter(q["c"] for q in f)
        gm = sum(gameable(q["opts"], q["c"]) for q in f)
        lg = sum(key_longest(q["opts"], q["c"]) for q in f)
        img = sum(1 for q in f if q.get("img"))
        held = sum(1 for q in f if not q["_set"])
        s = set(forms_ids[fi])
        leaks = sum(1 for i in forms_ids[fi] for j in W[i] if j in s) // 2
        print("Form %s: 60 q | A/B/C/D %d/%d/%d/%d | gameable %d (%.1f%%) | key longest %d (%.0f%%) | pictures %d | held-back items %d | residual pair flags %d"
              % (name, pos[0], pos[1], pos[2], pos[3], gm, gm / 60 * 100, lg, lg / 60 * 100, img, held, leaks))
        lp = {l: dict(sorted(Counter("ABCD"[q["c"]] for q in f if q["_lec"] == l).items())) for l in LECS}
        print("        positions per lecture:", lp)
        report["forms"][name] = dict(gameable=gm, key_longest=lg, positions={"ABCD"[k]: v for k, v in sorted(pos.items())},
                                     pictures=img, held_back_items=held, lecture_positions=lp, residual_pair_flags=leaks,
                                     per_lecture_pictures={l: sum(1 for q in f if q["_lec"] == l and q.get("img")) for l in LECS},
                                     leadins=dict(Counter(q["_lead"] for q in f)))
    for field in ("_lead", "io"):
        cell = defaultdict(lambda: [0] * NF)
        for fi, name in enumerate(FORMS):
            for q in result[name]:
                cell[(q["_lec"], q[field])][fi] += 1
        worst = max(max(v) - min(v) for v in cell.values())
        print("(lecture, %s) cells: %d, widest spread across forms = %d" % (field.strip("_"), len(cell), worst))
        report["widest_spread_" + field.strip("_")] = worst
    report["held_back_used"] = {l: sum(1 for n in FORMS for q in result[n] if q["_lec"] == l and not q["_set"]) for l in LECS}
    print("held-back pool items used per lecture:", report["held_back_used"])
    if dry or DRAFT:
        if DRAFT and not dry:
            path = os.path.join(ROOT, FOLDER, "master-exams.json")
            json.dump({n: [page_q(q) for q in result[n]] for n in FORMS}, open(path, "w", encoding="utf-8"), ensure_ascii=False)
            print("DRAFT written to", os.path.relpath(path, ROOT), "(for review export only; re-run FINAL before shipping)")
        return
    path = os.path.join(ROOT, FOLDER, "master-exams.json")
    json.dump({n: [page_q(q) for q in result[n]] for n in FORMS}, open(path, "w", encoding="utf-8"), ensure_ascii=False)
    rep = os.path.join(HERE, "pdm_e4_masters_report.json")
    json.dump(report, open(rep, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    print("wrote", os.path.relpath(path, ROOT), "and", os.path.basename(rep))


if __name__ == "__main__":
    need = None
    if "--need-review" in sys.argv:
        need = sys.argv[sys.argv.index("--need-review") + 1]
    build(dry="--dry-run" in sys.argv, need_out=need)
