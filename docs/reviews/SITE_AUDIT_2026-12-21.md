# Site audit, 2026-12-21: accessibility (WCAG 2.2 AA) and plain language

What was checked: the working copy of `docs/ledger_explorer/template.html` and
`viewer_data.js/.css`, including the uncommitted landing page. The built
`site_v3/index.html` was run locally and checked in a browser. Colours were
measured with the WCAG contrast formula, light and dark themes. The paper PDF
was checked for tagging.

What was not checked: a pass with a real screen reader (VoiceOver, NVDA), an
automated scanner (axe, WAVE), and Windows High Contrast mode. Even with every
fix below applied, "100% WCAG 2.2" needs one manual screen-reader pass to
confirm it.

**Verdict.** The site does not yet meet WCAG 2.2 AA. There are 14 failures. Most
are small fixes in the template. Two take more work: the clickable table rows,
and the untagged PDF. The landing page reads well, but it is missing three of
the paper's four findings, and it uses words the rest of the site has
replaced.

**Status (2026-12-21, later the same day).** Applied in `template.html`,
`viewer_data.js` and `viewer_data.css`, and `site_v3/` rebuilt: A1–A13 and
every "should fix" item. Checked in the browser: landmarks, titles and focus on
every view; the glossary pop-up and the tabs by keyboard; data-explorer rows,
paging and record views; the status messages; both themes. A14 was then fixed: the paper is
now a tagged PDF 2.0 (PDF/UA-2) built with LuaLaTeX, with alt text, table
header cells and MathML (see `docs/PAPER_CHANGELOG.md`). Part 2 (L1–L4) was
applied as proposed. Afterwards, at the author's request, the whole site
switched to the paper's terms (aggregator, seat, harness, list of
disagreements, caveat list), which replaces L2's "editor" proposal.
Still open: a check with a PDF/UA validator (PAC or veraPDF), and the
screen-reader pass.

---

## Part 1. Accessibility

### Failures (must fix for AA)

