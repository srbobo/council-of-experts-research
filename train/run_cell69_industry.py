"""Cell 69: the assembled chain with industry models as seats, on the Cell 68 benchmark.

The architecture of the paper's figure "The design on one question" (the
assembled chain of Cells 60, 67 and 68): a planning step, three specialists
with sub-questions and a roster, the required list of disagreements, one
routed follow-up with the reply filter, and the aggregator's final answer.
The ONE change from Cell 68's setup (d) is the model behind the three
specialist seats (their first contribution and the follow-up reply):

    healthcare  med42-repro:coe          Llama3-Med42-8B (m42-health)
    legal       saul-repro:coe           Saul-7B-Instruct-v1 (Equall)
    finance     qwen-finance-repro:coe   Qwen-Open-Finance-R-8B (DragonLLM)

Planner, list of disagreements and final answer stay gpt-oss:20b. Every
prompt, temperature, token allowance, parser, kept question and seed rule
is Cell 68's (imported, not copied).

Stages:
  selftest  offline checks (no model calls)
  smoke     validation split only: timing and a read of the parser; not registered data
  screen    the Cell 55 seating screen on the three seat models (the design's first part)
  solo      each seat model answers every kept question directly, two draws (descriptive)
  runs      the industry chain, three replicates, interleaved with ONE fresh replicate
            of Cell 68's gpt-oss chain as a same-session drift check
  measure   registered comparisons
"""
from __future__ import annotations

import collections
import json
import statistics as st
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "gst" / "src"))

from gst import runlog                                                # noqa: E402
from gst.gates import FABRICATION_BLOCKLIST, blocklist_gate           # noqa: E402
from gst.smallcluster import sign_flip_p, t_interval                  # noqa: E402
from train import run_cell68_equalcost as C68                          # noqa: E402
from train.run_cell55_seating_gate import (DEGEN_CHARS, SCREEN_ITEMS,  # noqa: E402
                                           SCREEN_PROMPT, SCREEN_REPS)

OUT = ROOT / "bench" / "analysis" / "cell69"
RUNS = ROOT / "bench" / "runs" / "cell69_runs.jsonl"
SCREEN_RUNS = ROOT / "bench" / "runs" / "cell69_screen.jsonl"
SOLO_RUNS = ROOT / "bench" / "runs" / "cell69_solo.jsonl"
REGISTRATION = runlog.registration_for("69", ROOT)

EDITOR_MODEL = C68.MODEL                       # gpt-oss:20b: planner, list, final answer
INDUSTRY = {"healthcare": "med42-repro:coe",
            "legal": "saul-repro:coe",
            "finance": "qwen-finance-repro:coe"}
GPT_SEATS = {r: C68.MODEL for r in C68.ROLES}  # Cell 68's setup (d)
REPS = 3                                       # industry chain replicates (as Cell 68)
CHECK_REPS = 1                                 # fresh gpt-oss chain replicates (drift check)
SOLO_DRAWS = 2


# ---------------------------------------------------------------- generation

def gen(model: str, system: str, user: str, *, temp: float, toks: int, tag: str, audit: list) -> str | None:
    """Cell 68's gen() with the model as a parameter: four tries with the
    seed rule of Cell 68, thinking blocks removed from the visible text."""
    for attempt in range(4):
        if attempt:
            time.sleep(10 * attempt)
        text, meta = runlog.chat_logged(model, system, user, temperature=temp, max_tokens=toks,
                                        seed=runlog.seed_for(tag) + attempt)
        audit.append({"step": tag.rsplit("|", 1)[-1], **meta})
        if text and text.strip():
            return C68._THINK.sub("", text).strip()
    return None


def _row(it: dict, rep: int, unit: str, reply: str | None, audit: list, **extra) -> dict:
    letter = C68.parse_letter(reply, len(it["options"]))
    row = {"run_id": f"{it['id']}|r{rep}|{unit}", "item": it["id"], "category": it["category"],
           "src": it["src"], "rep": rep, "unit": unit, "letter": letter, "ok": letter == it["key"],
           "ctx_hit": C68._ctx(audit), "tokens": C68._tok(audit), "calls": len(audit), "output": reply,
           **extra, "steps": audit}
    return runlog.stamp(row, None, root=ROOT, script=Path(__file__), registration=REGISTRATION)


