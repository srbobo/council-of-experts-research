"""Cell 70: the plain pipeline with industry models as seats, on the Cell 68 benchmark.

The paper's central comparison (domain models from three fields under one
aggregator, against the aggregator model role-prompted for each field) was
made only inside the assembled harness (Cell 69). This cell makes it in the
plain one-layer pipeline, Cell 68's setup (c): three proposers answer the
question under the healthcare, legal and finance role prompts, then
gpt-oss:20b, as editor, reads the three and answers. The ONE change from
Cell 68's setup (c) is the model behind the three proposers:

    healthcare  med42-repro:coe          Llama3-Med42-8B (m42-health)
    legal       saul-repro:coe           Saul-7B-Instruct-v1 (Equall)
    finance     qwen-finance-repro:coe   Qwen-Open-Finance-R-8B (DragonLLM)

Every prompt, temperature, token allowance, parser, kept question, pile-order
rule and the editor are Cell 68's (imported, not copied). Seat calls reuse
Cell 69's gen() (Cell 68's gen with the model as a parameter).

Stages:
  selftest  offline checks (no model calls)
  smoke     validation split only: one question per section; timing and parser; not registered data
  screen    the Cell 55 seating screen on the three seat models (repeated before use)
  runs      the industry pipeline, three replicates, interleaved per question with ONE fresh
            replicate of Cell 68's role-prompted pipeline as a same-session drift check
  measure   registered comparisons
"""
from __future__ import annotations

import collections
import json
import random
import statistics as st
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "gst" / "src"))

from gst import runlog                                                # noqa: E402
from gst.smallcluster import sign_flip_p, t_interval                  # noqa: E402
from train import run_cell68_equalcost as C68                          # noqa: E402
from train import run_cell69_industry as C69                           # noqa: E402
from train.run_cell55_seating_gate import (DEGEN_CHARS, SCREEN_ITEMS,  # noqa: E402
                                           SCREEN_PROMPT, SCREEN_REPS)

OUT = ROOT / "bench" / "analysis" / "cell70"
RUNS = ROOT / "bench" / "runs" / "cell70_runs.jsonl"
SCREEN_RUNS = ROOT / "bench" / "runs" / "cell70_screen.jsonl"
REGISTRATION = runlog.registration_for("70", ROOT)

EDITOR_MODEL = C68.MODEL                       # gpt-oss:20b, the editor in both setups
INDUSTRY = dict(C69.INDUSTRY)
GPT_SEATS = {r: C68.MODEL for r in C68.ROLES}  # Cell 68's setup (c)
REPS = 3                                       # industry pipeline replicates (as Cell 68)
CHECK_REPS = 1                                 # fresh role-prompted pipeline replicates (drift check)
PREFIX = "c70|"


def _row(it: dict, rep: int, unit: str, reply: str | None, audit: list, **extra) -> dict:
    letter = C68.parse_letter(reply, len(it["options"]))
    row = {"run_id": f"{it['id']}|r{rep}|{unit}", "item": it["id"], "category": it["category"],
           "src": it["src"], "rep": rep, "unit": unit, "letter": letter, "ok": letter == it["key"],
           "ctx_hit": C68._ctx(audit), "tokens": C68._tok(audit), "calls": len(audit), "output": reply,
           **extra, "steps": audit}
    return runlog.stamp(row, None, root=ROOT, script=Path(__file__), registration=REGISTRATION)


def pipeline(it: dict, rep: int, seats: dict[str, str], unit: str, prefix: str) -> dict | None:
    """Cell 68's pipeline() line for line, with the proposer model per role as a
    parameter. Same system prompt per role (C68.SEATS), same user message as a
    direct draw, same pile order (Cell 68's seed string, so replicate r of this
    cell shows the roles in the order replicate r of Cell 68 did), same editor."""
    key = f"{prefix}{it['id']}|r{rep}|{unit}"
    order = list(C68.ROLES)
    random.Random(f"cell68|{it['id']}|{rep}").shuffle(order)
    audit: list = []
    texts = []
    for role in order:
        t = C69.gen(seats[role], C68.SEATS[role], C68.qtext(it) + C68.ANSWER_LINE, temp=C68.T_DRAW,
                    toks=C68.TOK_LONG, tag=f"{key}|seat-{role}", audit=audit)
        if t is None:
            return None
        texts.append(t)
    pile = "\n\n".join(f"--- ANALYST {C68.LETTERS[i]} ---\n{t}" for i, t in enumerate(texts))
    out = C69.gen(EDITOR_MODEL, C68.EDITOR_SYS, f"{pile}\n\nQuestion:\n{C68.qtext(it)}", temp=C68.T_EDIT,
                  toks=C68.TOK_LONG, tag=f"{key}|pipe-editor", audit=audit)
    if out is None:
        return None
    return _row(it, rep, unit, out, audit, order=order, seat_models=[seats[r] for r in order],
                proposer_letters=[C68.parse_letter(t, len(it["options"])) for t in texts], proposals=texts)


