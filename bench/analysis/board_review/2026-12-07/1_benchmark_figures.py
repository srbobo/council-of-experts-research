"""Board review of paper v0.12: recompute benchmark figures from raw run records. No model calls."""
import json, collections, statistics as st, sys, math
from pathlib import Path
ROOT = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(ROOT)); sys.path.insert(0, str(ROOT / "gst" / "src"))
from gst.smallcluster import t_interval, sign_flip_p
from gst.gates import blocklist_gate, FABRICATION_BLOCKLIST

def load(n): return [json.loads(l) for l in open(ROOT / f"bench/runs/{n}.jsonl")]
R68, R69, R70 = load("cell68_runs"), load("cell69_runs"), load("cell70_runs")
SCR = load("cell68_screen")
kept = json.loads((ROOT / "bench/analysis/cell68/screen.json").read_text())["keep"]
kept = [k if isinstance(k, str) else k.get("id") for k in kept]
print("kept", len(kept))

# keys and options from parquet
import pyarrow.parquet as pq
tab = pq.read_table(ROOT / "bench/external/mmlu_pro/test-00000-of-00001.parquet").to_pylist()
LET = "ABCDEFGHIJ"
items = {}
for r in tab:
    qid = f"q{r['question_id']}"
    if qid in kept:
        opts = [o for o in r["options"] if o.strip() != "N/A"]
        key = r["options"][r["answer_index"]]
        items[qid] = dict(cat=r["category"], src=r["src"], n=len(opts), key=LET[opts.index(key)])
print("items found", len(items))

sys.path.insert(0, str(ROOT / "train"))
from train.run_cell68_equalcost import parse_letter
from train.run_cell69_industry import lenient_letter

def acc(rows, unit):
    d = collections.defaultdict(list)
    for r in rows:
        if r["unit"] == unit and not r["ctx_hit"]:
            d[r["item"]].append(float(r["ok"]))
    return {i: st.mean(v) for i, v in d.items()}

def acc_direct(rows):
    d = collections.defaultdict(list)
    for r in rows:
        if r["unit"].startswith("direct"):
            d[r["item"]].append(float(r["ok"]))
    return {i: st.mean(v) for i, v in d.items()}

def acc_vote(rows):
    from train.run_cell68_equalcost import vote
    by = collections.defaultdict(dict)
    for r in rows: by[(r["item"], r["rep"])][r["unit"]] = r
    d = collections.defaultdict(list)
    for (i, rep), u in by.items():
        v = vote([u[f"direct{k}"]["letter"] for k in range(4)])
        d[i].append(float(v == items[i]["key"]))
    return {i: st.mean(v) for i, v in d.items()}

def pair(a, b, ids=None, label=""):
    ids = [i for i in (ids or kept) if i in a and i in b]
    d = [a[i] - b[i] for i in ids]
    m, lo, hi = t_interval(d)
    p = sign_flip_p(d)
    print(f"  {label:<48} {m:+.3f} [{lo:+.3f}, {hi:+.3f}] p={p:.4f} n={len(ids)}")
    return p

A = dict(one=acc_direct(R68), vote=acc_vote(R68), b2=acc(R68, "selfmoa"), pipe=acc(R68, "pipeline"),
         chain=acc(R68, "chain"), chain_ind=acc(R69, "chain_ind"), chain_fresh=acc(R69, "chain_gpt"),
         pipe_ind=acc(R70, "pipe_ind"), pipe_fresh=acc(R70, "pipe_gpt"))
print("\n== accuracies (mean over questions)")
for k, v in A.items(): print(f"  {k:<12} {st.mean(v.values()):.3f}  n={len(v)}")
# industry chain with missing run counted as wrong
print("\n== paired differences")
ps = {}
ps["P70.1"] = pair(A["pipe_ind"], A["pipe"], label="P70.1 ind pipe - role pipe")
ps["P70.2"] = pair(A["pipe_ind"], A["one"], label="P70.2 ind pipe - one")
ps["P70.3"] = pair(A["pipe_ind"], A["chain_ind"], label="P70.3 ind pipe - ind harness")
pair(A["pipe_fresh"], A["pipe"], label="P70.0 drift")
ps["P69.1"] = pair(A["chain_ind"], A["chain"], label="P69.1 ind harness - role harness")
pair(A["chain_ind"], A["pipe"], label="P69.2 ind harness - role pipe")
pair(A["chain_ind"], A["one"], label="P69.3 ind harness - one")
pair(A["chain_fresh"], A["chain"], label="P69.0 drift")
pair(A["chain_ind"], A["chain_fresh"], label="ind harness - fresh role harness")
ps["P68.2"] = pair(A["pipe"], A["b2"], label="P68.2 pipe - b2")
pair(A["pipe"], A["one"], label="P68.1 pipe - one")
pair(A["chain"], A["pipe"], label="P68.3 chain - pipe")
pair(A["chain"], A["one"], label="role harness - one")
pair(A["pipe"], A["vote"], label="pipe - vote")
pair(A["vote"], A["one"], label="vote - one")
inter_a = {i: (A["pipe"][i] - A["chain"][i]) - (A["pipe_ind"][i] - A["chain_ind"][i]) for i in kept}
pair(inter_a, {i: 0.0 for i in kept}, label="harness cost role minus industry (interaction)")
# pipeline vs fresh (same session)
pair(A["pipe_ind"], A["pipe_fresh"], label="ind pipe - fresh role pipe (same session)")
# by field
for cat in ("law", "health", "business"):
    ids = [i for i in kept if items[i]["cat"] == cat]
    pair(A["pipe_ind"], A["pipe"], ids, label=f"  P70.1 {cat}")
    pair(A["chain_ind"], A["chain"], ids, label=f"  P69.1 {cat}")

