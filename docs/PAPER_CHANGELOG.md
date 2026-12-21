# Paper changelog

History of `docs/paper_combined.tex`. The paper itself keeps the corrections to draft v0.2 (Appendix A) and a short list of changed statements (Appendix B); the full lists are here.

## v1, tagged PDF (21 December 2026)

The same v1 text, rebuilt as a tagged PDF (PDF 2.0, PDF/UA-2) so that screen readers can follow it. No wording or result changed.

- **Engine**: LuaLaTeX (TeX Live 2026) instead of Tectonic, which cannot tag. `docs/checkpdf.sh` now uses LuaLaTeX and fails if the PDF is not tagged.
- **Structure**: headings, lists, tables (with header cells), captions, references and links are tagged; the reading order follows the two columns; language en-US; the title is shown in the reader's window. Math is tagged with MathML (unicode-math, Latin Modern Math).
- **Alt text**: Figures 1 and 2 have text descriptions; Figure 2's lists every row's difference, interval and p-value.
- **Look**: titlesec is replaced by the tagged heading templates, set to the same sizes and spacing. Some lines break differently under the new engine; every figure and table is on the same page, and the paper is still 12 pages.

## v1 (17 December 2026)

First numbered release. The text is draft v0.17.1 with the draft wording removed. No result changed.

- **Title block**: "v1, December 2026" (was "Draft v0.17.1, December 2026. Supersedes v0.17.").
- **Data and Code**: "the history of this paper's drafts" is now "the history of this paper's versions".

## Draft v0.17.1 (15 December 2026)

One sentence corrected before publication, after an audit of the repository. No result changed.

- **Data and Code**: v0.17 said that the registration commit of each experiment is listed in `docs/REGISTRATION_COMMITS.json`. The file lists the experiments run since October 2026 (Cells 62 to 70), which include the paper's comparison. The text now says so.
- **Script added**: `bench/analysis/cell70/drafts_set_aside.py` prints the counts of Section 6.1 (90 of 408 runs; right in 44; a draft right in 21), which no script in the repository printed before. The counts are unchanged.
- **Title block**: "Draft v0.17.1, December 2026. Supersedes v0.17."

## Draft v0.17 (15 December 2026)

At the author's request: Appendix C (Additional Benchmark Results, added in v0.16.22) is removed, and the draft becomes v0.17, closing the v0.16.x round. No result changed. 12 pages (was 13), 0 unresolved references.

- **Moved into Section 6**, because its claims had their only evidence in Appendix C:
  - Figure 2 caption: the two main comparisons against the repeated role-prompted runs, -0.061 [-0.155, +0.032] and +0.066 [-0.019, +0.152], not registered.
  - Table 5 caption: a listed field term appears in 12% of industry texts and 47% of role-prompted ones (harness).
  - Section 6.4: about a third of the harness's wrong answers were the model's usual ones, against about half for one answer and the pipeline; and the evidence that unreadable replies, the token allowance and the follow-up's routing do not appear to explain the loss.
- **No longer in the paper** (still in the stored records and analysis):
  - The result of the registered check that `gpt-oss:20b` had not changed between sessions: 57.4% in the pipeline, +0.007 [-0.075, +0.090], and 39.7% in the harness, -0.059 [-0.142, +0.025]. Section 5 still says the runs were repeated for this check.
  - Med42's medical vocabulary against its own base model (+0.232 [+0.072, +0.412]) and the two other medical adaptations.
  - The harness's intervals by field, how often the aggregator followed a majority of the drafts, and how the router shared out the follow-ups.
- **Title block**: "Draft v0.17, December 2026. Supersedes v0.16.25."

## Draft v0.16.25 (15 December 2026)

At the author's request: duplicated commentary removed from Section 6. No result changed. Section 6's prose goes from about 1,220 to 1,140 words. 13 pages.

- **Corrected, drafts set aside (6.1)**: v0.16.24 said there was "no sign" that the aggregator wasted knowledge the specialists had offered. That was too strong: in 21 of the 90 runs a draft held the right answer and the aggregator passed it over. The text now says so, and that on balance leaving the drafts did not cost the council accuracy (it was right in 44).
- **Not shown to beat one answer**: was said three times. It stays in 6.2 for the pipeline with industry seats; 6.3 says only that the role-prompted pipeline is the one council shown to beat one answer. Figure 2 has the harness's comparisons with one answer.
- **6.1**: dropped the closing sentence on builders, which restated the heading (the Conclusion makes the point). The harness paragraph no longer repeats that the two kinds of seat came out level.
- **6.2, cost**: the two sentences saying that the saving came from smaller output are one.
- **6.3**: the vote's gain is stated once, not twice; the last paragraph no longer ends by restating its heading.
- **6.4**: dropped "Writing a disagreement down did not make the aggregator act on it"; the next two sentences say it.
- **Kept on purpose**: the summary in the section's opening, the "after the results were seen" labels (each marks different figures), and the executive analogy in 6.4.
- **Title block**: "Draft v0.16.25, December 2026. Supersedes v0.16.24."

## Draft v0.16.24 (15 December 2026)

At the author's request: Section 6 was still too verbose; its prose should be analytical and leave the data to the tables and figures. No benchmark result changed; one reading of the results is corrected. Section 6's prose goes from about 1,900 to 1,220 words. 13 pages.

- **Corrected, drafts set aside (6.1)**: v0.16.23 said that by ignoring the domain drafts the aggregator "gave up the gain a council is meant to bring". The stored runs contradict this. In the 90 of 408 runs where its answer was in none of the industry drafts, the aggregator was right in 44, and any of the three drafts was right in only 21. Section 6.1 now says it usually left the drafts when they were wrong. Computed on 15 December 2026 from the stored runs, after the results were seen.
- **Table 4** is now full width and takes in the accuracies by field (the old Table 5), with two new columns: tokens relative to one answer, and the share of runs whose answer was in none of the drafts. The by-field accuracies of the vote (50.0%, 64.7%, 52.8%) and of plain drafts (46.7%, 57.3%, 61.1%) are new to the paper, as is the 3% for plain drafts as a table entry.
- **Table 5** (was Table 6) covers the plain pipeline as well as the harness, and shows where the tokens were saved. The "verdict" column and the readable-letter row (still in Table 4) are gone. New to the paper: the pipeline's characters per draft (1,514 against 1,291) and its field-term rates per seat.
- **Figure 2**: the caption now gives the gap between the harness's two losses (0.061 [-0.019, +0.141]), which was in the text of 6.3.
- **Prose**: one argument per paragraph. The two paragraphs on the harness's loss are merged, and the explanations without support become one sentence.
- **Introduction, finding 2**: removed "This supports our conjecture above that the aggregator may not use what the seats give it", which the corrected reading does not support.
- **Conclusion**: what a council gains depends on the aggregator "as well as" on the seats (was "as much on the aggregator as on the seats"). "Wrote shorter contributions", and "wrote less" in recommendation 5, become "generated fewer tokens": in the pipeline the industry drafts were longer, though they used fewer tokens.
- **Not changed**: Section 5 and Appendix C. Appendix C's token-savings paragraph and pipeline field terms now repeat Table 5.
- **Title block**: "Draft v0.16.24, December 2026. Supersedes v0.16.23."

## Draft v0.16.23 (15 December 2026)

At the author's request: a second pass of Section 6, because the numbers were stated plainly with little analysis ("why does this finding matter and what is the data saying"). No result changed. About 1,900 words (v0.16.22: 1,300; v0.16.21: 2,600), with the same two intervals in the prose. 14 pages.

Each finding now says what the data show and why it matters:
- **Accuracy (6.1)**: the case for an industry council is that specialists know more; in the pipeline the interval leaves room for a gain of under two points, in the harness up to seven.
- **Drafts set aside (6.1)**: ignoring them cost nothing against one answer but gave up the council's gain; a specialist's knowledge counts only if the aggregator takes it up.
- **Seats in the harness (6.1)**: if the steps around the seats set the answer, the case for a domain seat there rests on cost.
- **Cost (6.2)**: the heading adds "but not cheap". With industry seats the pipeline uses about three times the tokens of one answer (6,165 against 1,960) and the harness about seven (13,817), and neither was shown to beat it.
- **Field language (6.2)**: a specialist is seated to raise what the aggregator would not; the link to the drafts being set aside is named as untested.
- **Harness below the pipeline (6.3)**: about three times the pipeline's tokens with role-prompted seats (23,204 against 7,936) and no gain shown over one answer; parts that work on arranged inputs did not make a better whole.
- **The vote (6.3)**: points to repeated asking, more than the roles, as the source of the gain, and sets the bar for any council.
- **Why the harness falls short (6.4)**: if dividing the question is the cause, the loss is a mismatch with the task (untested); the three explanations set aside would have been faults to repair; writing a disagreement down did not make the aggregator act on it, tied to the executive of Section 4.
- The ratios are computed from Table 4; nothing else is new.
- **Title block**: "Draft v0.16.23, December 2026. Supersedes v0.16.22."

## Draft v0.16.22 (15 December 2026)

At the author's request: the five proposed changes to Section 6, which was too dense and verbose. No result changed. Section 6's prose goes from about 2,600 to 1,300 words, from 204 to 44 numbers and from 23 to 2 intervals; a new Appendix C of about 700 words holds the supporting checks. 13 pages.

- **1. Statistics out of the sentences**: Figure 2 is redrawn across both columns with twelve comparisons (was seven), each with its difference, interval and p-value; filled marks are registered predictions, open marks descriptive. p-values not printed before come from the stored results (0.12, 0.15 for the role-prompted harness against one answer, 0.27, 0.49, 0.61, 0.94, and 0.0004 for the vote, shown as < 0.001). Holm-adjusted values stay in the caption.
- **2. One account of accuracy in 6.1**: the plain pipeline and the harness are reported together; the repeat runs move to Appendix C.
- **3. Section 6.4** leads with the task (dividing the question leaves no majority to follow); unreadable replies, the token allowance and routing become one paragraph, with the figures in Appendix C. The heading says "may be": the cause was not identified.
- **4. Section 6.2**: the vocabulary check is one paragraph. Table 6 loses its accuracy row, which repeated Table 4.
- **5. Run-in headings state the finding**; the label "What this means" (nine uses) is gone.
- **Appendix C, Additional Benchmark Results**: repeat runs; the harness by field; how the drafts were read and used; where the tokens were saved; field vocabulary and Med42 against its base; unreadable and cut-short replies; usual wrong answers; routing and order.
- **Dropped from the paper**: the earliest advisory runs' carriage of field terms (53% from industry seats, 49% from role-prompted ones; few scenarios, other prompts, no interval), and the remark that the pipeline's five-point estimate complicates the reading that the seats matter little in the harness.
- **Title block**: "Draft v0.16.22, December 2026. Supersedes v0.16.21."

## Draft v0.16.21 (15 December 2026)

At the author's request (add an introductory paragraph to Section 6). No result changed.

- **Section 6, opening**: a new paragraph gives the question (whether the domain models earn their seats, the phrase Section 9 returns to), the short answer (not shown to make the council more accurate, but cheaper) and what each of the four subsections covers. It carries no figures.
- **Title block**: "Draft v0.16.21, December 2026. Supersedes v0.16.20."

## Draft v0.16.20 (15 December 2026)

At the author's request (keep only the important points of the Runs paragraph). No result changed.

- **Section 5, Runs**: about half the length. Kept: three runs per question; the industry setups ran in later sessions with the same prompts and settings; the role-prompted setup was repeated in those sessions to check for a change in `gpt-oss:20b` (Section 6.1 reports the repeat runs); the smaller token allowance in the harness (Section 6.4 tests it).
- Dropped, with where it still stands: that a step at its allowance passes on text cut short (Section 6.4, Appendix B); that the industry models were screened again before each session (Section 4.1 says the screen is repeated before each use). No longer stated: the order of the two industry sessions, and that the repeat was run question by question alongside the industry runs.
- **Title block**: "Draft v0.16.20, December 2026. Supersedes v0.16.19."

## Draft v0.16.19 (15 December 2026)

At the author's request (Figure 1 took up too much of the page). No result changed.

- **Figure 1**: redrawn about 40% shorter. Boxes have less padding, the rows are closer, the finance seat's name is on one line, the reply filter's two lines become one, and the final document sits beside the assembly step instead of below it. The text size, the boxes, the arrows and the caption are the same.
- The paper is 13 pages again (was 14).
- **Title block**: "Draft v0.16.19, December 2026. Supersedes v0.16.18."

## Draft v0.16.18 (15 December 2026)

At the author's request (the screening counts could be a table). No result changed.

- **Section 5, Questions**: the candidates and kept questions per section move to a new Table 3, with the share kept (25.9% law, 13.1% health, 9.0% business, 14.0% overall; computed from the same counts). The stopping rule and the note that each question belongs to one field move to its caption. The text keeps the total and the two sentences on how the screen was used.
- Later tables move up by one: accuracy is Table 4, accuracy by field Table 5, the seat comparison Table 6.
- **Title block**: "Draft v0.16.18, December 2026. Supersedes v0.16.17."

## Draft v0.16.17 (15 December 2026)

At the author's request (state generally that parts of the harness were activated as needed and not all were used in every run). No result changed.

