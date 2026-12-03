"""Cell 68 accuracy by MMLU-Pro section (paper v0.7, Table 'by section').

Descriptive, computed after the results were seen. Reads the stored run
records only; calls no model and writes nothing.

    .venv/bin/python bench/analysis/cell68/section_checks.py
"""
import collections
import json
import math
import statistics as st
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
runs = [json.loads(line) for line in (ROOT / "bench" / "runs" / "cell68_runs.jsonl").open()]
by = collections.defaultdict(dict)
for r in runs:
    by[(r["item"], r["rep"])][r["unit"]] = r
cat = {r["item"]: r["category"] for r in runs}

q = collections.defaultdict(lambda: collections.defaultdict(list))
for (item, rep), u in by.items():
    draws = [u[f"direct{j}"] for j in range(4)]
    q[item]["a"].append(st.mean(float(d["ok"]) for d in draws))
    got = [d["letter"] for d in draws if d["letter"]]
    key = next((d["letter"] for d in draws if d["ok"]), None)
    vote = None
    if got:  # runner's rule: plurality, ties to the first tied letter in draw order
        c = collections.Counter(got)
        top = max(c.values())
        vote = next(x for x in got if c[x] == top)
    q[item]["b"].append(float(key is not None and vote == key))
    for arm, unit in (("b2", "selfmoa"), ("c", "pipeline"), ("d", "chain")):
        if unit in u:
            q[item][arm].append(float(u[unit]["ok"]))

T95 = {36: 2.030, 50: 2.010, 136: 1.978}


def interval(diffs):
    n = len(diffs)
    m = st.mean(diffs)
    se = st.stdev(diffs) / math.sqrt(n)
    return m, m - T95[n] * se, m + T95[n] * se


for section in ("law", "health", "business", "all"):
    items = [i for i in q if section == "all" or cat[i] == section]
    acc = {a: st.mean(st.mean(q[i][a]) for i in items) for a in ("a", "b", "b2", "c", "d")}
    print(f"{section:<9} k = {len(items):>3}  " + "  ".join(f"{a} {v:.3f}" for a, v in acc.items()))
    for x, y in (("c", "a"), ("b", "a"), ("c", "b2"), ("d", "c")):
        m, lo, hi = interval([st.mean(q[i][x]) - st.mean(q[i][y]) for i in items])
        print(f"            {x} - {y}  {m:+.3f} [{lo:+.3f}, {hi:+.3f}]")