def _preflight(models) -> None:
    for m in models:
        t, _ = runlog.chat_logged(m, "Reply with the single word OK.", "ping", temperature=0.0, max_tokens=256)
        if not t or not t.strip():
            raise SystemExit(f"PREFLIGHT FAILED: {m}")


# ---------------------------------------------------------------- stages

def stage_smoke() -> None:
    """Validation split (not in the test pool): the first question of each
    section through the industry pipeline. Not registered data."""
    items = C68.load_items(C68.VALID, C68.VALID_SHA)
    _preflight([EDITOR_MODEL, *INDUSTRY.values()])
    OUT.mkdir(parents=True, exist_ok=True)
    path = OUT / "smoke.jsonl"
    path.unlink(missing_ok=True)
    first = {}
    for it in items:
        first.setdefault(it["category"], it)
    for cat, it in first.items():
        t0 = time.time()
        row = pipeline(it, 0, INDUSTRY, "pipe_ind", "SMOKE|")
        if row is None:
            print(f"  pipeline {it['id']} ({cat}): FAILED", flush=True)
            continue
        runlog.append_jsonl(path, row)
        walls = [round(a.get("wall_s") or 0) for a in row["steps"]]
        print(f"  pipeline {it['id']} ({cat}): {time.time()-t0:.0f}s letter {row['letter']} key {it['key']} "
              f"proposer letters {row['proposer_letters']} step seconds {walls} tokens {row['tokens']}", flush=True)


def stage_screen() -> None:
    """The Cell 55 seating screen, repeated before use: two screen scenarios,
    six answers each; a model fails if any answer has fewer than 800 visible
    characters."""
    from examples.test_cases import get_case
    _preflight(INDUSTRY.values())
    done = {r["run_id"] for r in runlog.read_jsonl(SCREEN_RUNS)}
    for role, model in INDUSTRY.items():
        for case in SCREEN_ITEMS:
            for rep in range(SCREEN_REPS):
                rid = f"{model}|screen|{case}|r{rep}"
                if rid in done:
                    continue
                audit: list = []
                t = C69.gen(model, SCREEN_PROMPT, get_case(case).prompt, temp=0.7, toks=4096,
                            tag=f"{PREFIX}{rid}", audit=audit)
                vis = C68._THINK.sub("", t or "").strip()
                runlog.append_jsonl(SCREEN_RUNS, runlog.stamp(
                    {"run_id": rid, "model": model, "role": role, "case": case, "rep": rep,
                     "chars": len(vis), "output": vis, "steps": audit},
                    None, root=ROOT, script=Path(__file__), registration=REGISTRATION))
    rows = runlog.read_jsonl(SCREEN_RUNS)
    result = {}
    for role, model in INDUSTRY.items():
        chars = [r["chars"] for r in rows if r["model"] == model]
        short = sum(c < DEGEN_CHARS for c in chars)
        result[model] = {"role": role, "answers": len(chars), "short": short, "min_chars": min(chars),
                         "pass": short == 0 and len(chars) == 2 * SCREEN_REPS}
        print(f"  {role:<10} {model:<24} answers {len(chars)} under {DEGEN_CHARS} chars: {short} "
              f"(shortest {min(chars)}) -> {'PASS' if result[model]['pass'] else 'FAIL'}")
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "screen.json").write_text(json.dumps({"models": result,
                                                 "pass": all(v["pass"] for v in result.values())}, indent=1))


def _screen_passed() -> None:
    p = OUT / "screen.json"
    if not p.exists() or not json.loads(p.read_text())["pass"]:
        raise SystemExit("the seating screen has not passed for all three seat models: runs not permitted")