- **Section 4.1, "What the industry models replace"**: the last three sentences (which parts acted on the benchmark, and the fixed seat order) become "The harness's parts are activated as needed, so not every part was used in every run (Figure 1 and Appendix A.6)."
- Where the details still stand: the caveat list was not built on the benchmark because it cannot change the letter (Figure 1 caption); the reply filter matched none of 501 replies (Appendix A.6); the screen ran before each session (Section 5); the fixed seat order and its effect (Figure 1 caption, Section 6.4).
- **Title block**: "Draft v0.16.17, December 2026. Supersedes v0.16.16."

## Draft v0.16.16 (15 December 2026)

At the author's request. No result changed.

- **Section 4, how the tests were run**: removed "The rewording was measured on the benchmark runs. The tests of conflicting and misquoted figures reported here were run after the harness was first assembled; an earlier, smaller test of conflicting seats led to its design."
- "Four of these five behaviors come from controlled tests" becomes "Most of these behaviors ...", since the exception is no longer named here. Appendix A.4 still says the rewording was measured on the benchmark.
- No longer stated in the paper: that the conflict and misquote tests of Table 2 came after the harness was first assembled. The paper does not say they came before it either (the claim corrected in v0.16.14).
- **Title block**: "Draft v0.16.16, December 2026. Supersedes v0.16.15."

## Draft v0.16.15 (15 December 2026)

At the author's request (the opening of Section 4 should refer to the architecture and to the behavior of a chief executive or president, and say that the first objective was to measure whether the architecture mimics the real world). No result changed.

- **Section 4, opening**: a new first paragraph recalls the analogy of Section 1 and states the objective: whether the aggregator, in the executive's place, weighs what its seats say, settles their disagreements openly and passes on their warnings. The summary of the five behaviors follows as the answer ("Often it did not"), with the analogy used for the conflicting figures (an executive who sides with the first adviser to speak) and the follow-up (an adviser called back into the room).
- The standard is the analogy's good executive, "as a good executive would"; the paper has no data on how real executives behave and does not claim any.
- **Title block**: "Draft v0.16.15, December 2026. Supersedes v0.16.14."

## Draft v0.16.14 (15 December 2026)

At the author's request (the opening of Section 4 should summarize the findings about the aggregator). No result changed.

- **Section 4, opening**: was mostly how the tests were run, with one of the five behaviors described. Now the first paragraph summarizes all five, led by the one that matters most for a council (the aggregator settles its seats' disagreements without saying so), and a short second paragraph says how they were tested and points to Table 2 and Appendix A.
- **Corrected, order of the tests and the harness**: earlier drafts said the aggregator was tested "before building" the harness. The harness was first assembled by 1 September 2026 (Cell 61). The tests of conflicting and misquoted figures that Table 2 reports (Cell 63) were registered on 1 October and finished on 5 October. The smaller conflict test of August (Cell 47), the phrase test (Cell 41) and the follow-up tests (Cells 54 and 56) came before it. The rewording figure (44% to 59%) was measured on the benchmark runs, not in a controlled test. Section 4 now says so, and the introduction's paragraph (v0.16.8) drops "first" and "then".
- "The part of the harness built for each" becomes "the harness's response to it": Table 2 gives no harness part for the misquoted figure ("none needed").
- The two limits Appendix A puts on the tests stay attached where they change the reading: adding the phrase shows compliance, not caution; the misquote is not followed, but it is not reported either.
- **Title block**: "Draft v0.16.14, December 2026. Supersedes v0.16.13."

## Draft v0.16.13 (15 December 2026)

At the author's request (Section 3's "Before the benchmark" paragraph is results and should appear in Section 6). No result changed; every figure in the paragraph is kept.

- **Section 3**: the paragraph is removed. The section now holds only the council and its control.
- **Section 6.3**, new closing paragraph "An earlier test with no room to gain": the council's 56 of 60 against 57 of 59 for the aggregator alone, the two harder in-house sets (97.7% and 98.3%), and what they mean.
- **Section 6.2**, new short paragraph before "What this means": Med42's medical vocabulary against its own base model (+0.232 [+0.072, +0.412]), the two other medical adaptations, and that Saul and the finance model were not compared with their bases. The next paragraph no longer repeats the Med42 result or points to Section 3.
- **Section 5, Questions**: one sentence now gives the reason for screening the questions: on the project's own earlier questions the aggregator alone was right nearly every time, so a council had no room to help (pointing to Section 6.3).
- **Title block**: "Draft v0.16.13, December 2026. Supersedes v0.16.12."

## Draft v0.16.12 (15 December 2026)

At the author's request. No result changed.

- **Section 3, "The control"**: removed its third paragraph, on which tests use which seats. Section 4, the Table 2 caption and Appendix A say the aggregator tests used role-prompted or scripted seats; Section 5 lists both kinds of seat for the benchmark. No longer stated: that those seats were used because their inputs and outputs are easier to control.
- **Title block**: "Draft v0.16.12, December 2026. Supersedes v0.16.11."

## Draft v0.16.11 (15 December 2026)

At the author's request (the paragraph on the control can be more verbose). No result changed.

- **Section 3, "The control"** becomes three short paragraphs. The first says what the control is for: it keeps the council's form and changes only the models, so a difference points to the models in the seats. The second takes the three ways the seats differ one sentence at a time (size and type, where the role prompt goes, what the aggregator can read) and says why they matter: the comparison does not test what fine-tuning adds, which would take each model's own base. The third says which tests use which seats.
- **Corrected**: the aggregator tests used "role-prompted or scripted seats", as Section 4, Table 2 and Appendix A say; this paragraph said only "role-prompted".
- **Title block**: "Draft v0.16.11, December 2026. Supersedes v0.16.10."

## Draft v0.16.10 (15 December 2026)

At the author's request. No result changed.

- **Section 3**: removed "(In the earlier advisory tests the aggregator was told instead to 'Write the final answer to the decision-maker's question.')". Appendix B still says the prompts of the earlier advisory tests are in the project's repository.
- **Title block**: "Draft v0.16.10, December 2026. Supersedes v0.16.9."

## Draft v0.16.9 (15 December 2026)

At the author's request (the Contributions paragraph was a run-on). No result changed.

- **Introduction, Contributions**: one sentence joined by semicolons becomes five, one idea each.
- "A harness whose parts each answer a measured behavior" becomes "a harness built in response to measured behaviors": the screen does not answer any behavior in Table 2.
- The harness result is shortened to "did not help on this benchmark", since finding 4, just above, gives the comparison.
- **Title block**: "Draft v0.16.9, December 2026. Supersedes v0.16.8."

## Draft v0.16.8 (15 December 2026)

At the author's request (the paragraph on the aggregator's behaviors should introduce the study of the aggregator and the harness built from it, and come before "We seated..."). No result changed.

- **Introduction**: the paragraph that followed the findings ("The aggregator's behaviors that shaped the harness hold under controlled tests ...") is rewritten and moved up, between "Two things could keep the council from helping" and "We seated Med42, Saul and Qwen-Open-Finance-R". It now says why the aggregator was studied (the second of the two things depends on it), how, two examples of what was found, and that the harness was built to correct these behaviors.
- **"We seated" paragraph**: the definition of the harness moves to the new paragraph, so this one now says only "inside the harness".
- No longer in the introduction: both figures shown in about one in six replies; invented authority in 10 to 15% of replies, every case on one legal item. Both stay in Table 2 and Appendix A.
- **Title block**: "Draft v0.16.8, December 2026. Supersedes v0.16.7."

## Draft v0.16.7 (15 December 2026)

At the author's request (finding 4's lead sentence and first sentence said the same thing, and the wording did not hold together). No result changed.

- **Introduction, finding 4**: the lead sentence was "With either kind of seat, the harness scored below the role-prompted pipeline"; now "The harness hurt accuracy instead of helping", in line with the abstract. The comparison that supports it follows once: about ten points below the plain pipeline with role-prompted seats, with either kind of seat.
- "Not shown to differ from one answer" becomes "not shown to do better or worse than a single answer from the aggregator".
- "Asking the aggregator four times, as a vote or as that pipeline, gained about seven points" becomes "Two simpler setups did gain: that pipeline and a vote of four answers from the aggregator each scored about seven points above a single answer."
- **Title block**: "Draft v0.16.7, December 2026. Supersedes v0.16.6."

## Draft v0.16.6 (15 December 2026)

At the author's request (finding 1's lead sentence did not match the simplicity of the other findings). No result changed.

- **Introduction, finding 1**: the lead sentence was "Domain seats were not shown to differ from the aggregator playing each field, with or without the harness"; now "The domain seats were not shown to improve accuracy." The comparison and the two forms of the council are in the sentences that follow, with the same figures.
- The closing sentence now carries the "not shown to differ" claim the lead sentence held: "The test showed neither a difference nor equivalence in either form, and no field showed an advantage for the domain seats."
- **Title block**: "Draft v0.16.6, December 2026. Supersedes v0.16.5."

## Draft v0.16.5 (15 December 2026)

At the author's request (finding 2 should say it confirms the conjecture about the aggregator). No result changed.

- **Introduction, finding 2** now ends: "This supports our conjecture above that the aggregator may not use what the seats give it." It points back to the second of the "two things" that could keep the council from helping.
- "Supports", not "confirms": the 22% and 3% were computed after the results were seen, and why the aggregator set the drafts aside was not tested (Section 6.1). The sentence leaves out the conjecture's other half, that the aggregator may prefer one seat's opinion, because this finding does not measure it; the conflict tests of Section 4 do.
- **Title block**: "Draft v0.16.5, December 2026. Supersedes v0.16.4."

## Draft v0.16.4 (15 December 2026)

At the author's request. No result changed.

- **Introduction**: "Three things could keep the council from helping" becomes "Two things". The third, that the gain of several calls may come from sampling several times and not from the specialists, moves out.
- **Section 5, reference points**: the moved sentence now says why the vote and the plain drafts are included ("They are included because the gain of several calls may come from sampling several times, not from the specialists: ..."). The section did not give a reason before. Wording and citations are otherwise unchanged.
- **Title block**: "Draft v0.16.4, December 2026. Supersedes v0.16.3."

## Draft v0.16.3 (15 December 2026)

At the author's request. No result changed.

- **The executive analogy moves from the opening of Section 3 to the introduction**, as its third paragraph, after the paragraph that defines the seat, the lead aggregator and the industry council. The wording is unchanged. Section 3 now opens on the council itself ("The council has three seats, one per field, and a lead aggregator").
- **Section 9**: the pointer back to the analogy now names Section 1 instead of Section 3.
- **Title block**: "Draft v0.16.3, December 2026. Supersedes v0.16.2."

## Draft v0.16.2 (15 December 2026)

At the author's request. No result changed.

- **Introduction, third paragraph**: removed "If the control does as well, the fine-tuned models add components to run and maintain, and nothing to the answer." The paragraph now ends on what the control is. Section 9 still says a domain model has to earn its seat against the model it would replace.
- **Title block**: "Draft v0.16.2, December 2026. Supersedes v0.16.1."

## Draft v0.16.1 (15 December 2026)

At the author's request (the abstract's fourth finding should say, more generally, that the harness meant to fix the aggregator's problems hurt the council). No result changed.

- **Abstract, fourth finding**: was "with either kind of seat the harness scored about ten points below role-prompted seats without it, and a vote of four answers gained about as much over one answer as those seats did"; now "the harness, built to fix the aggregator's behaviors, hurt the council's accuracy instead: with either kind of seat, it scored below role-prompted seats without it."
- The comparison stays in the sentence because it is the one that was shown. For industry seats against their own pipeline the loss was not shown (-0.049 [-0.107, +0.009], Section 6.3).
- Dropped from the abstract: the ten-point figure and the vote of four answers. Both stay in the introduction's fourth finding and Section 6.3; the vote is also in the recommendations.
- **Title block**: "Draft v0.16.1, December 2026. Supersedes v0.16."

## Draft v0.16 (15 December 2026)

At the author's request: v0.15.11 becomes v0.16, closing the v0.15.x round (the 14 December audit's 26 items, then the author's revisions of the Limitations, Discussion, Conclusion and Appendix A). The text is unchanged from v0.15.11; only the title block changes. 13 pages, 0 LaTeX errors, 0 unresolved references.

- **Title block**: "Draft v0.16, December 2026. Supersedes v0.15.11."

## Draft v0.15.11 (15 December 2026)

At the author's request (Appendix A "should not take 2 pages ... simplify the appendix information to only what is critical for the reader to reference for additional context to the arguments made in the main paper"). Appendix A is cut to what the main text cites: the figures behind each row of Table 2, the harness parts that Section 4.1 says work on arranged inputs, the listing-order result Section 6.4 uses, and the harness-on-its-own-target test Section 6.4 summarizes. No result changed. About 940 words (was about 2,000 of prose plus Table 6); the paper is 13 pages (was 15), 0 LaTeX errors, 0 unresolved references. All six subsections and their labels are kept, so every cross-reference still resolves.

