# Council of Experts

A research program asking whether a *council* of specialist LLMs, whose answers
an editor model combines into one report (a Mixture-of-Agents design), gives
better answers than one model answering directly. Everything runs locally on
Apple Silicon with Ollama, and no paid API is used.

It started in May 2026 as a prototype. From July it became a series of
experiments ("cells"), each with its expectations written down before it ran:
61 through September 2026, and six more run between 1 and 5 October 2026 (Cells
62 to 67), and Cell 68 between 9 and 18 October 2026. The result so far is one
paper draft and a redesigned system (the harness).

**October 2026 review.** A review of the whole program
([docs/BOARD_REVIEW_2026-10-01.md](docs/BOARD_REVIEW_2026-10-01.md)) did not
accept the paper as drafted. One widely quoted number came from a scoring bug,
several ranges were too narrow, and in most experiments the three "specialists"
were the editor model in three roles. The corrections are in STATUS.md and the
runbook, and the paper was rewritten with a new title and scope. Cells 62 to 67
then tested what recomputing could not fix. Two of them added to what the
program claims: the editor's answer follows a figure the question states over a
note that misquotes it, and a caveat appended to a report changes the decision
of six different reader models. One showed that when two sources disagree, the
one listed first usually wins and the reader is rarely told. Three could not
answer their question with one person and local models (whether the AI judges'
labels match a person's, whether caveats are lost more than other content, and
whether judges from other model families share the two judges' preferences).
The author could not provide the blind labels two experiments needed, so both
were changed before any result was read; one experiment was scored a second
time after a counting fault was repaired. All of this is in the runbook, with
the paper now at draft v0.13.

**Cell 68 (9 to 18 October 2026)** put the founding question to a test with room
to improve and equal cost: 136 public questions (MMLU-Pro law, health and
business) on which the model alone is right about half the time. Four calls
beat one, by 7 points for the role-prompted pipeline and about as much for a
vote of four plain answers; the two cannot be told apart, and the roles are not
shown to add accuracy over sampling the same model. The full rebuilt system was 11 points less accurate than the
plain pipeline on these questions. A second internal review
(`docs/BOARD_REVIEW_2026-11-08.md`) followed.

**Cell 69 (29 November to 2 December 2026)** put the original industry models
(Med42, Saul, Qwen-Open-Finance-R) into the seats of the full system on the
same 136 questions. It was right in 0.463 of runs against 0.456 with
role-prompted gpt-oss seats (+0.007 [-0.052, +0.067]): the two cannot be told
apart, and both were about 10 points below the plain pipeline. The industry
models alone were right in 0.14 to 0.25 (0.17 to 0.31 read leniently). Paper draft v0.13 is centred on one
comparison: domain models from several fields under one aggregator against
the aggregator role-prompted for each field. It leaves out results scored by AI
judges.

**Cell 70 (4 to 6 December 2026)** made the same comparison without the
harness: the plain pipeline with the industry models as seats, against Cell
68's role-prompted pipeline, on the same 136 questions. It was right in 0.512
of runs against 0.566 (−0.054 [−0.125, +0.017]): not shown to differ, with no
sign of a gain. Given the industry drafts, the editor gave a letter none of them
gave in about a fifth of runs (a third if drafts written in other answer
formats count as giving no letter).

**Public site:** <https://councilofexperts.netlify.app> shows every cell in plain
language, the claims, a glossary, the harness, and the saved run data.

## Where to start

| If you want… | Read |
|---|---|
| The findings, in plain language | [docs/PLAIN_LANGUAGE_COMPANION.md](docs/PLAIN_LANGUAGE_COMPANION.md) or the public site |
| The paper (draft v0.13: domain models from three fields under one aggregator against the aggregator role-prompted for each field, in a plain pipeline and in a harness; recommendations; no AI-judge results) | [docs/paper_combined.pdf](docs/paper_combined.pdf) (source: [paper_combined.tex](docs/paper_combined.tex)) |
| The review and what it changed | [docs/BOARD_REVIEW_2026-10-01.md](docs/BOARD_REVIEW_2026-10-01.md); corrected figures in [bench/analysis/stage0/report.txt](bench/analysis/stage0/report.txt) |
| What the program claims today, and how sure it is | [docs/STATUS.md](docs/STATUS.md), the authoritative claims record |
| Every experiment, in order, with its full reasoning | [RUNBOOK_PAPER_HARDENING.md](RUNBOOK_PAPER_HARDENING.md), the lab notebook the site is built from |
| The redesigned system | [docs/HARNESS_SEAT_ARCHITECTURE.md](docs/HARNESS_SEAT_ARCHITECTURE.md) |
| Which local models are used, and how to rebuild them | [docs/MODEL_INVENTORY.md](docs/MODEL_INVENTORY.md) |

## Repository map

| Path | What's in it |
|---|---|
| `train/` | One script per cell (`run_cellNN_*.py`), training data, Modelfiles and adapter configs |
| `bench/runs/`, `bench/analysis/` | Saved run records and per-cell analysis: the evidence behind every result |
| `bench/*.py` | The prototype's comparison runner; older cells still import it |
| `council/` | The original council: cabinet, orchestrator, prompts |
| `gst/` | Measurement kit (gates, statistics, dictation registry) used by later cells; since October 2026 also small-sample statistics (`smallcluster`) and logged model calls (`runlog`) |
| `bench/labels/` | Blind labelling tasks for a person (Cells 62 and 66) and their labels |
| `bench/queue/` | Status and logs of the unattended run queue (`train/run_queue.py`) |
| `harness/` | Earlier measurement layer (Cells 19–20) |
| `examples/` | The advisory test cases every cell draws from |
| `docs/` | The paper, the claims record, design notes, audits, frozen test items |
| `docs/ledger_explorer/` | Builds the public site from the runbook and STATUS.md |
| `site_v3/` | The built public site (committed, and deployed as-is by Netlify) |
| `archive/` | Retired material: the May prototype, earlier sites and paper drafts (see [archive/README.md](archive/README.md)) |

## Common tasks

```bash
# install
uv sync

# re-run one stage of a cell (each script lists its stages in its docstring)
.venv/bin/python train/run_cell61_bundle_ab.py measure

# rebuild the public site after editing the runbook or STATUS.md
.venv/bin/python docs/ledger_explorer/build.py

# reproduce the review's numbers and the corrected figures (no model calls)
.venv/bin/python bench/analysis/board_review/checks.py
.venv/bin/python train/run_stage0_corrections.py

# see what the run queue for Cells 62 to 67 did (it finished on 5 October 2026)
.venv/bin/python train/run_queue.py status

# compile the paper and check for errors or unresolved references
cd docs && ./checkpdf.sh paper_combined.tex
```

**Editing the runbook:** the site's plain-language summaries are keyed by runbook
line number, so edit existing lines in place rather than inserting or deleting
lines above entries that already have summaries.

**Deploying:** Netlify builds are paused (`[build.ignore]` in `netlify.toml`).
To publish, remove that block for a single push, then put it back.

**Blind labelling (optional):** two experiments were planned to compare AI judges
with one person's labels. The labels could not be provided and both experiments
were amended on 2 October 2026, so nothing waits on them. The tool and the tasks
remain; labels made now would no longer be blind to the published results.

```bash
.venv/bin/python train/label_blind.py bench/labels/cell62_sentences --practice   # 20 practice sentences
.venv/bin/python train/label_blind.py bench/labels/cell62_sentences              # pass 1 (404 sentences)
.venv/bin/python train/label_blind.py bench/labels/cell62_sentences --pass 2     # at least 7 days later
.venv/bin/python train/label_blind.py bench/labels/cell66_conveyed               # 120 pairs, once the queue has drawn them
```

Commit each finished labels file before any scoring (the tool prints the command).

## House rules for new experiments

- Local models only, $0 API spend.
- Write down what you expect, and what would prove it wrong, before running.
- Change one thing per comparison.
- No keyword-counting (regex) measurements (since 2026-08-09).
- Run the pre-recommendation checklist before proposing a cell (STATUS.md §6).
- With few scenarios or items, analyse at the scenario or item level and print
  how many there are; count every pair in a preference comparison (since
  2026-10-01, STATUS.md §6 items 10 to 15).
- Every model call goes through `gst.runlog` so the record carries its time,
  model digest, seed and settings.
- Try a text-matching check on the output habits of the model it will read
  before registering a pass mark that depends on it (STATUS.md §4, finding 22).
- Say the editor's answer "follows" a figure; do not say it "catches" or
  "verifies" one (STATUS.md §6 item 16).

## Status

Personal research, not a product. Current paper draft: v0.13, December 2026
(the industry-model council and its harness on a public benchmark; results
scored by AI judges left out and listed).
