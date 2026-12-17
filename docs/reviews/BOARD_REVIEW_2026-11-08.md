# Defense review: paper draft v0.5

**Date:** 2026-11-08
**Submission:** `docs/paper_combined.tex` / `.pdf`, draft v0.5 (commit `5c69a6d`, 21 pages), read against the runbook through the MODEL INVENTORY entry (line 13180, commit `e89756b`), `docs/STATUS.md`, the Cell 62 to 68 run records and check scripts, and the review of 2026-10-01
**Outcome:** referred for **minor corrections** as a registered component study. Not yet acceptable as a paper about aggregation pipelines: that needs a change of framing, not new data. Re-examination is not required if the corrections in Section 6 are made and the independent rerun is done.

This review was produced by the same AI assistant that designed most of the experiments, wrote the readings and drafted the paper. It is a self-audit in the sense the 2026-10-01 review warned about. Treat it as a list of checkable claims. Every recomputed figure below comes from `bench/analysis/board_review/checks_2026-11-08.py`, which reads stored records, calls no model and writes nothing.

---

## 1. Decision

The 2026-10-01 review refused the paper for three reasons: headline numbers were wrong, the measures did not mean what the paper said, and the system described was not the system tested. All three are now fixed or disclosed. Draft v0.5 reports what was done, scopes each claim to one 20B model and in-house items, keeps failed and not-evaluable outcomes in view, and lists its deviations. Experiment 68 is the first test in the program on questions written by someone else, with room to improve and at equal cost, and it was designed carefully. I would sign off on the work as a technical report once the corrections below are made.

Three things keep it from being a paper about pipelines.

