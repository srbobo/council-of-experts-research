# Review of paper draft v0.14 against the third review

**Date:** 2026-12-11
**Submission:** `docs/paper_combined.tex`, draft v0.14 (commit `6cfce13`, one commit ahead of `origin/main`, not pushed). 16 pages, 20 references.
**Read against:** the third review (`docs/reviews/BOARD_REVIEW_2026-12-07.md`, on v0.12, applied as v0.13), the author's v0.13.x critique notes (`docs/PAPER_CHANGELOG.md`), and the stored run records. Figures were recomputed with the third review's scripts (`bench/analysis/board_review/2026-12-07/`) and one new script, `bench/analysis/board_review/2026-12-11/v014_checks.py`. No model was called.
**Outcome:** **minor corrections.** Every registered result still reproduces. The v0.13.x rewrites kept almost all of the third review's corrections. One correction has slipped back in (recommendation 1 on fine-tuning). The rewrite also introduced one selective report (routing on law questions) and a few inconsistencies in counts and wording. None of them changes a result.

As with the earlier reviews, this is a self-audit by the assistant that drafted the paper.

---

## 1. Fix before sharing

**1. Recommendation 1 says the control separates out fine-tuning again.** It says the role-prompted control "separates what the fine-tuning adds from what the council's form adds". The third review (B1) removed this claim, because the swap changes the whole model: base model, size, architecture, how the role prompt arrives, and whether the reasoning is visible. Sections 3, 4, the Discussion and the Limitations now say this correctly. Recommendation 1 is the one place that still contradicts them.
*Fix:* "The first separates what the domain models add from what the council's form adds; here they added no detectable accuracy."

**2. The routing split is reported for one harness only, and recommendation 6 runs against it.** Section 5.4 reports that on law questions the role-prompted harness was right in 44.2% of runs when the follow-up went to the healthcare seat and 38.9% when it went to the legal seat. It does not report the industry harness, where the gap is wider: 46.9% (96 runs) against 27.8% (54 runs). Recommendation 6 then advises routing the follow-up "to the seat of the question's field". In both harnesses the runs routed to the legal seat on law questions did *worse*. The split is observational: the router picks legal only when the list names legal first, which may mark harder questions. Still, the paper's own data point away from the recommendation, and the paper reports only the milder half. This is the same kind of selective report as the third review's C4.
*Fix:* report both splits. In recommendation 6, keep "vary the order in which seats are listed". For routing, either drop "route to the seat of the question's field" or add: "on law questions here, runs routed to the legal seat did worse (observational), so test this first."

**3. The Holm adjustment is described two ways.** The Statistics paragraph says Holm-adjusted p-values "are given across the registered primaries". The results give them across each experiment's three predictions instead: 0.36 for the pipeline swap and 0.017 for the harness against the pipeline. The per-experiment values match the registrations (Cell 70 registered "Holm across P70.1 to P70.3") and reproduce: 0.35 to 0.37 and 0.016. The six-primary Holm values (0.47, 0.98, 0.98, 0.22, 0.020, 0.0007) were dropped with the old Appendix B and now appear nowhere.
*Fix:* "Holm-adjusted p-values are given across each experiment's registered predictions."

---

## 2. Consistency and wording

**4. The abstract's counts don't match the body.**
- The abstract says "found four behaviors". Table 2 and Section 4 list five. The misquote test is the one the abstract leaves out.
- The abstract has "Four findings". The introduction has three, grouped differently: there, the set-aside figure is part of finding 1, and the harness shortfall is part of finding 2.
- The introduction says "Our tests of the aggregator found both (finding 3 below): it picked between conflicting seats, and it wrote the seats' caveats in its own words". Finding 3 covers the first-listed seat and the invented citations. It does not mention caveats.
*Fix:* make the abstract say five behaviors, or say "four behaviors that shaped the harness" and name them. Either give the introduction four findings to match, or point the cross-reference at Table 2 instead of "finding 3".

**5. "They were no better, and not worse" (Section 5.1, the harness).** The result is "not shown" in either direction, so "not worse" claims more than the test can show. This breaks the paper's own wording rule.
*Fix:* "they were not shown to be better or worse."

**6. Shares in Section 5.1 are still decimals.** "A letter in 0.80 of Med42's drafts, 0.64 of Saul's and 0.68…", "0.82, 0.72 and 0.94", "right in 0.49… 0.54". Under the author's rule, shares and accuracies are percentages, as Section 5.4 now has them: 80%, 64%, 68%; 82%, 72%, 94%; 49%, 54%.

**7. The power figures disagree slightly.** Setup says a difference "had to be about nine to ten points to be found four times in five". The Limitations say ten in the pipeline and eight in the harness, which is the third review's figure (B5). Use "about ten points in the pipeline and eight in the harness" in both places.

**8. Small items.**
- Table 1 caption: "Weights checksums" should be "Weight checksums".
- Introduction: "Three assumptions could falsify the architecture" uses research jargon. Try "Three things could make the council fail to help".
- The paper points readers to the public repository for its changelog and records, but v0.14 (`6cfce13`) is not pushed. The repository is public, and its last push was 2026-12-07. Push before circulating the PDF, or the link shows v0.13.

