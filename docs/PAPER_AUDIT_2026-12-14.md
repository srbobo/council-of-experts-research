# Audit of paper draft v0.15 against the author's critique notes

**Date:** 2026-12-14
**Submission:** `docs/paper_combined.tex`, draft v0.15. This is v0.14.28 (commit `6eaff22`) with only the title block changed. 16 pages, 20 references, 0 LaTeX errors, 0 unresolved references.
**Read against:** the author's critique patterns from the v0.13.x and v0.14.x rounds (15 points; see `docs/PAPER_CHANGELOG.md`), the narrative rules (one story, no cell numbers, no LLM-judge results), and the stored run records. Figures were rechecked with the earlier scripts (`bench/analysis/board_review/2026-12-07/`, `2026-12-11/v014_checks.py`) and one new script, `bench/analysis/board_review/2026-12-14/v015_checks.py`. No model was called.
**Outcome:** **minor corrections.** Every registered result still reproduces, and so do the token figures added in v0.14.23. One count is wrong (543 follow-up replies; there were 501). Three claims say more than the tests show. The rest are about structure, repetition and number format. Most of the v0.14.x round's rewrites follow the critique notes. The places that don't are mostly the parts that round did not reach: the introduction's finding 4, Section 6.4, the Discussion and the Conclusion.