1. **It does not say what its thesis is.** The title names phrases, planted figures and caveats. The strongest result (experiment 68) is not in the title and appears in Section 7. The "main claims" table lists five results chosen after the fact from before the review, while the seven experiments registered after the review (the paper's best evidence) are kept out of it. Five numbered questions in the introduction, a sixth added for experiment 68, and a design section whose every system-level test came out negative do not add up to one argument.
2. **Several statements claim more than their intervals allow.** "A vote of four plain answers is as accurate as the pipeline" is an equivalence claim. The data do not support it even against a margin of five points (Section 4.2). The abstract says all 68 experiments were "registered before they ran", which the paper's own Setup section contradicts.
3. **Two of the ten conditions from 1 October are still open.** No sentence label, preference or decision in the paper comes from a person, and no one outside the project has rerun the numbers. The first cannot be met by one person alone and must stay as a stated limitation. The second needs about an hour of one outside person and has not been arranged.

There is also one wrong figure (Section 3, item 1) and a handful of smaller misstatements.

---

## 2. What has improved, and where the October conditions stand

**What holds up, in addition to what the October review credited.**

- **Experiment 68's design.** One factor in the primary comparison: setups (b2) and (c) differ only in the proposers' system prompt (runner lines 205–232). Token counts of (b), (b2) and (c) are within 7% of each other. Screen draws were not reused. The tie rule of the vote favours no setup. Questions come from a public benchmark with a fixed key. The registration named the primary prediction and the margin before any test question was sent.
- **The recomputations reproduce.** Every Cell 68 figure in Table 8 and the abstract matches `measured.json` (accuracy 0.496 / 0.561 / 0.544 / 0.566 / 0.456; P68.1 +0.070 [+0.018, +0.123]; P68.2 +0.022 [−0.034, +0.078]; P68.3 −0.110 [−0.176, −0.044]). I checked the Cell 63, 64, 65, 66 and 67 figures against the runbook readings (for example 25 of 29 and 22 of 27 agreeing pairs in Cell 65, the 22-of-33 and 16-of-28 follow-up routing in Cell 67) and found them right. The tally of 29 predictions (11 supported or passed, 3 failed, 1 check failed, 7 not evaluable, 1 not shown, 6 reported without a test) matches the registrations.
- **Honest handling of the awkward outcomes.** The Cell 67 re-scoring is disclosed with both scorings, the narrower Cell 63 wording is used, and the chain's −0.110 is reported plainly with the admission that its cause cannot be traced.

**The ten conditions from the 2026-10-01 review (Section 12 there).**

| # | Condition | Status in v0.5 |
|---|---|---|
| 1 | Correct every checkable error | Done (Appendix A) |
| 2 | Title, abstract and setup state that proposers and aggregator are one 20B model | Done |
| 3 | Report the sentence instrument with kappa and check it against human labels | Kappa reported; human check not made (Cell 62 not evaluable). Results marked † |
| 4 | Item-level intervals; preference on all pairs with ties | Done |
| 5 | Transport as a relative measure; validated carriage; adoption on checkable items | Adoption retested (Cell 63). Relative measure attempted and not evaluable (Cell 66). Carriage restated as a verbatim rate |
| 6 | Withdraw or restate self-assessment and corroboration | Done |
| 7 | Rewrite related work; remove priority claims | Done, but thin for experiment 68 (Section 4.6) |
| 8 | Limitations, cost, deviations, data statement, AI role | Done |
| 9 | One end-to-end test of the assembled system with a concurrent baseline | Partly: Cell 68 runs the chain beside the pipeline on accuracy; Cell 67 compares the chain with itself |
| 10 | One outside person reruns the analysis and signs off | **Not done.** No single command regenerates the paper's numbers either (Addendum A.4 asked for one) |

---

## 3. Errors to correct

Line numbers are for `docs/paper_combined.tex`.

| # | The paper says | The records show |
|---|---|---|
| 1 | L1516–1517: on two-to-one splits the aggregator "took the minority letter in about one case in seven" | One case in **four**. The aggregator took the minority letter in 54 of 208 strict two-to-one splits for plain drafts (0.26) and 58 of 224 for role drafts (0.26). The 0.137 in `reading_checks.py` section B divides by all 408 replicates, not by the splits. The same sentence is in the runbook at line 12985. The conclusion that the aggregator mostly follows its drafts' majority still holds (three times in four), but less strongly than written. |
| 2 | L67 and L1727: three of four added judges chose the first-listed answer "in at least 98%" | The third judge chose it in 740 of 756 = **0.979**. Write "in 98% or more of judgments for two and 97.9% for the third", or "about 98%". |
| 3 | L58–59, abstract: "Across 68 numbered experiments registered before they ran" | L286–287 says there are 66 registration entries for 68 experiments, one of which has two, so at least three numbered experiments have none. L289–292 says the order of registration and data collection cannot be verified for experiments 25 to 60. The abstract should say "66 registration entries for 68 numbered experiments; for those since October 2026 the order is verifiable". |
| 4 | L163–165: "a vote of four plain answers is as accurate as the pipeline"; L1781–1782: the pipeline is "no more accurate than a vote"; STATUS directive 17 prescribes "did as well" | Pipeline minus vote is +0.005, 95% interval [−0.061, +0.071]. That interval is as wide as the pipeline's whole gain over one answer. A 90% interval of [−0.051, +0.061] fails an equivalence test even at a ±0.05 margin. Write: "a vote of four plain answers gained about as much (+0.066); the data cannot rank the vote against the pipeline". |
| 5 | L1393: the chain made "7–12" calls | Two runs made 4 calls (plan not parsed). Write "4 to 12 (median 8)". |
| 6 | L1759–1760: detecting a few points from role prompts "would need about four times the replicates or questions" | Replicates and questions are not interchangeable. More replicates shrink only the noise within a question; differences between questions shrink only with more questions. Before this sentence is kept, split the variance of the P68.2 differences into within- and between-question parts. Rough sizing from the realised standard error (0.028): about 2.5 times the questions to detect +0.05 with 80% power, and about 7 times to detect +0.03. |
| 7 | L1655–1658: the Cell 68 result "is in line with Self-MoA's" | Self-MoA compares mixing different models with repeated samples of one model. Cell 68 compares role prompts with plain prompts on one model. The nearer prior work is on personas in system prompts (Section 4.6). |
| 8 | L1854–1856, impact statement: "a fuller pipeline was less accurate than a simple one" | This holds for one chain, on multiple-choice knowledge questions it was not built for, with a final prompt changed for the experiment (L1476–1483 says so). The impact statement drops that scope. |

None of these changes a registered verdict.

---

## 4. Questions for the candidate

Each heading is a question the committee would ask at a defense, followed by the problem behind it and what an acceptable answer looks like.

### 4.1 "In one sentence, what does this thesis show?"

The paper cannot answer this yet, and the structure shows it.

- **The title describes the least robust results.** "Instructed phrases, planted figures and caveats" are, respectively, a compliance result (Cell 41), a result decided largely by the layout (Cell 63's 0 of 122 against 112 of 122, which the paper itself says is close to guaranteed, L677–680), and a question that could not be answered (Cells 62 and 66). The result most readers will care about, accuracy at equal cost on public questions, is not in the title.
- **The "main claims" table is the wrong table.** Table 1 (L362–382) lists five results from before the review, chosen afterwards, with a Holm adjustment the text admits "describes rather than protects" (L353–355). An adjustment that protects nothing gives an appearance of rigour without the substance. The prospectively registered primary predictions of the seven experiments run since the review are the real confirmatory set. By the paper's own Table 9 their outcome is: **supported in two (63, 64), failed in one (67, at p = 0.055), not shown in one (68) and not evaluable in three (62, 65, 66).** That summary belongs in the abstract and in the first table.
- **Version history crowds the argument.** The introduction carries three "What changed" paragraphs and the appendices carry three change logs. A reader has to get through corrections to v0.2, v0.3 and v0.4 before finding out what is true. Keep one corrections appendix (for readers who saw the public earlier versions) and move the rest to the repository.
- **The design section (Sections 4 to 6) is a negative result told as a proposal.** Every system-level test of the assembled design came out against it or empty: no preference difference (Cell 61), the primary prediction not met in the live chain (Cell 67), and 11 points less accurate than the plain pipeline (Cell 68). That is a legitimate finding, but the paper still presents the design over three sections with a full architecture figure, as if it were the contribution.

**An acceptable answer:** something like "On one 20B model, role-prompted aggregation buys accuracy only through the extra samples, and the components meant to make it safer either measure compliance or failed when assembled; here is what each test was and how the measurements went wrong." Then restructure to match: experiment 68 first, the component behaviours second, the assembled design as a negative result third, and the measurement lessons last, since the paper itself suspects they are the most durable contribution (L1796).

### 4.2 "What exactly does experiment 68 license?"

- **"Did as well" is an equivalence claim (Section 3, item 4).** The program's own rule, written after the review criticised Cell 61, is that no claim of "no difference" is made without a registered margin. The wording rule in STATUS directive 17 breaks that rule. The defensible statement is that the vote's gain over one answer (+0.066 [+0.031, +0.100]) is about the size of the pipeline's (+0.070 [+0.018, +0.123]), and that the comparison of the two was post hoc and cannot separate them.
- **The primary test was set up to come out "not shown".** The design fixed 0.05 as the smallest difference worth detecting (`SMALLEST` in the runner), and the pre-run computation said a half-width of about 0.07 (L1491–1493). At that precision the primary prediction had about 29% power for a true gain of +0.05 and about 13% for +0.03 (42% and 18% at the realised precision). Prior work on personas (Section 4.6) suggests the true effect is near zero or small. "Not shown" was therefore the expected outcome under every plausible effect. That is item 12 of the program's own pre-run checklist. The paper should state the power next to the verdict, so that "not shown" is read as "not testable at this size", which L1500–1502 says only in words.
- **The non-inferiority bar was attainable in one direction only.** For P68.3 to be "supported", the lower bound had to clear −0.05. With the realised half-width of 0.066 that needed the chain to beat the pipeline by at least 0.016. A registered bar that can only be passed by doing better than the comparison is not a non-inferiority test (checklist item 4). It is moot because the chain failed clearly, but the paper should not describe P68.3 as a margin test without saying this.
- **The effects are conditional on a screened population.** The screen kept questions the model gets right two to four times in six. That is where sampling and voting have the most leverage. The +0.070 and +0.066 are estimates for that slice, not for MMLU-Pro or for advisory questions. In health and business, where the model's screen draws were right 0.75 and 0.84 of the time, the kept questions are an unusual tail of those sections. The abstract's "screened so that one answer from the model is right about half the time" is accurate. The paper should also say the gains would be smaller on unscreened questions.
- **The screen enriches for disputed keys, and that is not neutral.** L1553–1556 says disputed keys "add noise to every setup alike". For one important case that is not so. In 85 of the 136 kept questions every wrong screen draw chose the same letter: one strong competing option. If that option is the defensible answer and the key is wrong, voting concentrates the model on the "wrong" letter and lowers the vote's measured accuracy. If the key is right, voting raises it. The direction depends on how many keys are wrong. 111 of the 136 questions come from the original MMLU (46 from professional law), whose errors have been catalogued by others. A no-model check is to join the 136 against a published error annotation of MMLU (for example MMLU-Redux, Gema et al. 2024, arXiv:2406.04127; coverage of these subjects to be confirmed), and to report the Cell 68 comparisons without the flagged questions.
- **Contamination.** The questions are public and may be in the model's training data (L1552–1553 says so). That could interact with sampling (memorised items are unanimous and leave no room to vote), which is one more reason the effect sizes are specific to this slice.

### 4.3 "Why did the chain lose 11 points, and why should a reader care?"

The paper is right that the cause cannot be identified, because the chain's plan, contributions and list were not stored (L1540–1542). Two candidate explanations can be ruled down from what was stored:

- **The follow-up route.** The router sends the follow-up to the first role named, which put the healthcare proposer on 86 of 150 law runs. Accuracy on law was 0.442 when the follow-up went to healthcare and 0.389 when it went to legal. The misrouting does not explain the loss. It is still a defect in the system under test, and should be listed among the record's errors (L1631–1643), not only described.
- **The 4,096-token allowance of the chain's intermediate steps** (against 16,384 for the pipeline's proposers). An intermediate step used its whole allowance in 20 of 408 chain runs. Those runs were right 0.550 of the time, against 0.451 for the rest. The allowance does not explain the loss either. The difference should still be listed among the ways the chain differs from the pipeline (L1476–1483 lists three; this is a fourth).

What is left is the design itself: three proposers answering sub-questions of a question with one keyed answer, none of them asked for a letter. That is the most likely explanation, and it is untested. The paper says the result "says nothing about its reports" (L1544–1545). That is correct, and it means the result says little about the design as intended. It deserves one sentence in the abstract, not a headline figure.

### 4.4 "Who, other than models you chose, measured anything?"

Nobody, and v0.5 says so plainly. The committee would press three consequences.

- **The preference result is still one judge that wrote both answers plus one 30B judge.** Cell 65 could not widen it because the small judges choose by position. Calling preference one of "five groups of results [that] hold" (L60) is stronger than "two local judges, one of which wrote the answers, lean toward the four-call answer". Given Cell 68, the most likely reading of that lean is the extra samples, not the roles. The paper should say so in Section 3.2 as an inference, not leave it implicit.
- **Model versions before experiment 62 are unknown.** The new MODEL INVENTORY entry (runbook line 13180) records that run records before Cell 62 carry no model version, and that Ollama library tags can be re-pushed with different weights. The paper's claims about "one 20B model" across experiments 41 to 61 assume the weights did not change between July and October. That cannot be shown. The Data and Code statement (L1824–1842) should cite `docs/models/` and the inventory entry, and Limitations should state the gap.
- **The assistant also wrote the wording rules.** The Use of AI statement (L1806–1822) is good. It should add that the assistant proposed the wording rules the paper follows (for example "follows the case", "did as well"). Item 4 of Section 3 shows why that matters: a wording rule set by the analyst can carry an overclaim into every artifact at once.

### 4.5 "Why should a reader trust the registrations?"

- **The October recommendation was not taken for experiment 68.** The review asked, at minimum, that a registration be pushed before the first run, or timestamped by an outside service (Addendum A.1 noted a GitHub issue costs nothing). Experiment 68's entry was committed 9 seconds before its first call and pushed four days later, after the screen had finished (L296–298). The paper discloses this. The committee would still ask why the free remedy was not used for the experiment that now carries the paper's main new result. For the next registered experiment, push first, or open an issue that quotes the commit hash, and record the push time in the run record.
- **The pre-run attainability check was done and then not acted on.** Section 4.2 above: the design computed that a difference of 0.05 would usually not be shown and kept that comparison as the primary. Either register a primary the design can detect, or label it in advance as "can only detect ≥ 0.07".

### 4.6 "What does prior work already say about experiment 68?"

Related work cites Self-MoA, self-consistency and "More Agents" for the sampling baselines, which is right. Two lines of work bear more directly on P68.2 and the chain, and are missing. I have not opened these for this review. Confirm each before citing.

- **Personas in system prompts:** Zheng et al., "When 'A Helpful Assistant' Is Not Really Helpful: Personas in System Prompts Do Not Improve Performances of Large Language Models" (Findings of EMNLP 2024; arXiv:2311.10054), test many role prompts on MMLU-style questions and find no reliable gain. That is the closest precedent for "role prompts are not shown to add accuracy".
- **Multi-agent methods against sampling at matched cost:** Huang et al., "Large Language Models Cannot Self-Correct Reasoning Yet" (ICLR 2024; arXiv:2310.01798), report that multi-agent debate does no better than self-consistency with the same number of responses; Smit et al., "Should we be going MAD? A Look at Multi-Agent Debate Strategies for LLMs" (arXiv:2311.17371), report similar results across debate protocols. These frame both the vote result and the chain result.
- **Benchmark key errors:** Gema et al., "Are We Done with MMLU?" (arXiv:2406.04127), for Section 4.2's key-error point.

With these, the honest positioning of experiment 68 is "a registered small-scale replication of known results (role prompts and multi-agent structure do not beat sampling at equal cost), plus one new negative result for a specific assembled chain".

### 4.7 Presentation

- **The abstract** is about 330 words with more than twenty statistics. The October review criticised eleven. Lead with the question, the seven registered primaries and their outcomes, and the one-line Cell 68 result. Move the rest to the body.
- **Section 7 mixes registered and post-hoc results** in one flow. L1506 marks the switch ("computed after the results were seen"), which is good. A subheading would make it hard to miss.
- **Precision.** Shares such as 0.990 and 0.946 in Table 8 are fine at n = 408 to 1,632. Shares over 61 runs or fewer should be given as counts first, as most already are.

---

## 5. What can be claimed today

Scoped to `gpt-oss:20b` in every role unless stated, local LLM judges and readers, and no human measurement.

- An instruction to label estimates with a named phrase produces that phrase in about two thirds of answers, and a phrase chosen the day before behaves the same (Cell 41).
- Two local judges, one of which wrote both answers, lean toward the four-call pipeline answer over a single answer, and against the answer with the instructed phrase. Smaller judges choose by position and cannot test this (Cells 43, 43-R, 65).
- When the question states a figure, the answer uses it and ignores a contribution that misquotes it. When the question states nothing and two contributions disagree, the answer usually follows the one listed first and rarely says there was a disagreement. Two other aggregator models showed both figures much more often (Cell 63).
- Six reader models from five developers change a one-word decision when a decisive sentence is appended, without being told to read attachments. Burying it among nine other caveats lowers the effect by about 12 points (Cells 51, 64).
- On 136 public multiple-choice questions screened for uncertainty, four calls beat one by about 7 points whether the four are a plain vote or the role-prompted pipeline. The data cannot rank the two, and role prompts are not shown to add accuracy over plain drafts at this sample size (Cell 68).
- The assembled chain is 11 points less accurate than the plain pipeline on those questions. Its cause is not identified (Cell 68).
- The measurement lessons in Section 10 of the paper, to which this review adds: a registered primary needs a power statement next to its verdict, and a wording rule needs the same scrutiny as a number.

---

## 6. Corrections required, in order

The pre-recommendation checklist was run on each item that proposes new work (items 7 and 8). It changed one recommendation: a first draft proposed rerunning the chain with ablations straight away. Item 6 of the checklist (the result is known, so any rerun is descriptive) and item 12 (one replicate on 136 questions gives a half-width of about 0.09, as large as the effect to explain) moved it to a descriptive storage run first.

**No model calls; author alone (about one to two days).**

1. Fix the eight items of Section 3, in the paper, the runbook (line 12985), STATUS directive 17 and the companion and site wherever "did as well" or "one in seven" appears.
2. Replace Table 1 with the seven registered primaries of experiments 62 to 68 and their outcomes. Holm across them if a correction is wanted; it will then protect something. Keep the five older results as a descriptive table.
3. Retitle and restructure along the lines of Section 4.1. Suggested title: "Role-Prompted Aggregation on One 20B Model: A Registered Study of Accuracy at Equal Cost, Component Behaviours and Measurement Failures".
4. Add the power of P68.2 and the one-sided attainability of P68.3 next to their verdicts.
5. Add the persona and debate-versus-sampling literature (Section 4.6) after confirming each source.
6. Cite `docs/models/` and the inventory entry; state in Limitations that model versions before Cell 62 are unrecorded.

**Needs about one hour of one outside person (condition 10 from October).**

7. Write a single script that regenerates every number in the paper from the raw records, with a table of about 25 headline numbers to compare, and ask one person outside the project to run it and sign off. If no one is available, say so in the paper. *What is given up without it: any independent check of the arithmetic; this review is not one.*

**Optional new work, author alone.**

8. *Key audit, no model calls, a few hours.* Join the 136 questions against a published MMLU error annotation where coverage allows. For the rest, the author reads the 85 questions with a single competing option, blind to which setups got them right, and marks keys that look disputed. Report the Cell 68 comparisons with and without the flagged questions, labelled descriptive. *Checklist: 2 and 3 (the author is not independent, so blinding to outcomes is the minimum), 6 (data seen: descriptive only).*
9. *Chain storage run, about 20 hours of machine time.* One replicate of the chain on the 136 questions with every intermediate text stored, and no new comparison registered. Read whether proposers answer the question at all, whether the plan's sub-questions drop the options, and where the right letter is lost. Register an ablation only if the reading points to one part. *Checklist: 1 (any later ablation changes one part), 6 (descriptive), 9 (the cheaper alternative, reading stored texts, does not exist because nothing was stored), 12 (one replicate cannot resolve less than about 9 points, so it is not a test).*

Items 1 to 7 are enough for the technical report. A venue paper on aggregation pipelines would also need a second model in every role, which the 32 GB machine allows (`phi4:14b` or `qwen3-vl:30b`), on the experiment 68 design. That is a separate study of about ten days of machine time, and is not required here.

---

## Appendix: reproducing the figures in this review

```bash
.venv/bin/python bench/analysis/board_review/checks_2026-11-08.py
```

| Output section | Supports |
|---|---|
| 1. Headline figures | Section 2 (figures reproduce) |
| 2. Two-to-one splits | Section 3, item 1 |
| 3. Power and attainability | Section 4.2, 4.5; Section 3, item 6 sizing |
| 4. Equivalence at ±0.05 | Section 3, item 4; Section 4.2 |
| 5. Chain route and token allowance | Section 4.3; Section 3, item 5 |
| 6. Cell 65 first-listed share | Section 3, item 2 |

Figures checked by reading rather than by script: the Cell 63 to 67 numbers against runbook lines 10846–12035 and 11645–11660; the prediction tally against the P62.0 to P68.3 labels in the runbook; the registration and push times against L286–298 of the paper and the runbook's registration entries; source counts of the 136 questions from `bench/runs/cell68_runs.jsonl`.