| # | WCAG | Where | Problem | Fix |
|---|---|---|---|---|
| A1 | 1.4.3 Contrast | Light theme, site-wide | `--ink-3` (#737D82) is used for small grey text and fails everywhere: 3.81:1 on the page, 4.21:1 on cards, 3.57:1 in table headers. This includes the search placeholder, the counts, stat labels, footer, field labels and the harness figure labels. | Set light `--ink-3` to **#5C666B**. That gives 5.3:1 on the page, 5.9:1 on cards and 5.0:1 in table headers. |
| A2 | 1.4.3 Contrast | Light theme: outcome chips, `.kind`, notices | Chip text on its own tint is just under 4.5:1: held 4.29, failed 4.36, too close to call 4.30, stopped 4.23. The amber notices are 4.41. | Darken the light text colours: `--ok` #256B41, `--bad` #9E3A33, `--ne` #755812, `--neutral` #586066, `--amber` #7D5410. Each reaches 5.0:1 or more on its tint. |
| A3 | 1.4.3 Contrast | Dark theme | `--ink-3` on `--surface-2` (table headers) is 4.47:1. Grey text on a hovered or selected row is 3.9:1. | Set dark `--ink-3` to **#8F9A9E**: 5.2:1 on headers, 4.55:1 on selected rows. |
| A4 | 1.4.11 Non-text contrast | Search boxes, selects, filter chips, nav buttons | Control borders use `--line-2`, at 1.5 to 1.7:1. A low-vision reader cannot see where a search box is. | Add a `--control` border colour for form controls and buttons only: light **#7E878C** (3.3:1), dark **#66757B** (3.5:1). Keep `--line-2` for decorative rules. |
| A5 | 1.4.1 Use of colour, 1.1.1 | Cell list, "Expectations" column | Each square's meaning is shown only by colour: green, red, amber or dashed. Screen readers get nothing (the label is in `title`, which they mostly skip). The dashed "not graded" square and the "never run" bar segment are also 1.7:1. | Add hidden text to each square (`<span class="sr-only">P70.1: didn't hold up</span>`). Give each outcome a shape as well as a colour (✓ ✕ ~ –). Darken the dashed border to `--control`. |
| A6 | 2.4.1 Bypass blocks, 1.3.1 | Every view except the landing page | Only the landing page has `<main>`. There is no skip link anywhere. | Wrap every view in `<main id="main" tabindex="-1">` and add a "Skip to content" link as the first item in the body. |
| A7 | 2.4.2 Page titled | All views | Every view is titled "Council of Experts", so browser history, tabs and screen-reader page announcements cannot tell them apart. | Set `document.title` in `render()`, for example "Cell 70: Do industry models… · Council of Experts". |
| A8 | 2.4.3 Focus order | All in-site navigation | After a link is followed, the page is redrawn and focus falls to `<body>`. Keyboard users start over from the top, and screen-reader users are not told the page changed. | After each render, move focus to the new `<h1>` (give it `tabindex="-1"`). Also restore focus to the clicked row when returning to the list. |
| A9 | 4.1.3 Status messages | `#app` wrapper | `aria-live="polite"` is on the whole app. Every redraw is queued to be read out: each keystroke in search, each filter click, each page change. | Remove it from `#app`. Put a small `role="status"` element on the result counts ("Showing 12 of 77", "40 of 544"). |
| A10 | 4.1.2 Name, role, value; 2.1.1 Keyboard | Cell list rows; data-explorer rows | Rows are clickable `<tr tabindex="0">` with no role or name. A screen reader announces a table row, not a link. In the judgments and analysis view, rows have no `tabindex` at all, so the keyboard cannot open them. | Put a real `<a href="#cell/…">` around the title in each row and keep the whole-row click as an extra. In the data explorer, use a `<button>` in the first cell of each row. |
| A11 | 2.1.1 Keyboard, 4.1.2 | Glossary pop-ups (dotted-underline words) | The pop-up is added at the end of `<body>`, and focus stays on the word. "See it in the glossary" and "Close" can only be reached by tabbing through the whole page, and the pop-up closes as soon as focus leaves the word. A screen reader is never moved to the definition. (Checked in the browser.) | When the pop-up opens, move focus into it (to the definition, `tabindex="-1"`). Or insert it directly after the word in the page. Escape already closes it and returns focus, which is right. |
| A12 | 1.3.1, 3.3.2 Labels | Data explorer search boxes | They have a placeholder but no label, so screen readers announce "search, edit text" with no purpose. | Add `aria-label` ("Search these records") or a visible label. |
| A13 | 2.4.11 Focus not obscured (new in 2.2) | Cell list (sticky filter bar); landing page (fixed "Pause background" button) | When tabbing backwards, the focused row can end up hidden under the sticky filter bar. On the landing page the fixed button can cover a focused link at the bottom right. | Add `scroll-padding-top` equal to the sticky bar's height on the list view, and `scroll-padding-bottom: 72px` on the landing page. |
| A14 | 1.3.1, 2.4.2, 3.1.1 (PDF) | `paper/paper.pdf` | The PDF is **untagged**: no structure, no reading order for the two columns, no document title, no language (`pdfinfo`: Tagged: no). Screen readers read it as one flat stream and may mix the columns. | Compile with LuaLaTeX and `\DocumentMetadata{lang=en-US, pdfstandard=ua-2, testphase=latest}`, then set `pdftitle` in hyperref. XeLaTeX (the current engine) cannot tag. The other route is an HTML version of the paper on the site, which would also read better on phones. |

### Should fix (not strict failures, but they trip people up)

- **Tabs on cell pages** (Explanation / Data) have `role="tab"` but no
  `aria-controls`, no `role="tabpanel"` and no arrow-key support. Either finish
  the ARIA tab pattern or remove the roles and use `aria-pressed` buttons.
- **`aria-selected` on plain buttons and table rows** (data-explorer sources
  list, judgments rows) is not valid ARIA there. Use `aria-current="true"`.
- **A button inside `<summary>`** ("Plain text" / "Formatted" in the data
  explorer) is nested interactive content. Screen readers announce it
  inconsistently. Move it into the panel body.
- **The Escape key anywhere goes to the cell list.** A screen-reader user who
  presses Escape to leave a mode loses their place. Limit it to closing pop-ups.
- **The harness figure's text alternative** is one sentence. The figure carries
  about 25 measured values. Add a "Text version" disclosure under the figure
  listing each box and label, and point `aria-describedby` at it.
- **Heading levels**: cell pages jump from h2 to h4 (the right-hand rail boxes),
  and the harness page gets a second h1 from the embedded design document.
  Lower the rail headings to h3, and shift the embedded markdown headings down
  two levels.
- **Ambiguous link text**: "Study" (harness page) and "Previous study" / "Next
  study" do not say which study. Add the title, visibly or with `aria-label`.
- **"Council" in the brand name is turned into a glossary button** in the
  landing-page lead ("<u>Council</u> of Experts puts…"). Exclude the project
  name from glossary matching.

### Already passing

`lang="en"`; zoom not blocked; no horizontal scrolling at narrow widths (data
tables and the figure scroll inside their own boxes, which is allowed); a
visible 2px focus ring with 5.6:1 contrast or better; reduced-motion respected
and the moving background has a pause button (2.2.2); the scroll-in sections
keep all text in the page; filter chips use `aria-pressed`; nav uses
`aria-current`; the PDF frame has a title; the org chart is a real list; small
targets pass 2.5.8 through the spacing exception; dark theme text contrast,
apart from A3.

---

## Part 2. Language on the landing page

**Who it is for.** The site's own style guide
(`docs/ledger_explorer/plain/STYLE_GUIDE.md`) describes the reader as a
curious, intelligent non-scientist who knows what AI models are but not
statistics or the project's nicknames. The landing page should be the lead-in
for that reader. The paper is the technical deep dive, and the cell explorer
is the full record.

**Readability now** (Flesch–Kincaid grade): hero 11.1, "The idea" 11.0, "The
council" 8.1, "The key finding" 6.7. The cell list intro is 14.1, at 27 words
per sentence. A grade of 9 to 10 suits a general reader of science writing.
The hero and "The idea" need only small trims. The bigger problems are what
the page leaves out and the words it uses.

### L1. The page tells one finding of four, and not the first one

The paper has four findings: (1) the industry models were not shown to answer
better, (2) the lead model often set their answers aside, (3) they made the
council cheaper, (4) the safeguards hurt accuracy. The landing page headlines
(3) as "The key finding". It mentions (1) only in a supporting sentence, and
(2) and (4) not at all. A reader leaves thinking the study found a win. Those
two missing findings are also the best story for this reader, because they
pay off the page's own C-suite analogy: the executive who doesn't listen to
its advisers.

**Proposed replacement for the "key finding" section:**

> **What we found**
>
> **The specialists did not give better answers.** In both versions of the
> council, accuracy with the industry models was not shown to differ from
> accuracy with the general model playing each role. No field showed an
> advantage.
>
> **The executive often went its own way.** In about a fifth of plain runs,
> the final answer matched none of the answers its specialists gave.
>
> **The specialists made the council cheaper.** With the industry models in
> the seats, the council with checks used 40% fewer tokens (the word pieces
> models read and write) and took 27% less time. The plain council saved 22%
> of tokens and no time.
>
> **The safeguards backfired.** The extra checks we built to fix the
> executive's habits lowered accuracy. With either kind of specialist, the
> council with checks scored below the plain council with role-played
> specialists.
>
> *What it means:* a specialist model has to earn its seat against the general
> model it would replace. Here it earned it on cost, not on accuracy. Even the
> leanest council used about three times the tokens of a single answer.

(All figures are from the paper's abstract, Table "tokens" and the
Recommendations section. No judge-scored results are used.)

### L2. Words that clash with the rest of the site

| On the landing page | Elsewhere on the site | Proposal |
|---|---|---|
| "lead aggregator" | "editor" (glossary, cell pages, data explorer) | Use **"the editor"** throughout, or **"the executive"** to keep the analogy. Add "(the paper calls it the aggregator)" once. |
| "seat" | "specialist" (glossary term; "seat" is listed as the notebook's word) | Keep "seat" for the metaphor, but define it once: "each specialist holds a seat". |
| "full system" / "plain version" (undefined) | "rebuilt system", "the harness", "plain pipeline" | Define both in one sentence in "The council" section (see L3). Then use "with checks" / "plain" on this page. |
| "tokens" (undefined) | glossary "Token" | Define in passing: "tokens (the word pieces models read and write)". |
| "fine-tuned" (undefined) | glossary "Fine-tuning" | "given extra training on one field's texts" on first use. |
| "gpt-oss:20b" (a software tag) | "gpt-oss-20B" in the glossary | "gpt-oss-20b, an open model from OpenAI". |
| "Explore the cells", nav "All cells" | "cell" is lab jargon to a new reader | Button: **"Browse every experiment"**. Nav: **"Experiments"**. Keep "cell" inside the explorer, where the glossary defines it. |

### L3. Smaller wording changes

- **Hero lead** (grade 11 → about 9):
  > Council of Experts gives three AI models, each trained for one field
  > (healthcare, law or finance), a seat as advisers to one general model,
  > which weighs their advice and writes the answer. We tested whether this
  > council answers better than the general model playing all three roles
  > itself.
- **"The council" section:** add the comparison design and the test set in
  two sentences, which gives the page its scientific grounding:
  > We ran each council two ways: plain (ask, answer, combine) and with extra
  > checks we built along the way. All of them answered the same 136
  > multiple-choice questions on law, health and business from MMLU-Pro, a
  > public test used across AI research, three times each.
- **"The idea":** "the chief financial officer" → "the finance chief" and "each
  secretary answerable for one department" → "each secretary in charge of one
  department". The analogy itself works and should stay.
- **"Go deeper":** say what each destination is for: "The paper has the
  methods, the statistics and our six recommendations. The experiment explorer
  has every test we planned: what we expected, what happened, and the saved
  model runs."
- **Page description** (`<meta name="description">` in `build.py`): it still
  describes the explorer. Proposed: "Do AI models trained for healthcare, law
  and finance make a better advisory council than one general model playing
  every role? An independent study, its findings, and every experiment behind
  them."

### L4. The cell list intro (`#cells`)

It is grade 14 with 27-word sentences, and "The paper now asks one question"
is a process sentence. Now that the landing page carries the story, cut this
intro to two sentences about the list itself:

> Each row is one experiment ("cell"). Before it ran, we wrote down what we
> expected and what would prove us wrong. Afterwards we wrote down what
> happened, mistakes included. Open a row for the full record and the saved
> model runs.

---

## Suggested order of work

1. Template-only accessibility fixes A1–A13 and the "should fix" list (one
   session; rebuild `site_v3/`).
2. Landing-page and description wording (L1–L4), after the author approves
   the text.
3. Tagged PDF (A14): switch the paper build to LuaLaTeX with
   `\DocumentMetadata`, and check the result with a PDF/UA checker (PAC 2024
   or veraPDF).
4. One VoiceOver pass over the landing page, a cell page, the data tab and the
   glossary to confirm.
