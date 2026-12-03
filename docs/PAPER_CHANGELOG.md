# Paper changelog

History of `docs/paper_combined.tex`. The paper itself keeps the corrections to draft v0.2 (Appendix A) and a short list of changed statements (Appendix B); the full lists are here.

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