def stage_runs() -> None:
    _screen_passed()
    items = C68._kept()
    _preflight([EDITOR_MODEL, *INDUSTRY.values()])
    done = {r["run_id"] for r in runlog.read_jsonl(RUNS)}
    plan = [(rep, "pipe_ind", INDUSTRY) for rep in range(REPS)]
    plan.insert(1, (0, "pipe_gpt", GPT_SEATS))    # same session, interleaved per question
    plan += [(rep, "pipe_gpt", GPT_SEATS) for rep in range(1, CHECK_REPS)]
    t0, fails = time.time(), 0
    for n, it in enumerate(items, 1):
        for rep, unit, seats in plan:
            rid = f"{it['id']}|r{rep}|{unit}"
            if rid in done:
                continue
            row = pipeline(it, rep, seats, unit, PREFIX)
            if row is None:
                fails += 1
                print(f"  EMPTY generation on {rid} (consecutive {fails})", flush=True)
                if fails >= 3:
                    raise SystemExit("ABORTING: three consecutive failures; resumable.")
                continue
            fails = 0
            runlog.append_jsonl(RUNS, row)
        el = time.time() - t0
        print(f"  {n}/{len(items)} questions, {el/3600:.1f}h, ~{el/n*(len(items)-n)/3600:.1f}h left", flush=True)


# ---------------------------------------------------------------- measure

def _per_question(rows, unit_pred) -> dict[str, float]:
    """Mean accuracy per question over replicates. As in Cell 68's measure, a
    run that hit the context limit is set aside (and counted), not scored.
    'One answer' is the mean over all four direct draws, as in Cells 68 and 69."""
    by = collections.defaultdict(list)
    aside = 0
    for r in rows:
        if unit_pred(r):
            if r.get("ctx_hit"):
                aside += 1
                continue
            by[r["item"]].append(float(r["ok"]))
    if aside:
        print(f"  (set aside for hitting the context limit: {aside} runs)")
    return {i: st.mean(v) for i, v in by.items()}


def _compare(name: str, x: dict, y: dict) -> dict:
    ids = sorted(set(x) & set(y))
    d = [x[i] - y[i] for i in ids]
    m, lo, hi = t_interval(d)
    p = sign_flip_p(d)
    word = "SUPPORTED" if lo > 0 else ("FALSIFIED" if hi < 0 else "NOT SHOWN")
    print(f"  {name:<58} {m:+.3f} [{lo:+.3f}, {hi:+.3f}]  p = {p:.4f}  n = {len(ids)}  {word}")
    return {"mean": m, "lo": lo, "hi": hi, "p": p, "n": len(ids), "word": word}


def _holm(ps: dict[str, float]) -> dict[str, float]:
    order = sorted(ps, key=ps.get)
    out, run = {}, 0.0
    for k, name in enumerate(order):
        run = max(run, min(1.0, (len(order) - k) * ps[name]))
        out[name] = run
    return out