- **Opening**: what the tests stand behind; inputs written for the test, role-prompted or scripted seats, exact-match scoring; run-level counts in the repository.
- **A.1** keeps the checkable-figure test: design in two sentences; 52 right and 62 wrong with one right and one wrong seat; 42 of 61 against 10 of 61 by listing position; 170 of the 226 runs that followed either seat (74.5% [66.4%, 82.6%]); both figures in 41 of 244; "Analyst A" confound; phi4 and qwen3-vl. **Removed**: Table 6 (counts for all five layouts and three aggregators); the first, advisory-scenario conflict test (36 of 40; 18 and 20 of 40; 5 of 40 mentioned both); temperature, allowance and retry details; the reasons given when a conflict was acknowledged; the 18.6% interval.
- **A.2** two sentences: 0 of 122 against 112 of 122, registered, p = 0.0001; follows the question's figure, not error-catching. Removed: the template-averaged difference and the note that the layout made 112 of 122 close to guaranteed.
- **A.3** two sentences: about two thirds, never the other phrase, same length; measures compliance, not caution. Removed: the prompt wording, intervals, run counts and lengths.
- **A.4** three sentences: why no survival figure (κ 0.19 to 0.41); 44 to 59% of content words from the seats. Removed: the description of advisory caveats and the closing design advice.
- **A.5** fact in all 21 replies, 4 with invented authority; 10% and 15% in a second experiment, every case on one legal item (15 of 20); the same two invented decisions recurred. Removed: the 36 runs and 21 named disagreements; the closing sentence.
- **A.6** one short paragraph per part. Screen: the two failing models had the most short contributions; a model that passed failed later; the industry models passed before the benchmark (removed: two prompts and six answers, p = 1/45, shortest answers). Two seats per quantity: 40 of 40; 63% of 42 (removed: 85 to 95% of private values passed on; missing against stated). List: 391 of 396 (removed: 46 of 54 follow-ups on advisory runs). Filter: 141 stored replies; none of 501 on the benchmark (the advisory flag stays in Section 4.1). Caveat list: 72.7% against 3.6%, 81.8% in prose, four other readers +0.515, nine caveats −0.118 (removed: design counts, temperature, p-values, how the loss split across readers, and the note that the planted sentence was a decisive fact while the harness's own lists hold hedges). Harness on its own target: 2 to 19 of 61; 31 to 24 (p = 0.055, failed the registered rule); list both 31, answer both 2; first-listed 35 of 43 (removed: 710 calls, shuffled roles, the +0.290 interval, where the follow-up went).
- **Title block**: "Draft v0.15.11, December 2026. Supersedes v0.15.10."

## Draft v0.15.10 (15 December 2026)

At the author's request ("I personally like A and B. Rewrite the section 9 with those. For C, do not delve into specifics but allude back to the analogy of the CEO or president"). Section 9 is rewritten from options A ("The specialist has to earn its seat") and B ("Domain models are a cost decision") of the five offered, with C ("The aggregator decides") as a paragraph that returns to Section 3's executive analogy without the specific mechanisms. No result changed. 15 pages, 0 LaTeX errors, 0 unresolved references. About 500 words (v0.14.28: about 770).

- **Opening** (A): a domain model is seated on the assumption that it knows its field better; here the three were not shown to do better than the aggregator told to play each field, in either form; a domain model has to earn its seat against the model it would replace, under the same prompts, on the council's questions.
- **Cost** (B): what they offered was a cheaper council (shorter contributions, fewer tokens, less time in the harness); a small loss of accuracy is not ruled out; the choice of seat becomes a question of budget, with accuracy as the condition.
- **The executive** (C): the aggregator often behaved like the executive Section 3's analogy warns against, one who settles the advisers' disagreements without hearing them out, or without saying so; what a council gains from its seats depends as much on the aggregator as on the seats.
- **Recommendations**, six (were nine): compare every domain seat with the aggregator playing its field; compare the council with a vote of the same cost; treat a small domain model as a way to cut cost, keep it for what it measurably gives, accept it only if accuracy holds, check again on each swap; count tokens where they are spent; do not expect a small seat to bring its field's vocabulary; screen each model before each use.
- **Open questions** paragraph unchanged.
- Dropped recommendations and where their content still stands: keep conflicts visible and decide them outside the aggregator, vary seat order, do not route the follow-up by field (no longer stated; routing figures remain in Section 6.4); caveats as a short list, no caution instruction (Appendix A.6, Table 2); filter a re-asked seat's replies (Appendix A.6, Table 2); use the plain pipeline or a vote for multiple-choice recall (Section 6.3's results); store every intermediate text including the aggregator's reasoning (no longer stated; the paper no longer says the aggregator's reasoning was not stored).
- **Title block**: "Draft v0.15.10, December 2026. Supersedes v0.15.9."

## Draft v0.15.9 (15 December 2026)

At the author's request: Section 8 (Limitations) drops five paragraphs: "A fixed seat order in the harness", "The swap changes more than fine-tuning", "Arranged inputs", "Vocabulary measure" and "Registration and the record". It keeps "A small test on single-field questions", "One benchmark", "The local files were not checked against published scores" and "No people, and no judges". Section 6.4's pointer to the removed seat-order paragraph ("The fixed order also limits the comparison of seats (Section 8).") is removed. No result changed.

Where the removed points still stand:
- Whole-model swap: Section 3 ("So the comparison tests these domain models against the aggregator model, not their fine-tuning").
- Fixed seat order: Section 6.4 and the Figure 1 caption state the order.
- Aggregator tests used role-prompted or scripted seats: Sections 3 and 4, Table 2 caption, Appendix A.
- Aggregator's reasoning not stored: recommendation 9.
- Registration history (July 2026; run records carry their registration commit since October 2026): Data and Code.

No longer stated anywhere in the paper:
- In the harness the legal and finance seats were never listed first, even on their own fields' questions; the pipeline shuffled the order.
- The aggregator tests' items were written with a language model, and several outcomes were close to guaranteed by the design.
- The benchmark's visible answer is a line and a letter, so whether field terms reached the answer cannot be measured.
- The pipeline test was registered after the harness results were known.
- Records before October 2026 cannot show the order of registration and data collection; early run records mislabelled the seats; the registrations are the author's own; no one outside the project has rerun the analysis.

- **Title block**: "Draft v0.15.9, December 2026. Supersedes v0.15.8."

## Draft v0.15.8 (15 December 2026)

At the author's request ("Check the limitations section for redundancy", then "Yes, apply all"). No result changed. 15 pages, 0 LaTeX errors, 0 unresolved references.

- **Vocabulary measure** becomes one sentence: "The benchmark's visible answer is a line and a letter, and the aggregator's reasoning output was not stored, so whether the seats' field terms reached the answer cannot be measured." Dropped as repeats: defined after the results (Section 6.2), lists written for advisory scenarios and the one stored role-prompted run per question (Table 5 caption), counts terms not knowledge (6.2). The one-line-answer point is restored: v0.14.25 cut it from 6.2 as "said elsewhere" and v0.14.26 said it stayed in this paragraph, but no version since v0.14 had it here.
- **No people, and no judges** becomes two sentences: every reader is a model, no decision, label or preference from a person, caveat list's help to a person not measured; no figure uses labels or judgments from language models, and every result is scored against a public key, a computed answer, a planted value, a count, or a reader model's one-word decision. "Labels from language models ... enter no figure here" and "Evaluation of answers by LLM judges is outside the scope" were the same point.
- **A small test on single-field questions**: the power sentence points to Section 5; "in the pipeline the interval leaves room for a loss of twelve" dropped (Section 6.1, recommendation 3).
- **One aggregator, one benchmark** becomes **One benchmark**: "gpt-oss:20b plays the aggregator, the planning step and the list of disagreements throughout" dropped (Section 4.1); the one-aggregator scope moves to Section 7's "One council configuration", which now reads "... each held by one domain model (Med42, Saul and Qwen-Open-Finance-R), under one aggregator, gpt-oss:20b, in two forms ...".
- **Arranged inputs**: "They used role-prompted or scripted seats" dropped (Sections 3 and 4, Table 2 caption, Appendix A); "None was repeated with the industry models." kept.
- **Title block**: "Draft v0.15.8, December 2026. Supersedes v0.15.7."

## Draft v0.15.7 (15 December 2026)

At the author's request (the point "has been stated ad nauseam"): Section 7, "One machine, local open-weight models", drops "and the aggregator often set their drafts aside". The sentence is split: "The industry seats here were smaller than the aggregator they were compared with. Domain models as large as the aggregator or larger, or closed models offered through a paid service, might write drafts it weighs more, and would not need the 4-bit conversions used here." No result changed.

- **Title block**: "Draft v0.15.7, December 2026. Supersedes v0.15.6."

## Draft v0.15.6 (15 December 2026)

At the author's request ("Remove the contents of section 7. Move the 'one council configuration' from the limitations into section 7. Add another paragraph that discusses the hardware configuration ... and how moving to close source models or higher parameter models could bolster the findings in the council's favor"). No result changed. 15 pages (was 16), 0 LaTeX errors, 0 unresolved references.

- **Section 7 (Discussion)**: its four paragraphs are removed ("The answer to the paper's question", "What industry seats might still add", "The aggregator decides, at least inside the harness", "Sampling gives about the same gain as the council"). Most of their content is stated elsewhere. Points that were only there and are now gone: the pipeline, where the drafts have the most say, had the lowest estimate; two unmeasured benefits (a better-written report, fewer errors of fact within a field); across the aggregator tests, the aggregator rather than the seats settled what reached the answer; how much the seats matter depends on the council's form; the sampling result matches Self-MoA.
- **Section 7** now holds **One council configuration** (moved unchanged from the Limitations) and a new paragraph, **One machine, local open-weight models**: every model ran on one MacBook Air (Apple M5, 32 GB) through Ollama, with 4-bit weights and no paid service; that limit chose 7 to 8B seats and a 20B aggregator (about 3.6B active) and set the pace (62.6 hours for the industry harness session); larger domain models or closed models through a paid service might write drafts the aggregator weighs more and would not need 4-bit conversions; none of this was tested, and it may not favour the council, because a larger aggregator would also play every seat in the control and aggregating samples of one strong model is a hard baseline (Self-MoA). The machine is given as the M5 the project records and the system report name; the request said "M7".
- **Section 8 (Limitations)** now opens with "A small test on single-field questions".
- **Title block**: "Draft v0.15.6, December 2026. Supersedes v0.15.5."

## Draft v0.15.5 (15 December 2026)

At the author's request ("Yes, add it"): the Conclusion's list of open questions adds the limit stated in the Limitations' "One council configuration": "other models in the same fields, other mixes of fields and councils of more than three seats", placed before "another aggregator". No result changed.

- **Title block**: "Draft v0.15.5, December 2026. Supersedes v0.15.4."

## Draft v0.15.4 (15 December 2026)

At the author's request (the first Limitations paragraph "should focus on the fact that only one industry configuration was selected with one model for each, it was never expanded to other compositions of industries, under n number of seats on the council higher than 3, or even other models within those industries"). No result changed. 16 pages, 0 LaTeX errors, 0 unresolved references.

- **Section 8, first paragraph**, now **One council configuration**: one council of three seats (healthcare, law, finance), each held by one domain model, in two forms; not repeated with other models in those fields, with seats for other fields, or with more than three seats; another model, mix of fields or a larger council could give a different result, so the findings are for these three models in these three seats, not for industry councils in general.
- The old paragraph's other disclosures are kept, each in its own place in the Limitations:
  - detectable differences (about ten points in the pipeline, eight in the harness; room for a loss of twelve) and single-field questions: new paragraph **A small test on single-field questions**;
  - the harness's fixed seat order: new paragraph **A fixed seat order in the harness** (Section 6.4's pointer to the Limitations still holds);
  - the pipeline test registered after the harness results: moved to **Registration and the record**.
- **Title block**: "Draft v0.15.4, December 2026. Supersedes v0.15.3."

## Draft v0.15.3 (14 December 2026)

At the author's request ("Go through 14–26"): the remaining items of `docs/reviews/PAPER_AUDIT_2026-12-14.md`. No result changed. 16 pages, 0 LaTeX errors, 0 unresolved references.

- **Item 14, Tables 3 and 4** give accuracies and readable-letter shares as percentages (51.2%, 97.5%, ...), as the text and Table 5 do; Table 3's caption says "guessing gives 10%".
- **Item 15, finding 1** gives its differences in decimals, as the body and Figure 2 do: −0.054 [−0.125, +0.017] and +0.007 [−0.052, +0.067] (were −5.4 percentage points [−12.5, +1.7] and +0.7 [−5.2, +6.7]).
- **Item 16, Appendix A** gives each share and its interval in one unit: 74.5% [66.4%, 82.6%], 18.6% [8.7%, 28.5%], 63.3% [50.6%, 75.8%].
- **Item 17, Section 3**: the aggregator alone on the in-house sets, 97.7% and 98.3% (was 0.977 and 0.983).
- **Item 18, finding 4** in three sentences: "With either kind of seat, the harness scored about ten points below the plain pipeline with role-prompted seats. It was not shown to differ from one answer. Asking the aggregator four times, as a vote or as that pipeline, gained about seven points over one answer." "where the larger savings were measured" dropped.
- **Item 19, Section 4.1**: the five harness parts are a numbered list (screen, planning step, list of disagreements, reply filter, caveat list), one or two short sentences each, instead of one sentence.
- **Item 20, Section 6.4 "Routing and order"**: the router sentence is split: the rule (healthcare first when the line names several); how often the line named several (96%, 386 of 404); how often the aggregator named healthcare first (66%, 268 of 404).
- **Item 21, jargon**: "the registered primary" becomes "the main registered comparison" (6.1, twice; Figure 2 caption "main registered comparisons"; "the main comparison uses the earlier runs"; Registration "its main comparison"); "drifted" becomes "changed between sessions" and "The drift check does not change this" becomes "The repeat run does not change this" (twice); "answer reader" becomes "reading of replies"; "the live-chain figure test" becomes "the test of the harness on its own target" (its Appendix A.6 title); "parseable" becomes "readable"; "item-level drop" becomes "difference averaged over items"; "by template" becomes "averaged over templates" (three places).
- **Item 22, readable letters**: "and gave a readable answer more often" dropped from finding 3 (true in the harness, reversed in the pipeline: 97.5% against 98.8%). Table 5's verdict for the row is "higher" (was "better"); the caption already calls the cost rows descriptive.
- **Item 23, Section 6.4 errors**: "32% ... against 50 to 55%" becomes "About a third of its wrong letters (31% and 34% for the two harnesses) ... against about half (49 to 56%)".
- **Item 24, Limitations**: the run-record note now says what it means for the paper: "Run records of several early tests named the industry models as seats that gpt-oss:20b in fact played; the figures here read the model from each reply, not from the label." (`RUNBOOK_PAPER_HARDENING.md`, seat label correction of 2026-12-02; `bench/analysis/open_vocabulary/measure.py` reads `raw_response.model`.)
- **Item 25, Section 6.2**: "with no model called" dropped (Data and Code says no analysis script calls a model).
- **Item 26, Appendix B Settings**: the industry seats are named once; then "Industry harness session: 543 runs in 62.6 hours; ... 59 of 407 industry runs (57 at the allowance)" and "Industry pipeline session: ... 2 of 408 runs".
- **Title block**: "Draft v0.15.3, December 2026. Supersedes v0.15.2."

