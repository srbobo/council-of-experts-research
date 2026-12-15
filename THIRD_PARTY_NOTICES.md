# Third-party notices

The [MIT licence](LICENSE) covers the code, the documents and the run records
written for this project. The material below comes from, or is derived from, other
people's work and stays under its own terms. The MIT licence does not apply to it.

## Built with Meta Llama 3

`train/adapters/med42-orpo/` holds LoRA weights trained on
[Llama3-Med42-8B](https://huggingface.co/m42-health/Llama3-Med42-8B), itself a
fine-tune of Meta Llama 3. They are distributed under the Meta Llama 3 Community
License, with the attribution notice in
[`train/adapters/med42-orpo/NOTICE`](train/adapters/med42-orpo/NOTICE). The text of
the licence is in [`LICENSES/META-LLAMA-3.txt`](LICENSES/META-LLAMA-3.txt).

## Other model weights

| Path | Base model | Licence of the base model |
|---|---|---|
| `train/adapters/saul-*` | [Saul-7B-Instruct-v1](https://huggingface.co/Equall/Saul-7B-Instruct-v1) | MIT |
| `train/adapters/qwen-finance-orpo/` | [Qwen-Open-Finance-R-8B](https://huggingface.co/OVHaiLLM/Qwen-Open-Finance-R-8B) | Apache 2.0 |
| `train/adapters/qwen-lead-*` | [Qwen2.5-7B-Instruct](https://huggingface.co/Qwen/Qwen2.5-7B-Instruct) | Apache 2.0 |

The files in `docs/models/modelfiles/` are Ollama's descriptions of the models as
installed. Each keeps the licence text its publisher attached.

## Fonts

`archive/poc_2026-05/server/static/fonts/` holds Inter and JetBrains Mono, both under the
SIL Open Font License 1.1.

## Dataset excerpts

| Path | Source | Terms |
|---|---|---|
| `bench/analysis/cell62/check_items.json` (400 sentences), and their copies in `site_v3/data/` | SFU Review Corpus with negation and speculation annotations (Konstantinova et al., 2012) | GPL-3, as stated in the corpus's readme |
| `bench/analysis/cell66/check_items.json` (the items whose id starts with `frank`), and their copies in `site_v3/data/` | FRANK (Pagnoni et al., 2021) | MIT for the dataset; the quoted news sentences belong to their publishers |
| Questions quoted in `bench/runs/cell68_*`, `cell69_*` and `cell70_*`, and their copies in `site_v3/data/` | MMLU-Pro (Wang et al., 2024) | MIT |

Download addresses and checksums are in [docs/EXTERNAL_DATA.md](docs/EXTERNAL_DATA.md).