As with the earlier reviews, this is a self-audit by the assistant that drafted the paper. Items the author has already decided are not raised again: B2 (the seats' own draft accuracy), "brought less field vocabulary" in the abstract, Discussion and Conclusion, and the seat-alone results.

---

## 1. Fix before sharing

**1. "The harness cost accuracy with either kind of seat" claims more than was shown for the industry seats.** *(Pattern 6, overclaiming; pattern 15, precision)*
Where: the introduction's finding 4 (heading), Contributions ("it cost accuracy with either kind of seat"), and the first sentence of Section 6.3.
Both harnesses were measured against the plain pipeline *with role-prompted seats*. Both differences are shown: −0.103 and −0.110. But against its own pipeline, the industry harness was −0.049 [−0.107, +0.009], which is not shown. Section 6.3's second paragraph says so itself. So "the harness cost accuracy" is shown for role-prompted seats only. For industry seats, the shown result is that the harness scored below the role-prompted pipeline.
*Fix:* "With either kind of seat, the harness scored about ten points below the plain pipeline with role-prompted seats." Recommendation 9 ("it cost ten points") can stay, because it is about the harness against the pipeline, and that held for the same seats (−0.110).

**2. The Discussion gives a cause that was not tested.** *(Pattern 6)*
Where: Section 7, "The aggregator decides": "it fails at the last step ... because that step hands the result back to the same aggregator. A design that needs a conflict resolved should therefore decide it outside the aggregator."
Section 6.4 says the part of the harness that costs accuracy was not identified. The test of the harness on its own target shows *where* the conflict was lost: the list named both figures in 31 runs, and the answer showed both in 2. It does not show *why*.
*Fix:* "yet the conflict is lost at the last step, where the same aggregator writes the answer. A design that needs a conflict resolved could decide it outside the aggregator; that was not tested here." Recommendation 6 ("decide them outside the aggregator") should carry the same "not tested" note, as its seat-order advice already does.

**3. Wrong count: 543 follow-up replies.** *(Factual)*
Where: Appendix A.6, part 4: "none of its 543 stored replies matched."
543 is the number of runs in the industry harness session (407 industry and 136 role-prompted). In 42 of them the list named no seat, so no follow-up was sent. The follow-up replies number 501 (404 and 97), and none was withheld. The number came in with the third review (2026-12-07), so it predates v0.14.
*Fix:* "none of its 501 follow-up replies matched."

**4. "Sampling gives most of the gain" outruns its own paragraph.** *(Pattern 6)*
Where: the Discussion heading "Sampling gives most of the gain", and Section 6.3: "the gain comes mostly from asking the model several times, not from the council's form."
The same paragraphs say the pipeline and the vote "cannot be ranked" (+0.005 [−0.061, +0.071]), and that role prompts over plain drafts were not shown (+0.022 [−0.034, +0.078]). "Mostly" rests on point estimates (4.8 of 7.0 points).
*Fix:* "Sampling gives about the same gain as the council" (heading), and "the gain was matched by asking the model several times" (6.3).

**5. A confound for the main comparison is hidden in Section 6.4.** *(Pattern 13, right place)*
Where: the end of 6.4 "Routing and order": "in the harness the legal and finance seats were never listed first, even on their own fields' questions."
This limits the paper's main comparison, because the aggregator follows the first-listed of two conflicting seats. A reader of the Limitations would not see it.
*Fix:* move the sentence to Limitations, "Two council forms, single-field questions", or to the harness paragraph of 6.1. Leave a pointer in 6.4 if needed.

---

## 2. Against the critique notes

### Structure: lead with the point, right place, say it once (patterns 1, 2, 9, 13)

**6. Section 6.1's pipeline paragraph does five jobs.** It has the registered comparison, the pipeline against one answer, the pipeline against the industry harness, the drift check with an unregistered comparison, and the by-field note. The harness half of 6.1 splits its drift check into its own paragraph and ends with "What this means". The pipeline half does neither.
- The pipeline against the industry harness (+0.049 [−0.009, +0.107]) is given again in 6.3 as the harness cost for industry seats (−0.049 [−0.107, +0.009]). It is one comparison stated twice.
- The pipeline against one answer (+0.017) belongs with "Sampling against the council" in 6.3.
*Fix:* move both to 6.3, or drop the +0.049 from 6.1. Give the drift check its own two-sentence paragraph, as in the harness half. End with a "What this means" sentence. One option: "Three 7 to 8B domain models in the seats did not lift a pipeline that the aggregator model lifts when it plays every seat."

**7. Section 6.4's first paragraph has no run-in heading, and it makes its point twice.** The other three paragraphs of 6.4 have headings ("Routing and order", "The task", "The harness's own target"). The first opens with "the evidence points to the harness changing the problem the aggregator answers" and closes with "which suggests that the harness changes the problem the aggregator answers."
*Fix:* add a heading such as **Two explanations set aside**, and keep the "changes the problem" point once, at the end, as the finding the figures lead to.

**8. "The task" (6.4) spends its second half on the plain-draft aggregator.** It covers the 3% outside the drafts, the minority letter in one two-to-one split in four, and the listing order not deciding choices. The contrast is useful, but the paragraph never says what it means for the harness. *Fix:* end with one sentence that ties it back. One option: "Where the drafts give a majority, the aggregator follows it; the harness takes that majority away by dividing the question."

**9. The Conclusion's first paragraph repeats the Discussion's first paragraph.** It has the same intervals (twelve lower to two higher; five lower to seven higher), tokens, vocabulary and "a fifth of runs". *Fix:* cut it to two sentences: the question and the one-line answer, then "From these results we draw the following recommendations."

**10. Recommendations 3 and 4 overlap.** Recommendation 3 ends "Choose industry seats for what they cost, not for accuracy, unless a validation on the target questions shows otherwise." Recommendation 4 is "Use them where cost matters, after checking accuracy." *Fix:* merge them into one recommendation, which leaves nine. Recommendation 3's "set the industry drafts aside in about a fifth of runs" is the sixth time the paper gives that figure (after the abstract, finding 2, Section 6.1, the Discussion and the Conclusion's first paragraph). The recommendation can drop it.

**11. "A word count made after the results" appears six times in the body.** It is in 6.2 twice ("The check was defined after the results were known"; "Because the measure is a word count defined afterwards"), the Discussion twice (paragraphs 1 and 3), the Conclusion and the Limitations. *Fix:* keep it in 6.2 (once) and in the Limitations; drop it from Discussion paragraph 1 and from the Conclusion.

