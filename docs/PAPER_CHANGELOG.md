# Paper changelog

History of `docs/paper_combined.tex`. The paper itself keeps the corrections to draft v0.2 (Appendix A) and a short list of changed statements (Appendix B); the full lists are here.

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

