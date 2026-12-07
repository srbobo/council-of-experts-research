"""Four-way comparison: {industry, role-prompted gpt-oss} seats x {plain pipeline, harness}.

Descriptive, defined on 2026-12-06 after every registered result of Cells 68,
69 and 70 was known, at the author's request. Reads stored run records only;
calls no model and writes nothing.

    .venv/bin/python bench/analysis/cell70/four_way.py
"""
import collections, json, re, statistics as st, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(ROOT)); sys.path.insert(0, str(ROOT / "train"))
from gst.smallcluster import sign_flip_p, t_interval
import run_cell70_industry_pipeline as M
from train.run_probe_domain_signature import FRAMEWORKS

C68 = M.C68
items = {it["id"]: it for it in C68.load_items(C68.TEST, C68.TEST_SHA)}
old = M.runlog.read_jsonl(C68.RUNS); c69 = M.runlog.read_jsonl(M.C69.RUNS); c70 = M.runlog.read_jsonl(M.RUNS)
FIELD = {"law": "legal", "health": "healthcare", "business": "finance"}

SET = {  # accuracy / cost rows (three replicates each)
    "harness_ind": [r for r in c69 if r["unit"] == "chain_ind"],
    "pipe_ind":    [r for r in c70 if r["unit"] == "pipe_ind"],
    "harness_gpt": [r for r in old if r["unit"] == "chain"],
    "pipe_gpt":    [r for r in old if r["unit"] == "pipeline"],
}
TEXT = {  # runs with stored seat texts (gpt harness: only the fresh Cell 69 replicate)
    "harness_ind": SET["harness_ind"],
    "pipe_ind": SET["pipe_ind"],
    "harness_gpt": [r for r in c69 if r["unit"] == "chain_gpt"],
    "pipe_gpt": SET["pipe_gpt"],
}

def seat_texts(r):
    if r.get("contributions"):
        return dict(r["contributions"])
    if r.get("proposals"):
        return {role: (t or "") for role, t in zip(r["order"], r["proposals"])}
    return {}

def _rx(k):
    k=k.lower()
    tail = "" if k in ("indemnif","amortiz") else r"(?:s|es)?(?![a-z])"
    return re.compile(r"(?<![a-z])"+re.escape(k)+tail)
_RX={f:{k:_rx(k) for k in v} for f,v in FRAMEWORKS.items()}
def terms_in(text, field=None):
    lo = (text or "").lower()
    fs = [field] if field else list(FRAMEWORKS)
    return {k.lower() for f in fs for k in FRAMEWORKS[f] if _RX[f][k].search(lo)}
def qtext(it): return (it["question"] + " " + " ".join(it["options"])).lower()

def secs(r): return sum(s.get("wall_s") or 0 for s in r.get("steps") or [])

def acc(rows): return M._per_question(rows, lambda r: True)

def by_q(rows, f):
    d = collections.defaultdict(list)
    for r in rows:
        v = f(r)
        if v is not None and v == v: d[r["item"]].append(v)
    return {k: st.mean(v) for k, v in d.items()}

def pair(a, b):
    ks = sorted(set(a) & set(b)); d = [a[k] - b[k] for k in ks]
    m, lo, hi = t_interval(d)
    return f"{m:+.3f} [{lo:+.3f}, {hi:+.3f}] p={sign_flip_p(d):.3f} n={len(d)}"

names = ["harness_ind", "pipe_ind", "harness_gpt", "pipe_gpt"]
print("setup         runs  calls  tokens  med_s  letter  right   law  health  business")
A = {}
for n in names:
    rs = SET[n]; A[n] = acc(rs)
    cat = {r["item"]: r["category"] for r in rs}
    sec = {c: st.mean(v for q, v in A[n].items() if cat[q] == c) for c in ("law", "health", "business")}
    print(f"{n:<13} {len(rs):>4} {st.mean(int(r['calls']) for r in rs):6.1f} {st.mean(int(r['tokens']) for r in rs):7.0f} "
          f"{st.median(secs(r) for r in rs):6.0f} {sum(1 for r in rs if r['letter'])/len(rs):7.3f} {st.mean(A[n].values()):6.3f} "
          f"{sec['law']:6.3f} {sec['health']:7.3f} {sec['business']:9.3f}")

print("\naccuracy, question-level paired differences")
print(" pipeline - harness, industry seats :", pair(A["pipe_ind"], A["harness_ind"]))
print(" pipeline - harness, role-prompted  :", pair(A["pipe_gpt"], A["harness_gpt"]))
print(" industry - role, harness           :", pair(A["harness_ind"], A["harness_gpt"]))
print(" industry - role, pipeline          :", pair(A["pipe_ind"], A["pipe_gpt"]))
did = {q: (A["pipe_ind"][q] - A["harness_ind"][q]) - (A["pipe_gpt"][q] - A["harness_gpt"][q]) for q in A["pipe_ind"]}
print(" interaction (pipe-harness)_ind - (pipe-harness)_role:", pair(did, {q: 0 for q in did}))
print(" industry pipeline - role harness   :", pair(A["pipe_ind"], A["harness_gpt"]))

