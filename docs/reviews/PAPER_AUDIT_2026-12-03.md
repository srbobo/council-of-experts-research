# Audit of paper draft v0.9 against the notebook (2026-12-03)

Scope: every number and factual claim in `docs/paper_combined.tex` (v0.9, commit c39045b), checked against `RUNBOOK_PAPER_HARDENING.md` (RB), `docs/STATUS.md`, the run records in `bench/runs/`, and the outputs of the no-model check scripts (`bench/analysis/cell68/{chain,reading,section}_checks.py`, `bench/analysis/cell69/{checks,vocabulary}.py`, re-run today). No model was called and nothing in the paper was changed. Paper line numbers are given as L###.

**Status:** sections A to C applied in paper draft v0.9.1 the same day (see `docs/PAPER_CHANGELOG.md`). Section D is not applied: `docs/models/MODEL_INVENTORY.md`'s heading, the finance model card's training mix and the MMLU key audit remain open.

**Verdict:** minor corrections, plus one correction about registration that matters. The benchmark figures are right. Every cell of Tables 3, 4 and 5, Figure 3, the Holm value for the industry-seat experiment, and the token, call and time counts all reproduce. All 60 cells of the checkable-figure table match. The problems fall into four groups:

- one statement about registration that the record contradicts;
- four claims that are wrong;
- several results that rest on LLM judges, although the paper says it reports none;
- wording that goes further than the intervals allow.

## A. Wrong, or contradicted by the record

1. **Registration timing (L715–718).** The paper says the comparisons were "pushed to the public repository before the first test question". That holds for the industry-seat experiment: the push was at 2026-11-29T15:13:53Z and the first call at 15:14:03Z (RB 13537). It does not hold for the equal-cost experiment. Its execution entry, ddabf2a, was committed at 2026-10-09T23:48:01Z, and the first screen call on test questions came at 23:48:10Z. The setup runs began at 2026-10-13T09:16:28Z (first step in `bench/runs/cell68_runs.jsonl`), and the push came at 22:45:58Z that day. That entry defined the primary as it was run (pipeline against plain drafts). Appendix B says "pushed four days later", so the paper also contradicts itself. *Fix:* say the equal-cost entry was committed before the first call and pushed after the runs began, and only the seat-swap entry was public before data.

2. **"None best in its own field"** (abstract L75–76, Finding 2 L148–149, Sec. 7.2 L839, Rec. 2 L1161–1163). Under the registered parser, Med42 scored law 0.230, health 0.310 and business 0.181. Health is its best field. Its 0.310 is also the highest of the three seat models on health (finance model 0.26, Saul 0.15; `cell69/measured.txt`). Sec. 7.2 itself says "Med42 was best on health". The claim holds only under the lenient reading, where the finance model reaches 0.33 on health. Rec. 2's "two were near chance there" fits Saul (0.12) but not the finance model (0.21 on business, twice chance). *Fix:* "only Med42 did best in its own field, and even there it was right in under a third."

3. **"Invented legal authority in 10 to 15% of replies on one topic"** (Finding 6 L169–170, Rec. 8 L1191; Table 2 is ambiguous). The 0.100 and 0.150 are out of all 60 replies per arm across six items. On the one item, the rate was 15 of 20 (0.60 briefed, 0.90 unbriefed); on the other five items it was 0 of 100 (RB 8604–8611). *Fix:* "in 10 to 15% of all replies, all on one legal item, where most replies did."

4. **Two-source test: "did not report that two values existed" and "all-or-nothing by item"** (L361–362). In the two-source arm, 5 of 40 runs contain both values, all on one item, which labelled one value "typical" (RB 7445–7448, 7493–7497). With two sources, the per-item planted-figure rates were 1.0, 0.8, 0, 0, 0.2, 0.6, 1.0 and 0, so three of eight items were partial (RB 9857–9859). The October correction at RB 9861 repeats the paper's wording, so the record contradicts itself. *Fix:* "rarely reported both (5 of 40 runs, one item)"; "largely decided by item".

5. **Holm value for the live-chain test** (Table 6 caption, L1324). The raw p-values are 0.8714, 0.4875, 0.0547, 0.0039 and 0.000122. Holm with monotonicity gives 0.975, 0.975, **0.164**, 0.016 and 0.0006. The table says 0.17; it should be 0.16. `docs/PAPER_CHANGELOG.md:21` repeats 0.17.

6. **The second medical adaptation and "the industry models' own text"** (L283–288; Discussion L1057–1058, L966–968).
   - The +0.109 interval spans zero, so "as did" is not shown.
   - In that comparison the registered primary P42.1 failed, and P42.3 failed *because* Med42 and OpenBioLLM disagree. The record concludes "a property of Med42, not of medical fine-tuning" (RB 6464–6472).
   - The third fine-tune (Meditron3, −0.041 [−0.099, +0.025]) is left out.
   - Of the three seats, only Med42 was ever compared with its base. Saul and the finance model never were.
   - *Fix:* "visible in Med42's text"; mention OpenBioLLM as not shown and give Meditron3.