## Draft v0.15.2 (14 December 2026)

At the author's request ("Yes, go through 6–13"): the structure items of `docs/reviews/PAPER_AUDIT_2026-12-14.md`. No result changed; no figure added.

- **Item 6, Section 6.1 pipeline.** One paragraph becomes three, as in the harness half: the registered comparison and the by-field note; "The drift check does not change this." with the fresh run (57.4%, +0.007) and the unregistered −0.061; and a new "What this means": with gpt-oss:20b in every seat the pipeline gained over one answer (Section 6.3), but with the domain models it was not shown to gain at all (+0.017 [−0.044, +0.078] against one answer), and the next paragraphs show one reason. The industry pipeline against the industry harness (+0.049) is removed from 6.1; it stays in 6.3 as the harness's cost for industry seats (−0.049). The +0.017 stays in 6.1, where it now carries the meaning, rather than moving to 6.3 as the audit suggested. Section 6.3 gets a label (`sec:simpler`) for the cross-reference.
- **Item 7, Section 6.4 opening.** Split under two run-in headings: **Two explanations set aside** (unreadable replies; the token allowance) and **A different kind of error** (opens with the finding, then the 32% against 50 to 55%, then "This suggests that the harness changes the problem the aggregator answers"). The point is now made once.
- **Item 8, "The task".** Ends with "What this means: given whole answers, the aggregator mostly follows their majority; the harness, by dividing the question, leaves it no majority to follow, which may be part of what it loses."
- **Item 9, Conclusion.** The opening paragraph, which repeated the Discussion's intervals, vocabulary and "a fifth of runs", becomes: the question; "they did no detectably better, in a plain pipeline or inside a harness, but they cost fewer tokens"; and the lead-in to the recommendations.
- **Item 10, Recommendations 3 and 4** merged: "Choose industry seats for cost, not accuracy, and check accuracy first." (60% of the tokens and 73% of the time in the harness, 78% and the same time in the pipeline; a loss of up to twelve not ruled out, so validate on the target questions first). "Set the industry drafts aside in about a fifth of runs" dropped from it. Nine recommendations (was ten).
- **Item 11, "a word count made after the results".** Dropped from the Discussion's first paragraph ("They cost fewer tokens and brought less field vocabulary.") and from the Conclusion (with item 9). Section 6.2's "What this means" ends "The measure supports the accuracy result rather than standing as a finding of its own." It stays in 6.2 ("The check was defined after the results were known"), Discussion paragraph "What industry seats might still add", and the Limitations.
- **Item 12, Holm.** "after Holm adjustment across that experiment's three predictions" becomes "after Holm adjustment" in 6.1 and 6.3; the Statistics paragraph says which family. The second part of item 12 (the whole-model caveat in the Discussion) is left for the author.
- **Item 13, Discussion order.** The paragraphs now follow the introduction's three risks: "What industry seats might still add" (opens "The introduction named three things that could keep the council from helping. The first was that the seats would not know more than the aggregator. On these measures they did not"), "The aggregator decides, at least inside the harness" ("The second risk was that the aggregator would not use what the seats gave it."), and "Sampling gives about the same gain as the council" ("The third risk was that the gain of several calls would come from sampling, not from the specialists.").
- **Title block**: "Draft v0.15.2, December 2026. Supersedes v0.15.1."

## Draft v0.15.1 (14 December 2026)

At the author's request ("Yes, apply 1–5"): the five fix-first items of `docs/reviews/PAPER_AUDIT_2026-12-14.md`. No result changed.

- **Item 1, the harness's cost.** "The harness cost accuracy with either kind of seat" was shown only for role-prompted seats; against its own pipeline the industry harness was −0.049 [−0.107, +0.009], not shown. Finding 4's heading becomes "With either kind of seat, the harness scored below the role-prompted pipeline."; Contributions say "with either kind of seat, it scored below the plain pipeline with role-prompted seats"; Section 6.3 opens "With either kind of seat, the harness scored below the plain pipeline with role-prompted seats." and its "What this means" says "does worse than the plain pipeline with role-prompted seats". Recommendation 9 is unchanged (same-seat comparison, −0.110).
- **Item 2, untested cause.** Discussion, "The aggregator decides": "it fails at the last step ... because that step hands the result back to the same aggregator. A design ... should therefore decide it outside the aggregator." becomes "a conflict is lost at the last step, where the same aggregator turns its list of disagreements into the answer. A design that needs a conflict resolved could decide it outside the aggregator; that was not tested here." Recommendation 6 ends "show the list to the reader, or decide the conflict outside the aggregator (neither was tested here)."
- **Item 3, count.** Appendix A.6, part 4: "none of its 543 stored replies matched" becomes "none of its 501 follow-up replies matched" (543 was the number of runs; 42 runs sent no follow-up; 404 industry and 97 role-prompted replies).
- **Item 4, sampling.** Section 6.3: "the gain comes mostly from asking the model several times, not from the council's form" becomes "asking the model several times gains about as much". Discussion heading "Sampling gives most of the gain" becomes "Sampling gives about the same gain as the council".
- **Item 5, fixed seat order.** The sentence that the legal and finance seats were never listed first in the harness moves from Section 6.4 ("Routing and order") to the Limitations, which now also say the pipeline shuffled the order (`train/run_cell68_equalcost.py`, `pipeline()`); the Limitations paragraph is retitled "Two council forms, a fixed seat order, single-field questions". Section 6.4 keeps a pointer.
- **Title block**: "Draft v0.15.1, December 2026. Supersedes v0.15."

## Draft v0.15 (14 December 2026)

At the author's request: v0.14.28 becomes v0.15, closing the v0.14.x revision round (v0.14.2 to v0.14.28, author's critique of 13 and 14 December 2026). The text is unchanged from v0.14.28; only the title block changes. An audit of v0.15 against the author's critique notes is in `docs/reviews/PAPER_AUDIT_2026-12-14.md`.

- **Title block**: "Draft v0.15, December 2026. Supersedes v0.14.28."

## Draft v0.14.28 (14 December 2026)

At the author's request ("Have section 6.3 follow the same formatting patterns as other paragraphs"): Section 6.3 is rewritten in the paper's results pattern. Each paragraph has a run-in heading like Section 6.1's (**The harness against the pipeline**, **Whether the cost depends on the seats**, **Sampling against the council**), opens with its finding in one plain sentence, gives the figures, and ends with "What this means". Accuracies are given as percentages (46.3%, 45.6%, 56.6%, 49.6%); differences and intervals stay decimals. Same figures and verdicts; no result changed. 0 LaTeX errors, 0 unresolved references.

- **Title block**: "Draft v0.14.28, December 2026. Supersedes v0.14.27."

## Draft v0.14.27 (14 December 2026)

At the author's request ("Make both changes"), after the question of how Section 6.3 differs from the harness part of 6.1 (6.1 compares the two kinds of seat inside the harness; 6.3 compares the harness, and the pipeline, with simpler setups). No result changed. 0 LaTeX errors, 0 unresolved references.

- **Section 6.3** retitled "Against Simpler Setups" (was "The Harness against Simpler Setups"); its last paragraph, on the pipeline against one answer and a vote, is not about the harness.
- **Section 6.1, "What this means" (harness)**: the closing sentence, which repeated the pipeline paragraph above it, becomes "The plain pipeline, where the estimate was five points lower, suggests the picture is not that simple."
- **Title block**: "Draft v0.14.27, December 2026. Supersedes v0.14.26."

## Draft v0.14.26 (14 December 2026)

At the author's request ("Yes, trim both"): the point that a one-line answer cannot show which field terms got through is removed from two recommendations; it stays once, in the Limitations' "Vocabulary measure". Recommendation 5 drops "and in an answer long enough to hold it" and "a one-line answer carries almost none". Recommendation 10 ends "the part of a council that costs accuracy cannot be traced, and without a reasoning model's reasoning output, neither can what it took from the seats" (was "... cannot be read when the answer is short"). No result changed. 0 LaTeX errors, 0 unresolved references.

- **Title block**: "Draft v0.14.26, December 2026. Supersedes v0.14.25."

## Draft v0.14.25 (14 December 2026)

At the author's request: Section 6.2, "A check on field vocabulary", drops two sentences. "It matches each seat's text, as whole words, against a fixed list of its field's terms, written in August 2026 for advisory scenarios and not changed since." (the method is in Table 5's caption and the Limitations' "Vocabulary measure"); and "Whether any of these terms reach the answer cannot be read on this benchmark, whose visible answer is a line and a letter." (said elsewhere). The next sentence now opens "In the project's earliest runs on six advisory scenarios, where the answer was a written report, the aggregator carried ...". No result changed. 15 pages (was 16), 0 LaTeX errors, 0 unresolved references.

- **Title block**: "Draft v0.14.25, December 2026. Supersedes v0.14.24."

## Draft v0.14.24 (14 December 2026)

At the author's request ("less important to the paragraph"): Section 6.2, Cost, drops "The finance seat was the slowest call (median 86 seconds, against 22 to 25 for the other two)." and "These figures are descriptive; the token comparisons are across sessions and the time comparisons within one." The second is still stated in Table 5's caption (cost rows descriptive; tokens against Table 3's role-prompted runs, time against the same session's run). No result changed. 0 LaTeX errors, 0 unresolved references.

- **Title block**: "Draft v0.14.24, December 2026. Supersedes v0.14.23."

## Draft v0.14.23 (14 December 2026)

At the author's request ("Make this paragraph more readable. It should be discussed why cutting tokens matters ... What tokens specifically? ... remove [the letter percentage]"): Section 6.2's "Cost and reliability" paragraph becomes **Cost**, in two paragraphs. No result changed. 16 pages (was 15), 0 LaTeX errors, 0 unresolved references.

- **Why tokens matter** (new): tokens are what a call reads (input) and writes (output); hosted models charge by them, usually more for output; output tokens set how long an answer takes; on one local machine they limit how many questions can be run. For gpt-oss:20b the output includes its hidden reasoning, so a short answer can still cost many tokens.
- **Which tokens** (new figures, from the stored step records: `prompt_tokens` and `output_tokens`, Ollama's prompt_eval_count and eval_count, summed per run): in the harness the saving is about half in the seats' output (2,982 per run for the industry seats against 7,496 for gpt-oss:20b in the seats, reasoning included) and about half in the aggregator steps' input (5,266 against 10,033, because the seats' texts were shorter); the aggregator's own output was about the same (3,790 against 3,411). In the pipeline the saving is almost all seat output (3,239 against 4,996). That gpt-oss:20b's output count includes its reasoning is shown by its final pipeline step: a median of 9 visible characters against 400 to 511 output tokens.
- **Removed**: the readable-letter shares (98.0% against 94.6%), already in Table 3, Table 5 and finding 3 of the introduction.
- **Title block**: "Draft v0.14.23, December 2026. Supersedes v0.14.22."

## Draft v0.14.22 (14 December 2026)

At the author's request: Section 6.1, "In the harness", drops "We had expected the industry seats to be no better and possibly worse; they were not shown to be either." No result changed. 0 LaTeX errors, 0 unresolved references.

- **Title block**: "Draft v0.14.22, December 2026. Supersedes v0.14.21."

## Draft v0.14.21 (14 December 2026)

At the author's request ("condense it to one sentence"): Section 6.1, the answer-reader note after the figures on how the aggregator used the industry drafts. Two sentences and the per-model readable shares (80%, 64%, 68% registered; 82%, 72%, 94% lenient) become: "Draft letters are read as the aggregator reads them, accepting answer lines such as "Final line: ANSWER: C"; a stricter reading, which rejects these, puts the aggregator outside the drafts in 129 runs rather than 90." The 129-against-90 disclosure (third review, A2) stays; the per-model shares remain in the run records. No result changed. 15 pages (was 16), 0 LaTeX errors, 0 unresolved references.

- **Title block**: "Draft v0.14.21, December 2026. Supersedes v0.14.20."

