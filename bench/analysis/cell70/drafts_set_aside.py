"""How often the aggregator's answer was in none of the three drafts, and who was right then.

Prints the counts behind Section 6.1 of the paper ("The aggregator often left the
domain seats' drafts"): of the pipeline runs whose final letter no draft gave, in how
many the final letter was right, and in how many any draft held the right letter.
Descriptive, counted after the registered results of Cell 70 were known. The drafts'
letters use the lenient reading of the third review (docs/reviews/BOARD_REVIEW_2026-12-07.md);
the strict reading is printed beside it. Reads stored run records only; calls no model
and writes nothing. Needs the MMLU-Pro test file (docs/EXTERNAL_DATA.md).

    .venv/bin/python bench/analysis/cell70/drafts_set_aside.py
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path[:0] = [str(ROOT), str(ROOT / "gst" / "src"), str(ROOT / "train")]
from train import run_cell68_equalcost as C68                 # noqa: E402
from train import run_cell70_industry_pipeline as C70         # noqa: E402
from train.run_cell69_industry import lenient_letter          # noqa: E402

items = {it["id"]: it for it in C68.load_items(C68.TEST, C68.TEST_SHA)}
SETS = [
    ("industry drafts (Cell 70)", C70.RUNS, "pipe_ind"),
    ("role-prompted drafts (Cell 68)", C68.RUNS, "pipeline"),
]

for name, path, unit in SETS:
    runs = [r for r in C70.runlog.read_jsonl(path) if r["unit"] == unit]
    print(f"\n{name}: {len(runs)} runs")
    for reading in ("lenient", "strict"):
        outside = right = held = 0
        for r in runs:
            it = items[r["item"]]
            drafts = ([lenient_letter(t, len(it["options"])) for t in r["proposals"]]
                      if reading == "lenient" else r["proposer_letters"])
            if not r["letter"] or r["letter"] in drafts:
                continue
            outside += 1
            right += r["letter"] == it["key"]
            held += it["key"] in drafts
        print(f"  {reading:<8} final letter in no draft: {outside} ({outside / len(runs):.1%}); "
              f"of these, final letter right {right}, a draft held the right letter {held}")