7. **"About ninety registered predictions, about 35 recorded as failed" over "the whole program"** (L1333–1336). This is the 2026-10-01 count, which ran through about Cell 60 (BOARD_REVIEW_2026-10-01:42). The 2026-11-08 ledger had 118 graded outcomes through Cell 68, 46 of them falsified or failed. Cell 69 adds more. *Fix:* recount, or date the figure.

8. **"The seats run locally as 4-bit conversions"** (Table 1 caption, L246–248) and **"all three industry models passed again"** (L562–563).
   - The 4-bit statement is true of the benchmark only. The in-house accuracy test (Cell 36) used an 8-bit finance file (`qwen-finance-r:coe`) and community Q4 files for Med42 and Saul, not the `-repro` conversions (RB 13219–13221, 13439).
   - The finance model was never screened before Cell 69, and the earlier screen tested different files. So "again" is wrong for it.

9. **"In every other test that had seats, gpt-oss:20b played them"** (App. E, L1430–1432). Cell 25 used phi4, qwen2.5 and mistral as proposers, and the Cell 55 screen seated ten candidates. This is minor because neither cell is reported, but the sentence is absolute.

10. **"41 key quantities"** (L576). `docs/CELL57_LABELS.json`, unchanged since the freeze commit, holds 42 labels over 12 cases. The commit message and the October review say 41, and the recall figures (0.633, 0.813, 0.531) match RB 8747–8771. No Cell 57 output is stored to settle which count is right. *Action:* find the dropped label, or say 42.

## B. Results that rest on LLM judges, against the paper's own scope

L1122–1125 says every result is scored against "a public key, a computed answer, a planted value, a count, or a reader model's one-word decision". These do not meet that standard:

- **Caveats, 61 of 2,037 (L459–461, Table 2, Rec. 7).** The 2,037 are the seat sentences that *both* LLM judges (gpt-oss:20b, qwen2.5:7b) labelled as caveats. Their agreement was kappa 0.19–0.41, and the labels are marked PROVISIONAL (RB 7526–7530, 9806–9836, 12408–12427). The paper discloses "two labelling models" but not the weak agreement or the provisional status. Note too that 2,037 is 291 distinct sentences × 7 repeats.
- **"The aggregator used the reply anyway"** (re-ask, L474). This rests on a two-judge adoption classification (RB 6852–6858).
- **"No measure here shows the instruction changing anything beyond the phrase"** (L451–452). This rests on two-judge sentence labels that found only 66% and 35% of the instructed phrases (RB 9827–9831). The record already narrowed it to "no change larger than about 0.13 in the share the judges can see" (RB 10039–10045).
- **The content filter's results** (3 of 6; 52%, L595–599) were scored by LLM judges.

*Fix:* drop these, or keep them and narrow the scope sentence to say which figures rest on model labels and how weak those labels are.

## C. Wording stronger than the evidence

- **"On par" and "the same accuracy to within about six points either way"** (Finding 1 L142–146; Sec. 7.1 L815; Table 5 "on par"; Discussion "cost no accuracy" L1062–1063; Conclusion L1145–1146; Rec. 4 "no measured loss" L1171–1172). The interval is [−0.052, +0.067]: five points lower to nearly seven higher. Sec. 7.1 correctly says equivalence is not shown, and the 2026-11-08 rule is not to write "as accurate as". *Fix:* "not shown to differ (from five points lower to seven higher)"; replace the verdict "on par" with "not shown to differ".
- **"Four calls beat one by about seven points whether by a vote, by the aggregator over plain drafts, or over role-prompted drafts"** (L1081–1084). Plain drafts with the aggregator gained +0.048, about five points (+0.046 [+0.001, +0.091] in the 131-question check). "Sampling explains the gain" is causal, but pipeline minus vote runs up to +0.071. *Fix:* "five to seven points"; "sampling alone gave about the same gain".
- **Rec. 1, "the vote gained as much as any council"** (L1159–1160). Write "about as much"; the two cannot be ranked.
- **The first-listed share, 170 of 244 (0.745), is a post-hoc figure** (L379–381 and the headline of Table 2). The record says it was not registered and "chosen after seeing the data" (RB 11003–11007). Label it as such.
- **Readers, L618–621.**
  - "Changed fewer decisions (0.43 against 0.55)": these are uptake figures (relevant minus irrelevant), pooled over all six readers, not shares of decisions changed.
  - "Most of the loss in the two smallest readers": those two account for about 55% of it. phi4 (14B) lost about as much as llama3, and qwen2.5:7b lost almost nothing.
  - "Other developers": true only relative to OpenAI. qwen3-vl and qwen2.5 share a developer.