## Draft v0.14.20 (14 December 2026)

At the author's request ("flip the paragraph to have the prose at the beginning and the supporting data following ... clarify the language a bit around the data results"): Section 6.1, "How the aggregator used the industry drafts", is now two paragraphs. The first gives the finding and what it means: the aggregator acted less as an editor and more as a solver working alone (followed an agreeing majority less often, chose an answer no draft gave about eight times as often, and was then right about as often as alone); the industry seats added nothing that reached the answer in those runs; why was not tested. The second gives the figures, each as a percentage with its count (70% vs 80% following an agreeing majority; 22% vs 3% outside the drafts; right 49% there, 49.6% alone, 54% otherwise), then the answer-reader detail (80%, 64%, 68% registered; 82%, 72%, 94% lenient; 129 rather than 90 runs with the registered reader). Removed the repeated summary ("With industry drafts, then, ... otherwise it mostly followed them."). Same figures; no result changed. 16 pages, 0 LaTeX errors, 0 unresolved references.

- **Title block**: "Draft v0.14.20, December 2026. Supersedes v0.14.19."

## Draft v0.14.19 (13 December 2026)

At the author's request: Section 5's Registration paragraph is one sentence: "Each prediction was registered before its test ran: a dated entry gave its question, its primary comparison, the analysis and the result that would count as failure, so that no result could be chosen after the data were seen." ("Each comparison ... before it ran" becomes "Each prediction ... before its test ran".) Dropped: the July/October dates and checkable order, the three benchmark entries with the pipeline entry written after the harness results, and the pointer to the repository. These remain in the Limitations ("Two council forms", "Registration and the record") and in Data and Code. No result changed. 16 pages, 0 LaTeX errors, 0 unresolved references.

- **Title block**: "Draft v0.14.19, December 2026. Supersedes v0.14.18."

## Draft v0.14.18 (13 December 2026)

At the author's request ("could be shortened significantly"): Section 5's Registration paragraph, from about 160 words to about 75. Kept: what an entry fixes (question, primary comparison, analysis, failure rule) and why; registration since July 2026, checkable since October 2026 through the registration commit in each run record; three entries for the benchmark, the pipeline one written after the harness results were known; pointer to the repository. Dropped: the entry names (equal-cost, seat swap, pipeline swap; used nowhere else), the separate list of time and model version (Data and Code lists them), and the longer rationale. No result changed. 16 pages, 0 LaTeX errors, 0 unresolved references.

- **Title block**: "Draft v0.14.18, December 2026. Supersedes v0.14.17."

## Draft v0.14.17 (13 December 2026)

At the author's request ("Table 3 should be moved into section 6, correct?"): Table 3 (accuracy) and Figure 2 (paired differences) were already in Section 6 in the source, but as top-of-column floats they printed above the "6. Results" heading, in Section 5's page. Both now follow the first results paragraph in the source, and the `flafter` package keeps any float from printing before the point where it is defined. Table 3 and Figure 2 now print on page 7, after the heading; Table 4 moves to page 8 and Table 5 to page 9; the other floats keep their pages. No text changed. 16 pages, 0 LaTeX errors, 0 unresolved references.

- **Title block**: "Draft v0.14.17, December 2026. Supersedes v0.14.16."

## Draft v0.14.16 (13 December 2026)

At the author's request ("worth noting the difference in how the aggregator behaves and what its testing ... but maybe more succinct"): Section 3's control paragraph is condensed to the point a reader needs there. It now says the swap changes the whole model, not only its fine-tuning (size and architecture; system message against user message; hidden against visible reasoning), and ends "So the comparison tests these domain models against the aggregator model, not their fine-tuning." Moved to Appendix B: why each industry model receives its prompt in the user message (restored as before v0.14.14), the finance model's reasoning removal and its exception, and the 4-bit files. The parameter counts are already in Table 1. No result changed. 16 pages, 0 LaTeX errors, 0 unresolved references.

- **Title block**: "Draft v0.14.16, December 2026. Supersedes v0.14.15."

## Draft v0.14.15 (13 December 2026)

At the author's request ("Yes, merge into 3"): Section 5's "What the swap changes" paragraph is merged into Section 3's control paragraph, which already stated the whole-model point in short. Section 3 now says the swap changes more than the fine-tuning, then gives the size and architecture, how the role prompt arrives, how the working reaches the aggregator (the finance exception now reads "mostly where its step was cut short (Appendix B)", since the token allowance is introduced later) and the 4-bit files, ending with its original conclusion. Section 5 keeps questions, setups, runs and scoring only. The Limitations and Appendix B pointers now refer to Section 3. No result changed. 16 pages, 0 LaTeX errors, 0 unresolved references.

- **Title block**: "Draft v0.14.15, December 2026. Supersedes v0.14.14."

## Draft v0.14.14 (13 December 2026)

At the author's request ("Apply it, and trim the Limitations and Appendix B repeats"), after a review of the paragraph that followed Section 5's list of setups for cohesion and repetition. No result changed. 16 pages, 0 LaTeX errors, 0 unresolved references.

- **Section 5, split**: the paragraph joined two topics with a "therefore" that did not follow (the token allowance; what the seat swap changes). The allowance sentences move to the end of **Runs** ("Section 6.4 checks whether this explains the harness's shortfall"). The swap becomes its own run-in paragraph, **What the swap changes**: size and architecture, how the role prompt arrives, how the working reaches the aggregator, 4-bit files, and "The comparison is therefore between whole models (Section 3)".
- **Finance reasoning detail**: shortened in Section 5 to "except in 61 runs where it was left unfinished, mostly at the token allowance"; the breakdown (59 of 407 harness runs, 57 at the allowance; 2 of 408 pipeline runs) moves to Appendix B's settings.
- **Limitations, "The swap changes more than fine-tuning"**: cut to "It replaces the whole model (Section 5); isolating fine-tuning would need the base models in the seats." (it repeated Section 5's list).
- **Appendix B**: the sentence on how the industry models receive their role prompt (repeating Section 5) becomes a pointer to Section 5 and to docs/models/modelfiles/.
- **Title block**: "Draft v0.14.14, December 2026. Supersedes v0.14.13."

## Draft v0.14.13 (13 December 2026)

At the author's request ("The same for both the harness subsections here"): Section 5, Setups, the two harness items are rewritten like the pipeline item, opening with what each is and giving one step per sentence. "Harness, industry seats": the council inside the harness of Section 4.1; gpt-oss:20b plans and writes a sub-question for each seat; the industry models answer them; gpt-oss:20b lists the disagreements, the seat named in the list answers one follow-up that passes the reply filter, and gpt-oss:20b gives the final answer. The parenthetical list of steps and "a roster" are gone (the prompts are in Appendix B). "Harness, role-prompted seats": "the same harness, step for step ... This is the control for the harness." Call counts read "model calls per question". No result changed. 16 pages, 0 LaTeX errors, 0 unresolved references.

- **Title block**: "Draft v0.14.13, December 2026. Supersedes v0.14.12."

## Draft v0.14.12 (13 December 2026)

At the author's request ("should read more clearly"): Section 5, Setups, the "Pipeline, industry seats" item is split into short sentences, opening with what it is: "the council of Section 3 without the harness. Med42, Saul and Qwen-Open-Finance-R each answer the question under their field's role prompt. gpt-oss:20b, the aggregator, reads the three drafts and gives the final answer. Four model calls per question." No result changed. 16 pages, 0 LaTeX errors, 0 unresolved references.

- **Title block**: "Draft v0.14.12, December 2026. Supersedes v0.14.11."

## Draft v0.14.11 (13 December 2026)

At the author's request: Section 5's opening drops "That needs questions written by others, in the seats' fields, with a fixed key." No result changed. 16 pages, 0 LaTeX errors, 0 unresolved references.

- **Title block**: "Draft v0.14.11, December 2026. Supersedes v0.14.10."

## Draft v0.14.10 (13 December 2026)

At the author's request ("Yes, correct it"): a correction to the setup's description of how each model's working is handled. No result changed. 16 pages, 0 LaTeX errors, 0 unresolved references.

- **Corrected** (Section 3, "Swapping the seats therefore changes more than the fine-tuning"): "the finance model's reasoning section is removed before the aggregator reads its text" was not true in every run. The removal (`_THINK` in `train/run_integration_demo.py`) matches only a closed `<think>...</think>` section, so an unfinished section passes through. From the stored texts (`bench/runs/cell69_runs.jsonl` contributions, `bench/runs/cell70_runs.jsonl` proposals): the aggregator read the finance model's unfinished reasoning in 59 of the 407 industry harness runs (14%), 57 of them where the step reached its 4,096-token allowance and 2 where it did not, and in 2 of the 408 industry pipeline runs. (In 8 further harness runs the finance step reached the allowance after its reasoning had closed, so a cut answer was passed on.) The sentence now says so; Med42 and Saul's handling is unchanged in wording.
- **Found by**: the check of the author's token-cap hypothesis (13 December 2026), which found the hypothesis not supported: Med42 and Saul never came near the allowance (longest 982 and 1,127 tokens in the harness), and runs with a cut finance step were not less accurate within field.
- **Not changed**: the vocabulary check (`bench/analysis/cell69/vocabulary.py`) counts the stored seat texts, which for those 59 runs include the unfinished reasoning. It is an unregistered supporting check and was not measured again without those texts.
- **Title block**: "Draft v0.14.10, December 2026. Supersedes v0.14.9." (Renumbered from a second v0.14.9: this correction was made in a parallel session after the v0.14.9 below.)

## Draft v0.14.9 (13 December 2026)

At the author's request (the passage "can be generalized"): Section 4.1, "What the industry models replace". The list of which harness parts ran on the benchmark, the 543 replies and the two fixed rules become: "Not every part of the harness acted on each benchmark question. The screen ran before each session, the caveat list was left out because it cannot change a multiple-choice letter, and the reply filter had nothing to withhold (Figure 1 and Appendix A.6). The fixed order in which the seats were listed, which favoured the healthcare seat, is discussed in Section 6.4." The details stay where they were already given: the Figure 1 caption (order, caveat list not built), Section 5 Runs (screen before each session), Appendix A.6 part 4 (0 of 543 replies matched) and Section 6.4 (order and the healthcare tie-break). No result changed. 16 pages, 0 LaTeX errors, 0 unresolved references.

- **Title block**: "Draft v0.14.9, December 2026. Supersedes v0.14.8."

## Draft v0.14.8 (13 December 2026)

At the author's request: Table 2's rows are separated by 4 pt of space (`\addlinespace[4pt]`), so the five behaviors no longer run together. No text changed. 16 pages, 0 LaTeX errors, 0 unresolved references.

- **Title block**: "Draft v0.14.8, December 2026. Supersedes v0.14.7."

## Draft v0.14.7 (13 December 2026)

At the author's request ("Yes, ragged-right"): Table 2's three columns are set ragged-right (the `array` package is added for the column format), removing the stretched spacing and hyphenation of the justified cells. No text changed. 16 pages, 0 LaTeX errors, 0 unresolved references.

- **Title block**: "Draft v0.14.7, December 2026. Supersedes v0.14.6."

## Draft v0.14.6 (13 December 2026)

At the author's request: Table 2's columns rebalanced so the Evidence column is widest (behavior 0.29, evidence 0.38, harness response 0.25 of the text width; were 0.36, 0.25, 0.31). The table is shorter, with most evidence entries on two lines. No text changed. 16 pages, 0 LaTeX errors, 0 unresolved references.

- **Title block**: "Draft v0.14.6, December 2026. Supersedes v0.14.5."

## Draft v0.14.5 (13 December 2026)

At the author's request ("Trim it"): the introduction's paragraph of three risks keeps the risks and their citations only. No result changed. 16 pages, 0 LaTeX errors, 0 unresolved references.

- **Removed** (repeated by the sentence after the findings list and by Section 4): "Our tests of the aggregator found this (Table 2): given two conflicting seats it followed one, usually the first listed, and it wrote the seats' caveats in its own words, so their wording need not survive. A harness was built in response (Section 4)."
- **Harness introduced**: "built in response to those behaviors of the aggregator" (which pointed back to the removed sentences) becomes "built in response to how the aggregator handled conflicting seats in our tests (Section 4)".
- **Title block**: "Draft v0.14.5, December 2026. Supersedes v0.14.4."

## Draft v0.14.4 (13 December 2026)

At the author's request ("simply state that less vocabulary was propagated by the aggregator"): Introduction, finding 3. The word-count sentence and its qualifiers become "They also brought less field vocabulary to the aggregator than role-prompted seats." Worded as what the seats brought, not what the aggregator passed on: on the benchmark the answer is one line, so what reached it cannot be read (the qualifiers remain in Section 6.2). No result changed. 16 pages, 0 LaTeX errors, 0 unresolved references.

- **Title block**: "Draft v0.14.4, December 2026. Supersedes v0.14.3."

## Draft v0.14.3 (13 December 2026)

At the author's request: introduction wording only. No result changed. 16 pages, 0 LaTeX errors, 0 unresolved references.

- **Removed**: ", because it is the one a builder of an industry council needs".
- **Control**: "the aggregator model plays it through role-based prompting, told to act as a healthcare, legal or finance analyst".
- **Second risk**: "an aggregator that quietly picks one of two conflicting seats, or rewrites away a seat's caveat, hides exactly what a council is for" becomes "an aggregator may prefer the opinion of one seat rather than weigh the tensions that two seats bring to the surface". The next sentence follows it: "Our tests of the aggregator found this (Table 2): given two conflicting seats it followed one, usually the first listed, and it wrote the seats' caveats in its own words" (was "found both: it picked between conflicting seats, and ...").
- **Article**: "A harness was built in response" (first mention).
- **Title block**: "Draft v0.14.3, December 2026. Supersedes v0.14.2."

## Draft v0.14.2 (13 December 2026)

At the author's request: abstract wording only. No result changed. 16 pages, 0 LaTeX errors, 0 unresolved references.

- **Closing sentence removed**: "Each question belongs to one field, one aggregator was used throughout, and all accuracy is scored against the benchmark's public key" (redundant).
- **Article**: "four behaviors that shaped a harness" (the harness is not yet defined there); the next sentence becomes "We built the harness with a part answering each".
- **No "plain pipeline"**: the comparison is made "with and without" the harness; finding 2 reads "in about a fifth of runs without the harness"; finding 4 reads "the harness scored about ten points below role-prompted seats without it, and a vote of four answers gained about as much over one answer as those seats did".
- **Finding 3**: "the domain seats cost fewer tokens and brought less field vocabulary" ("a word count made after the results found" removed; the body still says the count is unregistered).
- **Title block**: "Draft v0.14.2, December 2026. Supersedes v0.14.1."

## Draft v0.14.1 (11 December 2026)

At the author's request ("Yes, apply them"): the corrections from the review of v0.14 against the third review (`docs/reviews/PAPER_AUDIT_2026-12-11.md`, checks in `bench/analysis/board_review/2026-12-11/v014_checks.py`). No registered result changed. 16 pages, 0 LaTeX errors, 0 unresolved references.

- **Recommendation 1**: "separates what the fine-tuning adds" becomes "separates what the domain models add ... here they added no detectable accuracy". The swap changes the whole model (third review, B1); this was the one place that still said otherwise.
- **Section 6.4, Routing and order**: adds the industry harness's split on law questions, 46.9% (96 runs) with the follow-up to the healthcare seat against 27.8% (54 runs) to the legal seat, beside the role-prompted 44.2% against 38.9%; says the split is observational (the router picks the legal seat only when the list names it first) and that routing to the question's field would not have helped on this evidence.
- **Recommendation 6**: "route the follow-up to the seat of the question's field" is replaced by "Do not assume that sending the follow-up to the seat of the question's field helps", with the law-question split; "vary the order" stays, marked untested.
- **Statistics**: Holm-adjusted p-values are "across each experiment's registered predictions" (was "across the registered primaries"), matching the values reported (0.36, 0.017) and the registrations.
- **Abstract**: "found four behaviors that shaped the harness" (Table 2 lists five; the misquote test needed no harness part).
- **Introduction, Findings**: four findings in the abstract's order: (1) not shown to differ; (2) the aggregator set the domain seats' drafts aside, 22% (90 of 408) against 3% (11 of 408) with role-prompted drafts, right about as often as answering alone; (3) cost and the word count; (4) the harness cost accuracy with either kind of seat. The former finding 3, the aggregator's behaviors under controlled tests, follows the list as a sentence. The earlier "(finding 3 below)" now points to Table 2.
- **Section 6.1, harness**: "they were no better, and not worse" becomes "they were not shown to be either".
- **Section 6.1, How the aggregator used the industry drafts**: shares as percentages (80%, 64%, 68%; 82%, 72%, 94%; right in 49%, 49.6%, 54%).
- **Setup, power**: "about ten points in the pipeline, or eight in the harness" (was "nine to ten"), matching the Limitations.
- **Introduction**: "Three assumptions could falsify the architecture" becomes "Three things could keep the council from helping".
- **Table 1 caption**: "Weight checksums" (typo).
- **Title block**: "Draft v0.14.1, December 2026. Supersedes v0.14."

## Draft v0.14 (11 December 2026)

At the author's request ("Bump to version 0.14 and commit"): v0.13.42 is released as v0.14, closing the round of minor versions v0.13.1 to v0.13.42 (wording, structure and scope at the author's request; one statement corrected, the reading of an answer line that names two letters; no result changed). 16 pages.

