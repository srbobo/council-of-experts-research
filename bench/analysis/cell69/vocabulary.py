"""Field vocabulary in the harness: do the industry seats write more of their
field's vocabulary than role-prompted gpt-oss seats, and does it reach the
final answer?

Descriptive, defined on 2026-12-03 after every registered result of the
industry-seat experiment was known, at the author's request for the paper.
Reads stored run records only; calls no model and writes nothing.

The final reply on these questions is a short answer line (median under
100 visible characters; the model's reasoning is not part of the reply), so
transfer is read in the aggregator's list of disagreements, its longest
visible text, as well as in the final reply.

Term lists: FRAMEWORKS from train/run_probe_domain_signature.py, fixed on
2026-08-11 for the Med42-versus-base comparison and not changed here. They
were written for advisory scenarios, so many terms will not occur in
multiple-choice questions; a second, list-free measure is reported beside
them.

Comparison: industry-seat runs (three per question) against the fresh
role-prompted gpt-oss runs of the same session (one per question), the only
gpt-oss harness runs whose seat texts were stored. Question-level paired
differences (industry mean over replicates minus gpt-oss), 95% t-interval.

    .venv/bin/python bench/analysis/cell69/vocabulary.py
"""
import collections
import json
import re
import statistics as st
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
from gst.smallcluster import sign_flip_p, t_interval      # noqa: E402
from train import run_cell68_equalcost as C68              # noqa: E402
from train.run_probe_domain_signature import FRAMEWORKS, field_terms    # noqa: E402

FIELD = {"law": "legal", "health": "healthcare", "business": "finance"}
STOP = set("""about above after again against because before being below
between could doing during further having other should their there these
those through under until where which while would answer answers option
options question correct therefore however because given based analysis
analyst specialist""".split())

items = {it["id"]: it for it in C68.load_items(C68.TEST, C68.TEST_SHA)}
rows = [json.loads(line) for line in (ROOT / "bench/runs/cell69_runs.jsonl").open()]


def qtext(it):
    return (it["question"] + " " + " ".join(it["options"])).lower()


def terms_in(text, field=None):
    # whole-word matching since 2026-12-07 (third review): the earlier
    # substring test counted "IRR" in "irrelevant", "dicta" in "predictable"
    return field_terms(text, field)


def per_k(n, text):
    return n / max(len(text or "") / 1000, 1e-9)


def words(text):
    return {w for w in re.findall(r"[a-z][a-z\-]{5,}", (text or "").lower()) if w not in STOP}


def measures(r):
    it = items[r["item"]]
    q = qtext(it)
    own = FIELD[r["category"]]
    seat_texts = dict(r.get("contributions") or {})
    seat_all = " ".join(seat_texts.values()) + " " + (r.get("followup") or "")
    final = r.get("output") or ""
    m = {}
    # 1. each seat's own-field term density in its first contribution
    for role, txt in seat_texts.items():
        m[f"dens_{role}"] = per_k(len(terms_in(txt, role)), txt)
    m["seat_chars"] = st.mean(len(t) for t in seat_texts.values()) if seat_texts else 0
    # 2. the question's own-field terms that are new (not in the question) in the seat texts
    new_seat = terms_in(seat_all) - terms_in(q)
    new_final = terms_in(final) - terms_in(q)
    m["new_terms_seats"] = len(new_seat)
    m["new_terms_final"] = len(new_final)
    m["carried_terms"] = len(new_seat & new_final)
    m["final_own_dens"] = per_k(len(terms_in(final, own)), final)
    # 3. list-free: content words of the final answer that are not in the question
    #    and that occur in some seat text, as a share of the final's new words
    fw = words(final) - words(q)
    sw = words(seat_all)
    m["final_new_words"] = len(fw)
    m["share_from_seats"] = len(fw & sw) / len(fw) if fw else float("nan")
    m["final_chars"] = len(final)
    # 4. the disagreement list, the aggregator's longest visible text: field terms
    #    new to the question that it shares with the seats
    tens = r.get("tensions") or ""
    new_tens = terms_in(tens) - terms_in(q)
    m["tension_chars"] = len(tens)
    m["new_terms_tensions"] = len(new_tens)
    m["carried_to_tensions"] = len(new_seat & new_tens)
    m["carried_share"] = len(new_seat & new_tens) / len(new_seat) if new_seat else float("nan")
    tw = words(tens) - words(q)
    m["tension_words_from_seats"] = len(tw & sw) / len(tw) if tw else float("nan")
    return m


by = collections.defaultdict(lambda: collections.defaultdict(list))
for r in rows:
    if not r.get("contributions"):
        continue
    for k, v in measures(r).items():
        if v == v:  # drop NaN
            by[(r["item"], r["unit"])][k].append(v)

keys = ["dens_healthcare", "dens_legal", "dens_finance", "seat_chars", "new_terms_seats",
        "new_terms_final", "carried_terms", "final_own_dens", "final_new_words",
        "share_from_seats", "final_chars", "tension_chars", "new_terms_tensions",
        "carried_to_tensions", "carried_share", "tension_words_from_seats"]
print(f"runs with stored seat texts: industry {sum(1 for r in rows if r['unit']=='chain_ind' and r.get('contributions'))}, "
      f"gpt-oss {sum(1 for r in rows if r['unit']=='chain_gpt' and r.get('contributions'))}")
print(f"{'measure':<18} {'industry':>9} {'gpt-oss':>9}   industry minus gpt-oss (question level)")
for k in keys:
    ind, gpt, d = [], [], []
    for item in items:
        a, b = by.get((item, "chain_ind"), {}).get(k), by.get((item, "chain_gpt"), {}).get(k)
        if a:
            ind.append(st.mean(a))
        if b:
            gpt.append(st.mean(b))
        if a and b:
            d.append(st.mean(a) - st.mean(b))
    m, lo, hi = t_interval(d)
    print(f"{k:<18} {st.mean(ind):>9.3f} {st.mean(gpt):>9.3f}   {m:+.3f} [{lo:+.3f}, {hi:+.3f}]  p = {sign_flip_p(d):.3f}  n = {len(d)}")

print("\nseat own-field density by section (industry / gpt-oss), the seat whose field matches the question")
for cat, role in FIELD.items():
    vals = {u: [st.mean(by[(i, u)][f"dens_{role}"]) for i in items
                if items[i]["category"] == cat and by.get((i, u), {}).get(f"dens_{role}")]
            for u in ("chain_ind", "chain_gpt")}
    print(f"  {cat:<9} {role:<11} {st.mean(vals['chain_ind']):.3f} / {st.mean(vals['chain_gpt']):.3f}")

print("\naccuracy by whether the final answer carried a new field term from the seats (industry runs)")
for u in ("chain_ind", "chain_gpt"):
    c = collections.defaultdict(list)
    for r in rows:
        if r["unit"] == u and r.get("contributions"):
            c[measures(r)["carried_terms"] > 0].append(float(r["ok"]))
    print(f"  {u}: carried {len(c[True])} runs right {st.mean(c[True]) if c[True] else float('nan'):.3f}; "
          f"none {len(c[False])} runs right {st.mean(c[False]):.3f}")