- **Live chain, L637–639.** "The follow-up went to whichever seat was listed first, so the answer kept that seat's figure": the follow-up went to the first-listed holder in 38 of 61 runs, and the 35-of-43 split by order was not registered. Drop "so".
- **Phrase-swap, "answer length did not change"** (L442). With the instruction, answers ran 4–6% shorter (7,758 / 7,309 / 7,485 characters), and no test was run. Write "about the same".
- **Finding 3, L153–155: "less field vocabulary per character in every field, about the same in law"** contradicts itself. Overall density was lower in all three seats, legal included (−0.067 [−0.107, −0.026]). Only on law questions was the legal seat close (0.218 against 0.233). Say that.
- **Abstract, "right in 0.14 to 0.31"** (L75) mixes the registered parser (0.14) with the lenient one (0.31). The registered range is 0.14–0.25, as Table 5 says.
- **Table 5 caption, cost rows** (L938–939). The time row's 455 s comes from the fresh gpt-oss run in the same session, not Table 3's runs; those had a median of 482 s, which would make the saving −31%. The same-session figure is the better one; fix the caption, not the number.
- **"A model more than twice their size" and "20B"** (L150–151, L1048–1049, L268–269). gpt-oss-20b is a mixture-of-experts model: about 21B parameters in total, but only about 3.6B active per token. The size contrast holds for total parameters only. Say so, since it bears on the cost argument too. (This comes from the model's published card, not from the notebook.)
- **Sec. 3, "The council was first run on the project's own sixty questions"** (L274). That test (Cell 36, 2026-08-10) came after Cells 1–35 had already run the council. Write "Early on" or "On the project's own sixty questions".
- **"Reports a conflict in about one reply in five"** (L581, Table 2): 41/244 = 0.17, or 0.186 by template, so it is nearer one in six. RB 8410 warns against quoting a single rate, since the range on record is 0.21–0.58 across cells. This is minor.
- **"About 50% for every other setup"** (L1008–1009) was computed for one answer, the plain-draft editor and the pipeline (50, 55 and 51%), not for the vote. This is minor.
- **Deviation bullet, L1366–1367.** The 4,096-token allowance for the two other aggregators was registered (RB 10233–10235). It is a limitation, not a deviation.

## D. Outside the paper but inconsistent with it

- `docs/models/MODEL_INVENTORY.md` lines 13–18 still call the `-repro` files "custom fine-tunes". Appendix E rightly says they are 4-bit conversions.
- Table 1's "Qwen3-8B fine-tuned on a mix that is about half finance" has no source in the repo. Check it against the model card before submission.
- The key audit the 2026-11-08 review proposed (join the 136 questions against the published MMLU error annotation) is still not done. Limitations says so (L1104).

## Verified (no action)

- **Benchmark.**
  - Every accuracy, interval and p-value in Tables 3, 4 and 5 and Figure 3.
  - Holm 0.017 within the seat-swap experiment.
  - Tokens 13,817 and 23,204; calls 4–12 and 7–11; readable letters (399/407, 386/408, 231/153/144 of 272).
  - Lenient readings 0.173 and 0.309.
  - Drift −0.059 and the same-session +0.066.
  - The 407/408 sensitivity (+0.005); routes 324/76/4/3 and 233/408; 96 of 150 on law.
  - Accuracy among answered runs (0.482 against 0.573); allowance runs (0.550 against 0.451).
  - Minority letter in one two-to-one split in four; no order effect on choices.
  - Screen counts (974, 4,958, 50/193, 50/381, 36/400); 85/136; 111 and 46 from MMLU.
  - 62.6 hours; the written expectation "no better, possibly less".
- **Vocabulary.** Every row of Table 5 reproduces from `vocabulary.py`.
- **Aggregator tests.**
  - All 60 cells of the checkable-figure table; 52/62, 42/61 and 10/61; 0.745; 41/244 and 0.186; 236 and 164; 0.79 and 0.74; 148 cut off.
  - Misquote: 0/122 against 112/122, +0.923, p = 0.0001.
  - Phrase-swap: +0.667 and +0.698, 0/252, 2,907 spans.
  - Re-ask: 21/21, 4 of 21, 6/60 and 9/60.
  - In-house test: 56/60 against 57/59, 0.977 and 0.983, Med42 +0.232.
- **Harness.**
  - Screen: 17/18 and 6/18, p = 1/45, shortest answers 1,410/1,553/2,116.
  - Planning step: 40/40, 0.85–0.95, 0.633, 0.813 and 0.531.
  - List of disagreements: 391/396 and 46/54. Blocklist: 141 replies.
  - Readers: +0.691, +0.515 (four new readers), −0.118.
  - Live chain: 2→19, 31→24, p = 0.0547, 31 and 2, 35/43, 23/16/12/10, 710 calls.
  - Cost: fourteen calls, 14–18 minutes.
- **Appendices.** Deviation bullets; Appendix E's list of cells and "eight early tests"; run records carry the registration, script hash, digest, seed and time; no analysis script calls a model.
- **Rules from earlier reviews.** "follows", not "catches"; one in four, not one in seven; no "did as well"; 0.030, not 0.174; no Cell numbers in prose.