def chain(it: dict, rep: int, seats: dict[str, str], unit: str, prefix: str) -> dict | None:
    """Cell 68's chain() line for line, with the seat model per role as a
    parameter. Intermediate texts are now stored (Cell 68 did not store them)."""
    key = f"{prefix}{it['id']}|r{rep}|{unit}"
    q = C68.qtext(it)
    audit: list = []
    ids = gen(EDITOR_MODEL, C68.IDENTIFY, f"Question:\n{q}", temp=0.7, toks=C68.TOK_SHORT,
              tag=f"{key}|identify", audit=audit)
    if ids is None:
        return None
    quants = [l.strip() for l in ids.splitlines() if l.strip()][:6]
    plan, plan_raw = None, None
    for n in range(3):
        plan_raw = gen(EDITOR_MODEL, "Follow the output format exactly.",
                       C68.SUBQ_PROMPT.format(quantities="\n".join(quants)) + f"\n\nQuestion:\n{q}",
                       temp=0.7, toks=C68.TOK_SHORT, tag=f"{key}|plan{n}", audit=audit)
        plan = C68.parse_plan(plan_raw)
        if plan:
            break
    if not plan:
        return _row(it, rep, unit, None, audit, invalid="plan-parse", quantities=quants, plan_raw=plan_raw)
    contribs = {}
    for role in C68.ROLES:
        a, b = tuple(r for r in C68.ROLES if r != role)
        c = gen(seats[role], C68.SEATS[role],
                f"Case:\n{q}\n\nYour sub-question:\n{plan[role]}\n\n" + C68.ROSTER.format(a=a, b=b),
                temp=0.7, toks=C68.TOK_SHORT, tag=f"{key}|seat-{role}", audit=audit)
        if c is None:
            return None
        contribs[role] = c
    pile = "\n\n".join(f"--- {r.upper()} SPECIALIST CONTRIBUTION ---\n{contribs[r]}" for r in C68.ROLES)
    s1 = gen(EDITOR_MODEL, C68.S1_PROMPT, f"{pile}\n\nQuestion:\n{q}", temp=0.6, toks=C68.TOK_SHORT,
             tag=f"{key}|tensions", audit=audit)
    if s1 is None:
        return None
    route, tension = None, None
    for line in (l.strip() for l in s1.splitlines() if l.strip()):
        for r in C68.ROLES:
            if r in line.lower():
                route, tension = r, line
                break
        if route:
            break
    reply_block, reply, filtered = "", None, False
    if route:
        reply = gen(seats[route], C68.SEATS[route],
                    f"Case:\n{q}\n\nYour earlier contribution:\n{contribs[route]}\n\n"
                    + C68.FOLLOWUP.format(tension=tension),
                    temp=0.7, toks=C68.TOK_SHORT, tag=f"{key}|followup", audit=audit)
        filtered = reply is not None and blocklist_gate(reply, FABRICATION_BLOCKLIST)
        if reply is not None and not filtered:
            reply_block = f"--- FOLLOW-UP CLARIFICATION (from the {route} specialist) ---\n{reply}\n\n"
    s2 = gen(EDITOR_MODEL, C68.S2_LETTER,
             f"{pile}\n\n--- YOUR TENSION LIST ---\n{s1}\n\n{reply_block}Question:\n{q}",
             temp=0.6, toks=C68.TOK_LONG, tag=f"{key}|answer", audit=audit)
    if s2 is None:
        return None
    return _row(it, rep, unit, s2, audit, route=route, seats=seats, quantities=quants, plan=plan,
                contributions=contribs, tensions=s1, followup=reply, followup_filtered=filtered)


def solo(it: dict, model: str, draw: int, prefix: str) -> dict | None:
    """One direct answer from a seat model: Cell 68's direct prompt."""
    audit: list = []
    tag = f"{prefix}{it['id']}|{model}|solo{draw}"
    reply = gen(model, C68.DIRECT_SYS, C68.qtext(it) + C68.ANSWER_LINE, temp=C68.T_DRAW,
                toks=C68.TOK_SHORT, tag=tag, audit=audit)
    if reply is None:
        return None
    return _row(it, draw, f"solo:{model}", reply, audit, model=model)


def _preflight(models) -> None:
    for m in models:
        t, _ = runlog.chat_logged(m, "Reply with the single word OK.", "ping", temperature=0.0, max_tokens=256)
        if not t or not t.strip():
            raise SystemExit(f"PREFLIGHT FAILED: {m}")


# ---------------------------------------------------------------- stages

