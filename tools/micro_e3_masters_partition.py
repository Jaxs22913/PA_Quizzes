#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Assemble the five Microbiology Exam 3 Master Exams, 5 x 60 (shape from tools/micro_e2_masters_partition.py).

    python3 tools/micro_e3_masters_partition.py            # build, report, write the JSON
    python3 tools/micro_e3_masters_partition.py --dry-run  # build and report, write nothing

Then tools/render_micro_e3_masters.py renders the five pages, and tools/add_stable_qids.py gives them ids.

BLOCK. Exam 3 (Wednesday 2026-12-02, calendar-data.js "EXAM #3 (14-19)") covers Lectures 14-19, all built:
14 Gram-Negative Bacilli (Webster), 15 Fungi (Fair), 16 Food Safety (Fair), 17 Parasites (Webster; deck file
"Lecture 16"), 18 DNA Viruses (Webster), 19 RNA Viruses (Fair).

ALLOCATION: by scheduled hours (timetable_weighted_exams; calendar-data.js lines 214, 233, 234, 250, 262, 279):
Lectures 14, 17 and 18 are three-hour slots (1-4 pm), Lectures 15, 16 and 19 two-hour slots, 15 hours in all. 60 x
hours / 15 is a whole number for every lecture: 12 / 8 / 8 / 12 / 12 / 8 in EVERY form (60 / 40 / 40 / 60 / 60 / 40
over the five forms).

WHERE THE QUESTIONS COME FROM: the FULL pools (tools/micro_l{14..19}_pool_*.py), minus each lecture partition's
EXCLUDE list, plus master-only pools written to fill Professor Webster's Know-cold gaps (tools/micro_l14_pool_m.py,
micro_l17_pool_m.py, micro_l18_pool_m.py). The 120 Webster Review master questions (tools/micro_e3_webster_pool_*.py)
are a separate exam and are NOT drawn on. EVERY QUESTION SHIPPED HERE HAS A CURRENT BLIND RECORD WHOSE PICK IS THE KEY
AND A CURRENT AUDIT PASS in tools/blind_review.json (REQUIRE_PASS). While a candidate is still unreviewed the search may
use it at a cost (POOL_ONLY_COST); --allow-unreviewed renders such a draft for the review export, and the final build
(without the flag) refuses anything not passed. Items that failed review are listed in FAILED and never used.

PROFESSOR WEBSTER'S EXAM 3 REVIEW (13 November 2026, Lecture 18 recording part 2 [55:18] and part 3; page
micro-exam-3-webster-review.html) WEIGHTS HER THREE LECTURES (14, 17, 18). Every form carries at least one question for
each item she put at "Know cold" (COLD below: 13 for Lecture 14, 12 for Lecture 17, 10 for Lecture 18). One question may
count for two items (an O157:H7 question is one of the four Escherichia coli types; an enterotoxigenic question is the
toxigenic side of toxigenic versus invasive), which is how Lecture 14's 13 items fit its 12 slots. Lecture 17's 12 items
fill its 12 slots, so her "Know it" parasites (Trypanosoma brucei, Leishmania, Loa loa and Toxocara, the flukes, the
tapeworms) appear only where a question also serves a Know-cold item; her Light-touch items contribute nothing by
choice. Dr. Fair's lectures (15, 16, 19) stay purely hours-weighted: the review is silent on them, which is not a skip.

STRATIFICATION (cms_ophtho_masters): every (lecture, lead-in) and (lecture, objective) cell is spread across the five
forms within one of even where supply allows. Simulated annealing (seeded) over swaps INSIDE a lecture keeps out of one
form: a question whose key appears in another's stem, two questions with one key, the topic quizzes' near-twin
CLUSTERS, near-identical stems, and one picture twice.

