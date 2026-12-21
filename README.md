# Council of Experts

Fine-tuned language models are published for many fields. One way to use
several together is to give each field a seat and let a stronger general model
read what the seats write and decide: an industry council. This repository holds
a research program that tests whether such a council is worth having, with the
plans written down before the experiments ran, and the paper that came out of it.

Everything runs on one laptop (Apple M5, 32 GB) with open-weight models through
Ollama. The numbered experiments use no paid API.

- **Paper (v1):** [docs/paper_combined.pdf](docs/paper_combined.pdf), *Domain
  Models from Three Fields under One Aggregator: A Registered Comparison with the
  Aggregator Role-Prompted for Each Field*
- **Website:** <https://councilofexperts.netlify.app>, every experiment in plain
  language, with its saved inputs and outputs

## What the paper asks and finds

We seated Med42 (healthcare), Saul (law) and Qwen-Open-Finance-R (finance) under
`gpt-oss:20b`, and compared them with `gpt-oss:20b` playing each of the three
seats under the same role prompt. The test is 136 public multiple-choice
questions from the law, health and business sections of MMLU-Pro, answered three
times by every setup. The comparison was made twice: in a plain pipeline (three
drafts, one aggregator) and inside a harness we built around the council.

| Setup | Right | Tokens, one answer = 1 |
|---|---|---|
| Pipeline, role-prompted seats | 56.6% | 4.0 |
| Vote of four answers from one model | 56.1% | 4.0 |
| Pipeline, industry seats | 51.2% | 3.1 |
| One answer | 49.6% | 1.0 |
| Harness, industry seats | 46.3% | 7.0 |
| Harness, role-prompted seats | 45.6% | 11.8 |

1. **The industry models were not shown to improve accuracy.** The difference is
   −0.054 [−0.125, +0.017] in the pipeline and +0.007 [−0.052, +0.067] in the
   harness. The test shows neither a difference nor that the two are equal.
2. **The aggregator often set the industry drafts aside.** It gave an answer none
   of them gave in 22% of pipeline runs, against 3% with role-prompted drafts.
3. **The industry models cost fewer tokens**, 22% fewer in the pipeline and 40%
   fewer in the harness, and brought less of their field's vocabulary.
4. **The harness hurt accuracy instead of helping.** With either kind of seat it
   scored about ten points below the pipeline with role-prompted seats.

With 136 questions, a true difference had to be about ten points in the pipeline,
or eight in the harness, to be found four times in five. The results are for
these three models in these three seats, on one benchmark whose questions each
belong to a single field.

## Where to start

