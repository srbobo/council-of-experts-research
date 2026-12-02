"""Cell 69 descriptive checks, written after the registered measure was read.

Reads the stored run records only; calls no model and writes nothing.
None of these rows is a registered prediction.

    .venv/bin/python bench/analysis/cell69/checks.py
"""
import collections
import json
import statistics as st
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
from gst.smallcluster import sign_flip_p, t_interval  # noqa: E402

new = [json.loads(line) for line in (ROOT / "bench/runs/cell69_runs.jsonl").open()]
old = [json.loads(line) for line in (ROOT / "bench/runs/cell68_runs.jsonl").open()]
cat = {r["item"]: r["category"] for r in old}
items = sorted({r["item"] for r in new})


def per_q(rows, pred, fill_missing=None):
    by = collections.defaultdict(list)
    for r in rows:
        if pred(r):
            by[r["item"]].append(float(r["ok"]))
    if fill_missing:
        for item, n in fill_missing.items():
            by[item] += [0.0] * (n - len(by[item]))
    return {i: st.mean(v) for i, v in by.items()}


def cmp(label, x, y, keep=None):
    ids = [i for i in sorted(set(x) & set(y)) if keep is None or keep(i)]
    d = [x[i] - y[i] for i in ids]
    m, lo, hi = t_interval(d)
    print(f"  {label:<56} {m:+.3f} [{lo:+.3f}, {hi:+.3f}]  p = {sign_flip_p(d):.4f}  n = {len(ids)}")


ind = per_q(new, lambda r: r["unit"] == "chain_ind")
fresh = per_q(new, lambda r: r["unit"] == "chain_gpt")
chain68 = per_q(old, lambda r: r["unit"] == "chain")
pipe68 = per_q(old, lambda r: r["unit"] == "pipeline")
one68 = per_q(old, lambda r: r["unit"].startswith("direct"))

print("1. Coverage")
c = collections.Counter(r["item"] for r in new if r["unit"] == "chain_ind")
missing = {i: 3 for i, n in c.items() if n < 3}
print(f"  industry chains stored {sum(c.values())}/408; short: {dict((i, c[i]) for i in missing)}")
print("  sensitivity, the missing replicate counted as wrong:")
cmp("industry chain minus Cell 68 chain (P69.1)",
    per_q(new, lambda r: r["unit"] == "chain_ind", missing), chain68)

print("\n2. Accuracy by section")
for section in ("law", "health", "business", "all"):
    keep = (lambda i: True) if section == "all" else (lambda i, s=section: cat[i] == s)
    ids = [i for i in items if keep(i)]
    row = "  ".join(f"{n} {st.mean(s[i] for i in ids):.3f}" for n, s in
                    (("ind", ind), ("fresh-gpt", fresh), ("c68-chain", chain68), ("c68-pipe", pipe68), ("one", one68)))
    print(f"  {section:<9} k = {len(ids):>3}  {row}")
for section in ("law", "health", "business"):
    cmp(f"{section}: industry chain minus Cell 68 chain", ind, chain68, lambda i, s=section: cat[i] == s)

print("\n3. Replicate spread of the gpt-oss chain")
for rep in range(3):
    v = [float(r["ok"]) for r in old if r["unit"] == "chain" and r["rep"] == rep]
    print(f"  Cell 68 chain replicate {rep}: {st.mean(v):.3f} (n = {len(v)})")
for rep in range(3):
    v = [float(r["ok"]) for r in new if r["unit"] == "chain_ind" and r["rep"] == rep]
    print(f"  industry chain replicate {rep}: {st.mean(v):.3f} (n = {len(v)})")
print(f"  fresh gpt-oss chain (one replicate): {st.mean(fresh.values()):.3f}")
r0_68 = per_q(old, lambda r: r["unit"] == "chain" and r["rep"] == 0)
cmp("drift, replicate-matched: fresh minus Cell 68 replicate 0", fresh, r0_68)
print("  same session, not registered (P69.0 did not exclude zero):")
cmp("industry chain minus fresh gpt-oss chain", ind, fresh)

print("\n4. Readable final letters")
for name, rows, unit in (("industry chain", new, "chain_ind"), ("fresh gpt-oss chain", new, "chain_gpt"),
                         ("Cell 68 chain", old, "chain")):
    v = [r for r in rows if r["unit"] == unit]
    print(f"  {name:<22} {sum(r['letter'] is not None for r in v)}/{len(v)}")

print("\n5. Steps, allowances, routes, time")
for unit in ("chain_ind", "chain_gpt"):
    v = [r for r in new if r["unit"] == unit]
    steps = [s for r in v for s in r["steps"]]
    capped = collections.Counter(s["step"].split("-")[0] for s in steps if s.get("budget_exhausted"))
    print(f"  {unit}: steps {len(steps)}, used whole allowance {sum(capped.values())} {dict(capped)}")
    print(f"    route {dict(collections.Counter(r.get('route') for r in v))}")
    walls = sorted(sum(s["wall_s"] for s in r["steps"]) for r in v)
    print(f"    seconds per chain: median {st.median(walls):.0f}, max {walls[-1]:.0f}")
    seat = collections.defaultdict(list)
    for s in steps:
        if s["step"].startswith(("seat-", "followup")):
            seat[s["model"]].append(s["wall_s"])
    for m, w in seat.items():
        print(f"    {m:<24} seat/follow-up calls {len(w)}, median {st.median(w):.0f} s")
longest = max((s["wall_s"], r["run_id"], s["step"], s["t_utc"]) for r in new for s in r["steps"])
print(f"  longest single step: {longest[0]:.0f} s, {longest[1]} {longest[2]} at {longest[3]} (the Mac slept 19:03-19:53 UTC on 2026-11-30)")