**12. Smaller repeats.**
- "after Holm adjustment across that experiment's three predictions" appears in 6.1 and 6.3. The Statistics paragraph already says so, so "(0.36 after Holm adjustment)" is enough.
- "Because the swap changes the whole model, none of this isolates what fine-tuning adds" is in Section 3, the Discussion and the Limitations. The Limitations entry is a one-line pointer back to Section 3. The Discussion sentence is the one that could go. This is the author's call: it is the paper's main caveat.

### Cohesion (pattern 5)

**13. The Discussion does not return to the introduction's three risks.** The introduction names three things that could keep the council from helping: the seats may not know more than the aggregator; the aggregator may not use them well; the gain may come from sampling. The Discussion's paragraphs answer exactly these, but in another order (answer → aggregator → seats → sampling) and without naming them. *Fix:* order the Discussion as the introduction does (seats, aggregator, sampling), and open with one sentence. One option: "Each of the three risks named in the introduction showed up."

### Number format (pattern 3)

**14. Tables 3 and 4 give accuracies and shares as decimals** (0.512, 0.975). The text and Table 5 give them as percentages (51.2%, 98.0%). *Fix:* convert both tables to percentages. Table 3's caption "guessing gives 0.10" becomes "10%".

**15. The introduction's finding 1 gives differences in percentage points** (−5.4 [−12.5, +1.7]; +0.7 [−5.2, +6.7]). The body, Figure 2 and the rule use decimals (−0.054 [−0.125, +0.017]). *Fix:* use decimals, or keep points on purpose for the introduction. Either way, it should be one choice.

**16. Appendix A puts a percentage with a decimal interval**: "74.5% [0.664, 0.826]", "18.6% [0.087, 0.285]", "63.3% [0.506, 0.758]". *Fix:* one unit per expression, e.g. 74.5% [66.4%, 82.6%].

**17. Section 3 gives "0.977 and 0.983"** for the aggregator alone on the in-house sets. *Fix:* 97.7% and 98.3%.

### Plain, short sentences and jargon (pattern 4)

**18. The introduction's finding 4 is one sentence of about 60 words**, and "below the plain pipeline with role-prompted seats with either kind of seat" reads as a contradiction. *Fix (with item 1):* "With either kind of seat, the harness scored about ten points below the plain pipeline with role-prompted seats. It was not shown to differ from one answer. Asking the aggregator four times, as a vote or as that pipeline, gained about seven points over one answer." Drop "where the larger savings were measured" (finding 3 says it).

**19. Section 4.1 packs the five harness parts into one sentence of about 130 words**, joined by semicolons. *Fix:* one short sentence per part, or a numbered list like the Setup's list of setups.

**20. Section 6.4, "Routing and order"**: the sentence from "The router sends the follow-up..." to "...268 of 404" chains a semicolon and two clauses. *Fix:* split it into three sentences: the rule, how often the tie-break applied, and how often the aggregator named healthcare first.

**21. Research jargon still in the text.**
- "the registered primary" (6.1, twice) and "registered primaries" (Figure 2 caption). Try "the registered comparison".
- "drift" and "the drift check" (Setup, 6.1). Try "to check that gpt-oss:20b had not changed between sessions", which the Setup already half-says.
- "the live-chain figure test" (6.4). This name appears nowhere else. Appendix A.6 calls it "The harness on its own target". Use that.
- "by template", "item-level drop", "parseable" (Appendix A). These are in the appendix and lower priority.

### Overclaiming, smaller items (pattern 6)

**22. Readable letters.** The introduction's finding 3 says the domain seats "gave a readable answer more often", and Table 5's verdict is "better". This held in the harness (98.0% against 94.6%, descriptive, no interval). In the pipeline it was the reverse (97.5% against 98.8%). v0.14.23 already took the readable shares out of the Cost paragraph. *Fix:* drop "and gave a readable answer more often" from finding 3. In Table 5, use the verdict "higher (descriptive)" or leave the verdict empty for this row.