- **Title block**: "Draft v0.14, December 2026. Supersedes v0.13.42."

## Draft v0.13.42 (11 December 2026)

At the author's request ("Add the 4-bit conversion note back into Section 5"): the note cut with the appendix on where the industry models were used returns in Section 5's paragraph on what the swap changes, after "All the models run with 4-bit weights": the local files med42-repro, saul-repro and qwen-finance-repro are 4-bit conversions of the published weights, not further fine-tunes, with base revisions, conversion scripts and checksums in the repository. No result changed. 16 pages.

- **Title block**: v0.13.42.

## Draft v0.13.41 (11 December 2026)

At the author's request ("Keep data and code simply to reflect the repo on git with the registration mention. Cut Appendix B, C, E, F, G"): the appendix is cut to two sections and Data and Code points to the public repository. No result changed. 16 pages (was 18).

- **Data and Code** rewritten in one paragraph: everything is in the public repository (https://github.com/srbobo/council-of-experts-research); experiments registered in dated commits from July 2026; since October 2026 each run record carries its registration commit, script hash, model digest, seed and time; pointers to docs/REGISTRATION_COMMITS.json, the project log (RUNBOOK_PAPER_HARDENING.md), docs/models/ and docs/PAPER_CHANGELOG.md. The file-by-file list of runners, analysis scripts and commits is removed.
- **Cut**: Registered Outcomes (with Table 7 and its Holm values), Deviations from Registrations, Where the Industry Models Were Used, Field Vocabulary Details (with Table 8) and Changes from Earlier Drafts (with the list of statements of earlier drafts that the record does not support). Their content remains in the repository: the project log, the review and audit files, and this changelog.
- **Kept**: A (Tests of the Aggregator and the Harness Parts) and B (Benchmark Settings and Prompts, was D).
- **References fixed**: Section 5's Registration now says each entry's predictions, outcomes and deviations are recorded in the repository (Data and Code); pointers to the cut appendices are removed from the Table 5 caption, Section 6.2, Limitations and A.4; the prompts appendix points to the repository for the earlier advisory prompts.
- **Title block**: v0.13.41.

## Draft v0.13.40 (11 December 2026)

At the author's request ("Why is the registrastion of October 2026 as the date?", then "To my knowledge registrstion happened way before october 2026, circa July and August if I recall"): the paper now separates when registration began (July 2026, per the git history: a pre-registered fallback on 10 July and a registered test matrix on 11 July) from when it became checkable (October 2026, when, after the first internal review, run records began to carry a timestamp, the model's version and the registration commit). Before, Table 7's caption and Appendix B tied the date to "the internal review of October 2026", which read as if registration began then. No result changed. 18 pages.

- **Section 5, Registration**: adds "The project has registered its experiments this way since July 2026; since October 2026 each run record also carries its time, the model's version and the commit of its registration, so a reader can check that the entry came first."
- **Limitations, Registration and the record**: "Registration began in July 2026, but records made before October 2026 carry no timestamps or model versions ..."
- **Table 7 caption**: "The registered experiments this paper reports whose run records carry timestamps (October 2026 onward)"; the earlier aggregator tests are "registered too, between July and September 2026" (phrase-swap 12 August, follow-up 25 August, screen 28 August, per the commits).
- **Appendix B**: opens with the July start and the October change, then "Between July and the review about ninety registered predictions had been made".
- **Appendix G**: "67 entries for 69 numbered experiments, registered since July 2026, and the order can be verified only since October 2026."
- **Title block**: v0.13.40.

## Draft v0.13.39 (11 December 2026)

At the author's request ("Audit the appendix to determine what is relevant to keep", then "Yes, apply all"): the appendix is trimmed and one section is folded away. No result or claim changed. 18 pages (was 19); the appendix has seven sections (was eight).

- **Citations**: Section 5 now cites the deviations appendix (Registration: "and every deviation from them in Appendix C") and the settings (Runs), neither of which the main text cited before.
- **A.1, A.4–A.6**: shares as percentages, intervals kept as decimals (74.5% [0.664, 0.826]; 18.6%; 79% and 74%; 44 to 59%; 10% and 15%; 85 to 95%; 63.3%, 81.3%, 53.1%; 72.7%, 3.6%, 81.8%; 43% against 55%).
- **A.3**: the phrase-swap figure (two bars the text already gives), the equation M = C + B (never cited, from an older framing) and the "phrase used for months" sentence are removed. The section now ends "A count of the phrase therefore measures that the instruction was followed, not that the answer became more cautious".
- **A.6**: the abandoned content-filter sentences (scored by model judges) are removed. The Cost paragraph is removed; its 14 to 18 minutes moves to Section 4.1, which already gave the fourteen calls.
- **Experimental Details (old D) removed**: each test's sizes move into its own subsection of A (two-source repeats and matching; checkable-figure templates, temperature, allowance and retries; phrase-swap 378 runs and 0 of 252; follow-up 36 runs, list named the disagreement in 21; screen prompts; both reader tests; live-chain calls, shuffling and follow-up routing). The benchmark paragraph opens the prompts appendix, renamed "Benchmark Settings and Prompts" (now D).
- **B**: the pipeline-swap registration paragraph moves to the opening of C (no deviation; questions and earlier results known when written). The commit is in Data and Code.
- **E (was F)**: the sentence on the abandoned keyword counter is removed.
- **F (was G)**: the other aggregators' open-question figures (phi4, qwen2.5, Qwen lead model) are removed as off-topic.
- **G (was H), Changes from Earlier Drafts**: keeps the list of unsupported statements from earlier drafts, then one sentence each for the v0.9 audit and the third internal review, and the answer-line correction. The draft-by-draft account (v0.10 to v0.13.38) is left to this changelog. Later version bumps therefore change only the title block.
- **Title block**: v0.13.39.

## Draft v0.13.38 (11 December 2026)

At the author's request ("Yes make the change and also check to see if this information continue to be redundant elsewhere in the paper", then "Yes, all three"): three repeats outside the Discussion removed. No claim changed. 19 pages.

- **Section 4.1**: the assembled harness's result (the list named both figures in about half the runs, the answer in almost none, usually keeping the first-listed seat's figure) is removed; the section now points to Section 6.4 for how the assembled harness did. Section 6.4, "The harness's own target", now gives those figures itself, where before it pointed back to 4.1.
- **Introduction, second assumption**: "given two seats that disagree, it followed the one listed first and showed both figures in about one reply in six" becomes "it picked between conflicting seats", pointing to finding 3, which keeps the figures.
- **Conclusion, opening**: "The harness itself cost about ten points against the plain pipeline" removed; Recommendation 8 keeps it.
- **Title block**: v0.13.38; **Appendix H**: v0.13.1 to v0.13.38.

## Draft v0.13.37 (11 December 2026)

At the author's request ("Is there any redundancy in the discussion section for the harness?", then "Yes make the change"): the Discussion's harness material repeated Sections 4.1 and 6.4. No claim changed. 19 pages.