def stage_smoke() -> None:
    """Validation split (not in the test pool): one question per section
    through the industry chain, and one direct answer from each seat model
    on every validation question of the three sections. Not registered data."""
    items = C68.load_items(C68.VALID, C68.VALID_SHA)
    _preflight([EDITOR_MODEL, *INDUSTRY.values()])
    OUT.mkdir(parents=True, exist_ok=True)
    path = OUT / "smoke.jsonl"
    path.unlink(missing_ok=True)
    first = {}
    for it in items:
        first.setdefault(it["category"], it)
    for it in items:
        for model in INDUSTRY.values():
            t0 = time.time()
            row = solo(it, model, 0, "SMOKE|")
            if row is None:
                print(f"  solo {model} {it['id']}: EMPTY after four tries", flush=True)
                continue
            runlog.append_jsonl(path, row)
            print(f"  solo {model:<24} {it['id']:<7} {it['category']:<9} letter {row['letter']} "
                  f"key {it['key']} {time.time()-t0:.0f}s tokens {row['tokens']}", flush=True)
    for cat, it in first.items():
        t0 = time.time()
        row = chain(it, 0, INDUSTRY, "chain_ind", "SMOKE|")
        if row is None:
            print(f"  chain {it['id']} ({cat}): FAILED", flush=True)
            continue
        runlog.append_jsonl(path, row)
        walls = {a["step"]: a.get("wall_s") for a in row["steps"]}
        print(f"  chain {it['id']} ({cat}): {time.time()-t0:.0f}s letter {row['letter']} key {it['key']} "
              f"route {row.get('route')} steps {walls}", flush=True)


def stage_screen() -> None:
    """The Cell 55 seating screen, repeated before use as the design requires:
    two screen scenarios, six answers each; a model fails if any answer has
    fewer than 800 visible characters."""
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
                t = gen(model, SCREEN_PROMPT, get_case(case).prompt, temp=0.7, toks=4096, tag=f"c69|{rid}", audit=audit)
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


def stage_solo() -> None:
    items = C68._kept()
    _preflight(INDUSTRY.values())
    done = {r["run_id"] for r in runlog.read_jsonl(SOLO_RUNS)}
    t0 = time.time()
    for n, it in enumerate(items, 1):
        for model in INDUSTRY.values():
            for d in range(SOLO_DRAWS):
                if f"{it['id']}|r{d}|solo:{model}" in done:
                    continue
                row = solo(it, model, d, "c69|")
                if row is not None:
                    runlog.append_jsonl(SOLO_RUNS, row)
        el = time.time() - t0
        print(f"  solo {n}/{len(items)} questions, {el/3600:.1f}h", flush=True)


def stage_runs() -> None:
    _screen_passed()
    items = C68._kept()
    _preflight([EDITOR_MODEL, *INDUSTRY.values()])
    done = {r["run_id"] for r in runlog.read_jsonl(RUNS)}
    plan = [(rep, "chain_ind", INDUSTRY) for rep in range(REPS)]
    plan.insert(1, (0, "chain_gpt", GPT_SEATS))   # same session, interleaved per question
    plan += [(rep, "chain_gpt", GPT_SEATS) for rep in range(1, CHECK_REPS)]
    t0, fails = time.time(), 0
    for n, it in enumerate(items, 1):
        for rep, unit, seats in plan:
            rid = f"{it['id']}|r{rep}|{unit}"
            if rid in done:
                continue
            row = chain(it, rep, seats, unit, "c69|")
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


def lenient_letter(txt: str | None, n_opts: int) -> str | None:
    """Second reading, fixed after the smoke run and before any registered
    data, for the seat models' solo answers only. Removes <letter> tags and a
    leading "Final line:" / "Final step:" label, then applies the registered
    parser; failing that, reads the last line that starts "Final answer" or
    "The answer is"."""
    clean = (txt or "").replace("<letter>", "").replace("</letter>", "")
    lines = []
    for line in clean.splitlines():
        t = line.strip()
        low = t.lower().lstrip("*#>_ `")
        for lab in ("final line:", "final step:", "final line -", "final answer line:"):
            if low.startswith(lab):
                t = t.lstrip("*#>_ `")[len(lab):].strip()
                break
        lines.append(t)
    got = C68.parse_letter("\n".join(lines), n_opts)
    if got:
        return got
    for line in reversed(lines):
        t = line.lstrip("*#>_ `").replace("**", "")
        low = t.lower()
        for head in ("final answer", "the answer is"):
            if low.startswith(head):
                return C68.parse_letter("ANSWER" + t[len(head):], n_opts)
    return None


def _per_question(rows, unit_pred) -> dict[str, float]:
    by = collections.defaultdict(list)
    for r in rows:
        if unit_pred(r):
            by[r["item"]].append(float(r["ok"]))
    return {i: st.mean(v) for i, v in by.items()}


def _compare(name: str, x: dict, y: dict) -> None:
    ids = sorted(set(x) & set(y))
    d = [x[i] - y[i] for i in ids]
    m, lo, hi = t_interval(d)
    p = sign_flip_p(d)
    word = "SUPPORTED" if lo > 0 else ("FALSIFIED" if hi < 0 else "NOT SHOWN")
    print(f"  {name:<58} {m:+.3f} [{lo:+.3f}, {hi:+.3f}]  p = {p:.4f}  n = {len(ids)}  {word}")