def stage_measure() -> None:
    rows = runlog.read_jsonl(RUNS)
    old = runlog.read_jsonl(C68.RUNS)
    c69 = runlog.read_jsonl(C69.RUNS)
    ind = _per_question(rows, lambda r: r["unit"] == "pipe_ind")
    gpt_new = _per_question(rows, lambda r: r["unit"] == "pipe_gpt")
    pipe_old = _per_question(old, lambda r: r["unit"] == "pipeline")
    one_old = _per_question(old, lambda r: r["unit"].startswith("direct"))
    chain_ind = _per_question(c69, lambda r: r["unit"] == "chain_ind")
    print("=" * 78)
    print("CELL 70 — the plain pipeline with industry models as seats, on the Cell 68 questions")
    print("=" * 78)
    for name, s in (("industry pipeline", ind), ("role-prompted pipeline, fresh", gpt_new),
                    ("role-prompted pipeline, Cell 68", pipe_old), ("one answer, Cell 68", one_old),
                    ("industry harness, Cell 69", chain_ind)):
        if s:
            print(f"  accuracy  {name:<32} {st.mean(s.values()):.3f}  ({len(s)} questions)")
    for u in ("pipe_ind", "pipe_gpt"):
        v = [r for r in rows if r["unit"] == u]
        if v:
            print(f"  readable letter {u}: {sum(r['letter'] is not None for r in v)}/{len(v)}")
    res = {}
    print("\nP70.0 drift check (fresh role-prompted pipeline minus Cell 68's)")
    res["P70.0"] = _compare("fresh role-prompted pipeline minus Cell 68 pipeline", gpt_new, pipe_old)
    print("\nP70.1 (primary) industry pipeline minus role-prompted pipeline (Cell 68, three replicates)")
    res["P70.1"] = _compare("industry-seat pipeline minus role-prompted pipeline", ind, pipe_old)
    print("\nP70.2 industry pipeline minus one answer (Cell 68)")
    res["P70.2"] = _compare("industry-seat pipeline minus one direct answer", ind, one_old)
    print("\nP70.3 industry pipeline minus industry harness (Cell 69)")
    res["P70.3"] = _compare("industry-seat pipeline minus industry-seat harness", ind, chain_ind)
    holm = _holm({k: res[k]["p"] for k in ("P70.1", "P70.2", "P70.3")})
    print("\n  Holm-adjusted p across P70.1-P70.3: " + ", ".join(f"{k} {v:.4f}" for k, v in sorted(holm.items())))
    v = [r for r in rows if r["unit"] == "pipe_ind"]
    if v:
        print("\nDescriptive (industry pipeline)")
        for role, model in INDUSTRY.items():
            ls = [r["proposer_letters"][r["order"].index(role)] for r in v]
            print(f"  {role:<10} {model:<24} proposals with a readable letter {sum(x is not None for x in ls)}/{len(ls)}")
        maj = fin_in = n2 = 0
        for r in v:
            got = [x for x in r["proposer_letters"] if x]
            c = collections.Counter(got).most_common(1)
            if c and c[0][1] >= 2:
                n2 += 1
                maj += r["letter"] == c[0][0]
            fin_in += r["letter"] is not None and r["letter"] in got
        print(f"  final equals the drafts' majority letter (where two or more agree): {maj}/{n2}")
        print(f"  final letter among the drafts' letters: {fin_in}/{len(v)}")
        print(f"  tokens per run: mean {st.mean(r['tokens'] for r in v):.0f}; "
              f"median seconds per run {st.median(sum((s.get('wall_s') or 0) for s in r['steps']) for r in v):.0f}")
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "measured.json").write_text(json.dumps({"results": res, "holm": holm}, indent=1))


def stage_selftest() -> None:
    import inspect
    ok = True
    assert C68.ROLES == tuple(INDUSTRY), "roles differ from Cell 68"
    src68 = inspect.getsource(C68.pipeline)
    for frag in ("SEATS[role]", "qtext(it) + ANSWER_LINE", "temp=T_DRAW", "toks=TOK_LONG",
                 'random.Random(f"cell68|{it[\'id\']}|{rep}")', "editor(it, texts"):
        if frag not in src68:
            print(f"  Cell 68's pipeline no longer contains {frag}"); ok = False
    src_ed = inspect.getsource(C68.editor)
    for frag in ("EDITOR_SYS", "ANALYST {LETTERS[i]}", "temp=T_EDIT", "toks=TOK_LONG"):
        if frag not in src_ed:
            print(f"  Cell 68's editor no longer contains {frag}"); ok = False
    kept = json.loads((C68.OUT / "screen.json").read_text())["keep"]
    if len(kept) != 136:
        print(f"  kept questions: {len(kept)}, expected 136"); ok = False
    digests = {"gpt-oss:20b": "17052f91a42e", "med42-repro:coe": "4b01b57acbcd",
               "saul-repro:coe": "7c99a2132b63", "qwen-finance-repro:coe": "7a9a002a1f49"}
    for model, want in digests.items():
        dg = runlog.model_digest(model)
        print(f"  {model:<24} digest {dg}")
        if not dg or not str(dg).startswith(want):
            print(f"    differs from the digest Cells 68 and 69 ran ({want})"); ok = False
    assert _holm({"a": 0.01, "b": 0.04, "c": 0.5}) == {"a": 0.03, "b": 0.08, "c": 0.5}
    print("SELFTEST", "PASSES" if ok else "FAILS")


if __name__ == "__main__":
    {"selftest": stage_selftest, "smoke": stage_smoke, "screen": stage_screen,
     "runs": stage_runs, "measure": stage_measure}[sys.argv[1]]()