print("\n== readable letters, tokens, calls")
for name, rows, unit in (("pipe_ind", R70, "pipe_ind"), ("pipe_fresh", R70, "pipe_gpt"), ("pipe", R68, "pipeline"),
                         ("chain", R68, "chain"), ("chain_ind", R69, "chain_ind"), ("chain_fresh", R69, "chain_gpt")):
    v = [r for r in rows if r["unit"] == unit]
    calls = [r["calls"] for r in v]
    secs = [sum(s.get("wall_s") or 0 for s in r["steps"]) for r in v]
    print(f"  {name:<12} n={len(v)} readable={sum(r['letter'] is not None for r in v)} ({sum(r['letter'] is not None for r in v)/len(v):.3f})"
          f" tokens={st.mean(r['tokens'] for r in v):.0f} calls {min(calls)}-{max(calls)} median_s={st.median(secs):.0f} mean_s={st.mean(secs):.0f}")
    if unit.startswith("chain"):
        print("     no route:", sum(r.get("route") is None for r in v), " routes", collections.Counter(r.get("route") for r in v))

print("\n== editor vs drafts (pipeline)")
def editor_stats(rows, unit, lenient=False):
    v = [r for r in rows if r["unit"] == unit]
    none_of, maj_n, maj_follow, ok_none, ok_in = 0, 0, 0, [], []
    no_prop = 0
    for r in v:
        n = items[r["item"]]["n"]
        if lenient:
            pl = [lenient_letter(t, n) for t in r["proposals"]]
        else:
            pl = r["proposer_letters"]
        got = [x for x in pl if x]
        if not got: no_prop += 1
        c = collections.Counter(got)
        if c and c.most_common(1)[0][1] >= 2:
            maj_n += 1; maj_follow += r["letter"] == c.most_common(1)[0][0]
        if r["letter"] is not None and r["letter"] not in got:
            none_of += 1; ok_none.append(r["ok"])
        elif r["letter"] is not None:
            ok_in.append(r["ok"])
    print(f"  {unit:<10} lenient={lenient} n={len(v)} no readable proposal={no_prop} majority followed {maj_follow}/{maj_n}"
          f"  editor letter in none of drafts {none_of}/{len(v)} ({none_of/len(v):.3f})"
          f"  acc when none {st.mean(ok_none) if ok_none else float('nan'):.3f}  acc when among {st.mean(ok_in):.3f}")
editor_stats(R70, "pipe_ind"); editor_stats(R70, "pipe_ind", True)
editor_stats(R70, "pipe_gpt"); editor_stats(R68, "pipeline")
# draft readability
for unit, rows in (("pipe_ind", R70),):
    cnt = collections.Counter(); cntl = collections.Counter(); tot = collections.Counter()
    for r in rows:
        if r["unit"] != unit: continue
        for m, t, l in zip(r["seat_models"], r["proposals"], r["proposer_letters"]):
            tot[m] += 1; cnt[m] += l is not None; cntl[m] += lenient_letter(t, items[r["item"]]["n"]) is not None
    for m in tot: print(f"  draft readable {m:<24} strict {cnt[m]}/{tot[m]}  lenient {cntl[m]}/{tot[m]}")