| If you want… | Read |
|---|---|
| The argument and the evidence | [The paper](docs/paper_combined.pdf) ([source](docs/paper_combined.tex), [history of its versions](docs/PAPER_CHANGELOG.md)) |
| The same in plain language | [The website](https://councilofexperts.netlify.app) |
| What the program claims today, and how sure it is | [docs/STATUS.md](docs/STATUS.md) |
| Every plan, result, mistake and change, in order | [RUNBOOK_PAPER_HARDENING.md](RUNBOOK_PAPER_HARDENING.md), the project log |
| How the harness works | [docs/HARNESS_SEAT_ARCHITECTURE.md](docs/HARNESS_SEAT_ARCHITECTURE.md) |
| The models, their sources and checksums | [docs/models/](docs/models/), with an [inventory](docs/models/MODEL_INVENTORY.md) |
| The internal reviews and what they changed | [October](docs/reviews/BOARD_REVIEW_2026-10-01.md), [November](docs/reviews/BOARD_REVIEW_2026-11-08.md) and [December 2026](docs/reviews/BOARD_REVIEW_2026-12-07.md); all of them are in [docs/reviews/](docs/reviews/) |

The experiments are numbered, and the project log, the file names and the website
call them *cells*. The ones behind the paper's benchmark are:

| Cell | What it ran | Script |
|---|---|---|
| 68 | Role-prompted pipeline and harness, one answer, vote, plain drafts | [run_cell68_equalcost.py](train/run_cell68_equalcost.py) |
| 69 | The harness with the industry models as seats | [run_cell69_industry.py](train/run_cell69_industry.py) |
| 70 | The pipeline with the industry models as seats | [run_cell70_industry_pipeline.py](train/run_cell70_industry_pipeline.py) |

The project log and the website say *editor* and *specialists* where the paper
says *aggregator* and *seats*.

## Reproduce the paper's figures

These steps read the saved runs and call no model. They need Python 3.12 or later
and [uv](https://docs.astral.sh/uv/).

```bash
git clone --depth 1 https://github.com/srbobo/council-of-experts-research.git
cd council-of-experts-research
uv sync
uv pip install -e ./gst numpy pyarrow pytest
```

`--depth 1` skips the history. Leave it out to check when each plan was committed.

The benchmark questions are downloaded separately (MMLU-Pro, 4 MB, MIT licence):

```bash
mkdir -p bench/external/mmlu_pro
curl -sL -o bench/external/mmlu_pro/test-00000-of-00001.parquet https://huggingface.co/datasets/TIGER-Lab/MMLU-Pro/resolve/main/data/test-00000-of-00001.parquet
```

Then, from the top of the repository:

```bash
.venv/bin/python train/run_cell70_industry_pipeline.py measure   # the main comparison, plain pipeline
.venv/bin/python train/run_cell69_industry.py measure            # the main comparison, harness
.venv/bin/python train/run_cell68_equalcost.py measure           # role-prompted setups and reference points
.venv/bin/python bench/analysis/cell70/four_way.py               # cost and field vocabulary
.venv/bin/python bench/analysis/cell70/drafts_set_aside.py       # when the aggregator left every draft
.venv/bin/python train/run_cell63_checkable.py measure           # the aggregator and a wrong figure
.venv/bin/python -m pytest gst/tests                             # tests of the statistics code
```

The checksums of every external dataset are in
[docs/EXTERNAL_DATA.md](docs/EXTERNAL_DATA.md). Running the experiments again,
rather than their analysis, needs Ollama and the models in
[docs/models/](docs/models/); each script lists its stages at the top of the file.

## How the record works

Before each experiment ran, its question, its main comparison and the result that
would count as failure were written in the project log and committed. The commits
for Cells 62 to 70 are listed in
[docs/REGISTRATION_COMMITS.json](docs/REGISTRATION_COMMITS.json); since October
2026 every run record also carries the time, the model's digest, the seed and the
commit it ran from. Earlier records are weaker: the saved runs of Cells 25 to 60
were added to git on 24 September 2026, after their results were written up, and
carry no timestamps.

Failed predictions stay in the project log, withdrawn claims are listed in
[docs/STATUS.md](docs/STATUS.md), and superseded papers are kept in
[archive/](archive/README.md).

## Repository map

| Path | What is in it |
|---|---|
| `docs/` | The paper, the claims record, reviews, model records and frozen test items; [docs/README.md](docs/README.md) lists every file |
| `docs/ledger_explorer/`, `site_v3/` | The website's builder and its built copy, which Netlify serves as it is |
| `train/` | One script per experiment (`run_cellNN_*.py`), training data, Modelfiles and adapters |
| `bench/runs/`, `bench/analysis/` | Saved run records and analysis: the evidence behind every result |
| `gst/` | Statistics, checks and logged model calls, used by the later experiments |
| `council/`, `examples/` | The original council and its advisory test scenarios |
| `harness/` | An earlier set of measuring tools (Cells 19 and 20), not the harness in the paper |
| `bench/*.py`, `bench/queue/`, `bench/labels/` | The prototype's runner, the run queue's logs, and label tasks that were never labelled |
| `archive/` | Retired material: the May 2026 prototype, earlier papers and notes |

## Maintaining the repository

```bash
.venv/bin/python docs/ledger_explorer/build.py    # rebuild the website after editing its sources
cd docs && ./checkpdf.sh paper_combined.tex       # compile the paper and check its references (needs LuaLaTeX from TeX Live 2025+, e.g. TinyTeX, and poppler)
```

- The website's summaries are keyed by line number in the project log, so edit
  existing lines in place and add new entries at the end.
- Netlify builds are paused by the `[build.ignore]` block in `netlify.toml`. To
  publish, remove the block for one push, then put it back.
- The rules for new experiments are in [docs/STATUS.md](docs/STATUS.md), section 6.

## Models and data used

| Name | Role | Licence given by its publisher |
|---|---|---|
| [gpt-oss-20b](https://huggingface.co/openai/gpt-oss-20b) | aggregator, and every role-prompted seat | Apache 2.0 |
| [Llama3-Med42-8B](https://huggingface.co/m42-health/Llama3-Med42-8B) | healthcare seat | Llama 3 Community License |
| [Saul-7B-Instruct-v1](https://huggingface.co/Equall/Saul-7B-Instruct-v1) | legal seat | MIT |
| [Qwen-Open-Finance-R-8B](https://huggingface.co/OVHaiLLM/Qwen-Open-Finance-R-8B) | finance seat | Apache 2.0 |
| [MMLU-Pro](https://huggingface.co/datasets/TIGER-Lab/MMLU-Pro) | benchmark questions | MIT |

## Licence

The code, documents and run records written for this project are under the
[MIT licence](LICENSE). Some model weights and dataset excerpts keep their own
terms, listed in [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md).
Built with Meta Llama 3.

## About

Council of Experts is independent research by Sam Bobo. A language-model
assistant was used to write code, run analyses and draft text; the author
directed the work and takes responsibility for it. It is research, not a product,
and not a basis for real medical, legal or financial advice.