- "The aggregator decides, at least inside the harness" and "What the harness is for" merged into one paragraph under the first heading. It points to Table 2 for the aggregator's behaviors instead of listing them, and drops the list of harness parts, "did not improve the answer on its own target" and "cost ten points on the benchmark", which are stated in Sections 4.1, 6.3 and 6.4. It keeps the one point new to the Discussion: the harness fails at the step from its list to the answer because that step hands the result back to the same aggregator, so a conflict should be decided outside the aggregator (Recommendation 6). The plain-pipeline sentences (majority followed in 80% and 70% of runs; industry drafts set aside in about a fifth) are kept.
- "What industry seats might still add": the repeated clause "on this benchmark no loss of accuracy was detected, though in the plain pipeline a loss of up to twelve points is not ruled out" is removed (the intervals are in the Discussion's first paragraph).
- **Title block**: v0.13.37; **Appendix H**: v0.13.1 to v0.13.37.

## Draft v0.13.36 (11 December 2026)

At the author's request ("Is vocabulary worth noting in the paper given the current framing and experimentation done?", then "Yes"): field vocabulary stays, but as a supporting check, not a headline finding. It was not registered, was defined after the results were known, counts words from a fixed list rather than knowledge, and cannot be read in the benchmark's one-line answers. No result changed. 19 pages.

- **Abstract**: third finding now "the domain seats cost fewer tokens; a word count made after the results found they also brought less field vocabulary".
- **Finding 2**: heading is cost only ("They cost fewer tokens than the aggregator playing their field"); vocabulary becomes one sentence marked as not registered. The open-question sentence is removed from the finding.
- **Section 6.2** renamed "Cost, and a Check on Field Vocabulary". Cost comes first; vocabulary is one paragraph (how the check was made and its limits, harness and pipeline counts, written-report shares) and one "What this means" paragraph ending "it supports the accuracy result rather than standing as a finding of its own". Table 5 drops the three rows on what reached the aggregator's list, puts cost before vocabulary and marks the vocabulary rows as not registered.
- **New Appendix G, "Field Vocabulary Details"** (Changes from Earlier Drafts becomes H): by-field densities and sub-question sources, what reached the aggregator's list (new Table 8 with the three moved rows), the plain pipeline by seat, and the open-question re-reading, all moved from 6.2. References in Appendices A.4 and F now point to it.
- **Discussion** and **Conclusion**: "brought less field vocabulary" kept, now qualified as "on a word count made after the results". The Discussion drops the list-share and "why some reports carried more" sentences.
- **Limitations, Vocabulary measure**: shortened to what 6.2 does not already say.
- Recommendation 5 ("Do not assume field vocabulary transfers") unchanged.
- **Title block**: v0.13.36; **Appendix H**: v0.13.1 to v0.13.36, noting the vocabulary change.

## Drafts v0.13.32 to v0.13.35 (11 December 2026)

At the author's request ("Yes starting with 6.2 onward"): apply the critique patterns of v0.13.1–v0.13.31 (finding first, what it means, percentages for shares with decimals kept for differences and intervals, plain sentences, no overclaiming) to the rest of the paper in one pass. No result changed. 19 pages.

- **v0.13.32, Section 6.2 and Table 5.** New opening finding: the industry seats cost less but did not bring more field vocabulary than gpt-oss:20b playing their field; they brought less. Each block now opens with its finding ("In the harness the industry seats wrote less, and used fewer field terms ..."; "Whether the seats' vocabulary reaches the final answer cannot be read on this benchmark"; "The same holds where each seat answers the whole question"; "Where the answer is a written report, the aggregator carried about half ..."; "The industry seats are where the council saves"), and the two vocabulary blocks end with "What this means". Shares as percentages: 12% (146 of 1,221) and 47% (192 of 408) of seat texts with any list term; list shares 19.2% vs 9.1% and 44.3% vs 58.8%; readable letters 98.0% vs 94.6%. Table 5: right answers 46.3%/45.6%, the two share rows and readable letters in percent ("+3.4 points"); densities per 1,000 characters and all differences with intervals stay decimals. Fixed a broken sentence ("the other aggregators used then" with a lowercase start and no "Under"). Removed "about as many ... reached the list" in draft (not shown to differ).
- **v0.13.33, Sections 6.3 and 6.4.** 6.3 opens "The harness cost accuracy, and that bounds what the comparison inside it can show", then "The cost was not shown to depend on the seats", then "Where the plain pipeline gains, the gain comes mostly from asking the model several times". 6.4 opens with what was and was not identified; accuracies in percent (48.2% vs 57.3%; 54.2% vs 45.1%; 52.3% vs 45.0%; 44.2% vs 38.9%); routing counts with percentages (96%, 66%, 80%, 64%, 57%, counts kept); each block opens with its point; the last ends with "What this means".
- **v0.13.34, Discussion and Limitations.** Discussion's first paragraph split into shorter sentences, ending with the whole-model caveat; "What industry seats might still add" opens with "neither showed here" and keeps the author's "brought less field vocabulary" (replacing "did not bring field vocabulary into the council", which overstated). Limitations: "One aggregator, one benchmark" rewritten (opening claim; "Some keys may also be wrong"; 63% (85 of 136); the duplicate "Small differences cannot be seen" removed); "The swap bundles several changes" renamed "The swap changes more than fine-tuning" and made two sentences.
- **v0.13.35, Conclusion.** Opening: "they did no detectably better: their accuracy was not shown to differ ..." (author's "brought less field vocabulary" kept). Recommendation 3: "The aggregator sets the answer" (unscoped since v0.13 narrowed it to the harness) becomes "Here they did not, in either form: inside the harness the aggregator's own steps appear to set the answer, and in the plain pipeline it set the industry drafts aside in about a fifth of runs." Other recommendations unchanged.
- **Title block**: v0.13.35; **Appendix G**: v0.13.1 to v0.13.35.

## Draft v0.13.31 (11 December 2026)

At the author's request: "That whole section can be more cohesive and share the results more plainly". No result changed.

- **Section 6.1, "In the harness"**, rewritten as three paragraphs: (1) the finding first ("Inside the harness, too, the industry seats were not shown to be more or less accurate ..."), the accuracies, the primary and its interval in words, the expectation (kept, as the author chose in v0.13.28), and the by-field differences (moved up from their own paragraph); (2) the drift check and the different follow-up paths, opened by "The drift check does not change this"; the drift is written as $-0.059$ (was "below ... by 0.059" with a negative interval); (3) "What this means": the seat swap did not detectably change accuracy, the simplest reading and that it was not tested directly, and the plain pipeline's mixed picture.
- **Title block**: v0.13.31; **Appendix G**: v0.13.1 to v0.13.31.

## Draft v0.13.30 (11 December 2026)

At the author's request: in the "In the harness" section, percentages where appropriate, intervals kept as decimals. No result changed.

- **Section 6.1, "In the harness"** and its following paragraphs: accuracies 46.3% and 45.6%; drift-check run 39.7% against the earlier three at 46.3%, 46.3% and 44.1%; runs with no follow-up 28% (115 of 408) against under 1% (3 of 407). Differences with intervals stay as decimals (+0.007 [−0.052, +0.067], −0.059 [−0.142, +0.025], +0.066 [−0.019, +0.152], and the by-field differences).
- **Title block**: v0.13.30; **Appendix G**: v0.13.1 to v0.13.30.

## Draft v0.13.29 (11 December 2026)

At the author's request: "There is no statement about what the results mean in the 'How the aggregator used the industry drafts.' section". No result changed.

- **Section 6.1, "How the aggregator used the industry drafts"** ends with an interpretation (computed after the results, as the paragraph already says): given industry drafts the aggregator acted less as an editor and more as a solver alone (followed an agreeing majority less often, 70% vs 80%; overrode all drafts about eight times as often, 90 vs 11 of 408; right about as often as alone when it did, 0.49 vs 0.496); in those runs the industry seats added nothing that reached the answer, "one reason, though not shown to be the only one", that they did not raise the pipeline's accuracy; why the aggregator discounted the drafts (form, content or errors) was not tested.
- **Title block**: v0.13.29; **Appendix G**: v0.13.1 to v0.13.29.

## Draft v0.13.28 (11 December 2026)

At the author's request ("Pipeline one only"), after asking whether the expectation sentences were needed. No result changed.

- **Section 6.1, "In the plain pipeline"**: removed "Before the run, informed by the earlier results, we expected the industry pipeline to be less accurate than the role-prompted one and probably less accurate than one answer. Its estimate is below the role-prompted pipeline, though the interval includes zero, and above one answer, not below." The disclosure that the expectation drew on earlier results stays in Limitations and Appendix C. The by-field sentence is kept. The harness paragraph's expectation sentence is kept (author's choice).
- **Title block**: v0.13.28; **Appendix G**: v0.13.1 to v0.13.28.

## Draft v0.13.27 (11 December 2026)

At the author's request: "Clarify the language in that paragraph and make percentages (not intervals) a percentage number". No result changed.

- **Section 6.1, "In the plain pipeline"**: accuracies as percentages (51.2%, 56.6%, the drift-check run 57.4%); differences and their intervals stay as proportions ($-0.054$ [−0.125, +0.017], etc.), as in Figure 2. Reworded: "the registered primary is not shown" becomes "This difference ... is the registered primary, and it is not shown"; "neither a difference nor equivalence is shown" becomes "the test gives no sign that the industry seats help, but it does not show that the two setups are equal either"; the drift check is introduced by its purpose ("To check that gpt-oss:20b had not drifted between sessions ..."); "The expectation written before the run" becomes "Before the run, informed by the earlier results, we expected ..."; "in every field" becomes "in all three".
- **Title block**: v0.13.27; **Appendix G**: the folded note now reads v0.13.1 to v0.13.27.

## Draft v0.13.26 (11 December 2026)

At the author's request: start the "In the plain pipeline" section with a sentence that states the finding clearly. No result changed. 19 pages.

- **Section 6.1, "In the plain pipeline"** (accuracy) now opens: "The industry seats did not make the plain pipeline more accurate than gpt-oss:20b playing each field: the estimate points the other way, about five points lower, but no difference was shown." The vocabulary paragraph of the same name in 6.2 is unchanged.
- **Title block**: v0.13.26. **Appendix G**: the one-sentence notes for v0.13.1 to v0.13.26 are folded into one paragraph (wording revisions listed by area; the scoring correction kept; the Saul/system-turn note left out, since it corrected an intermediate draft, not v0.13). This keeps the paper at 19 pages.

## Draft v0.13.25 (11 December 2026)

At the author's request: the paragraph on when the entries were pushed "can be cut", and the decision-rule paragraph "can be moved to the statistics section". No result changed. 19 pages (was 20).

- **Section 5, Registration**: now one paragraph (method, reason, the three entries, pointer to Appendix B). Cut: the entries kept in the public repository; seat swap and pipeline swap pushed before their first test question; equal-cost entry committed nine seconds before its first call and pushed after its runs began. The late push remains in Appendix C ("committed 9 seconds before the first screen call and pushed four days later") and Appendix G.
- **Section 5, Statistics**: the decision rule (supported / fails / not shown; intervals about six to seven points either side; power; "Not shown" does not mean equal) follows the statistics paragraph, unchanged.
- **Title block** and **Appendix G**: v0.13.25.

## Draft v0.13.24 (11 December 2026)

At the author's request: the registration section "should outline the methodology and why"; the old version "is too rambly and just outlines predictions", and the same treatment should carry through the rest of the paragraph. No result changed. 20 pages (was 19).

- **Section 5, "Registration"**, now three paragraphs:
  1. Method and reason: each comparison written down before it ran (question, primary, checks, analysis, failure result), because with many setups, fields and measures a result chosen after the data can look stronger than it is; the three entries named by what they test (equal cost, seat swap, pipeline swap, the last written after the first two were read); predictions and outcomes pointed to Appendix B.
  2. How the order can be checked: entries in the public repository; seat swap and pipeline swap pushed before their first test question; equal-cost entry committed nine seconds before its first call, pushed after its runs began (Appendix C).
  3. The decision rule and what it means: supported / fails / not shown by the 95% interval; with 136 questions × 3 runs, intervals reach about six to seven points either side; power about one in three for five points, nine to ten points needed for four in five; "Not shown" leaves a few points open and does not mean equal.
- **Removed from Section 5** (all still in Appendix B, Table 7): the list of predictions of each entry (industry harness above role-prompted harness, plain pipeline and one answer; pipeline above one answer, role prompts above plain drafts, role-prompted harness within five points of the pipeline; industry pipeline above role-prompted pipeline, one answer and industry harness).
- **Title block** and **Appendix G**: v0.13.24.

## Draft v0.13.23 (11 December 2026)

At the author's request ("Again, can be clarified"). No result changed.

- **Section 5, "Scoring"**: written as full sentences: the reply is read for the letter on its last ANSWER line and is right if it matches the key; a reply with no such line, or whose line does not give one of the question's option letters, counts as wrong, and how often is reported per setup; accuracy is the average over questions of the share of that question's runs that were right; guessing among ten options is right one time in ten.
- **Correction**: "or with two [letters]" is removed. `parse_letter` in `train/run_cell68_equalcost.py` reads only the last ANSWER line and takes its first letter when the next character is not a letter, so "ANSWER: A, B" is read as A, not counted wrong; a reply with two ANSWER lines is scored on the last.
- **Title block** and **Appendix G**: v0.13.23.

## Draft v0.13.22 (11 December 2026)

At the author's request ("This paragraph can be simplified"). No result changed.

- **Section 5, "Runs"**: three sessions in order (gpt-oss:20b setups first, industry harness next, industry pipeline last); each later session ran the matching role-prompted setup once more, question by question, as the drift check; prompts, temperatures, allowances and answer reader reused unchanged ("imported from the earlier runner" dropped); the industry models passed the screen again before each of their sessions. "Role-prompted and plain setups" becomes "the setups with gpt-oss:20b in every part".
- **Title block** and **Appendix G**: v0.13.22.

## Draft v0.13.21 (11 December 2026)

At the author's request ("I dont think this sentence even makes sense": "Swapping a seat bundles the model's training, its base model and size ..."). No result changed.

- **Section 5**: the one-sentence list becomes an opening claim ("Swapping the seats therefore changes more than the fine-tuning") and three sentences, one per difference: training, base and size; how the role prompt arrives (gpt-oss:20b as a system message, each industry model at the start of the user message); where the working goes (gpt-oss hidden reasoning, finance reasoning removed before the aggregator reads it, Med42 and Saul in the reply). "That is what putting the industry models in the seats means here" becomes "The comparison is therefore between whole models, not between one model with and without its fine-tuning."
- **Appendix E, correction**: v0.13.11 said only Saul's role prompt goes into the user turn. The model files (`docs/models/modelfiles/med42-repro_coe.Modelfile`, `qwen-finance-repro_coe.Modelfile`, `saul-repro_coe.Modelfile`) put the system text at the start of the user turn for all three; Section 5 was right.
- **Title block** and **Appendix G**: v0.13.21.

## Draft v0.13.20 (11 December 2026)

At the author's request ("Yes, add it"), after asking why the 4,096 vs 16,384 token allowance was significant. No result changed.

- **Section 5**: after the allowance sentence, "A step that reaches its allowance passes on text cut short, so this difference could account for part of any shortfall of the harness; Section 6.4 checks it."
- **Title block** and **Appendix G**: v0.13.20.

## Draft v0.13.19 (10 December 2026)

At the author's request ("This part reads awkwardly"). No result changed.

- **Section 5, "Questions"**: the screen is described in shorter sentences: kept questions the aggregator answers right about half the time; hash-ordered candidates, up to six answers, kept at two to four right, answering stopped once settled; a section's screening ended at 50 kept or 400 candidates, whichever came first; 50 of 193 law, 50 of 381 health, 36 of 400 business; "The screen's answers were not reused in the experiments, and the industry models played no part in it" (merges "Its draws were not reused" and "screened on the aggregator, not on the industry models"). "Draws" no longer used here.
- **Title block** and **Appendix G**: v0.13.19.

## Draft v0.13.18 (10 December 2026)

At the author's request ("This paragraphs wording can be improved starting with 'Where the comparison sits.'"). No result changed.

- **Section 4.1, last paragraph**: heading "Where the comparison sits" becomes "What the industry models replace". Opens with the general point (only the seats change; every other step is gpt-oss:20b and identical), then the pipeline, then the harness. "Arms" removed. The benchmark run is said in three short sentences: parts 2–4 on each question, the screen before each experiment rather than per question, no caveat list; "The reply filter never acted: it matched none of the 543 stored follow-up replies"; the fixed seat order and the healthcare tie-break introduced as "two fixed rules".
- **Title block** and **Appendix G**: v0.13.18.

## Draft v0.13.17 (10 December 2026)

At the author's request: Table 2 should "use percentages where appropriate instead of decimals", with decimals kept for intervals. No result changed.

- **Table 2, Evidence column**: first-listed 75% (170 of 226); both figures 17% (41 of 244); misquote followed 0% (0 of 122) against 92% (112 of 122); each phrase in 67% and 70% of answers (was "about two thirds"; 0.667 and 0.698 in Appendix A.3); 44% to 59% of the list's content words (was 0.44 to 0.59); fact in 100% of replies (21 of 21). Counts kept in parentheses; "10 to 15%" unchanged. The Behavior column keeps "about one reply in six". Table 2 has no intervals.
- **Layout**: Table 2's source moved to just before Section 4's heading, so it prints at the top of page 4 with Section 4 (the longer Section 3 had pushed it to page 5); Figure 1 stays on page 5.
- **Title block** and **Appendix G**: v0.13.17.

## Draft v0.13.16 (10 December 2026)

At the author's request ("This should be summarized"). No result changed.

- **Section 4.1**: the assembled harness's result is summarized in words: the list named both figures in about half the runs (was 31 of 61), the final answer showed both in almost none (2 of 61) and usually kept the first-listed seat's figure (35 of 43, still marked as counted after the data were seen); about fourteen calls against four. The counts remain in Appendix A.6 (the harness parts).
- **Title block** and **Appendix G**: v0.13.16.

## Draft v0.13.15 (10 December 2026)

At the author's request ("This paragraph reads awkwardly"). No result changed.

- **Section 4, opening paragraph** reworded into shorter sentences. "The comparison runs inside a harness" (outdated since the pipeline comparison was added) becomes "One of the two forms in which the comparison was made is a harness, built in response to what the aggregator does with its seats' text". The test inputs, the scoring and the Table 2 / Appendix A pointers are split into separate sentences; "an instructed phrase" becomes "a phrase the aggregator had been told to use"; the closing becomes "Whatever a domain seat knows can then be lost without a trace." Content unchanged.
- **Title block** and **Appendix G**: v0.13.15.

## Draft v0.13.14 (10 December 2026)

At the author's request ("This section can be condensed"). No result changed.

- **Section 3, "Before the benchmark"**: the passage on Med42's vocabulary against its base goes from five sentences to two. Kept: Med42 +0.232 [+0.072, +0.412] per 1,000 characters on six scenarios; not an effect of medical fine-tuning in general; Saul and the finance model not compared with their bases; pointer to Section 6.2. Removed from here: the other two adaptations' figures (+0.109 [−0.056, +0.300] same base; −0.041 [−0.099, +0.025] another base), now "two other medical adaptations were not shown to"; the sentence "The field vocabulary that fine-tuning is meant to add was visible in Med42's own text".
- **Title block** and **Appendix G**: v0.13.14.

## Draft v0.13.13 (10 December 2026)

At the author's request: "Within that paragraph lets generate the reference prompts and then point to the full prompts in the appendix with a reference link". No result changed.

- **Section 3, council paragraph**: the paraphrased seat prompt ("of the form ...") and the advisory aggregator prompt are replaced by the benchmark's healthcare seat prompt and plain-pipeline aggregator prompt, quoted in full as display blocks, with a note that the legal and finance seats read "legal"/"financial", that the harness adds its own steps around the same seat prompts, and a linked pointer to Appendix E for the full prompts and message layouts. The advisory aggregator prompt is kept as a parenthesis.
- **Title block** and **Appendix G**: v0.13.13.

## Draft v0.13.12 (10 December 2026)

At the author's request: open the council paragraph with the reason for the council, "referencing organizational structure like the CEO with the C-suite or the president with their cabinet". No result changed. 19 pages.

- **Section 3, new opening paragraph**: the council borrows its shape from how organizations decide across fields: a chief executive hears the C-suite (CFO, general counsel, a hospital's chief medical officer); a president hears a cabinet, each secretary answerable for one department. Each adviser brings one field; one person weighs them, settles disagreements and answers for the decision. Seats are the advisers, the lead aggregator the executive. The analogy also names the failure the aggregator tests found: settling advisers' disagreements without hearing them out or saying so.
- **Title block** and **Appendix G**: v0.13.12.

## Draft v0.13.11 (10 December 2026)

At the author's request: "are reference prompts listed in the appendix? If not please add them." They were not. No result changed. 19 pages (was 18).

- **New Appendix E, "Prompts Used on the Benchmark"**: every system prompt and user-message layout, quoted from `train/run_cell68_equalcost.py` (imported unchanged by the Cell 69 and 70 scripts): the answer line; one answer and the vote (and plain drafts); the three seat prompts; the plain-pipeline aggregator; the harness's six steps (key quantities, sub-questions with the roster line, seats, the list of disagreements, called "tensions" in the prompts, the follow-up, the final answer). Notes that industry and role-prompted seats get the same prompts, and that Saul's chat format has no system turn, so its role prompt starts the user turn (`docs/models/modelfiles/saul-repro_coe.Modelfile`). Advisory-test prompts are pointed to in the scripts.
- **Section 3**: after the benchmark-prompt parenthesis, "Appendix E gives every prompt used on the benchmark."
- The former Appendices E (where the industry models were used) and F (changes) are now F and G; all references are by label.
- **Title block** and **Appendix G**: v0.13.11.

## Draft v0.13.10 (10 December 2026)

At the author's request ("Yes, match it"). No result changed.

- **Introduction**: the same space (`\medskip`, flush left) above the "Contributions." header as above "Findings."
- **Title block**: v0.13.10; **Appendix F**: the v0.13.9 sentence now covers both headers.

## Draft v0.13.9 (10 December 2026)

At the author's request ("Findings as a header needs an additional line above it"). No result changed.

- **Introduction**: a blank line's space (`\medskip`) above the "Findings." header, which also now starts flush left.
- **Title block** and **Appendix F**: v0.13.9.

## Draft v0.13.8 (10 December 2026)

At the author's request ("Lets move table 1 closer to the introduction"). No result changed.

- **Table 1** (the industry council) moves from Section 3 into the introduction, before the paragraph that names the seats, which now cites it ("under gpt-oss:20b (Table 1) on one 32 GB machine"). It prints at the top of page 2 beside that paragraph (was page 3). Section 3 still cites it.
- **Title block** and **Appendix F**: v0.13.8.

## Draft v0.13.7 (10 December 2026)

At the author's request ("3 could be a reference point in 2 from the findings"; chose "Merge 3 into 2"). No result changed.

- **Introduction, findings**: finding 3 ("The harness in which the comparison ran cost accuracy") is folded into the end of finding 2 as "For reference, the harness in which the larger savings were measured cost accuracy: ..." (about ten points below the role-prompted pipeline with either seat, not shown to differ from one answer, four samples gaining about seven points). The list has three findings; the aggregator-behaviors finding is now 3. The abstract's four findings are unchanged.
- **Title block** and **Appendix F**: v0.13.7.

## Draft v0.13.6 (10 December 2026)

At the author's request ("Yes, make v0.13.6"), after asking whether finding 2 was too overarching. No result changed.

- **Finding 2 heading**: "They cost fewer tokens and bring less field vocabulary" becomes "They cost fewer tokens and introduced fewer field terms than the aggregator playing their field". Reasons: "bring" implied the vocabulary reached the answer, which the benchmark cannot show; by seat in the pipeline only Saul was lower (Med42 and the finance seat not shown); Med42 used more field vocabulary than its own base model. Fewer new field terms holds in both forms (0.91 vs 3.56 harness, 0.26 vs 0.48 pipeline). Body unchanged.
- **Title block** and **Appendix F**: v0.13.6.

## Draft v0.13.5 (10 December 2026)

At the author's request ("the interval on that paragraph can stay in notation form"). No result changed.

- **Finding 1**: the intervals return to bracket notation, in percentage points to match the percentages: "a difference of −5.4 percentage points [−12.5, +1.7]" and "a difference of +0.7 [−5.2, +6.7]" (were spelled out in words in v0.13.4).
- **Title block** and **Appendix F**: v0.13.5.

## Draft v0.13.4 (10 December 2026)

At the author's request: the figures of finding 1 (introduction) as percentages. No result changed.

- **Finding 1**: 0.512 / 0.566 / 0.463 / 0.456 become 51.2% / 56.6% / 46.3% / 45.6%; the intervals, given in words before ("twelve points lower to under two higher", "five points lower to seven higher"), now give their exact ends in percentage points (12.5 lower to 1.7 higher, i.e. [−0.125, +0.017]; 5.2 lower to 6.7 higher, i.e. [−0.052, +0.067]); "about a fifth of runs" becomes 22% (90 of 408). Results section, tables and figure keep proportions.
- **Title block** and **Appendix F**: v0.13.4.

## Draft v0.13.3 (10 December 2026)

At the author's request: the introduction's paragraph of three assumptions should reflect the aggregator findings that led to the harness. No result changed.

- **Introduction, second assumption**: adds "Our tests of the aggregator found both: given two seats that disagree, it followed the one listed first and showed both figures in about one reply in six, and it wrote the seats' caveats in its own words, so their wording need not survive. The harness was built in response (Section 4)." The first and third assumptions stay as stated risks; their outcomes are in the findings list.
- **Introduction, next paragraph**: "built after we tested what the aggregator does with its seats' text and found that it settles their disagreements without saying so (Section 4)" becomes "built in response to those behaviors of the aggregator", so it is not said twice.
- **Title block** and **Appendix F**: v0.13.3.

## Draft v0.13.2 (10 December 2026)

At the author's request: the introduction's paragraph on the gap and the control was "a bit awkward in its wording". No result changed.

- **Introduction, third paragraph**: "That comparison is the question of this paper, and it is the one a builder ... needs answered: if the aggregator model, told to act as ..., does as well in the seats, ... Role-prompted seats keep the council's structure and prompts and replace each domain model with the aggregator model" becomes "This paper makes that comparison, because it is the one a builder of an industry council needs. In the control, each seat keeps its prompt and its place in the council, but the aggregator model plays it, told to act as a healthcare, legal or finance analyst. If the control does as well, the fine-tuned models add components to run and maintain, and nothing to the answer."
- **Title block** and **Appendix F**: v0.13.2.

## Draft v0.13.1 (10 December 2026)

At the author's request: the abstract "has too much data and should be summarized into key findings", and the aggregator behaviors that prompted the harness should be summarized in it; "the beginning is quite nice". Minor versions (v0.13.x) are used for this round of critiques. No result changed. 18 pages.

- **Abstract**: the opening (the industry council, earlier systems, the gap, the seats and the benchmark) is kept, without "in two registered tests" there. New middle: the four behaviors found before the comparison (follows the first-listed of two disagreeing seats and seldom shows both figures; rewrites seats' caveats in its own words; adds whichever estimate phrase it is told to use; a re-asked seat sometimes invents legal authority), the harness built with a part for each, and the two settings of the comparison. The results become four findings without intervals or accuracies: not shown to differ in either registered test, no field advantage; drafts set aside in about a fifth of pipeline runs; fewer tokens but less field vocabulary; the harness about ten points below the role-prompted pipeline with either seat, a vote of four gaining about as much. Removed from the abstract (still in the introduction and results): 0.512 vs 0.566 and 0.463 vs 0.456 with intervals, one run in 37, time and length in the harness, the one-line answer and the open-question carry rate. The misquote behavior (no harness part needed) is not in the abstract.
- **Title block**: "Draft v0.13.1, December 2026. Supersedes v0.13."
- **Appendix F**: a v0.13.1 sentence.

## Draft v0.13 (7 December 2026)

At the author's request ("Yes, draft v0.13"), applying the third internal review (`docs/reviews/BOARD_REVIEW_2026-12-07.md`; checks in `bench/analysis/board_review/2026-12-07/`). No registered result changed. 18 pages.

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

At the author's request ("Yes, apply them"): the corrections of `docs/reviews/PAPER_AUDIT_2026-12-03.md`, an audit of v0.9 against the project log. No new model calls and no new analysis; every changed figure comes from an existing record or check script. 14 pages.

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

Made after the second internal review, `docs/reviews/BOARD_REVIEW_2026-11-08.md` (outcome: minor corrections). No new runs.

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

Rewrite after the first review, `docs/reviews/BOARD_REVIEW_2026-10-01.md`.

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

