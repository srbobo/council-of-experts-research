# Defense review: paper draft v0.12

**Date:** 2026-12-07
**Submission:** `docs/paper_combined.tex`, draft v0.12 (commit `2f53f33`, in sync with `origin/main`). It was read against the runbook entries CELL 68 EXECUTION REGISTRATION through CELL 70 READING (lines 12564–13877), the run records `bench/runs/cell68_runs.jsonl`, `cell68_screen.jsonl`, `cell69_runs.jsonl` and `cell70_runs.jsonl`, the runners for Cells 68–70, the analysis scripts the paper names, and the stored Modelfiles in `docs/models/modelfiles/`.
**Outcome:** **major revision of the interpretation; the registered results stand.** Every registered figure reproduces. One reported result is false because of a defect in the measuring tool. One headline figure is inflated by the answer reader. Several readings in Sections 5.2, 5.4 and 6 claim more than the data show. The harness described in Section 4 is not the harness that ran on the benchmark. No new model calls are needed for the corrections. Two optional experiments are proposed in Section 6.

As with the earlier reviews, this one was produced by the AI assistant that designed the experiments and drafted the paper, so it is a self-audit. Every recomputed figure comes from the scripts in `bench/analysis/board_review/2026-12-07/`. They read stored records, call no model and write nothing.

---

## 1. Decision

The paper asks one clear question: do domain models from three fields, seated under one aggregator, answer better than the aggregator role-prompted for each field? Its two registered answers ("not shown" in the plain pipeline, −0.054 [−0.125, +0.017]; "not shown" in the harness, +0.007 [−0.052, +0.067]) are correct, reproducible and honestly bounded. The registration record is now verifiable for both tests: the local reflog shows each registration pushed 9 to 10 seconds before its first test call.

The problems are in what the paper builds on those two answers:

1. **The tool that counts field vocabulary matches parts of words.** "IRR" matches "irrelevant" and "irritation", "dicta" matches "predictable", and "reserve" matches "preserve". One reported result reverses when whole words are matched (Section 3, A1).
2. **The paper's main explanation, that the aggregator sets the answer, is asserted more strongly than the data allow.** In the pipeline the point estimate fell by 5.4 points when weaker drafts went in. The editor followed the drafts' majority in 70 to 87% of runs. "A third of runs set aside" is partly a parser artifact (A2). The paper also leaves out the evidence that would let a reader judge the explanation: how often each seat's own draft was right.
3. **The harness on the benchmark is not the harness of Figure 1.** The reply flag does not exist in the code. The citation filter never fired. The caveat list was not built. The seat order is fixed with healthcare first. The router breaks ties in software in favour of healthcare (B1).
4. **The control is described as "removing the fine-tuning".** It swaps the whole model, and the paper's conclusion about fine-tuning goes further than this comparison allows (B2).

None of these touches a registered verdict. All of them touch the abstract, the findings list, the discussion or the recommendations.

---

## 2. What holds up (verified)