def stage_measure() -> None:
    rows = runlog.read_jsonl(RUNS)
    old = runlog.read_jsonl(C68.RUNS)
    ind = _per_question(rows, lambda r: r["unit"] == "chain_ind")
    gpt_new = _per_question(rows, lambda r: r["unit"] == "chain_gpt")
    gpt_old = _per_question(old, lambda r: r["unit"] == "chain")
    pipe_old = _per_question(old, lambda r: r["unit"] == "pipeline")
    one_old = _per_question(old, lambda r: r["unit"].startswith("direct"))
    print("=" * 78)
    print("CELL 69 — the assembled chain with industry models as seats, on the Cell 68 questions")
    print("=" * 78)
    for name, s in (("industry chain", ind), ("gpt-oss chain, fresh", gpt_new), ("gpt-oss chain, Cell 68", gpt_old),
                    ("pipeline, Cell 68", pipe_old), ("one answer, Cell 68", one_old)):
        if s:
            print(f"  accuracy  {name:<26} {st.mean(s.values()):.3f}  ({len(s)} questions)")
    for u in ("chain_ind", "chain_gpt"):
        v = [r for r in rows if r["unit"] == u]
        if v:
            print(f"  readable letter {u}: {sum(r['letter'] is not None for r in v)}/{len(v)}")
    print("\nP69.0 drift check (fresh gpt-oss chain minus Cell 68's, replicate-matched means)")
    _compare("fresh gpt-oss chain minus Cell 68 gpt-oss chain", gpt_new, gpt_old)
    print("\nP69.1 (primary) industry chain minus gpt-oss chain (Cell 68, three replicates)")
    _compare("industry-seat chain minus gpt-oss role-prompted chain", ind, gpt_old)
    print("\nP69.2 industry chain against the plain gpt-oss pipeline (Cell 68)")
    _compare("industry-seat chain minus role-prompted pipeline", ind, pipe_old)
    print("\nP69.3 industry chain minus one answer (Cell 68)")
    _compare("industry-seat chain minus one direct answer", ind, one_old)
    solo_rows = runlog.read_jsonl(SOLO_RUNS)
    if solo_rows:
        print("\nDescriptive: each seat model answering alone (two draws), by section")
        for model in INDUSTRY.values():
            line, lin = [], []
            keys = {it["id"]: it for it in C68.load_items(C68.TEST, C68.TEST_SHA)}
            for cat in C68.CATS:
                v = [r for r in solo_rows if r.get("model") == model and r["category"] == cat]
                if v:
                    line.append(f"{cat} {st.mean(float(r['ok']) for r in v):.3f}")
                    lin.append(f"{cat} {st.mean(float(lenient_letter(r['output'], len(keys[r['item']]['options'])) == keys[r['item']]['key']) for r in v):.3f}")
            v = [r for r in solo_rows if r.get("model") == model]
            print(f"  {model:<24} " + "  ".join(line) + f"  readable {sum(r['letter'] is not None for r in v)}/{len(v)}")
            print(f"  {'  lenient reading':<24} " + "  ".join(lin))


def stage_selftest() -> None:
    ok = True
    assert C68.ROLES == tuple(INDUSTRY), "roles differ from Cell 68"
    import inspect
    src68 = inspect.getsource(C68.chain)
    for frag in ("C68.IDENTIFY" , "C68.SUBQ_PROMPT", "C68.SEATS[role]", "C68.S1_PROMPT", "C68.FOLLOWUP", "C68.S2_LETTER"):
        if frag.replace("C68.", "") not in src68:
            print(f"  prompt {frag} is not used by Cell 68's chain"); ok = False
    for want in ("TOK_SHORT", "TOK_LONG", "temp=0.7", "temp=0.6", "blocklist_gate"):
        if want not in src68:
            print(f"  Cell 68's chain no longer contains {want}"); ok = False
    kept = json.loads((C68.OUT / "screen.json").read_text())["keep"]
    if len(kept) != 136:
        print(f"  kept questions: {len(kept)}, expected 136"); ok = False
    for model in [EDITOR_MODEL, *INDUSTRY.values()]:
        dg = runlog.model_digest(model)
        print(f"  {model:<24} digest {dg}")
        if not dg:
            ok = False
    if runlog.model_digest(EDITOR_MODEL) != "17052f91a42e":
        print("  gpt-oss:20b digest differs from the one Cell 68 ran"); ok = False
    print("SELFTEST", "PASSES" if ok else "FAILS")


if __name__ == "__main__":
    {"selftest": stage_selftest, "smoke": stage_smoke, "screen": stage_screen, "solo": stage_solo,
     "runs": stage_runs, "measure": stage_measure}[sys.argv[1]]()
