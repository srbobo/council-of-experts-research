# Paper changelog

History of `docs/paper_combined.tex`. The paper itself keeps the corrections to draft v0.2 (Appendix A) and a short list of changed statements (Appendix B); the full lists are here.

## Draft v0.13 (7 December 2026)

At the author's request ("Yes, draft v0.13"), applying the third internal review (`docs/BOARD_REVIEW_2026-12-07.md`; checks in `bench/analysis/board_review/2026-12-07/`). No registered result changed. 18 pages.

- **Field-term matching** (5.2, Table 4, Limitations, Appendix F): the three vocabulary scripts tested `term in text`, which counted "IRR" in "irrelevant"/"irritation", "dicta" in "predictable", "reserve" in "preserve". They now use `field_terms()` (whole words, plurals allowed) in `train/run_probe_domain_signature.py`. Consequences: harness densities 0.069/0.114, 0.120/0.191, 0.042/0.079 (all still lower); new terms 0.91 vs 3.56; terms also in the list 0.19 vs 0.29, −0.10 [−0.21, +0.01], now **not shown** (was "worse"); share 0.192 vs 0.091; pipeline new terms 0.26 vs 0.48; Saul −0.062; **the finance seat's "used more" (+0.043) is withdrawn** (−0.006 [−0.014, +0.003]). Open-question shares 53% vs 49% (was 48%); Med42-vs-base unchanged.
- **Aggregator against the industry drafts** (abstract, finding 1, 5.1, discussion, conclusion): drafts' letters read with Cell 69's lenient reader. Letter outside the drafts 90/408 (22%; 129 with the registered reader), comparator Cell 68's 11/408 (was the fresh replicate's 2/136); majority followed 124/177 vs 287/357.
- **Token allowance** (5.4, Appendix D): the 20 runs were steps that came back empty and were retried; now the 24 role-harness runs whose cut-short text was passed on (0.542 vs 0.451) and 65 industry runs (0.523 vs 0.450). 86 of 3,279 industry steps stopped at the cap.
- **Harness as run on the benchmark** (4.1, Figure 1, Table 2, 5.4, Appendix A.5): parts 2–4 ran; fixed seat order healthcare, legal, finance; router tie-break toward healthcare (386 of 404 first lines named several seats; aggregator named healthcare first in 268); the reply filter withholds matches and adds no flag on the benchmark, and matched none of 543 replies; the benchmark editor prompt noted.
- **The control** (1, 2, 3, 4, Discussion, Limitations): role-prompted seats replace the whole model, not the fine-tuning; bundled differences listed (base model, size, architecture, how the role prompt arrives, visible working); quantization removed from the list (all models 4-bit). New limitation: local files not checked against published scores.
- **Readings removed or narrowed**: "the quality of the advice matters less than how the aggregator is made to handle it"; "left the council's accuracy where it was"; "the share roughly follows how much shorter the report is"; "what limits transfer is ... how short the answer is". "The aggregator decides" now scoped to the harness, with the pipeline evidence beside it.
- **Other**: pipeline time equal (186 vs 187 s) beside its 22% token saving; tokens are not computing across these models; detectable size restated (about ten points in the pipeline, eight in the harness); same-session pipeline comparison reported (−0.061 [−0.155, +0.032]); the two harnesses' different follow-up rates (115/408 vs 3/407); "shows both figures" for "reports the conflict"; screen agreement read as a common wrong option, not a disputed key; Med42-vs-base n = 6 scenarios; live-chain registration's p-value rule noted; "about as much" for the vote; Recommendations 4, 5, 6, 8 adjusted.
- **Not changed (author's decision, 7 December: "Leave it out")**: the review's objection B2 (report the seats' own draft accuracy) is not applied; the figures stay in the record and the review.

## Draft v0.12 (6 December 2026)

At the author's request ("Make revisions based on the last cell findings and discussions thereafter"), after two questions about the four council setups and about why field vocabulary does not reach the final answer. No registered result changed; three descriptive results added, all computed after the benchmark results were known. 16 pages (main text ends on page 11).

- **Harness cost by seat type** (6.3): against the pipeline with the same seats, the harness cost role-prompted seats 11.0 points (registered, shown) and industry seats 4.9 (registered, not shown); the difference between the two costs, 0.061 [-0.019, +0.141], p = 0.15, is not shown. Script `bench/analysis/cell70/four_way.py`.
- **Why vocabulary does not reach the benchmark answer** (6.2): the visible final reply is only the answer line in 71-85% of runs (median 9 characters), while the final step generated a median of 193-511 tokens, nearly all in gpt-oss's separate reasoning output, which the runners did not store (`gst/src/gst/runlog.py` keeps `message.content` only). Transfer into the reasoning cannot be read.
- **Pipeline drafts' vocabulary** (6.2, new paragraph): industry drafts longer (1,514 vs 1,291 visible characters; gpt-oss's working is in its hidden reasoning), fewer new field terms (0.48 vs 0.66, -0.18 [-0.31, -0.06]); Saul fewer legal terms (-0.064 [-0.103, -0.025]), Med42 not shown, finance seat more (+0.043 [+0.004, +0.082]).
- **Open questions** (6.2, new paragraph): the project's early advisory runs (bench/runs/imported) re-read with the same term lists, counting only terms no prompt supplied, seat models read from each reply. Under gpt-oss:20b as lead on the six shared scenarios: industry seats introduced 2.2 terms per run, report carried 53% (36 runs); gpt-oss seats 5.8, 48% (362 runs, other prompts); lead's own terms 0.9 vs 0.25. Other leads (phi4, qwen2.5:7b, four Qwen lead versions; 452 runs on six to eight scenarios): reports about a third as long as the seats' texts, carrying 29-52%. Script `bench/analysis/open_vocabulary/measure.py`.
- **Abstract and finding 2**: "less than half as much" now scoped to the harness; the one-line answer and the open-question carry rate added.
- **Discussion**: transfer is limited by how much the seats bring and how short the answer is, not by a filter against industry seats. **Limitations** ("Vocabulary measure"): exact terms only; reasoning not stored; open-question figures from few scenarios, mixed prompts, lists fixed after the runs. **Recommendation 5** now asks for an answer long enough to hold the vocabulary; **Recommendation 10** adds storing the aggregator's reasoning. Open questions add the stored reasoning. **Appendix E** (where the industry models were used) says the early texts are re-read. **Data and Code** names both scripts. **Appendix F** adds a v0.12 paragraph.

## Draft v0.11 (6 December 2026)

At the author's request ("Yes, update paper"), after Cell 70 ran. Adds the registered comparison in the plain pipeline; no earlier result changed. 16 pages (main text ends on page 10).

- **Abstract**: two registered tests; the pipeline result first (0.512 against 0.566, −0.054 [−0.125, +0.017]), with the editor giving a letter none of the industry drafts gave in a third of runs (one in seventy with role-prompted drafts); then the harness result. "Whether domain seats help without the harness is not yet known" removed.
- **Introduction**: the comparison is made twice, in a plain pipeline and in a harness; finding 1 covers both; finding 2 adds the pipeline's 22% token saving; finding 3 drops "registered and has not yet run"; the first contribution names both forms.
- **Setup**: two pairs of setups (pipeline and harness, each with industry and role-prompted seats) and three reference points; "the plain pipeline" without a qualifier means the role-prompted one; runs and screens of the third session; the pipeline-swap registration (written after the first two had been read; pushed before its first test question); half-width 0.06 to 0.07, power 0.3 to 0.4.
- **Table 3** adds "Pipeline, industry seats" (4 calls, 6,165 tokens, letter 0.975, right 0.512) and moves the role-prompted pipeline into the comparison. **Figure 2** adds a top row (industry − role pipeline, −0.054 ± 0.071); the caption names the top two rows as the primaries. **Table 4** (by field) adds both pipelines.
- **6.1** opens with "In the plain pipeline" (primary, Holm 0.36, P70.2, P70.3, drift check, the stated expectation against the result, by field), then "How the aggregator used the industry drafts" (labelled as computed after the results: readable drafts 0.80/0.64/0.68; majority followed 96/137 against 99/114; letter outside the drafts 129/408 against 2/136, right 0.48 there), then "In the harness" (unchanged, plus one sentence linking the pipeline observation).
- **6.3**: "the plain pipeline with role-prompted seats" where the harness is compared with it.
- **Discussion**: the answer now covers both forms and both intervals; "the aggregator decides" adds that it sets industry drafts aside in a third of runs; the practical advantage notes that a loss of up to twelve points is not ruled out in the pipeline.
- **Limitations**: "One harness, single-field questions" becomes "Two council forms, single-field questions" (the pipeline test was registered after the harness results were known).
- **Conclusion**: both results; Recommendation 4 becomes "Use them where cost matters, after checking accuracy" (78% of the tokens in the pipeline; estimate five points lower there). Open questions drop the pipeline and add why the aggregator sets industry drafts aside.
- **Appendix B (Table 7)** adds the pipeline swap row; Holm across six primaries, top to bottom 0.46, 0.98, 0.98, 0.22, 0.020, 0.0007 (from raw p 0.154, 0.871, 0.487, 0.055, 0.0039, 0.00012). The paragraph on the registered-not-run comparison is replaced by its registration and conduct. **Data and Code** names Cell 70's measured results. **Impact statement**: "did not detectably move the council's accuracy in either form". **Appendix F** adds a v0.11 paragraph.

## Draft v0.10 (4 December 2026)

At the author's request: centre the paper on its novelty, "neither paper puts domain models from several fields under one aggregator, and neither compares them with the aggregator model role-prompted for each field". The author chose a new title, a shortened Sections 4-5 kept in the main text, and stating the harness-only limit and registering the plain pipeline with industry seats (Cell 70). No result changed. 15 pages (main text ends on page 10).

- **Title**: *Domain Models from Three Fields under One Aggregator: A Registered Comparison with the Aggregator Role-Prompted for Each Field* (was *Industry Models in the Seats of a Mixture of Agents: What They Add, What the Aggregator Does with Them, and How to Use Them*). Running head changed to match.
- **Abstract** rewritten in the order: the question, what earlier systems do (MoDEM, MMA), the registered result (+0.007 [-0.052, +0.067], no field shows an advantage), cost and vocabulary, the harness the comparison ran in and its ten-point shortfall, the comparison without the harness registered next, the limits (single-field questions, one aggregator).
- **Introduction**: a new paragraph states the gap and why the role-prompted control is the comparison a builder needs; the findings lead with the comparison (old findings 2 and 3 merged); the first contribution is the comparison, "to our knowledge".
- **Section 3** renamed "The Industry Council and Its Control"; the control paragraph says it is the comparison the paper is built on.
- **Sections 4 and 5 merged** into "The Aggregator and the Harness": a short introduction, Table 2 (behaviors), Section 4.1 "The Harness" (figure, one paragraph on the five parts, the live-chain result 31/61, 2/61, 35/43, cost), and a paragraph "Where the comparison sits" (the industry models replace gpt-oss only in the seat boxes). The five behavior subsections and the five harness-part paragraphs moved verbatim to a new Appendix A ("Tests of the Aggregator and the Harness Parts"); references updated (old Appendices A-E are now B-F).
- **Setup**: the question restated as the comparison; "each question belongs to one field" added; the two harness setups listed first and the other four as reference points; the plain pipeline with industry seats named as registered; the registration paragraph lists the primary first. Table 3 reordered the same way.
- **Results**: 6.1 renamed "Industry Seats against the Aggregator Playing Each Field"; the vocabulary section moved up to 6.2; "The Harness against Simpler Setups" (6.3) opens by saying the harness bounds what the comparison can show; the shortfall section follows.
- **Figure 2 caption** said the bottom row was the registered primary; in the rendered figure it is the top row (y = 6). Corrected.
- **Discussion** opens with "The answer to the paper's question". **Limitations** open with "One harness, single-field questions" (the plain pipeline with industry seats not run and registered; on each question two of the three seats were outside their field). **Conclusion** opens with the question and its answer; Recommendation 1 is now "Test any industry council against two controls first: the aggregator role-prompted for each field, and a vote at the same cost". Open questions add questions that need more than one field.
- **Data and Code** and Appendix B name the Cell 70 registration commit and runner. Appendix F has a v0.10 paragraph.

## Draft v0.9.3 (4 December 2026)

At the author's request ("Fix related work"). v0.9.2's Section 2 said: "We know of no published evaluation that seats domain models of this kind in an aggregation pipeline and compares them with role prompts on the aggregator model." A benchmark search found two close works, and the sentence is replaced by a paragraph, "Combining domain and general models", that says what each does and how this paper differs. Both papers were read from source (MMA: the Findings PDF, Sections 5.1 to 5.2 and Table 1; MoDEM: the arXiv HTML of v1).

- **MoDEM** (Simonds, Kurniawan, Lau; arXiv:2410.07490, 2024, no venue found): a fine-tuned DeBERTa-v3-large router sends each prompt to ONE expert per domain (health, math, science, coding, other); higher accuracy than Llama 3.1 70B / 8B on MMLU, MMLU-Pro and other sets; no combination of experts' outputs (listed as future work).
- **MMA** (Jia, Li, Liang, Xiao, Yang, Zhang; Findings of EMNLP 2025, pp. 13145-13160): one general model (Llama-3.1-8B-Instruct) plus one domain model (DISC-LawLLM; XuanYuan-13B-Chat), integrated at test time by Monte Carlo tree search. Its Table 1: an MoA aggregator over the two models scored below the domain model's maj@32 (legal 44.49 vs 47.55; finance 56.38 vs 59.06); MMA 53.68 and 62.68. Note: there the domain model is stronger than the general one in its field, the reverse of this paper's seats.
- The novelty statement is now: neither seats domain models from several fields under one aggregator, nor compares them with the aggregator model role-prompted for each field. Two references added (20 in all). 14 pages.

## Draft v0.9.2 (4 December 2026)

At the author's request ("Remove references to running the experiment with the industry models alone as that is not part of the narrative"): the paper no longer reports the industry models answering the benchmark questions directly. No figure elsewhere changed. 14 pages.

- Removed: the abstract sentence (0.14 to 0.25; Med42 on health); Finding 2 (its reading that the aggregator's steps set the answer is folded into Finding 1, now resting on the seat swap alone); the setup bullet "Description of the seats"; the three rows "The industry models alone" in Table 3 and the lenient-reading note in its caption; Section 7.2 "The Industry Models Alone" (its last paragraph, the untested reading that gpt-oss's own steps set the letter, now closes Section 7.1, worded from the 7-8B-for-20B swap); the "own seat" column of Table 4; the two seat-alone accuracy rows of Table 6; the Appendix B sentence about the lenient reading; the Appendix F clause about Med42 on health.
- Reworded: the discussion ("models of less than half the aggregator's total parameters"; on knowledge, the swap moved accuracy by no detectable amount); the conclusion; Recommendation 2, which becomes "Screen each industry model before seating it, and again before each use" (the own-field validation advice rested on the removed figures).
- The data stay in the record: the solo stage was a registered descriptive stage of the seat-swap experiment (runbook "CELL 69 PRE-REGISTRATION", `bench/runs/cell69_solo.jsonl`, `bench/analysis/cell69/measured.txt`), and README still describes it.

## Draft v0.9.1 (3 December 2026)

At the author's request ("Yes, apply them"): the corrections of `docs/PAPER_AUDIT_2026-12-03.md`, an audit of v0.9 against the project log. No new model calls and no new analysis; every changed figure comes from an existing record or check script. 14 pages.

- **Registration (Setup).** v0.9 said every comparison was pushed to the public repository before its first test question. True for the seat swap (push 2026-11-29T15:13:53Z, first call 15:14:03Z); not for equal cost (execution entry ddabf2a committed 9 s before the first call, pushed 2026-10-13T22:45:58Z, runs began 09:16:28Z that day). Setup and Appendix B now say so.
- **"No industry model was best in its own field"** (abstract, findings, Section 7.2, Recommendation 2): false under the registered parser. Med42's 0.310 on health is its best section and the highest of the three seat models there. Now "only Med42 did best in its own field, and there it was right in under a third". Recommendation 2's "two were near chance" is now about Saul alone (the finance model's 0.21 is twice chance). The abstract's range is 0.14 to 0.25 (registered parser; it had mixed in the lenient 0.31).
- **Fabrication rate.** "10 to 15% of replies on one topic" becomes "10 to 15% of all replies, every case on one legal item"; Section 4.5 adds 15 of 20 on that item and 0 of 100 elsewhere.
- **Two-source test.** "did not report that two values existed" becomes 5 of 40 replies (one item); "all-or-nothing by item" becomes "largely decided by item" (five of eight items all or none).
- **Holm.** Live-chain primary 0.16, not 0.17 (0.0547 × 3 = 0.164). The v0.8 entry below also says 0.17.
- **Vocabulary before the benchmark.** The second medical adaptation is not shown (+0.109, interval spans zero); the third (Meditron3, −0.041) is added; only Med42 among the seats was ever compared with its base. Section 7.4 and the discussion no longer generalize to all three industry models.
- **Key quantities:** 42, not 41 (`docs/CELL57_LABELS.json` at its freeze commit 2660b99; the commit message said 41).
- **Judge-based figures removed**, under the v0.8 rule: the caveat verbatim rate (61 of 2,037; its denominator is two judges' labels at kappa 0.19 to 0.41); "the aggregator used the reply anyway"; "no measure shows the instruction changing anything beyond the phrase"; the content filter's 3 of 6 and 52%. Section 4.4 now motivates the appended caveat list by a judge-free figure: 0.44 to 0.59 of the content words of the aggregator's list of disagreements come from the seats' text. Table 2's caveat row and Recommendation 7 follow.
- **Wording.** "On par", "the same accuracy", "cost no accuracy" and "no measured loss" become "not shown to differ" / "no loss detected; one under about five points not ruled out". "Sampling explains the gain" becomes "gives most of the gain", with five to seven points (plain drafts +0.048). "One reply in five" becomes "one in six" (41/244). The first-listed shares (170/244; 35/43) are labelled as computed after the data were seen. The readers paragraph gives uptake as relevant minus irrelevant over all six readers, and the loss as uneven rather than "mostly in the two smallest". Phrase-swap lengths given rather than "did not change". "Before the council" becomes "Before the benchmark". The finance model passed the screen for the first time, not "again". Table 1 and Section 3 note that gpt-oss:20b is a mixture of experts (about 21B parameters, about 3.6B active per token); the 4-bit caption applies to the benchmark only. Table 6's time row is labelled as within one session. Appendix B: the 4,096-token allowance of the two other aggregators was registered (a limitation, not a deviation). Appendix A: the "about ninety predictions" count is dated to the October 2026 review. Appendix F adds a v0.9.1 paragraph.

## Draft v0.9 (3 December 2026)

At the author's request: rewritten as one argument rather than a list of results, with no experiment named by its cell number in the text. No new model calls.

- **New title and flow.** *Industry Models in the Seats of a Mixture of Agents: What They Add, What the Aggregator Does with Them, and How to Use Them.* Introduction (the industry council: a lead aggregator plus industry seats, and three ways it could fail); related work; the industry council; what the aggregator does with its seats (controlled tests, exact match); the harness, each of its five parts tied to a measured behavior (screen; two seats per key quantity; required disagreement list and one follow-up; reply filters; appended caveats and no caution instruction); experimental setup; results; discussion; limitations; conclusion and recommendations (ten).
- **The comparison.** Four setups: one answer (0.496), plain pipeline (0.566), harness with role-prompted gpt-oss seats (0.456), harness with industry seats (0.463); vote and plain drafts kept as reference rows; the industry models alone as a description. Stated plainly that the plain pipeline with industry seats was not run.
- **New: what the industry seats contribute besides accuracy** (Section 7.4, Table 6), with a better / worse / on-par verdict per measure. Adds a descriptive vocabulary measurement, `bench/analysis/cell69/vocabulary.py` (stored texts only, defined after the results): the industry seats wrote less than half as much as role-prompted seats with fewer field terms per 1,000 characters in every field; the list of disagreements carried a larger share of their few new field terms (0.193 against 0.096) but fewer in absolute terms (0.24 against 0.38 per run); the final reply is an answer line, so transfer to it cannot be read.
- **LLM judges.** No judge-scored result and no list of judge experiments; one sentence in the limitations says evaluation by LLM judges is outside the scope. The reader-model PROCEED/HOLD tests stay, as support for the caveat list; the caveat list's benefit to a person is stated as unmeasured. The verbatim caveat rate (61 of 2,037) is kept as motivation, with the note that the caveat sentences were identified by two labelling models.
- **Experiments named by what they test** (seat swap, equal cost, checkable figure, live-chain figure test, two-source, phrase-swap, reader tests, screen, follow-up, planning step, in-house accuracy test, vocabulary comparison). File paths in Data and Code still carry cell numbers.
- **Removed:** the measurement-lessons section, the history section (its content is now Appendix D), the excluded-experiments appendix, the diagnostics charter, and the three references cited only there (Cameron et al.; Miller; Vaccaro). 14 pages.

## Draft v0.8 (2 December 2026)

At the author's request: focus the paper on the industry-specific models and the harness around them, and leave out the local LLM judges. Adds Cell 69 (commit `615ff29`).

- **New title and order.** *Industry Models as Seats in a Council Harness: A Registered Test on a Public Benchmark, with Tests of the Harness Parts.* Sections: introduction; where the industry models were used (new); the council and the harness (seat table, the design figure with Med42, Saul and Qwen-Open-Finance-R in the seats); setup; the council on a public benchmark (Cells 69 and 68 together, one table of seven setups, one figure of seven differences, a by-section table with each seat model's own-field accuracy); what the aggregator does with the seats' text (exact match only); tests of the harness parts; the assembled harness against the plain pipeline; lessons; limitations; related work; open questions; conclusion.
- **Judges left out.** Every result that rests on local LLM judges is removed: preference (43, 43-R, 48, 61, 65), sentence-label counts (30, 31, 46, the second outcome of 41, the verbatim rate of 48), the conveyed comparison (66), judge agreement with a person (62) and the follow-up sides (44, 54). Appendix A lists them. The confirmatory table now holds experiments 63, 64, 67, 68 and 69; Holm across five primaries (0.0006, 0.016, 0.17, 0.98, 0.98). The judge-related section, figures, the sentence-instrument appendix, the preference score and 12 references cited only there were removed. Reader-model decisions (51, 64) stay: they are one-word answers scored by exact match.
- **Correction: where the industry models were used.** Drafts v0.3 to v0.7 said the seats of the experiments numbered below 30 were fine-tuned domain models. Run records show gpt-oss:20b answered every seat in Cells 8, 13, 15, 17, 19, 20, 27 and 28 although the records name the industry models, and Cell 33's registration repeats the labels. The industry models wrote measured text only in Cells 1-6, 8B, 11 and 18 (keyword counter, not reported), 36 (exact match, 56/60 against 57/59), 42 (term-list count), 55 (character screen) and 69.
- **References added**, each checked against its source page: Med42-v2 (Christophe et al. 2024, arXiv:2408.06142), SaulLM-7B (Colombo et al. 2024, arXiv:2403.03883), and the Qwen-Open-Finance-R-8B model card (OVHaiLLM; no paper).

## Draft v0.7 (29 November 2026)

At the author's request. No new runs and no figure changed.

- **Results ordered by how they were scored.** The public benchmark (experiment 68) stays first and its section is titled "Accuracy at Equal Cost on a Public Benchmark"; a by-section table was added (law, health, business; descriptive, from `bench/analysis/cell68/section_checks.py`). Section 4 holds only exact-match results. Judge-scored results (preference, the caveat-count slope and the conveyed comparison, the follow-up sides classified by judges, and the assembled system's preference result) moved to a new Section 8, "Results That Rest on LLM Judges", read as provisional. The abstract, introduction, conclusion, the setup ("How results are weighted"), the design section and the descriptive table of older results now put judge-scored results last.
- **Coined terms replaced.** "battery" (question set), "headroom" (room to improve), "arm" (condition), "uptake" (share of decisions changed), "notebook" (project log), "verdict" (outcome), "naming was the scarce step", "a route works".
- **AI assistance.** The body no longer names the assistant. Where it is a methods fact, the text says scenarios, items, planted facts and several label sets were written with a language model, not by a person, and that the internal reviews were not independent of the design. The closing statement is one sentence.

## Draft v0.6 (8 November 2026)

Made after the second internal review, `docs/BOARD_REVIEW_2026-11-08.md` (outcome: minor corrections). No new runs.

- **Title and order.** New title: *Role-Prompted Aggregation on One 20B Model: A Registered Study of Accuracy at Equal Cost, Component Behaviors and Measurement Failures*. The accuracy experiment (68) is now Section 3, ahead of the component behaviors; the assembled design is presented with its negative outcome first; a new Section 8 collects the measurement lessons. The overview figure of the design was dropped (the architecture figure shows the same parts).
- **Abstract and introduction** rewritten around one question and the seven registered primaries (two supported, one failed, one not shown, three not evaluable). The three "What changed" paragraphs were replaced by one.
- **Confirmatory results.** Table 1 is now every registered outcome of experiments 62 to 68, with Holm-adjusted p-values across the four testable primaries (0.0005, 0.012, 0.11, 0.49). The former five "main claims" are kept as a descriptive table without a Holm column. The former late section and its table became "What Remains Open".
- **Corrections.** The aggregator took the minority letter on two-to-one splits in about one case in four (54 of 208, 58 of 224), not one in seven. A vote of four plain answers "gained about as much" as the pipeline; "is as accurate as" and "did as well" are withdrawn (pipeline minus vote +0.005 [-0.061, +0.071]; fails an equivalence test at ±0.05). The abstract no longer says all 68 experiments were registered before they ran. The third Cell 65 judge chose first-listed in 97.9%, not "at least 98%". The chain made 4 to 12 calls. "Four times the replicates or questions" replaced by question counts (about 2.5 times for 5 points, 7 times for 3). Self-MoA is no longer called "in line" with experiment 68. The impact statement scopes the chain result.
- **Added.** Power of P68.2 (about 0.29 for +0.05 as planned) and the one-sided reach of P68.3 beside their verdicts; the chain's 4,096-token step allowance as a fourth difference; checks that the misrouted follow-up and the allowance do not explain the chain's loss; the screened population and disputed keys as limits (111 of 136 questions from the original MMLU; 46 from professional law); model versions before experiment 62 unrecorded; no independent rerun; the assistant's role in the wording rules; four references (Zheng et al. 2024 on personas; Huang et al. 2024 and Smit et al. 2024 on debate against sampling; Gema et al. 2025 on MMLU errors), each checked against its source.

## Draft v0.5 (19 October 2026)

Experiment 68 added as Section 7 (commit `5c69a6d`).

## Draft v0.4 (5 October 2026)

Results of experiments 62 to 67 (commit `881f5eb`).

## Draft v0.3 (1 October 2026)

Rewrite after the first review, `docs/BOARD_REVIEW_2026-10-01.md`.

## Changes from Draft v0.3 (draft v0.4 and v0.5 appendices, as published)

**1. Experiments in progress.** The section that listed six
registered experiments now reports their outcomes.

**2. Two sources for a figure.** Earlier: with two sources "the
aggregator states one or the other about evenly." That described 8
items, each all-or-nothing. On 61 scored questions the answer follows
the first-listed contribution about three times in four.

**3. Whether the reader is told.** Earlier: with two sources the
aggregator "did not report that two values existed." That holds for
`gpt-oss:20b` (both figures in 17% of replies). Two other
aggregator models showed both figures in 97% and 67% of replies.

**4. Reader models.** Earlier: two readers, one of which wrote the
report and the other short of the registered threshold; an instruction
naming the attachment; a one-sentence list. Experiment 64 removes the
first two limits and reduces the third.

**5. The assembled system.** Earlier: its effect on wrong figures
"has not been measured as a system." Experiment 67 measured it for
the live chain, with a correction.

**6. The comparison of caveats with ordinary sentences.** Earlier:
"a registered experiment now does that." It ran and is not evaluable.

**7. Wording.** The registration of experiment 63 allowed
"catches a wrong figure when the case contradicts it." This draft
says the answer follows the question's figure.

## Changes from Draft v0.4 (draft v0.4 and v0.5 appendices, as published)

**1. Cost.** Earlier: "No comparison of equal cost ... was
run." Experiment 68 ran two, on accuracy.

**2. Accuracy.** Earlier: "We have no evidence that the pipeline
gives more correct answers than one model." On public questions that
leave room to improve it does (+0.070), and a vote of four plain
answers does as well.

**3. Public benchmarks.** Earlier: "No public benchmark is used to
evaluate the pipeline." Experiment 68 uses MMLU-Pro.

**4. The assembled system.** Earlier: evaluated on judge
preference and, for its live chain, on a planted figure. Its chain has
now been evaluated on accuracy and was less accurate than the plain
pipeline.

**5. Experiment 68.** Earlier: "Design only; not run", with four
arms. It ran with five, and the comparison
with a vote that the design called its key test is reported as
descriptive because it changes two things at once.

**6. Counts.** Earlier: 65 registration entries for 68 experiments;
26 predictions in the experiments after the review. Now 66 entries and
29 predictions.

