"""Checks of paper v0.14 figures not covered by the 2026-12-07 scripts. Reads stored run records; calls no model, writes nothing.
    uv run python -I bench/analysis/board_review/2026-12-11/v014_checks.py"""
import collections, json, statistics as st, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(ROOT)); sys.path.insert(0, str(ROOT / "train"))
from gst.smallcluster import sign_flip_p, t_interval
import run_cell70_industry_pipeline as M
from train.run_probe_domain_signature import field_terms
C68 = M.C68
items = {it["id"]: it for it in C68.load_items(C68.TEST, C68.TEST_SHA)}
old = M.runlog.read_jsonl(C68.RUNS); c69 = M.runlog.read_jsonl(M.C69.RUNS)
U = collections.defaultdict(list)
for r in old + c69: U[r["unit"]].append(r)
print("units", {k: len(v) for k, v in U.items()})
def acc(rows):
    d = collections.defaultdict(list)
    for r in rows: d[r["item"]].append(float(r["ok"]))
    return {k: st.mean(v) for k, v in d.items()}
def pair(a, b):
    ks = sorted(set(a) & set(b)); d = [a[k]-b[k] for k in ks]; m, lo, hi = t_interval(d)
    return f"{m:+.3f} [{lo:+.3f}, {hi:+.3f}] p={sign_flip_p(d):.4f} n={len(d)}"
A = {k: acc(v) for k, v in U.items()}
for k in A: print(k, round(st.mean(A[k].values()), 3))
b2 = ["selfmoa"]; U["one"] = U["direct0"]+U["direct1"]+U["direct2"]+U["direct3"]; A["one"] = acc(U["one"])
print("b2-like units", b2)
for k in b2: print(" ", k, "- one:", pair(A[k], A["one"]))
# accuracy among runs with a letter
for k in ("chain", "pipeline", "chain_ind"):
    rs = [r for r in U[k] if r["letter"]]
    print(f"acc given letter {k}: {st.mean(float(r['ok']) for r in rs):.3f} (run-level, n={len(rs)})",
          f"q-level {st.mean(acc(rs).values()):.3f}")
# modal direct-answer wrong letter
direct = collections.defaultdict(collections.Counter)
for k in ("direct0","direct1","direct2","direct3"):
    for r in U[k]:
        for x in [r.get("letter")]:
            if x: direct[r["item"]][x] += 1
print("selfmoa keys", sorted(U["selfmoa"][0].keys()))
def modal_share(k):
    n = h = 0
    for r in U[k]:
        it = items[r["item"]]
        if r["letter"] and not r["ok"]:
            wr = collections.Counter({l: c for l, c in direct[r["item"]].items() if l != it["key"]})
            if not wr: continue
            n += 1; h += r["letter"] == wr.most_common(1)[0][0]
    return f"{h}/{n} = {h/max(n,1):.2f}"
for k in ("chain", "chain_ind", "one", "selfmoa", "pipeline"): print("wrong = modal direct wrong", k, modal_share(k))
# harness seat texts containing any listed term
FIELD = {"law": "legal", "health": "healthcare", "business": "finance"}
for k in ("chain_ind", "chain_gpt"):
    own = anyl = tot = 0
    for r in U[k]:
        for role, t in (r.get("contributions") or {}).items():
            tot += 1; own += bool(field_terms(t, role)); anyl += bool(field_terms(t))
    print(f"{k} seat texts: with own-list term {own}/{tot}, with any-list term {anyl}/{tot}")
# law questions, role harness, by route
for k in ("chain", "chain_ind"):
    g = collections.defaultdict(list)
    for r in U[k]:
        if r["category"] == "law": g[r.get("route")].append(float(r["ok"]))
    print(k, "law by route", {a: (round(st.mean(v), 3), len(v)) for a, v in g.items()})
# plain drafts aggregator: letter outside drafts, minority in 2-1 splits
for k in b2:
    rs = U[k]; out = noletter = maj = mino = split = 0
    for r in rs:
        pl = [x for x in (r.get("proposer_letters") or r.get("draft_letters") or []) if x]
        if not pl: continue
        if not r["letter"]: noletter += 1
        elif r["letter"] not in pl: out += 1
        c = collections.Counter(pl).most_common()
        if len(pl) == 3 and c[0][1] == 2:
            split += 1; mino += r["letter"] == c[1][0]
    print(f"{k}: outside {out}/{len(rs)}, no letter {noletter}, minority in 2-1 split {mino}/{split}; keys {sorted(rs[0].keys())}")
print("--- modal over all direct answers")
def modal_all(k):
    n = h = 0
    for r in U[k]:
        it = items[r["item"]]
        if r["letter"] and not r["ok"]:
            n += 1; h += r["letter"] == direct[r["item"]].most_common(1)[0][0]
    return f"{h}/{n} = {h/max(n,1):.2f}"
for k in ("chain", "chain_ind", "one", "selfmoa", "pipeline"): print(k, modal_all(k))