print("\n== in-field draft accuracy (pipeline drafts), industry vs role-prompted gpt-oss (Cell 68 + fresh)")
FIELD = {"law": "legal", "health": "healthcare", "business": "finance"}
def draft_acc(rows, unit, lenient):
    d = collections.defaultdict(lambda: collections.defaultdict(list))
    for r in rows:
        if r["unit"] != unit: continue
        it = items[r["item"]]
        for role, t, l in zip(r["order"], r["proposals"], r["proposer_letters"]):
            x = lenient_letter(t, it["n"]) if lenient else l
            d[(it["cat"], role)][r["item"]].append(float(x == it["key"]))
    return {k: st.mean(st.mean(v) for v in dd.values()) for k, dd in d.items()}
di_s, di_l = draft_acc(R70, "pipe_ind", False), draft_acc(R70, "pipe_ind", True)
dg = draft_acc(R68, "pipeline", False)
for cat, role in FIELD.items():
    print(f"  {cat:<9} in-field seat ({role}): industry strict {di_s[(cat, role)]:.3f} lenient {di_l[(cat, role)]:.3f}  | gpt-oss role {dg[(cat, role)]:.3f}")
    offs = [r for r in ("healthcare", "legal", "finance") if r != role]
    print(f"            off-field industry (lenient) " + ", ".join(f"{o} {di_l[(cat, o)]:.3f}" for o in offs)
          + " | gpt-oss " + ", ".join(f"{o} {dg[(cat, o)]:.3f}" for o in offs))

print("\n== harness routing on law; first matched tension line naming >1 role")
for unit, rows in (("chain_ind", R69), ("chain_fresh", R69)):
    u = "chain_ind" if unit == "chain_ind" else "chain_gpt"
    v = [r for r in rows if r["unit"] == u]
    law = [r for r in v if r["category"] == "law"]
    print(f"  {unit} law runs {len(law)} routed healthcare {sum(r['route']=='healthcare' for r in law)}")
    multi = 0; first_line_hc = 0; n = 0
    for r in v:
        if not r.get("tensions"): continue
        for line in (l.strip() for l in r["tensions"].splitlines() if l.strip()):
            hits = [x for x in ("healthcare", "legal", "finance") if x in line.lower()]
            if hits:
                n += 1; multi += len(hits) > 1
                break
    print(f"  {unit} first matched line names more than one role: {multi}/{n}")
    blocked = sum(bool(r.get("followup_filtered")) for r in v)
    print(f"  {unit} follow-up replies blocklisted: {blocked}/{len(v)}")
law68 = [r for r in R68 if r["unit"] == "chain" and r["category"] == "law"]
print(f"  role harness (C68) law {len(law68)} routed healthcare {sum(r['route']=='healthcare' for r in law68)}")

print("\n== allowance-exhausted steps")
for name, rows, unit in (("chain", R68, "chain"), ("chain_ind", R69, "chain_ind"), ("chain_fresh", R69, "chain_gpt")):
    v = [r for r in rows if r["unit"] == unit]
    steps = sum(1 for r in v for s in r["steps"] if s.get("budget_exhausted") or s.get("done_reason") == "length")
    hit = [r for r in v if any(s.get("budget_exhausted") or s.get("done_reason") == "length" for s in r["steps"])]
    rest = [r for r in v if r not in hit]
    nsteps = sum(len(r["steps"]) for r in v)
    print(f"  {name:<12} exhausted steps {steps}/{nsteps}; runs {len(hit)} acc {st.mean(float(r['ok']) for r in hit) if hit else float('nan'):.3f}; rest acc {st.mean(float(r['ok']) for r in rest):.3f}")

print("\n== screen: wrong draws agreeing; sources")
by = collections.defaultdict(list)
for r in SCR:
    if r["item"] in kept: by[r["item"]].append(r)
same = 0; nwrong_dist = collections.Counter()
for i, v in by.items():
    wrong = [r["letter"] for r in v if not r["ok"]]
    nwrong_dist[len(wrong)] += 1
    if len(wrong) >= 2 and len(set(wrong)) == 1: same += 1
print("  all wrong draws same letter (>=2 wrong):", same, " wrong-draw count distribution", dict(nwrong_dist))
srcs = collections.Counter(items[i]["src"] for i in kept)
print("  ori_mmlu:", sum(v for k, v in srcs.items() if k.startswith("ori_mmlu")), " prof law:", srcs.get("ori_mmlu-professional_law"))

print("\n== Holm across six primaries")
raw = {"pipeline swap": ps["P70.1"], "seat swap": ps["P69.1"], "equal cost": ps["P68.2"], "live chain": 0.055, "reader": 0.0039, "checkable": 0.00012}
order = sorted(raw, key=raw.get); m = len(order); run = 0; out = {}
for k, name in enumerate(order):
    run = max(run, min(1, (m - k) * raw[name])); out[name] = run
for k in raw: print(f"  {k:<14} raw {raw[k]:.4f} holm {out[k]:.4f}")