| Claim in v0.12 | Recomputed | Source |
|---|---|---|
| Accuracies 0.496 / 0.561 / 0.544 / 0.566 / 0.456 / 0.463 / 0.512; fresh runs 0.397, 0.574 | identical | script 1 |
| P70.1 −0.054 [−0.125, +0.017]; P70.2 +0.017; P70.3 +0.049 [−0.009, +0.107]; P70.0 +0.007 | identical | script 1 |
| P69.1 +0.007 [−0.052, +0.067]; P69.2 −0.103 [−0.173, −0.033]; P69.3 −0.032; P69.0 −0.059 | identical | script 1 |
| P68.1 +0.070, P68.2 +0.022 [−0.034, +0.078], P68.3 −0.110; vote − one +0.066; pipeline − vote +0.005 | identical | script 1 |
| Harness cost by seat: difference 0.061 [−0.019, +0.141] | identical | script 1 |
| By-field harness differences (−0.007, −0.013, +0.056) | identical | script 1 |
| Tokens 6,165 / 7,936 / 13,817 / 23,204; readable letters 0.975 / 0.988 / 0.980 / 0.946 | identical (0.980 is 399/407) | script 1 |
| Calls: industry harness 7–11, role harness 4–12 | identical | script 1 |
| Draft readability Med42 0.80, Saul 0.64, finance 0.68; editor gave a letter outside the drafts in 129/408; right 0.48 there, 0.55 otherwise | identical under the registered reader | script 1 |
| Follow-up routes 324 / 76 / 4 / 3; 96 of 150 law runs to healthcare; 233 of 408 in the role harness; no follow-up in 115 of 408 | identical | script 1 |
| Screen: 974 candidates, 4,958 draws; 85 of 136 with agreeing wrong draws; 111 from original MMLU, 46 professional law | identical | script 1, `screen_checks.py` |
| Holm across six primaries 0.46 / 0.98 / 0.98 / 0.22 / 0.020 / 0.0007 | 0.47 / 0.98 / 0.98 / 0.22 / 0.020 / 0.0007 (sign-flip p is Monte Carlo above 20 questions; differences are in the third decimal) | script 1 |
| Registrations pushed before first test call (Cells 69, 70) | reflog: push 15:13:53Z, queue 15:14:03Z; push 17:38:11Z, queue 17:38:20Z | `git reflog` |
| Open-question transfer (53% vs 48%) | holds with whole-word matching (53% vs 49%) | script 5 |
| Med42 vs base +0.232 | holds with whole-word matching | ad hoc, same data |
| Checkable-figure table (all 15 rows sum to 122; "both" totals 41 / 236 / 164) | consistent | by hand |

---

## 3. Defects

### A. Statements the record contradicts (must fix)

**A1. "The finance seat used more [field terms] (0.100 against 0.057, +0.043 [+0.004, +0.082])" (Section 5.2, "In the plain pipeline") is a matching artifact.** `terms_in()` in `four_way.py`, `vocabulary.py` and `measure.py` tests `term in text`, which matches inside longer words. Over the 3,261 stored seat texts: "IRR" has 218 hits, of which 8 are the acronym (160 are "irrelevant", 49 "irritation"); "dicta" has 64 hits, of which 1 is the word (39 are "predictable"); "reserve" picks up "preserve"; "holding" picks up "upholding" and "withholding"; "IRB" picks up "airborne". The Qwen-based finance seat eliminates options with "irrelevant". With whole words (plurals allowed), the finance seat's density in the pipeline falls from 0.100 to 0.010, and the difference is −0.006 [−0.014, +0.003]: not shown. The other vocabulary rows keep their direction. In the harness all three seats are still lower with whole words: healthcare −0.045 [−0.074, −0.016], legal −0.071 [−0.109, −0.032], finance −0.036 [−0.063, −0.010]. Table 4's numbers change, so it must be recomputed (script 4).
*Fix:* match whole words in all three scripts, recompute Table 4 and the pipeline paragraph, and delete "and the finance seat used more". Add the matching rule to the Limitations ("Vocabulary measure").

