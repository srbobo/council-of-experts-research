"""Checks of paper v0.15 figures added in v0.14.2 to v0.14.28 and not covered by the
2026-12-07 and 2026-12-11 scripts. Reads stored run records; calls no model, writes nothing.
    uv run python -I bench/analysis/board_review/2026-12-14/v015_checks.py"""
import collections, statistics as st, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(ROOT)); sys.path.insert(0, str(ROOT / "train"))
import run_cell70_industry_pipeline as M

U = collections.defaultdict(list)
for r in M.runlog.read_jsonl(M.C68.RUNS) + M.runlog.read_jsonl(M.C69.RUNS) + M.runlog.read_jsonl(M.RUNS):
    U[r["unit"]].append(r)

SEAT = ("seat", "followup")  # steps played by the seats; every other step is gpt-oss:20b
print("== tokens per run (Section 6.2, Cost): seat output, aggregator-step input and output")
for k in ("chain", "chain_ind", "chain_gpt", "pipeline", "pipe_ind", "pipe_gpt"):
    so, ai, ao, tot = [], [], [], []
    for r in U[k]:
        s_o = a_i = a_o = 0
        for s in r.get("steps") or []:
            if s["step"].startswith(SEAT): s_o += s.get("output_tokens") or 0
            else: a_i += s.get("prompt_tokens") or 0; a_o += s.get("output_tokens") or 0
        so.append(s_o); ai.append(a_i); ao.append(a_o); tot.append(r.get("tokens") or 0)
    print(f"  {k:10s} n={len(U[k]):3d} total {st.mean(tot):6.0f}  seat out {st.mean(so):5.0f}  "
          f"agg in {st.mean(ai):6.0f}  agg out {st.mean(ao):5.0f}")

print("== follow-up replies in the industry harness session (Appendix A.6, part 4)")
n = 0
for k in ("chain_ind", "chain_gpt"):
    rs = U[k]; fu = sum(bool(r.get("followup")) for r in rs); filt = sum(bool(r.get("followup_filtered")) for r in rs)
    n += fu
    print(f"  {k:10s} runs {len(rs)}  follow-up replies {fu}  withheld {filt}")
print(f"  total follow-up replies {n} (the paper says 543, the number of runs)")