**23. Section 6.4: "32% ... against 50 to 55%".** The records give 31% and 34% for the two harnesses, and 49%, 51% and 56% for one answer, the pipeline and the plain-draft aggregator. The 12-11 audit accepted this as rounding, but "50 to 55" leaves out both ends. *Fix:* "about a third ... against about half."

### Each detail earns its place (patterns 10, 11)

**24. Limitations: "Run records of several early tests named the industry models as seats when gpt-oss:20b answered."** A reader cannot tell which tests these were, or whether any figure in the paper depends on them. *Fix:* either add "the figures here use the corrected labels" (if so), or cut the sentence. This is the author's call.

**25. Section 6.2: "computed from stored texts, with no model called."** This is a process detail; Data and Code already says no analysis script calls a model. Cut "with no model called".

**26. Appendix B, Settings, mixes two sessions under "Industry session".** It gives 543 runs and 62.6 hours (the harness session), then the finance figure for "2 of 408 pipeline runs" (the pipeline session). *Fix:* "Industry harness session: ...; industry pipeline session: ...".

---

## 3. Nits

- "A loss of twelve points" (6.1, Discussion, Limitations, Conclusion, recommendation 4) rounds −12.5 down. "About twelve" or "twelve and a half" is exact.
- Holm-adjusted values are given for two tests (0.36, 0.017) but not for the harness's registered comparison (p = 0.87). One clause, "no verdict changes after adjustment", would cover the rest.
- Table 4's column heads ("role p.", "ind. p.", "role h.", "ind. h.") need the caption to decode them. If Tables 3 and 4 are converted to percentages (item 14), consider spelling the heads out ("Pipeline, role", and so on) with a wider table.

---

## 4. What was checked and holds

| Figure | Paper | Records |
|---|---|---|
| Accuracies (Table 3) | 51.2, 56.6, 46.3, 45.6, 49.6, 56.1, 54.4% | same (scripts 2026-12-07 and 2026-12-11) |
| Registered differences and intervals (Figure 2, 6.1, 6.3) | as printed | same |
| By field (Table 4) and the by-field harness intervals | as printed | same |
| Tokens per run (Table 3) | 6,165; 7,936; 13,817; 23,204 | same |
| Seat output tokens, harness | 2,982 against 7,496 | 2,982; 7,496 |
| Aggregator-step input tokens, harness | 5,266 against 10,033 | 5,266; 10,033 |
| Seat output tokens, pipeline | 3,239 against 4,996 | 3,239; 4,996 (1,757 of the 1,771-token saving) |
| Savings "in about equal parts" | — | 4,514 and 4,767 of 9,387 |
| Median time | 331 vs 455 s (harness); 186 vs 187 s (pipeline) | same |
| Aggregator outside the drafts | 22% (90 of 408) vs 3% (11 of 408); 129 strict | same |
| Agreeing majority followed | 70% (124/177) vs 80% (287/357) | same |
| Routing | 80% (324/407), 64% of law (96/150), 57% (233/408), 96% (386/404) | same |
| Law by route | 44.2% vs 38.9% (role); 46.9% (96) vs 27.8% (54) (industry) | same |
| Seat texts with any own-list term | 146 of 1,221; 192 of 408 | same |
| Accuracy given a letter | 48.2% vs 57.3% | 48.2%; 57.3% |
| Holm per experiment | 0.36; 0.017 | same |
| Follow-up replies checked by the filter | 543 | **501** (item 3) |

---

## 5. Suggested order

1. Items 1 to 5 (claims and the one count) and item 26. These are wording and placement changes, not new results.
2. Items 6 to 13 (structure and repetition). Items 9, 10, 11 and 12 are cuts, so the author decides each one.
3. Items 14 to 25 (format, sentences, jargon).
4. Nits.

Nothing here needs a new run.
