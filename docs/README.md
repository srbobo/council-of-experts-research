# What is in this folder

## Start here

| File | What it is |
|---|---|
| [paper_combined.pdf](paper_combined.pdf) ([source](paper_combined.tex)) | The paper |
| [STATUS.md](STATUS.md) | What the project claims today, how sure each claim is, and the rules for new experiments |
| [HARNESS_SEAT_ARCHITECTURE.md](HARNESS_SEAT_ARCHITECTURE.md) | How the harness works |

## Records behind the paper

| File | What it is |
|---|---|
| [PAPER_CHANGELOG.md](PAPER_CHANGELOG.md) | What changed in each version |
| [REGISTRATION_COMMITS.json](REGISTRATION_COMMITS.json) | The commit that registered each experiment from Cell 62 on |
| [EXTERNAL_DATA.md](EXTERNAL_DATA.md) | The public datasets used, with download commands and checksums |
| [models/](models/) | The local models: their [inventory](models/MODEL_INVENTORY.md), settings and checksums |
| [reviews/](reviews/) | Internal reviews and audits, all written by the AI assistant that helped run the project |

In `reviews/`, the three `BOARD_REVIEW` files review the whole project or a paper
draft, and the three `PAPER_AUDIT` files check the text of a draft. The other four,
from August 2026, examine the early experiments and the measuring tools.

## Frozen test items

The `CELL<number>_*.json` files hold test items, labels and hand-checked confirmations
for single experiments. `DICTATION_REGISTRY.json` and `PHRASE_SWAP_FORMS.json` hold
the phrase lists used by several of them. The experiment scripts in `train/` read these
files from this folder. They stay here because moving them would mean editing those
scripts, and the Cell 63 script's checksum is stored with its results.

## Tools

| Path | What it does |
|---|---|
| `checkpdf.sh` | Compiles the paper as a tagged, screen-reader-accessible PDF (LuaLaTeX, TeX Live 2025+) and checks it: `cd docs && ./checkpdf.sh paper_combined.tex` |
| [ledger_explorer/](ledger_explorer/) | Builds the website in `site_v3/` |

## Paths in older records

On 16 December 2026 the reviews and audits moved from `docs/` to `docs/reviews/`,
`MODEL_INVENTORY.md` moved to `docs/models/`, and `HARNESS_DESIGN.md` became
[`harness/DESIGN.md`](../harness/DESIGN.md). The project log, `RUNBOOK_PAPER_HARDENING.md`,
is a dated record and still gives the old paths.