T = {n: by_q(SET[n], lambda r: int(r["tokens"])) for n in names}
print("\ntokens, paired: industry pipeline - industry harness", pair(T["pipe_ind"], T["harness_ind"]))

print("\nseat texts (runs with stored texts)")
print("setup         runs  chars/seat  own-field terms/1k chars (health legal finance)  own seat on own-field Q  new field terms in seats  new terms in final")
for n in names:
    rs = TEXT[n]; dens = collections.defaultdict(list); ownq = []; chars = []; new_s = []; new_f = []
    for r in rs:
        it = items[r["item"]]; q = qtext(it); tx = seat_texts(r)
        if not tx: continue
        for role, t in tx.items():
            chars.append(len(t)); dens[role].append(len(terms_in(t, role)) / max(len(t) / 1000, 1e-9))
        own = FIELD[r["category"]]; t = tx.get(own, "")
        ownq.append(len(terms_in(t, own)) / max(len(t) / 1000, 1e-9))
        allt = " ".join(tx.values()) + " " + (r.get("followup") or "")
        new_s.append(len(terms_in(allt) - terms_in(q)))
        new_f.append(len(terms_in(r.get("output") or "") - terms_in(q)))
    print(f"{n:<13} {len(rs):>4} {st.mean(chars):10.0f}   {st.mean(dens['healthcare']):.3f} {st.mean(dens['legal']):.3f} {st.mean(dens['finance']):.3f}"
          f"                    {st.mean(ownq):.3f}                {st.mean(new_s):.2f}                  {st.mean(new_f):.3f}")

print("\naggregator against the seats' letters (pipelines only; harness seats answer sub-questions)")
for n in ("pipe_ind", "pipe_gpt"):
    rs = SET[n]; outside = [r for r in rs if r["letter"] and r["letter"] not in [x for x in r["proposer_letters"] if x]]
    maj_n = maj_k = 0
    for r in rs:
        c = collections.Counter(x for x in r["proposer_letters"] if x).most_common(1)
        if c and c[0][1] >= 2: maj_n += 1; maj_k += r["letter"] == c[0][0]
    seat_ok = [x == items[r["item"]]["answer"] for r in rs for x in r["proposer_letters"] if x] if "answer" in next(iter(items.values())) else []
    print(f" {n}: letter outside drafts {len(outside)}/{len(rs)} (right {st.mean(float(r['ok']) for r in outside) if outside else float('nan'):.2f}); "
          f"follows 2+ majority {maj_k}/{maj_n}; readable drafts {sum(1 for r in rs for x in r['proposer_letters'] if x)}/{3*len(rs)}"
          + (f"; drafts right {st.mean(seat_ok):.3f}" if seat_ok else ""))

print("\nplain pipeline drafts, industry minus role-prompted, question-level paired")
def vocab_q(rows, f):
    return by_q(rows, f)
def dens_role(role):
    def f(r):
        t = seat_texts(r).get(role)
        return None if t is None else len(terms_in(t, role)) / max(len(t) / 1000, 1e-9)
    return f
def own_q(r):
    own = FIELD[r["category"]]; t = seat_texts(r).get(own, "")
    return len(terms_in(t, own)) / max(len(t) / 1000, 1e-9)
def new_seat(r):
    q = qtext(items[r["item"]]); return len(terms_in(" ".join(seat_texts(r).values())) - terms_in(q))
def chars(r): return st.mean(len(t) for t in seat_texts(r).values())
for name, f in [("chars per draft", chars), ("healthcare seat density", dens_role("healthcare")),
                ("legal seat density", dens_role("legal")), ("finance seat density", dens_role("finance")),
                ("own seat on own-field questions", own_q), ("new field terms in drafts", new_seat)]:
    a, b = vocab_q(TEXT["pipe_ind"], f), vocab_q(TEXT["pipe_gpt"], f)
    print(f" {name:<32} {st.mean(a.values()):8.3f} {st.mean(b.values()):8.3f}  {pair(a, b)}")

print("\nfinal step: visible reply against tokens generated (gpt-oss's reasoning output is not stored)")
for n in names:
    rs = SET[n]; L = [len(r.get("output") or "") for r in rs]; ot = [r["steps"][-1].get("output_tokens") or 0 for r in rs]
    print(f" {n:<12} answer line only {sum(1 for x in L if x <= 12)/len(L):.2f}; visible chars median {st.median(L):.0f}; "
          f"final-step output tokens median {st.median(ot):.0f}")