POSITIONS: permuted PER FORM onto exactly 15/15/15/15, each lecture's letters as even as its 8 or 12 allow, picture and
lead-in letters balanced; numeric (ordered) option sets keep ascending order; no letter and no lecture more than three
in a row.
"""
import sys, os, json, random, re, importlib, math
from collections import Counter, defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import blind_review as BR

FOLDER = "Microbiology Exam 3"
FORMS = ["A", "B", "C", "D", "E"]
LECS = [14, 15, 16, 17, 18, 19]
LEC_NAME = {14: "L14 Gram-Negative Bacilli", 15: "L15 Fungi", 16: "L16 Food Safety", 17: "L17 Parasites",
            18: "L18 DNA Viruses", 19: "L19 RNA Viruses"}
HOURS = {14: 3, 15: 2, 16: 2, 17: 3, 18: 3, 19: 2}
PER_FORM, SEED = 60, 20261202
ALLOC = {l: PER_FORM * h // sum(HOURS.values()) for l, h in HOURS.items()}
assert sum(ALLOC.values()) == PER_FORM and all(PER_FORM * h % sum(HOURS.values()) == 0 for h in HOURS.values())
POOLS = {14: ["micro_l14_pool_a", "micro_l14_pool_b", "micro_l14_pool_m"],
         15: ["micro_l15_pool_a", "micro_l15_pool_b"],
         16: ["micro_l16_pool_a", "micro_l16_pool_b"],
         17: ["micro_l17_pool_%s" % x for x in "abcde"] + ["micro_l17_pool_m"],
         18: ["micro_l18_pool_%s" % x for x in "abcd"] + ["micro_l18_pool_m"],
         19: ["micro_l19_pool_%s" % x for x in "abcd"]}
PICTURE_DIR = os.path.join(ROOT, FOLDER)
POOL_ONLY_COST = 1.0
UNREVIEWED_COST = 6.0
RESTARTS = 4
MARGIN_CHARS, MARGIN_FRAC = 8, 0.18
CITES = re.compile(r"(?i)\b(lecture|deck|professor|this course|in class|syllabus|lecturer)\b|\bslides? \d|"
                   r"\b(?:the|these|this) slides\b|\bon (?:the|this) slide\b")
# Stems kept out after review (blind pick differed from the key, or the audit said revise/hold and the item was not
# repaired): filled in as the review comes back.
FAILED = set()


# ------------------------------------------------------------------ Professor Webster's Know-cold items
def _t(q):
    return (q["q"] + " " + q["opts"][q["c"]][0]).lower()


def top(*ts):
    return lambda q: q["topic"] in ts


def kw(rx):
    return lambda q: re.search(rx, _t(q)) is not None


def any_(*ps):
    return lambda q: any(p(q) for p in ps)


HERPES = ("Herpesvirus family", "Herpes simplex virus type 1", "Herpes simplex virus type 2", "Herpes of the newborn",
          "Human herpesviruses 6 and 7", "Human herpesvirus 8", "Cytomegalovirus", "Epstein-Barr virus",
          "Varicella zoster virus")
CHART = ("Hepatitis B virus", "Adenovirus", "Human papillomavirus", "Polyomaviruses", "Parvovirus B19",
         "Adeno-associated virus", "Molluscum contagiosum", "Mpox", "Cowpox", "Orf virus", "Variola and smallpox")
COLD = [
    (14, "Pseudomonas aeruginosa", top("Pseudomonas aeruginosa")),
    (14, "Francisella and rabbit fever", any_(top("Francisella"), kw(r"francisella|tularemia|rabbit fever"))),
    (14, "Bordetella pertussis", top("Bordetella")),
    (14, "Legionella", top("Legionella")),
    (14, "toxigenic vs invasive diarrhea", kw(r"toxigenic|invasive|bloody")),
    (14, "coliform vs non-coliform: lactose", kw(r"lactose|coliform|macconkey|eosin")),
    (14, "the four Escherichia coli types", top("ETEC", "EIEC", "EPEC", "EHEC", "Escherichia coli")),
    (14, "O157:H7 and HUS", kw(r"o157|hemolytic uremic")),
    (14, "Proteus swarming", any_(top("Proteus & relatives"), kw(r"proteus|swarm"))),
    (14, "Salmonella Typhi and the carrier", kw(r"typhi\b|typhoid|carrier")),
    (14, "Yersinia pestis", top("Yersinia pestis")),
    (14, "Haemophilus", top("Haemophilus")),
    (14, "endotoxin", any_(top("Endotoxin"), kw(r"endotoxin|lipopolysaccharide|lipid a\b"))),
    (17, "Entamoeba histolytica", top("Entamoeba histolytica")),
    (17, "Naegleria and Acanthamoeba", top("Naegleria fowleri", "Acanthamoeba")),
    (17, "Giardia", top("Giardia lamblia")),
    (17, "Trichomonas", top("Trichomonas vaginalis")),
    (17, "Trypanosoma cruzi", top("Trypanosoma cruzi")),
    (17, "Plasmodium", top("Plasmodium")),
    (17, "Toxoplasma", top("Toxoplasma gondii")),
    (17, "Cryptosporidium and Cyclospora", top("Cryptosporidium", "Cyclospora cayetanensis")),
    (17, "what damage worms do", any_(top("Helminth pathology & diagnosis"),
                                     kw(r"blockage|migrat|feeding on|toxic (worm )?secretion"))),
    (17, "Enterobius", top("Enterobius vermicularis")),
    (17, "Trichinella", top("Trichinella spiralis")),
    (17, "why so few antiparasitic drugs", kw(r"eukaryot.*(drug|toxic)|(drug|toxic).*eukaryot|few(er)? drugs|"
                                              r"antiprotozoan|antihelminthic|side effect")),
    (18, "animal virus vs phage replication", top("Animal virus replication")),
    (18, "structure; envelope from budding", any_(top("Viral structure"), kw(r"envelope.*bud|bud.*envelope"))),
    (18, "acute, persistent chronic, persistent latent", top("Acute, chronic and latent infections")),
    (18, "oncogenic viruses", kw(r"oncogen|cancer|carcinoma|lymphoma|sarcoma")),
    (18, "teratogenic viruses", kw(r"teratogen|birth defect|congenital")),
    (18, "the eight human herpesviruses", top(*HERPES)),
    (18, "poxviruses multiply in the cytoplasm", kw(r"cytoplasm")),
    (18, "varicella zoster: when contagious", top("Varicella zoster virus")),
    (18, "Kaposi sarcoma herpesvirus", any_(top("Human herpesvirus 8"), kw(r"kaposi|herpesvirus 8"))),
    (18, "her chart: the other DNA viruses", top(*CHART)),
]


def gameable(opts, c):
    L = [len(o[0]) for o in opts]
    r = max(L[:c] + L[c + 1:])
    return L[c] > r and (L[c] - r) >= MARGIN_CHARS and L[c] >= r * (1 + MARGIN_FRAC)


def key_longest(opts, c):
    return len(opts[c][0]) > max(len(o[0]) for j, o in enumerate(opts) if j != c)


def lead_in(q):
    if q.get("img"):
        return "picture"
    last = re.split(r"(?<=[.!?;])\s+", q["q"].strip())[-1].lower()
    if re.search(r"\b(transmit|transmitted|spread|vector|carrie[sd]|acquire|acquired|reservoir|route)\b", last):
        return "transmission"
    if re.search(r"\b(treat|treatment|therapy|drug|antibiotic|prevent|prevention|vaccine|vaccination)\b", last):
        return "treat"
    if re.search(r"\b(test|diagnos\w*|stain\w*|culture\w*|medium|media|agar|identify|detect\w*)\b", last):
        return "lab"
    if re.match(r"(why|how|what happens|what causes|by what|what makes|what does .* do)", last):
        return "mechanism"
    if re.search(r"\bwhich (organism|bacterium|bacteria|genus|species|pathogen|virus|parasite|fungus|disease|"
                 r"condition|type|term|stage|form|family)", last):
        return "identify"
    return "define"


def _norm(t):
    t = t.lower(); t = re.sub(r"\([^)]*\)", "", t); t = re.sub(r"[^a-z0-9 ]", " ", t)
    t = re.sub(r"\b(a|an|the|of|in|and|or|to|is|are|it|its|by|for|with|on)\b", " ", t)
    return re.sub(r"\s+", " ", t).strip()


def check_rules(q, where):
    w = "%s: %s" % (where, q["q"][:60])
    assert len(q["opts"]) == 4, w
    assert 0 <= q["c"] < 4, w
    assert q["q"].rstrip().endswith("?") and q["q"].count("?") == 1, "%s: one ask per stem" % w
    assert not CITES.search(q["q"]), "%s: stem cites the course" % w
    assert len({o[0] for o in q["opts"]}) == 4, "%s: duplicate option" % w
    assert q["opts"][q["c"]][1].startswith("Correct"), "%s: key explanation" % w
    for j, o in enumerate(q["opts"]):
        assert len(o[1]) >= 60, "%s: explanation under 60 characters" % w
        assert not CITES.search(o[0]) and not CITES.search(o[1]), "%s: option cites the course" % w
        if j != q["c"]:
            assert not o[1].startswith("Correct"), "%s: distractor opens Correct" % w
    assert q.get("cite"), w
    if q.get("img"):
        assert q.get("alt") and q.get("slide"), "%s: picture without alt or slide" % w
        assert os.path.exists(os.path.join(PICTURE_DIR, q["img"])), "%s: missing %s" % (w, q["img"])


# ------------------------------------------------------------------ review status (tools/blind_review.json)
REC = BR.load_records()


def review_status(r):
    """'pass' = a current blind record whose pick is the key AND a current audit pass, computed exactly as
    tools/blind_review.py does (its Q class, `mis` attached from the pool sources)."""
    q = BR.Q(FOLDER, FOLDER + "/master", 0, {k: v for k, v in r.items() if k != "mis"})
    BR.attach_sources([q])
    b = BR.blind_of(REC, q.h)
    if not b:
        return "unreviewed"
    if BR.norm(b.get("pick_text") or "") != BR.norm(q.key_text):
        return "blind-miss"
    a = BR.audit_current(REC, q)
    if not a:
        return "audit-missing"
    return "pass" if a.get("verdict") == "pass" else "audit-" + str(a.get("verdict"))


def pool_records(l):
    out = {}
    for mod in POOLS[l]:
        try:
            m = importlib.import_module(mod)
        except ModuleNotFoundError:
            continue
        for name, v in vars(m).items():
            if name.isupper() and isinstance(v, list) and v and isinstance(v[0], dict) and "q" in v[0]:
                for r in v:
                    assert r["q"] not in out, "duplicate pool stem: %r" % r["q"][:80]
                    out[r["q"]] = r
    return out


def partition_module(l):
    try:
        return importlib.import_module("micro_l%d_partition" % l)
    except Exception as e:
        print("  (no partition module for L%d: %s)" % (l, e))
        return None


def load(allow_unreviewed):
    items, clusters, dropped = [], [], Counter()
    status_count = defaultdict(Counter)
    for l in LECS:
        pool = pool_records(l)
        pm = partition_module(l)
        excl = set(getattr(pm, "EXCLUDE", ()) or ()) if pm else set()
        sets = json.load(open(os.path.join(HERE, "micro_l%d_sets.json" % l), encoding="utf-8"))
        shipped = {q["q"] for qs in sets.values() for q in qs}
        assert shipped <= set(pool), "L%d: a shipped stem is not in the pool" % l
        for st, r in pool.items():
            if st in excl or st in FAILED:
                dropped[l] += 1
                continue
            try:
                check_rules(r, "L%d" % l)
            except AssertionError as e:
                print("  skip (fails a house rule):", e)
                dropped[l] += 1
                continue
            rs = review_status(r)
            status_count[l][rs] += 1
            if rs != "pass" and not (allow_unreviewed and rs == "unreviewed"):
                dropped[l] += 1
                continue
            q = json.loads(json.dumps({k: v for k, v in r.items() if k != "mis"}))
            q["_mis"] = r.get("mis")
            q["_lec"] = l
            q["_shipped"] = st in shipped
            q["_reviewed"] = rs == "pass"
            q["_lead"] = lead_in(q)
            q["_cold"] = [k for k, (cl, _, f) in enumerate(COLD) if cl == l and f(q)]
            items.append(q)
        if pm is not None and hasattr(pm, "CLUSTERS") and hasattr(pm, "POOL"):
            for n, cl in pm.CLUSTERS:
                stems = {pm.POOL[i]["q"] for i in cl}
                if len(stems) > 1:
                    clusters.append((n, stems))
        for mod in POOLS[l]:
            if mod.endswith("_m"):
                try:
                    m = importlib.import_module(mod)
                except ModuleNotFoundError:
                    continue
                for n, prefixes in getattr(m, "CLUSTERS_M", []):
                    stems = {s for s in pool for p in prefixes if s.startswith(p)}
                    if len(stems) > 1:
                        clusters.append((n, stems))
    for l in LECS:
        print("  L%d review status of usable pool items: %s" % (l, dict(status_count[l])))
    return items, clusters, dropped


def pair_weights(items, clusters):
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
    by_stem = {q["q"]: i for i, q in enumerate(items)}
    for n, stset in clusters:
        ids = [by_stem[s] for s in stset if s in by_stem]
        for a in ids:
            for b in ids:
                if a < b:
                    add(a, b, 8)
    for i in range(len(items)):
        for j in range(i + 1, len(items)):
            if keys[i] == keys[j]:
                add(i, j, 3)
            if items[i]["_lec"] == items[j]["_lec"]:
                jac = len(toks[i] & toks[j]) / max(1, len(toks[i] | toks[j]))
                if jac >= 0.6:
                    add(i, j, 4)
    return W


def picture_id(q):
    return q.get("img") or None


def main():
    dry = "--dry-run" in sys.argv
    allow = "--allow-unreviewed" in sys.argv
    rng = random.Random(SEED)
    items, clusters, dropped = load(allow)
    print("candidates per lecture:", {LEC_NAME[l]: sum(1 for q in items if q["_lec"] == l) for l in LECS},
          "| left out:", dict(dropped))
    W = pair_weights(items, clusters)
    NF, UNUSED = len(FORMS), len(FORMS)
    idx_by_lec = {l: [i for i, q in enumerate(items) if q["_lec"] == l] for l in LECS}
    for l in LECS:
        assert len(idx_by_lec[l]) >= ALLOC[l] * NF, "L%d has %d usable questions, needs %d" % (
            l, len(idx_by_lec[l]), ALLOC[l] * NF)
    supply = Counter(k for q in items for k in q["_cold"])
    short = {COLD[k][1]: supply[k] for k in range(len(COLD)) if supply[k] < NF}
    if short:
        print("Know-cold items with fewer than five usable questions:", short)

    def form_cost(ids):
        c = 0.0
        pic = Counter(picture_id(items[i]) for i in ids if items[i].get("img"))
        c += sum(v - 1 for v in pic.values()) * 50
        s = set(ids)
        c += sum(w for i in ids for j, w in W[i].items() if j in s) / 2
        top_ = Counter((items[i]["_lec"], items[i]["topic"]) for i in ids)
        c += sum(max(0, v - 3) for v in top_.values()) * 1.5
        c += sum(gameable(items[i]["opts"], items[i]["c"]) for i in ids) * 10
        lg = sum(key_longest(items[i]["opts"], items[i]["c"]) for i in ids)
        c += max(0, lg - 18) * 1.0
        have = Counter(k for i in ids for k in items[i]["_cold"])
        c += sum(30 for k in range(len(COLD)) if not have[k])
        c += sum(POOL_ONLY_COST for i in ids if not items[i]["_shipped"])
        c += sum(UNREVIEWED_COST for i in ids if not items[i]["_reviewed"])
        return c

    def lec_cost(l, bucket):
        per = [[i for i in idx_by_lec[l] if bucket[i] == b] for b in range(NF)]
        c = 0.0
        for field, wgt in (("_lead", 3), ("io", 2), ("topic", 0.6)):
            vals = {items[i][field] for i in idx_by_lec[l] if bucket[i] != UNUSED}
            for v in sorted(vals):
                cnt = [sum(1 for i in p if items[i][field] == v) for p in per]
                c += max(0, max(cnt) - min(cnt) - 1) * wgt
        img = [sum(1 for i in p if items[i].get("img")) for p in per]
        c += max(0, max(img) - min(img) - 1) * 4
        n_io = len({items[i]["io"] for i in idx_by_lec[l]})
        c += sum(max(0, min(n_io, 6) - len({items[i]["io"] for i in p})) for p in per) * 1.5
        return c

    def search(rng):
        bucket = [UNUSED] * len(items)
        for l in LECS:
            ids = idx_by_lec[l][:]
            rng.shuffle(ids)
            ids.sort(key=lambda i: (0 if items[i]["_reviewed"] else 1, 0 if items[i]["_cold"] else 1,
                                    0 if items[i]["_shipped"] else 1))
            need = [ALLOC[l]] * NF
            f = 0
            for i in ids:
                if not any(need):
                    break
                while need[f % NF] == 0:
                    f += 1
                bucket[i] = f % NF
                need[f % NF] -= 1
                f += 1
            assert all(n == 0 for n in need), (l, need)
        forms_ids = [[i for i in range(len(items)) if bucket[i] == b] for b in range(NF)]
        fcost = [form_cost(f) for f in forms_ids]
        lcost = {l: lec_cost(l, bucket) for l in LECS}
        cur = sum(fcost) + sum(lcost.values())
        best = (cur, bucket[:])
        steps = 300000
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
            nl = lec_cost(l, bucket)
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
        return best

    runs = [search(random.Random(SEED + r)) for r in range(RESTARTS)]
    print("restart costs:", [round(r[0], 2) for r in runs])
    cur, bucket = min(runs, key=lambda r: r[0])
    forms_ids = [[i for i in range(len(items)) if bucket[i] == b] for b in range(NF)]
    print("search cost %.2f: forms %s | lectures %s" % (cur, [round(form_cost(f), 1) for f in forms_ids],
                                                       {l: round(lec_cost(l, bucket), 1) for l in LECS}))

    # ---- hard assertions
    missing_cold = {}
    for fi, ids in enumerate(forms_ids):
        lc = Counter(items[i]["_lec"] for i in ids)
        assert all(lc[l] == ALLOC[l] for l in LECS), (fi, lc)
        pic = Counter(picture_id(items[i]) for i in ids if items[i].get("img"))
        assert all(v == 1 for v in pic.values()), "Form %s repeats a picture" % FORMS[fi]
        have = Counter(k for i in ids for k in items[i]["_cold"])
        miss = [COLD[k][1] for k in range(len(COLD)) if not have[k]]
        if miss:
            missing_cold[FORMS[fi]] = miss
    if missing_cold:
        print("FORMS MISSING Know-cold items:", missing_cold)
    if not allow:
        assert not missing_cold, "a form misses a Know-cold item"
        assert all(items[i]["_reviewed"] for ids in forms_ids for i in ids), "an unreviewed question is in a form"

    # ---- positions per form: exactly 15 each, each lecture as even as it can be
    result = {}
    for fi, name in enumerate(FORMS):
        qs = [items[i] for i in forms_ids[fi]]
        letters = [k % 4 for k in range(PER_FORM)]
        rng.shuffle(letters)
        want = letters[:]
        fixed = {k: q["c"] for k, q in enumerate(qs) if q.get("ordered")}
        for k, f in fixed.items():
            if want[k] != f:
                m = next(m for m in range(PER_FORM) if m not in fixed and want[m] == f)
                want[k], want[m] = want[m], want[k]

        def pcost(w):
            c = 0.0
            for l in LECS:
                cc = Counter(w[k] for k, q in enumerate(qs) if q["_lec"] == l)
                c += 3 * (max(cc[x] for x in range(4)) - min(cc[x] for x in range(4)))
            for grp in sorted({q["_lead"] for q in qs}):
                cc = Counter(w[k] for k, q in enumerate(qs) if q["_lead"] == grp)
                n = sum(cc.values())
                c += 0.5 * sum((cc[x] - n / 4) ** 2 for x in range(4))
            pc = Counter(w[k] for k, q in enumerate(qs) if q.get("img"))
            n = sum(pc.values())
            c += sum((pc[x] - n / 4) ** 2 for x in range(4))
            return c
        pc = pcost(want)
        for _ in range(20000):
            a, b = rng.sample(range(PER_FORM), 2)
            if want[a] == want[b] or a in fixed or b in fixed:
                continue
            want[a], want[b] = want[b], want[a]
            nc = pcost(want)
            if nc <= pc:
                pc = nc
            else:
                want[a], want[b] = want[b], want[a]
        out = []
        for k, (q, w) in enumerate(zip(qs, want)):
            o = [list(x) for x in q["opts"]]
            if k in fixed:
                assert q["c"] == w
            else:
                key = o.pop(q["c"]); o.insert(w, key)
            r = {kk: v for kk, v in q.items() if not kk.startswith("_") and kk != "ordered"}
            r["opts"] = o; r["c"] = w
            for kk in ("_lec", "_lead", "_shipped", "_reviewed", "_mis"):
                r[kk] = q[kk]
            out.append(r)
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
    assert len(stems) == len(set(stems)) == PER_FORM * NF, "a question appears twice"
    for n in FORMS:
        for q in result[n]:
            check_rules(q, "Form " + n)

    # ---- report
    report = {"hours": {LEC_NAME[l]: HOURS[l] for l in LECS},
              "per_form_allocation": {LEC_NAME[l]: ALLOC[l] for l in LECS}, "forms": {}}
    for fi, name in enumerate(FORMS):
        f = result[name]
        pos = Counter(q["c"] for q in f)
        assert [pos[i] for i in range(4)] == [15, 15, 15, 15], (name, pos)
        gm = sum(gameable(q["opts"], q["c"]) for q in f)
        lg = sum(key_longest(q["opts"], q["c"]) for q in f)
        lec = Counter(q["_lec"] for q in f)
        img = sum(1 for q in f if q.get("img"))
        po = sum(1 for q in f if not q["_shipped"])
        unrev = sum(1 for q in f if not q["_reviewed"])
        cold = Counter(COLD[k][1] for q in f for k, (cl, _, fn) in enumerate(COLD) if cl == q["_lec"] and fn(q))
        print("Form %s: A/B/C/D %d/%d/%d/%d | gameable %d (%.1f%%) | key longest %d (%.0f%%) | pictures %d | "
              "pool-only %d | unreviewed %d" % (name, pos[0], pos[1], pos[2], pos[3], gm, gm / 60 * 100, lg,
                                                lg / 60 * 100, img, po, unrev))
        print("        per lecture:", {l: lec[l] for l in LECS},
              "| letters per lecture:", {l: "".join(str(Counter(q["c"] for q in f if q["_lec"] == l)[x])
                                                     for x in range(4)) for l in LECS})
        report["forms"][name] = dict(positions={"ABCD"[k]: pos[k] for k in range(4)}, gameable=gm,
                                     gameable_pct=round(gm / 60 * 100, 1), key_longest=lg, pictures=img,
                                     pool_only=po, unreviewed=unrev, per_lecture={LEC_NAME[l]: lec[l] for l in LECS},
                                     know_cold={c[1]: cold[c[1]] for c in COLD},
                                     leadins=dict(Counter(q["_lead"] for q in f)))
    for field in ("_lead", "io"):
        cell = defaultdict(lambda: [0] * NF)
        for fi, name in enumerate(FORMS):
            for q in result[name]:
                cell[(q["_lec"], q[field])][fi] += 1
        worst = max(max(v) - min(v) for v in cell.values())
        print("(lecture, %s) cells: %d, widest spread across forms = %d" % (field.strip("_"), len(cell), worst))
        report["widest_spread_" + field.strip("_")] = worst
    mo = [dict(form=n, lecture=q["_lec"], q=q["q"]) for n in FORMS for q in result[n] if not q["_shipped"]]
    report["master_only"] = mo
    report["missing_know_cold"] = missing_cold
    print("master-only (pool questions not in any topic quiz): %d -> %s"
          % (len(mo), dict(Counter(LEC_NAME[m["lecture"]] for m in mo))))
    out = {}
    for n in FORMS:
        out[n] = []
        for q in result[n]:
            r = {k: v for k, v in q.items() if not k.startswith("_")}
            if q.get("_mis"):
                r["mis"] = q["_mis"]          # blind_review reads it; the renderer strips it
            out[n].append(r)
    if dry:
        return
    path = os.path.join(ROOT, FOLDER, "master-exams.json")
    json.dump(out, open(path, "w", encoding="utf-8"), ensure_ascii=False)
    rep = os.path.join(HERE, "micro_e3_masters_report.json")
    json.dump(report, open(rep, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    print("wrote", os.path.relpath(path, ROOT), "and", os.path.basename(rep))


if __name__ == "__main__":
    main()