**A2. "Given their drafts, the aggregator gave a letter that none of them gave in a third of runs" (abstract, Findings 1, Section 5.1, Discussion, Conclusion) is inflated by the answer reader.** The 129 of 408 runs count a draft as "giving no letter" when the registered reader cannot read it. Saul and the finance model often write "Final line: ANSWER: C" or "<letter>C</letter>". The aggregator reads those as letters, but the reader does not. Cell 69 fixed a lenient reading for exactly this, before any data. Read leniently, the drafts give a letter in 1,011 of 1,224 cases (registered reader: 866). The editor's letter is then outside the drafts in **90 of 408 runs (22%)**, not 32%. Its accuracy there is 0.49, so the "answers as it would alone" reading survives at the smaller size. The comparison figure is chosen inconsistently. The abstract's "one run in seventy" is the fresh replicate (2 of 136). Cell 68's 408 role-prompted runs give 11 of 408 (one in 37). Section 5.4 says "3 to 4%", which also counts replies with no letter.
*Fix:* "about a fifth of runs (a third if drafts written in other answer formats are counted as giving no letter), against one in 37 with role-prompted drafts" (Cell 68's 408 runs). Use one definition throughout.

**A3. The token-allowance evidence uses the wrong runs (Section 5.4; Appendix D).** "The 20 runs in which an intermediate step used all of it were right in 0.550" refers to Cell 68's runs with a `budget_exhausted` step. `runlog` sets that flag only when a step hits the cap *with an empty visible reply*, and such steps are retried. So those 20 runs are the ones in which truncation could not have reached the next step. The runs in which a truncated text *was* passed on (`done_reason == "length"` with visible text) are 24 in the role harness (28 steps), right in 0.542 against 0.451. In the industry harness they are 65 runs (66 steps), right in 0.523 against 0.450. The conclusion survives: truncated runs were not worse. But both the evidence and Appendix D's "steps that used their whole allowance: 20 of 3,279" are wrong. In the industry session 86 of 3,279 steps stopped at the cap: 20 with an empty reply that was retried, 66 cut and passed on.
*Fix:* replace with the `done_reason` figures. Say the split is observational.

**A4. "The aggregator lists the healthcare seat first" (Section 5.4) is partly a software effect, and the paper does not say that the harness fixes the seat order.** In the harness the seats' texts are always piled healthcare, legal, finance (`chain()` builds `pile` in `ROLES` order; the pipeline shuffles). The router takes the first line that names any seat. When that line names several seats, it picks healthcare because the code checks healthcare first. In 386 of 404 industry runs, the first line that names a seat names more than one. In that line the aggregator mentioned healthcare first in 268 of the 404 runs, but the router sent 324 to healthcare. In 64 runs the route differs from the seat the aggregator named first.
*Fix:* say the order is fixed and the tie goes to healthcare in software. Given the paper's own finding that the first-listed seat wins conflicts, also say that in the harness the law and business seats were never listed first. This bears on "no field showed an advantage" inside the harness.

**A5. Harness part 4 as described did not run (Section 4.1, Figure 1, Appendix A.5).** The paper says replies "are delivered to the aggregator with a flag". In `chain()`, a reply that matches the blocklist is withheld, and any other reply is passed on unmarked. There is no flag. On the benchmark the blocklist matched 0 of 543 stored follow-up replies, and the caveat list (part 5) was not built. The screen (part 1) runs before the benchmark, not on each question. On the benchmark, then, the harness was parts 2 and 3: planning, the list of disagreements, and one follow-up. The planning step also has a separate first call that lists the quantities (`identify`), which Figure 1 does not show.
*Fix:* state which parts ran on the benchmark; remove "flag on every reply" or label it as the advisory design.

**A6. The editor prompt quoted in Section 3 is not the benchmark's.** The quoted prompt ("Several specialists have written... Write the final answer") is the advisory `WRITER_PROMPT`. The benchmark editor's prompt is "Three analysts have written the contributions below. Answer the decision-maker's question. Work step by step, then end your reply with a final line of exactly: ANSWER: <letter>". Quote the one that produced the results, or say that the benchmark used a letter-answer variant.

### B. Assumptions that do not hold, or were never checked

**B1. "Role-prompted seats keep the structure and the prompts and remove the fine-tuning" (Sections 1, 2, 3).** They remove a whole model: base model, architecture, size and fine-tuning. Section 4 lists "4-bit quantization" as a bundled difference, but gpt-oss:20b also runs with 4-bit (MXFP4) expert weights, so quantization is the one thing that does *not* clearly differ. Two differences go unlisted:
- **How the role prompt arrives.** gpt-oss receives it as a system message. The `med42-repro` and `qwen-finance-repro` Modelfiles fold the system prompt into the user turn. Saul's Mistral-style template has no system role at all.
- **What the aggregator sees.** gpt-oss's own working stays in a hidden reasoning field. Med42 and Saul write theirs visibly. The finance model's `<think>` block is removed.
The Discussion's sentence "the fine-tuning that makes a model a domain model added no accuracy that could be detected" therefore claims more than the comparison tests. The comparison tests *these domain models* against *the aggregator model*.
*Fix:* "the domain models added no accuracy that could be detected over the aggregator's own role-played seats". Name the template and visible-reasoning differences in "The swap bundles several changes", and drop quantization from that list or qualify it.

**B2. The seats' own accuracy is the evidence the argument needs, and the paper leaves it out.** The introduction poses the first reason the answer could be no: "the seats may not know more than the aggregator". The paper never answers it, although its own registered runs do. The drafts stored in the pipeline comparison (not the separate solo stage) give, on questions of each seat's own field:

| field | in-field industry seat (lenient reader) | gpt-oss in the same role (Cell 68) |
|---|---|---|
| law | Saul 0.14 | 0.45 |
| health | Med42 0.30 | 0.55 |
| business | finance model 0.49 (0.35 registered reader) | 0.44 |

Guessing gives 0.10. Off its field, the finance model beat the domain seat on that domain's questions (law 0.39 against Saul's 0.14, health 0.43 against Med42's 0.30). That is the clearest evidence in the project that the base model matters more than the domain label. It also makes the paper's main reading testable: seats this weak moved the harness by +0.7 points and the pipeline by −5.4.
This is a board objection, not a correction. On 2026-12-04 the author removed the industry models' solo results as outside the narrative, and the choice remains the author's. The board's view is that a reader cannot judge "the aggregator sets the answer" without these figures. Note also that these are drafts within the registered comparison, not the solo stage.

**B3. Nobody checked that the local conversions reproduce the published models.** Saul is close to guessing in its own field. The `-repro` files are 4-bit conversions with hand-written chat templates. The community Med42 GGUF listed in Table 1 for the earlier in-house test carries a ChatML template (`<|im_start|>`) on a Llama-3 model, which is the wrong format for that model. The Cell 36 records carry no model field, so it cannot be confirmed which file produced 56 of 60. No conversion has been compared with a published score of the original weights. Until one is, "Saul" in this paper means "this conversion of Saul under this template".
*Fix (text):* add this to Limitations. *Optional check:* Section 6, E1.

**B4. Cost: "they cost less to run" holds for the harness only.** In the pipeline, the industry runs' median time was 186 seconds against 187 for the fresh role-prompted runs in the same session (mean 262 against 255). Tokens are not cost across these models: a dense 7 to 8B model computes more per token than gpt-oss, which uses about 3.6B parameters per token. Recommendation 4 ("the plain pipeline at 78% of the tokens") and the Discussion ("they cost less to run") should say that in the pipeline the saving was in tokens, not time. The harness's 27% time saving is within one session and holds.

**B5. "Neither test could see a difference under about six points" (Limitations) understates the blind spot.** Six points is the half-width, the smallest observed difference that would have counted. To detect a true difference with 80% power takes about 2.8 standard errors: about 10 points in the pipeline and 8.5 in the harness. The registered power of 0.3 to 0.4 at 5 points says the same thing. Write: "Differences under about ten points (pipeline) or eight (harness) would usually have gone undetected."

**B6. "In 85 of the 136 questions every wrong screen draw chose the same letter, which may mark a disputed key" (Limitations).** Because screening stopped once the decision was fixed, 102 of the 136 questions had exactly two wrong draws. Two wrong draws that agree are what any model with a favoured wrong option produces, so this is weak evidence of key errors. The check that would settle it is cheap: compare the 111 MMLU-origin questions with the published MMLU-Redux annotations. It needs a download, so it needs the author's approval.

### C. Readings that claim more than the data show (rewrite)

**C1. "An industry council is, in practice, its aggregator with advice. The quality of the advice matters less than how the aggregator is made to handle it." (Discussion.)** The second sentence compares two things that were never manipulated against each other. The only change to "how the aggregator handles it" was the harness, and it cost 11 points. With better advice (role-prompted drafts) the pipeline estimate was 5.4 points higher, not significantly. The editor followed the drafts' majority in 87% of role-prompted runs. *Suggested:* "Inside the harness the seats' text changed the answer little; in the plain pipeline the aggregator mostly followed its drafts' majority, and weaker drafts left the estimate 5 points lower, within the uncertainty."

**C2. "Replacing the seats... left the council's accuracy where it was, within the precision of either test" (Discussion), and Findings 1's "suggests the aggregator's own steps set the answer".** "Left where it was" reads as equivalence, which the runbook's wording rules forbid, and the pipeline estimate is −5.4. Limit the "aggregator sets the answer" reading to the harness, where Section 5.1 already places it.

**C3. "On this evidence the share that reaches a report roughly follows how much shorter the report is than its inputs" (Section 5.2), and "What limits transfer... is how much the seats bring and how short the answer is, not a filter against industry seats" (Discussion).** In the open-question table, six leads with about the same length ratio (0.33 to 0.36) carried 29% to 52% of the seats' terms, so length does not explain the spread. The gpt-oss comparison is 36 runs on six scenarios against 362 runs under other prompts, with no interval. "Carried" also means only that the term appears in both texts: when the aggregator is the same model as the seats, it would use the same words without taking them from the seats. *Suggested:* report the shares as observed, call the comparison two-factor and unregistered, and drop the causal sentence from the Discussion.

**C4. Same-session comparisons are reported selectively.** Section 5.1 reports the unregistered harness comparison against the fresh run (+0.066) "because it points the same way". The matching pipeline figure is not reported: industry pipeline against the fresh role-prompted run, −0.061 [−0.155, +0.032]. Report both, or neither.

**C5. Abstract scope.** "used less field vocabulary per character than the aggregator playing their field" is true in the harness only. In the pipeline, with whole words, Saul is lower and the other two are not shown to differ. "A vote of four answers gained as much as that pipeline" should be "about as much" (rule from the November review).

### D. Smaller items

- D1. "Seats' new field terms" excludes only words in the question. In the harness, 63 of 204 industry-seat field terms also appear in the planner's quantities or sub-questions, against 25 of 373 for role-prompted seats. These are echoes of the planner, which is gpt-oss in both arms. Excluding them would widen the gap, not reverse it, but the label "introduced by the seats" is inexact.
- D2. Only 97 of 1,221 industry harness seat texts, and 162 of 408 role-prompted ones, contain any field term from their own list, even with whole-word matching. Say that the measure fires rarely.
- D3. The role harness sent no follow-up in 115 of 408 runs; the industry harness in 3 of 407. The two harness arms took different paths, which matters for "the seats' text matters little". Report it beside P69.1.
- D4. "Reports the conflict in about one reply in six" means "both figures appear in the reply". Say so in Table 2.
- D5. Section 5.4, "Routing... This is a defect, but not the cause of the loss": the split is observational, so write "not evidently the cause".
- D6. The Med42-versus-base result rests on six scenarios. State n.
- D7. The live-chain primary is recorded as "Failed" at p = 0.055, while the other primaries that miss use "not shown". Keep the registered word, and add one clause saying that this registration used a p < 0.05 rule rather than the interval rule.
- D8. The novelty claim ("to our knowledge, the first...") has no documented search behind it. Record the search (databases, terms, date) in the changelog before submission.

---

## 4. Wording to replace

| v0.12 | Replace with |
|---|---|
| "gave a letter that none of them gave in a third of runs, against one run in seventy" | "gave a letter none of the drafts gave in about a fifth of runs (a third if drafts in other answer formats count as giving no letter), against one in 37 with role-prompted drafts" |
| "the finance seat used more ($0.100$ against $0.057$...)" | delete; "Med42 and the finance seat were not shown to differ" |
| "the fine-tuning that makes a model a domain model added no accuracy that could be detected" | "the domain models added no accuracy that could be detected" |
| "left the council's accuracy where it was, within the precision of either test" | "did not detectably move the council's accuracy; in the pipeline the estimate was five points lower" |
| "The quality of the advice matters less than how the aggregator is made to handle it." | delete (C1) |
| "What limits transfer, on this evidence, is how much the seats bring and how short the answer is, not a filter against industry seats." | delete (C3) |
| "Neither test could see a difference under about six points" | "Differences under about ten points (pipeline) or eight (harness) would usually have gone undetected" |
| "the 20 runs in which an intermediate step used all of it were right in $0.550$, against $0.451$" | "the 24 runs in which a step's text was cut at the allowance and passed on were right in $0.542$, against $0.451$ (observational)" |
| "delivered to the aggregator with a flag" | "withheld if they match the blocklist (on the benchmark, none did)" |
| "a vote of four answers gained as much as that pipeline" | "gained about as much as" |
| "they cost less to run" | "they cost fewer tokens in both forms and less time in the harness; in the pipeline the time was the same" |

---

## 5. Is v0.12 a thesis?

Yes, once revised, as a negative result with a clear question. The registered core is sound, the deviations are disclosed, and the registration order can now be checked. The weakness is the gap between a modest registered finding ("not shown, either way, within about ten points") and a discussion that turns it into a mechanism ("the aggregator decides; advice matters less") and a vocabulary story. The vocabulary story rests on a measuring tool that was never checked at the word level. After the Section 4 replacements, A1 to A6 and B1, B4 and B5, the paper would say less, and everything it says would be supported. B2 and B3 are the board's strongest requests beyond corrections.

---

## 6. Optional experiments (pre-recommendation checklist run)

Neither experiment is needed for the corrections above. Both answer questions the board would ask at the defense.

**E1. Check that the local conversions are faithful (B3).** Run Med42, Saul and the finance model, in the files used, on a small public set for which their developers report scores, under the official chat template and under the `-repro` template. *One factor:* the template, with the same weights. *Attainability:* developers report MedQA and LegalBench-style scores for full-precision weights, so a 4-bit gap of a few points is expected; the check is whether the files are close or near chance. *Cost:* a few hours on the one machine. *Cheaper alternative:* none that settles it. *What it gives up:* published scores are for full precision, so the check tests the file and template, not the quantization alone.

**E2. Base models in the seats, plain pipeline (B1).** Llama-3-8B-Instruct, Mistral-7B-Instruct and Qwen3-8B as proposers under the same role prompts, templates and files of the same 4-bit type, on the 136 questions, three replicates, interleaved with the industry pipeline. *One factor:* the domain training. Template, size, architecture and quantization are held. This is the comparison the paper's fine-tuning sentence needs. *Attainability:* half-width about 0.07 and power about 0.35 at five points, the same blind spot as P70.1. A "not shown" is the likely result unless the effect is large. *Checklist items that bite:* 1 (one factor), 4 and 12 (attainability, as stated), 6 (the 136 questions and every result are known), 9 (cheaper alternative: compare the stored industry drafts with base drafts only, without the editor, at a third of the cost). *Cost:* about 30 to 40 hours. Two of the base-model folders were removed on 2026-11-08 and would need to be fetched again, which needs the author's approval to download. *What it gives up:* it says nothing about advisory questions, the councils' intended use.

---

## 7. Files

- `bench/analysis/board_review/2026-12-07/1_benchmark_figures.py`: every accuracy, interval, Holm value, readability, cost, routing, editor-versus-drafts and in-field draft figure above.
- `2_router_and_allowance.py`: the router tie-break and the `budget_exhausted` / `done_reason` split.
- `3_term_matching.py`: substring against whole-word hits, per term, and the planner-echo count.
- `4_four_way_word_boundary.py`: `four_way.py` with whole-word matching (Table 4 and pipeline vocabulary).
- `5_open_vocabulary_word_boundary.py`: `measure.py` with whole-word matching.

None of them calls a model. Nothing here is committed.