---

## 3. Third-review items: status in v0.14

| Item | Status in v0.14 |
|---|---|
| A1 whole-word term matching; finance "used more" | **Fixed.** Table 5 and the pipeline figures reproduce with whole words (pipeline new terms 0.26 against 0.48, −0.21 [−0.31, −0.11]). |
| A2 "a third of runs" | **Fixed.** 22% (90 of 408) against 11 of 408; 129 under the registered reader is disclosed. |
| A3 token-allowance runs | **Fixed.** 24 runs 54.2% against 45.1%; industry 65 runs; Appendix B gives 86 of 3,279 (20 retried, 66 passed on). |
| A4 fixed seat order, healthcare tie-break | **Fixed.** Stated in Sections 4 and 5.4 and the Figure 1 caption (386 of 404; 268 of 404). |
| A5 the reply "flag" | **Fixed.** Now labelled as the advisory version. The advisory code does deliver a flagged header (`train/run_integration_demo.py`). The benchmark version adds none, and 0 of 543 replies matched. |
| A6 editor prompt | **Fixed.** The benchmark prompt is quoted, and the advisory one is noted. |
| B1 "removes the fine-tuning" | **Fixed in the body, regressed in recommendation 1** (item 1 above). |
| B2 seats' own draft accuracy | Left out by the author's decision; not raised again. |
| B3 conversions not checked against published scores | **Fixed** (new limitation). |
| B4 pipeline saves tokens, not time | **Fixed** (186 s against 187 s, stated). |
| B5 power | **Fixed in Limitations**; Setup differs slightly (item 7). |
| B6 agreeing wrong screen answers | **Fixed** ("marks a common wrong option more than a disputed key"). |
| C1 "quality of advice matters less" | **Removed.** |
| C2 "left where it was" | **Fixed** ("did not detectably move"). |
| C3 transfer causal claim | **Mostly fixed.** "Fewer arrived because they brought fewer" stays. The early open-question runs do support it: industry seats brought 2.19 new terms and 1.11 were carried, against 5.41 and 2.67 for gpt-oss seats. The caveats (few scenarios, different prompts, no interval) are stated. |
| C4 same-session comparisons | **Fixed** (both reported: +0.066 and −0.061). |
| C5 abstract scope; "about as much" | **Fixed.** "Brought less field vocabulary" stays in the abstract by the author's choice. |
| D2 how rarely the measure fires | **Fixed.** The paper's 146 of 1,221 and 192 of 408 (own-field list) are correct; the third review's 97 and 162 were wrong. |
| D3 different paths in the two harnesses | **Fixed** (115 of 408 against 3 of 407). |
| D5 "not evidently the cause" | **Fixed.** |
| D6 Med42 versus base, n | **Fixed** ("on six scenarios"). |
| D7 live-chain verdict word | **Fixed** ("the registered prediction required p < 0.05"). |
| D1 planner echoes in "introduced" terms | Not changed. Minor: removing the echoes would widen the gap, not reverse it. |
| D8 record of the novelty search | Partly done: the changelog records the search that found MoDEM and MMA, but not the databases, terms or date. |

---

## 4. What reproduces

Every number below was recomputed from the stored records and matches v0.14.

- Accuracies: 0.496, 0.561, 0.544, 0.566, 0.456, 0.463, 0.512; fresh runs 0.397 and 0.574.
- Registered differences: P70.1 −0.054 [−0.125, +0.017]; P70.2 +0.017; P70.3 +0.049; P69.1 +0.007 [−0.052, +0.067]; P69.2 −0.103; P69.3 −0.032; P68.1 +0.070; P68.2 +0.022; P68.3 −0.110. Drift checks +0.007 and −0.059.
- By field: the industry pipeline was below the role-prompted pipeline in every field, but no field difference is shown (law −0.087 [−0.207, +0.034]). So the Discussion's "holds … in each one" stands.
- Plain drafts against one answer: +0.048 [+0.005, +0.092]. So "four calls beat one by five to seven points" holds for all three ways of combining them.
- Tokens, time and readable letters: 40%, 27% and 22% savings; 98.0% against 94.6%. Calls: 7–11 and 4–12.
- Accuracy among runs that gave a letter: harness 48.2%, pipeline 57.3%.
- Wrong letters that match the model's most common direct answer: harness 31–34%, against 49–56% for the other setups. The paper's "32% against 50 to 55%" is within the definition's rounding.
- Drafts readable: 80%, 64% and 68% under the registered reader; 82%, 72% and 94% lenient. Majority followed: 124 of 177 (industry) and 287 of 357 (role-prompted).
- Registration: Cell 68's entry was committed 2026-10-09, before its runs (2026-10-13). Cells 69 and 70 were pushed seconds before their first call. Run records carry the registration commit, the script hash and the time, and each step carries the model digest and seed, as Data and Code states.

---

## 5. Files

- `bench/analysis/board_review/2026-12-11/v014_checks.py`: plain drafts against one answer, accuracy among lettered runs, most-common wrong letter, seat texts with list terms, routing on law by harness.
- The 2026-12-07 scripts (1, 2, 4, 5) were re-run unchanged.

Nothing here is committed.
