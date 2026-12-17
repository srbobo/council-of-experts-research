"""Recomputations behind docs/reviews/BOARD_REVIEW_2026-11-08.md (review of paper draft v0.5).

Reads stored run records and analysis outputs only. Calls no model, writes nothing.

    .venv/bin/python bench/analysis/board_review/checks_2026-11-08.py
"""
import collections
import json
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
RUNS = ROOT / "bench" / "runs" / "cell68_runs.jsonl"
MEAS = ROOT / "bench" / "analysis" / "cell68" / "measured.json"

runs = [json.loads(line) for line in RUNS.open()]
meas = json.loads(MEAS.read_text())
by = collections.defaultdict(dict)
for r in runs:
    by[(r["item"], r["rep"])][r["unit"]] = r


def z_power(effect: float, se: float, z: float = 1.959964) -> float:
    """One-sided power of 'interval lies above zero' for a true difference."""
    x = z - effect / se
    return 0.5 * math.erfc(x / math.sqrt(2))


print("1. Headline Cell 68 figures (measured.json)")
for arm in ("a", "b", "b2", "c", "d"):
    a = meas["arms"][arm]
    print(f"   {arm:<3} accuracy {a['accuracy']:.3f}  readable letter {a['answered']}/{a['runs']} = {a['answered']/a['runs']:.3f}")
for p in ("P68.1", "P68.2", "P68.3"):
    m = meas[p]
    print(f"   {p} {m['mean']:+.3f} [{m['lo']:+.3f}, {m['hi']:+.3f}]  p = {m['p']:.4f}  n = {m['n']}")

print("\n2. Editor on two-to-one splits (paper Section 7 says 'about one case in seven')")
for arm in ("b2", "c"):
    split = minority = 0
    for u in by.values():
        if arm == "b2":
            if "selfmoa" not in u:
                continue
            ds = [u[f"direct{j}"]["letter"] for j in range(3)]
            fin = u["selfmoa"]["letter"]
        else:
            if "pipeline" not in u:
                continue
            ds = u["pipeline"]["proposer_letters"]
            fin = u["pipeline"]["letter"]
        c = collections.Counter(x for x in ds if x)
        if c and sorted(c.values()) == [1, 2]:
            split += 1
            maj = max(c, key=c.get)
            if fin and fin != maj and fin in ds:
                minority += 1
    print(f"   ({arm}) splits {split}; final takes the minority letter {minority} = {minority/split:.3f} of splits, {minority/408:.3f} of all 408 replicates")

print("\n3. Power and attainability of the registered Cell 68 bars")
se_obs = (meas["P68.2"]["hi"] - meas["P68.2"]["lo"]) / 2 / 1.977
se_pre = 0.07 / 1.96
for eff in (0.03, 0.05):
    print(f"   P68.2 power for a true +{eff:.2f}: pre-run half-width 0.07 -> {z_power(eff, se_pre):.2f}; realised SE -> {z_power(eff, se_obs):.2f}")
hw3 = (meas["P68.3"]["hi"] - meas["P68.3"]["lo"]) / 2
print(f"   P68.3 'supported' needs lower bound > -0.05; with half-width {hw3:.3f} the chain must beat the pipeline by > {hw3 - 0.05:+.3f}")

print("\n4. 'A vote of four plain answers did as well': equivalence at a 0.05 margin (TOST, 90% interval)")
# question-level pipeline minus vote; the vote's tie rule is the runner's (first tied letter in draw order)
acc = collections.defaultdict(lambda: collections.defaultdict(list))
for (item, rep), u in by.items():
    if "pipeline" in u and all(f"direct{j}" in u for j in range(4)):
        letters = [u[f"direct{j}"]["letter"] for j in range(4)]
        got = [x for x in letters if x]
        if got:
            c = collections.Counter(got)
            top = max(c.values())
            v = next(x for x in got if c[x] == top)
        else:
            v = None
        # the key, recovered from any right draw (if no draw is right the vote cannot be right)
        k = None
        for j in range(4):
            d = u[f"direct{j}"]
            if d["ok"]:
                k = d["letter"]
        if k is None and u["pipeline"]["ok"]:
            k = u["pipeline"]["letter"]
        vote_ok = (v == k) if k is not None else False
        acc[item]["c"].append(float(u["pipeline"]["ok"]))
        acc[item]["b"].append(float(vote_ok))
d = [sum(acc[i]["c"]) / len(acc[i]["c"]) - sum(acc[i]["b"]) / len(acc[i]["b"]) for i in acc]
n = len(d)
mean = sum(d) / n
sd = math.sqrt(sum((x - mean) ** 2 for x in d) / (n - 1))
se = sd / math.sqrt(n)
print(f"   pipeline minus vote {mean:+.3f}, SE {se:.4f}, n = {n}")
print(f"   90% interval [{mean - 1.656*se:+.3f}, {mean + 1.656*se:+.3f}] -> equivalent within +/-0.05: {mean - 1.656*se > -0.05 and mean + 1.656*se < 0.05}")

print("\n5. Chain: does the follow-up route or the 4,096-token step allowance explain the loss?")
acc_route = collections.defaultdict(list)
for r in runs:
    if r["unit"] == "chain":
        acc_route[(r["category"], r.get("route"))].append(r["ok"])
for k in sorted(acc_route, key=str):
    v = acc_route[k]
    print(f"   {k[0]:<9} follow-up to {str(k[1]):<10} n = {len(v):>3}  right {sum(v)/len(v):.3f}")
ex = [r["ok"] for r in runs if r["unit"] == "chain" and any(s.get("budget_exhausted") for s in r["steps"])]
nex = [r["ok"] for r in runs if r["unit"] == "chain" and not any(s.get("budget_exhausted") for s in r["steps"])]
print(f"   runs with an intermediate step that used its whole allowance: {len(ex)}, right {sum(ex)/len(ex):.3f}; others {len(nex)}, right {sum(nex)/len(nex):.3f}")
calls = collections.Counter(r["calls"] for r in runs if r["unit"] == "chain")
print(f"   calls per chain run: {dict(sorted(calls.items()))}")

print("\n6. Added judge with the lowest first-listed share (Cell 65, paper says 'at least 98%')")
print(f"   740 / 756 = {740/756:.4f}")
