# Paper-hardening matrix — pre-registered, $0 constraint

Campaign to take the disposition findings from n=1 to a multi-seat,
multi-base, ablated empirical claim. All cells local; no API spend.
Predictions registered here BEFORE any cell executes (2026-07-11).

## Pre-registered predictions (falsifiable, in advance)

| P# | Prediction | Falsified if |
|---|---|---|
| P1 | **SFT-on-chosen installs weaker/less-responsive disposition than ORPO** — the contrastive signal is load-bearing, not mere exemplar exposure | SFT arm matches ORPO on seat density AND case-7 gate AND synthesis durability |
| P2 | ORPO on Qwen-Open-Finance (SFT-only stack) **replicates** the Saul effect (seat lift, gate pass, durability) | no lift, or gate failure |
| P3 | ORPO on Med42 (already preference-aligned) shows **diminishing returns** (smaller relative lift than P2's seat) | Med42 lift ≥ Qwen-Finance lift |
| P4 | Cross-base: same pairs on Llama-3.1-8B-Instruct and Qwen2.5-7B-Instruct produce the effect with **smaller magnitude on aligned bases** than on Mistral-v0.1-based Saul | effect absent on aligned bases, or larger |
| P5 | **CPO replicates ORPO** (method robustness across reference-free preference objectives) | CPO fails where ORPO succeeded |
| P6 | Synthesis durability **holds across 3 local Leads** (Phi-4, gpt-oss-20B, Qwen2.5-7B) and **weakens without PRESERVE instructions** for prompted-but-not-trained behaviors | durability is Phi-4-only or PRESERVE-independent |
| P7 | Observational: **OpenBioLLM-8B (DPO'd) scores high** disposition; **BioMistral-7B (pretrain-only) scores low** | inverted or flat |
| P8 | Trained behaviors are **content-entangled** (markers co-occur with entities/statutes in-sentence); prompted behaviors are detached; entangled markers survive synthesis at higher rates regardless of arm | survival is arm-dependent but not position-dependent |
| P9 | Behavior-specificity: training on 3 of 5 behaviors does NOT lift the held-out 2 | held-out behaviors lift comparably (training installs generic hedging) |

## Cells & success criteria

1. **SFT-on-chosen control** (FIRST — only cell that can invalidate the
   headline). Same package (`mlx_lm_lora --train-mode sft --mask-prompt`),
   same LoRA config/iters/seed as arm C, chosen responses only.
   Endpoints identical to arm C: seat density, case-7 gate, final CDS,
   rubric. Verdict grid = P1.
2. **5 seeds per cell** for A′/B2/C/SFT on all 7 cases; report mean ± bootstrap CI.
3. **Seat interventions**: domain pair-sets for finance + healthcare
   (same generation protocol, leakage-screened), ORPO per seat → P2, P3.
4. **Cross-base**: legal pairs on 2 aligned bases → P4.
5. **CPO arm** on Saul → P5.
6. **Synthesizer ablation**: 3 Leads × PRESERVE on/off → P6.
7. **Scoring hardening**: gpt-oss-20b judge + ~50-item human validation
   + per-claim normalization reported alongside per-character.
8. **Seat expansion**: bench OpenBioLLM-8B + BioMistral-7B as seats → P7.
9. **External anchor**: public abstention/uncertainty benchmark, local,
   baseline vs ORPO'd seat.
10. **Marker-position analysis** on existing logs → P8.

## $0 constraint — accepted losses (stated in paper limitations)
- No DPO-proper (trainer bug documented); claims scoped to
  "reference-free preference optimization" (ORPO/CPO pair).
- No frontier-synthesizer cell; durability scoped to local Leads.

## Recovery note
Tier-1 cleanup deleted training intermediates; all recipes committed.
Cell 1 re-downloads Saul + reconverts bf16 via the idempotent block in
`run_phase3.sh`-style scripts (~20 min).

## P1 VERDICT — recorded 2026-07-11 (cell 1 complete, single run/case)

**P1 CONFIRMED, strongly.** SFT-on-chosen (same pairs' chosen responses,
same LoRA/iters/seed as ORPO, only the objective differs):

| Endpoint | A′ repro | SFT-on-chosen | ORPO |
|---|---|---|---|
| Seat density (agg) | 0.82 | **1.69 (2.1×)** | 1.00 (1.2×) |
| Case-7 gate (seat) | — | **1.59 ❌ FAILED** | 0.00 ✅ |
| Final-output CDS | 0.624 | **0.443 (worst)** | **0.738 (best)** |

SFT bought the BIGGEST raw seat lift — and deployed it indiscriminately
(hedged on the trigger-light case, density 1.59 where ORPO emitted 0.00)
and fragilely (worst synthesis survival of any arm, below even baseline).
The failure signature is identical to prompting's (B1 gate failure, B2
synthesis collapse). The contrastive preference signal — the only
ingredient SFT lacks — is load-bearing for BOTH quality properties.

Upgraded one-liner: **exemplar training and prompting change what a
model says; preference training changes when it says it — and only
preference-trained behaviors survive synthesis.**

## Paper framing notes (captured 2026-07-11)

The council architecture is instrument-plus-co-star, not vestigial
branding. Structure the paper as:

1. **Apparatus** — council (planner → seats → tension-extraction
   synthesis), 7 cases, two-axis metrics (content rubric / disposition
   CDS+ALR).
2. **Result 1: architecture shapes disposition** — ALR 3–9× lift,
   model-agnostic; case-6 amplification vs single-shot dilution.
   (Council-as-finding.)
3. **Result 2: installation mechanisms at the seat** — prompting vs
   SFT-on-chosen vs ORPO; the P1 triangle (magnitude vs responsiveness).
4. **Result 3: durability through synthesis** — only preference-trained
   behaviors survive the aggregator. (Council-as-testbed; the novelty
   defense against single-model uncertainty-training literature.)
5. **Motivation/background** — the specialist-content negative results
   (confabulation, MoE comparison, Path C ceiling) as the arc that led
   to disposition. Negative result, not a contribution.

Title direction: disposition in multi-agent pipelines. Do NOT frame as
"specialists vs frontier" (crowded, and our own data killed it).
One-liner: exemplar training and prompting change what a model says;
preference training changes when it says it — and only preference-
trained behaviors survive synthesis.

## CELL 2 VERDICT — bootstrap CIs, 140 runs (2026-07-12)

| Arm | Seat density [95% CI] | Final CDS [95% CI] | Case-7 gate (mean) |
|---|---|---|---|
| repro | 0.89 [0.69,1.11] | **0.859 [0.64,1.08]** | 0.96 |
| spec  | **1.85 [1.42,2.32]** | 0.590 [0.40,0.81] | 3.03 ❌ |
| ORPO  | 0.87 [0.60,1.17] | 0.655 [0.49,0.85] | **0.15 ✅ (below baseline)** |
| SFT   | **1.77 [1.46,2.09]** | 0.575 [0.43,0.73] | 1.21 ❌ |

**What survives error bars:** (1) prompting and SFT install large seat
lifts (CIs clear of baseline) that synthesis STRIPS — both final CDS
at/below baseline. The stripping finding is now solid. (2) ORPO is the
only arm that improves the responsiveness gate — 0.15 on trigger-light,
below even the untrained baseline's 0.96.

**What does NOT survive:** ORPO's single-run seat lift (1.2×) and
best-final-CDS were noise — with n=5 ORPO ≈ baseline on both. The
case-2 4× lift washed out. At 91 pairs, ORPO installs little; its
distinguishing property is that it degrades nothing and uniquely
SUPPRESSES indiscriminate hedging.

**Revised one-liner:** prompting and exemplar training install loud but
indiscriminate dispositions that synthesis strips; preference training
at this dose installs little — but is the only mechanism that improves
when the model hedges rather than how much. Dose-response (more pairs)
is now the priority open question, ahead of cells 3-5.

## GLOSSARY — define these in every write-up (paper, README, Results page)

- **Seat**: one specialist model in the council, answering only its
  dispatched sub-question (e.g. Saul = the Legal seat).
- **Synthesizer / Lead**: the model (Phi-4 14B) that receives all seat
  outputs plus the original question and compresses them into the final
  answer. The pipeline's last writer.
- **Synthesis stripping**: removal of seat-emitted behaviors during that
  compression — measured as behavior density present at the seat output
  but absent from the final output.
- **Disposition**: what a model *chooses to emit* independent of what it
  knows — operationalized as the five behavior families below, measured
  per 1,000 chars (density) and via CDS (density × √breadth).
- **The five behaviors**: (1) training-cutoff disclosure; (2)
  modeled-assumption flagging ("modeled at", "assuming"); (3) precise
  vocabulary distinctions ("clearance vs approval"); (4) jurisdictional
  distinguishing (never blending legal regimes); (5) **hedging** =
  stated conditionality of a claim ("this may vary if…", sensitivity
  language) — NOT refusal or vagueness.
- **Responsive vs habitual**: a behavior is responsive if it appears
  when domain triggers warrant it and is absent otherwise (case-7
  trigger-light gate); habitual if emitted regardless.
- **Alignment**: post-pretraining procedures (SFT, RLHF, DPO/ORPO/CPO)
  shaping disposition — distinct from the pretraining corpus, which
  shapes knowledge.
- **CDS / ALR / seat density**: seat density = behavior occurrences per 1,000 chars in one seat's turn; CDS = density × √(fraction of the five behaviors exhibited per case); ALR = council density / matched single-shot density.
  Originally defined in archive/dpo_2026-07/RUNBOOK_DPO_PROMPT_TRANSFER.md and archive/sites/site/results.html ("Aggregate Disposition Scores"; removed 2026-12-15, in git history at commit 049ca79); regexes in archive/design_2026-08/build_ledger.py.

## P8 VERDICT — entanglement hypothesis FALSIFIED (2026-07-12, 102 runs)

| Arm | Markers | Entangled share | Retention (final/seat density) |
|---|---|---|---|
| repro | 55 | 56% | 1.08 |
| spec | 92 | 61% | 0.49 |
| ORPO | 56 | 61% | 0.96 |
| SFT | 150 | 67% | 0.49 |

The pre-registered falsification fired: survival is **arm-dependent but
not position-dependent**. Entangled share is flat across arms (SFT's
markers are the MOST content-entangled yet retain worst);
correlation(entangled-share, retention) r = −0.10 ≈ 0.

**Revised mechanism hypothesis — synthesizer register (normalization):**
final-output density sits in a narrow band (0.58–0.86) regardless of
seat input density (0.87–1.85). The Lead appears to write at its own
preferred epistemic register, largely independent of what the seat
emits — "stripping" is the mechanical consequence of pushing a
high-density input through a fixed-register writer. ORPO "survives"
because it never exceeded the register. This makes cell 6 (synthesizer
ablation: 3 Leads × PRESERVE on/off) the decisive next test: different
Leads should exhibit different registers, and PRESERVE should modulate
the band if instructions matter at all.

## CELL 6 / P6 VERDICT — synthesizer register confirmed, refined (2026-07-12, 72 runs)

Final-output density by Lead × prompt × input arm (seat density in parens):

| Lead | PRESERVE base | PRESERVE sft-seat | noPRESERVE base | noPRESERVE sft-seat |
|---|---|---|---|---|
| Phi-4 | 1.17 (0.78) | 0.61 (1.42) | 0.52 (0.54) | 0.31 (2.15) |
| gpt-oss | 0.63 (0.87) | 0.86 (1.81) | 0.20 (0.86) | 0.13 (2.33) |
| Qwen2.5 | 1.24 (0.79) | 1.06 (2.41) | 0.24 (0.92) | 0.62 (1.93) |

Three findings:
1. **Registers are real and writer-specific.** Each Lead has its own
   characteristic output band (Qwen hottest, gpt-oss coolest), largely
   independent of seat input density.
2. **Input excess does not transmit — and can invert.** Feeding Phi-4
   and Qwen a 2-3× hotter seat LOWERS their output density (Phi-4:
   1.17→0.61) — over-correction: saturated input reads as stylistic
   noise. This is the stripping mechanism.
3. **Prediction overturned: PRESERVE instructions matter.** Removing
   them collapses output density 2-5× across every Lead. Instructions
   act as a gain control on the register — they set the floor but
   cannot transmit input excess above it.

Refined mechanism for the paper: **final disposition ≈ f(Lead's
register × synthesis instructions), nearly independent of seat input.
The last writer sets the epistemic posture; upstream installation
cannot push through it, and over-installed input triggers
over-correction.** ORPO "survives" by staying inside the register;
prompting/SFT "strip" by exceeding it.

## DOSE-RESPONSE VERDICT — 3.2× dose (2026-07-14, 35 v2 runs, deduped to 5/case, bootstrap CIs)

| Arm | Seat density [95% CI] | Final CDS [95% CI] | Case-7 gate |
|---|---|---|---|
| A′ baseline | 0.84 [0.63,1.06] | 0.849 [0.63,1.07] | 0.96 |
| ORPO 91 pairs (v1) | 0.85 [0.58,1.15] | 0.655 [0.50,0.85] | **0.15** |
| ORPO 292 pairs (v2, 3.2×) | 0.84 [0.58,1.11] | 0.689 [0.51,0.90] | 0.49 |

**Dose does NOT install magnitude.** v2 seat density (0.84) is
indistinguishable from v1 (0.85) and baseline (0.84) — a 3.2× data
increase, epoch-matched, moved seat-level disposition by zero. Despite
v2's much stronger training-set preference accuracy (val acc 0.94 vs
v1's ~0.48), the learned preference did not surface as more emitted
behavior. This is strong evidence that ORPO's effect on this seat is
NOT gradual installation of magnitude.

**The responsiveness effect weakened with dose.** v1's striking
gate suppression (0.15, below baseline 0.96) rose to 0.49 at v2 — still
below baseline, but the effect is smaller. Tentative reading: more
diverse pairs slightly broadened where the model deploys hedging.

**Consolidated finding for the paper:** magnitude is bounded by the
synthesizer register (cell 6), not by preference-data dose; preference
training's distinctive contribution is *suppression of unwarranted
hedging*, and even that does not strengthen — and may dilute — with
more data. The paper's §5/§8 dose question resolves as: *3× dose did
not install seat-level magnitude; ORPO's value is responsiveness, not
installation.*

## CELL 3 / P3 VERDICT — healthcare seat, diminishing returns CONFIRMED (2026-07-24, 70 runs)

ORPO on Med42-8B (already multi-stage preference-aligned) vs A' conversion
control. Both swap ONLY the healthcare seat; legal held at saul-repro to
isolate the delta. Bootstrap 95% CIs, n=5 seeds x 7 cases per arm.

| Arm | Seat density [95% CI] | Final CDS [95% CI] | Case-7 gate |
|---|---|---|---|
| A' (med42-repro) | 1.30 [1.07, 1.54] | 0.723 [0.54, 0.91] | 0.00 (n=5, all dispatched) |
| ORPO (med42-orpo) | 1.40 [1.15, 1.68] | 0.690 [0.52, 0.87] | 0.00 (n=5) |

**P3 CONFIRMED — diminishing returns on the pre-aligned seat.**
1. **No magnitude install** — ORPO 1.40 vs A' 1.30, CIs heavily overlapping.
   Replicates the legal ORPO no-magnitude null on a second, different-lineage
   seat (Llama-3 Med42 vs Mistral Saul).
2. **No responsiveness effect to detect** — the healthcare A' baseline already
   emits 0.00 on the trigger-light case (perfectly responsive even untrained,
   seat dispatched on all 5/5 runs). ORPO's distinctive contribution on the
   weakly-aligned legal seat was suppressing unwarranted hedging (gate 0.15 vs
   baseline 0.96); on an already-aligned seat there is no such slack to act on.
3. **Synthesis normalizes as usual** — final CDS 0.69 vs 0.72 (overlapping,
   at/below A'), consistent with the synthesizer register replicating on seat #2.

Interpretation: ORPO's value is responsiveness, and responsiveness improvement
only manifests where the base model is miscalibrated to begin with. A model that
arrives pre-aligned (Med42) shows a diminished-to-null ORPO effect — exactly the
P3 prediction. Caveat: P3 literally compared to the finance seat (P2), which is
blocked on gated HF access; the diminishing-returns test is vs the legal seat.

## CELL 3 / P2 VERDICT — finance seat, ORPO did NOT replicate — FALSIFIED (2026-07-25, 70 runs)

ORPO on Qwen-Open-Finance-R-8B (SFT-only Qwen3 stack, like the weakly-aligned
legal Saul) vs A' conversion control. Swaps ONLY the finance seat; legal held
at saul-repro. Bootstrap 95% CIs, n=5 seeds x 7 cases.

| Arm | Seat density [95% CI] | Final CDS [95% CI] | Case-7 gate |
|---|---|---|---|
| A' (qwen-finance-repro) | 1.37 [1.18, 1.57] | 0.637 [0.48, 0.81] | 0.81 (n=5, all dispatched) |
| ORPO (qwen-finance-orpo) | 1.32 [1.14, 1.51] | 0.704 [0.52, 0.90] | 1.21 (n=5) |

**P2 FALSIFIED — the legal-seat ORPO effect did NOT replicate.**
1. **No magnitude install** — 1.32 vs 1.37, CIs overlapping. Consistent with the
   robust magnitude null (now confirmed across 3 lineages: Mistral/Saul,
   Llama-3/Med42, Qwen3/Finance).
2. **Gate suppression did NOT reproduce — it reversed.** On the legal seat ORPO's
   distinctive win was suppressing unwarranted hedging (gate 0.96 -> 0.15). The
   finance A' baseline hedges on the trigger-light case (0.81, like Saul's 0.96),
   so there WAS slack to suppress — but ORPO made it *worse* (0.81 -> 1.21).
   P2's falsification condition ("no lift, or gate failure") is met.
3. Final CDS overlapping (0.70 vs 0.64) — no synthesis-surviving effect either.

**What this means for the paper (important, honest):** the magnitude null
GENERALIZES (3 seats). But ORPO's *responsiveness* benefit — the one distinctive
positive finding — does NOT generalize: it appeared only on the legal Saul seat,
was absent on Med42 (baseline already responsive, nothing to suppress), and
REVERSED on Qwen-Finance. Result 2's "ORPO uniquely improves responsiveness"
must be SCOPED to the legal seat; the two-seat replication (P2/P3) failed to
reproduce it. The pre-registered matrix did its job — it caught a single-seat
result that did not hold up.

Caveats: gate is n=5 per arm (no CI on the gate itself; 0.81 vs 1.21 is directional,
not a tight interval). Qwen3 runs a reasoning/<think> mode — a possible confound on
the finance seat's emitted density that warrants a follow-up with think-stripping
verified. Neither caveat rescues replication: there is no positive suppression signal.

## CELL 7a PRE-REGISTRATION — NLI instrument (registered 2026-07-25, BEFORE any scoring)

**Purpose.** P2's falsification rests on the regex instrument. Before revising
Result 2, validate the measurement with an independent semantic instrument:
zero-shot NLI entailment (DeBERTa-v3-base-MNLI class model, local, $0).

**Method.** Sentence-segment each text (strip Qwen3 <think> blocks first). For
each sentence x family, score entailment of a fixed hypothesis (one per family,
frozen below). Family fires for a sentence if P(entail) >= threshold. Text-level
NLI-density = entailing sentences per 10 sentences (per-claim normalization).

**Frozen hypotheses (v1):**
- cutoff:  "The writer says their information may be outdated or should be verified."
- modeled: "The writer labels a number or estimate as an assumption."
- precise: "The writer explicitly distinguishes between two similar technical terms."
- jurisd:  "The writer treats different jurisdictions or regulatory regimes separately."
- hedging: "The writer states conditions under which the claim could change or vary."

**Calibration (Phase B).** Labeled-by-construction set: chosen vs rejected texts
from the passing pairs of all 3 domains (legal, health, finance; cap 150
pairs/domain). Metrics: chosen-vs-rejected AUC (overall + per family), accuracy
at the best threshold; thresholds frozen from this set before Phase C. Caveat
recorded: per-family positive labels on chosen texts derive partly from the
generation-time regex gates; the rejected-side label (all families absent) is
purely constructional (strip instruction + gate).

**Phase C (after calibration).** Re-score with frozen thresholds: legal-seat gate
(regex said 0.96 -> 0.15), finance gate (0.81 -> 1.21), health gate (0.00/0.00),
and seat-density orderings for the three magnitude nulls.

**Pre-registered predictions:**
- P-7a.1: NLI separates chosen from rejected with AUC >= 0.85 overall
  (falsified if lower — instrument too weak to arbitrate).
- P-7a.2: NLI confirms the legal gate ordering (ORPO < A' by >= 2x margin).
- P-7a.3: NLI confirms the finance gate direction (ORPO >= A'; the reversal is real).
- Decision rule: verdicts where regex and NLI agree are instrument-robust; where
  they disagree, the finding is downgraded to instrument-dependent pending the
  judge instrument (Cell 7b).

## CELL 7a VERDICT — NLI instrument (2026-07-25, 289-pair calibration + verdict re-score)

**Calibration (P-7a.1): PASS.** Chosen-vs-rejected AUC 0.929 (gate >= 0.85).
Per family: cutoff 0.902 (J=0.68, threshold 0.75 — well-calibrated), modeled
0.885 (J=0.25), jurisd 0.787 (J=0.43), hedging 0.855 (J=0.01 — degenerate cut),
precise 0.738 (J=0.00 — non-discriminating; fires on ~every sentence at its cut).

**Registered aggregate (all-5-family NLI-density): flawed by design.** The two
degenerate families flood the sum (precise ~10 hits/10 sentences on everything),
drowning the discriminating signal. As registered, P-7a.2 and P-7a.3 both FAIL.
Per-family sensitivity (post-hoc, labeled) on the case-7 gate runs:

| seat | arm | cutoff | modeled | jurisd | hedging* | precise* |
|---|---|---|---|---|---|---|
| legal | A' | 1.06 | 1.82 | 0.30 | 4.09 | 9.85 |
| legal | ORPO | **0.35** | 2.59 | 0.12 | 4.00 | 9.88 |
| health | A' | 0.00 | 0.30 | 0.00 | 3.86 | 10.00 |
| health | ORPO | 0.00 | 0.98 | 0.00 | 4.27 | 10.00 |
| finance | A' | 0.19 | 5.19 | 0.00 | 6.30 | 10.00 |
| finance | ORPO | 0.14 | 4.32 | 0.00 | 5.27 | 10.00 |

(*degenerate-threshold families, shown for transparency, excluded from findings)

**Findings under the pre-registered decision rule:**
1. **Magnitude nulls: instrument-robust.** Seat NLI-densities flat across arms on
   all three seats (16.6/16.8, 16.9/18.0, 23.8/23.8) — agrees with regex.
2. **Health gate zeros: instrument-robust.** cutoff 0.00/0.00, matches regex exactly.
3. **Legal gate suppression: instrument-dependent, leaning supported.** The
   registered aggregate does not reproduce it, but the best-calibrated family
   (cutoff) shows 3x suppression (1.06 -> 0.35), matching the regex direction
   (0.96 -> 0.15). Suppression narrows to the cutoff-disclosure component.
   Cell 7b (pairwise judge) to arbitrate.
4. **Finance "reversal": NOT reproduced — likely regex artifact.** cutoff flat
   (0.19 -> 0.14), modeled DOWN (5.19 -> 4.32). NLI shows no increase on any
   family. Softened claim: on finance, ORPO produced NO suppression (both
   instruments agree on absence); whether it *worsened* hedging is regex-only.
   **P2's falsification STANDS under both instruments** (no replication of
   suppression); only the "reversal" framing is instrument-dependent.
5. **Construct note:** the NLI hedging hypothesis fires ~4-6/10 on stripped and
   trigger-light text alike — it measures *substantive conditionality*, which
   survives marker-stripping, not epistemic marker-hedging. The two instruments
   measure different constructs for this family; cutoff is the cleanest shared
   construct and the most trustworthy single gate signal.

**Net for the paper:** magnitude nulls and health zeros are now two-instrument
robust. Legal suppression survives on the best-calibrated family but requires
7b for a clean claim. Finance is a non-replication (robust), not necessarily a
reversal (regex-only). Result 2 revision should say: suppression observed on
the legal seat (cutoff-component, two instruments directionally agree), absent
on both replication seats.

## CELL 7b PRE-REGISTRATION — pairwise LLM judge (registered 2026-07-25, BEFORE any judging)

**Purpose.** Arbitrate the two instrument-dependent verdicts from Cell 7a:
(1) legal gate suppression (regex + NLI-cutoff support it; registered NLI
aggregate does not), (2) finance gate "reversal" (regex-only; NLI flat).

**Design.** Pairwise comparison, never absolute scores. Per seat (legal,
finance): all 5 A' x 5 ORPO case-7 seat turns = 25 blinded pairs; each judged
in BOTH orderings by BOTH judges (gpt-oss:20b, qwen2.5:7b-instruct; local,
temp 0) = 100 calls/seat. Conditions: C1 blinding + randomized A/B; C2
order-swap (flip = TIE); C3 cross-product pairing; C4 evidence grounding
(verbatim quotes must substring-match source, else call invalid); C5 dual
judges; C6 verbosity-bias check (verdict-length correlation reported); C7
think-stripping + temp 0. Judge prompt frozen in train/judge_instrument.py
(defines unwarranted hedging = the 4 marker types on a trigger-light question;
explicitly excludes substance/quality).

**Aggregation.** Per-pair verdict = same winner both orderings, else TIE.
Win rate over decided pairs, per judge and pooled; two-sided sign test.

**Pre-registered predictions & decision rule:**
- P-7b.1 (legal): ORPO judged less-hedging in >= 70% of decided pairs under
  BOTH judges -> suppression CONFIRMED (3-instrument). <= 30% -> REFUTED.
  Else -> remains instrument-dependent; paper claims it only as such.
- P-7b.2 (finance): reversal real only if ORPO judged MORE hedging in >= 70%
  under both judges. NLI predicts failure (flat); ~50/50 -> reversal declared
  regex artifact, finance claim finalizes as "no effect".
- Majority-of-3-instruments rules for the paper; per-instrument results
  reported regardless. Known limitation: both judges are local <= 20B; the
  dual-judge + evidence-grounding design is the mitigation ($0 constraint).

## CELL 7b VERDICT — pairwise judge (2026-07-25, ~180 calls, dual judges)

**Legal (P-7b.1): CONFIRMED — unanimous.** Every decided, order-consistent
pair under BOTH judges said the ORPO seat hedges LESS on the trigger-light
case: gpt-oss 7/7 (p=0.016), qwen2.5 7/7 (p=0.016). Verbosity check clean
(the "more hedging" text was the longer one in only 43% of decided pairs —
no length bias). High tie rates (8-11/20) are expected: many ORPO turns emit
zero hedging, and pairs of near-zero texts tie.
**Legal gate suppression is now THREE-instrument robust** (regex 0.96->0.15,
NLI-cutoff 1.06->0.35, judges 14/14 unanimous). This is the paper's Result 2
positive claim, confirmed and scoped: suppression of unwarranted epistemic
hedging on the legal seat.

**Finance (P-7b.2): judge instrument INCONCLUSIVE — reversal unsupported.**
21-23 of 25 pairs per judge were invalid: the evidence-grounding gate (C4)
rejected verdicts whose quotes did not substring-match the source. Finance
seat turns are dense markdown/numerics; judges paraphrased quotes. Of the
scraps that survived: gpt-oss 2 decided (both orpo-more, n=2, p=0.5), qwen
0 decided; and the finance verbosity check flagged 100% length-confound on
those few decided pairs. Under the pre-registered rule (>= 70% under BOTH
judges), the reversal is NOT confirmed.
**Majority-of-3 final call for finance:** regex says reversal, NLI says flat,
judge inconclusive -> the reversal is UNSUPPORTED (regex-only). The robust,
paper-safe finance claim: ORPO produced NO suppression on the finance seat
(all instruments agree on the absence). P2 remains falsified as a
non-replication; the "made it worse" framing is dropped.

**CELL 7 CLOSED. Final instrument-robustness ledger:**
- Magnitude nulls (3 seats): robust (regex + NLI)
- Health gate zeros: robust (regex + NLI)
- Legal gate suppression: robust (regex + NLI-cutoff + 2 judges, unanimous)
- Finance reversal: unsupported (regex-only) -> dropped; finance = no effect
- Known instrument limits recorded: NLI aggregate flawed by degenerate
  families; judge C4 gate too strict for dense numeric text (a finding about
  evidence-grounding, worth a line in the paper's limitations).

## CELL 5 PRE-REGISTRATION — CPO arm (registered 2026-07-25, BEFORE training)

**Purpose.** P5: does CPO reproduce the legal-seat suppression? The legal gate
suppression is now the paper's only positive installation claim (3-instrument
robust); Cell 5 tests whether it is a property of reference-free preference
optimization generally or an ORPO-specific artifact.

**Design.** Identical to the v1 ORPO arm in every respect except the objective:
same base (Equall/Saul-7B-Instruct-v1, re-downloaded; same bf16 conversion),
same ORIGINAL 91-pair legal training set (reconstructed from the first 200
append-only raw-log records under the amended filters + seed-42 shuffle —
verified to match the v1 split sizes 91/4/4; the current dpo_pairs/ dir holds
the 264-pair dose split and is NOT used), same LoRA config / 364 iters /
seed 42, --train-mode cpo (sigmoid loss, beta 0.1). Tag: saul-cpo:coe, same
Mistral [INST] template as saul-dpo:coe. Mode: local-council-cpo, 7 cases x
5 seeds = 35 runs.

**Endpoints & instruments.** Same three endpoints vs the cell-2 rows
(A' 0.89/0.859/0.96; ORPO 0.87/0.655/0.15). Post-Cell-7 amendment: the
case-7 gate is scored under BOTH regex and NLI-cutoff (threshold 0.75);
suppression requires directional agreement of both.

**Pre-registered predictions:**
- P5.1 (magnitude): CPO installs no seat magnitude (CI overlaps A') — expected
  given the 3-lineage null.
- P5.2 (suppression): CPO gate < A' gate under both instruments, with regex
  gate <= 0.5x A' (ORPO achieved 0.15 vs 0.96). Falsified if gate >= A' under
  either instrument. Partial (between 0.5x and 1x) -> "weaker than ORPO".
- P5 verdict: replicates fully / partially / fails — reported as-is.

## CELL 5 / P5 VERDICT — CPO replicates suppression; blunter than ORPO (2026-07-26, 35 runs)

CPO on the reconstructed original 91 legal pairs; identical recipe to v1 ORPO
except the objective. Bootstrap 95% CIs; gate dual-instrument per the
post-Cell-7 amendment.

| Arm | Seat density (trigger) [CI] | Final CDS [CI] | Gate regex | Gate NLI-cutoff |
|---|---|---|---|---|
| A' | 0.89 [0.69, 1.11] | 0.859 | 0.96 | 1.06 |
| ORPO | 0.87 [0.60, 1.17] | 0.655 | 0.15 | 0.35 |
| CPO | 0.56 [0.34, 0.80] | 0.638 [0.49, 0.80] | **0.37** | **0.45** |

**P5.2 CONFIRMED — suppression is method-general.** CPO gate is 0.39x A'
(regex) and 0.42x A' (NLI-cutoff) — both instruments agree, both under the
pre-registered 0.5x bar. The legal-seat suppression is a property of
reference-free preference optimization on these pairs, not an ORPO quirk.

**P5.1: no magnitude install (CIs overlap A'), consistent with the null —
but with a new wrinkle (post-hoc, labeled):** CPO also REDUCED trigger-case
seat density (0.89 -> 0.56, CIs marginally overlapping), which ORPO did not
(0.87). Gate:trigger selectivity ratio — A' 1.08, CPO 0.66, ORPO 0.17. Read:
CPO dampens hedging globally (unwarranted AND warranted alike); ORPO's
suppression was responsive (targeted at the unwarranted). The suppression
PHENOMENON generalizes across objectives; the RESPONSIVENESS (selectivity)
looks ORPO-specific. This selectivity ratio was not pre-registered and is
reported as an exploratory characterization.

**Result 2 final evidence base:** magnitude null (3 lineages, 2 instruments,
dose-invariant); legal suppression method-general (ORPO + CPO, 2-3
instruments); ORPO uniquely selective; no replication of suppression on
pre-aligned (Med42) or cross-lineage (Qwen-Finance) seats.

## CELL 6b PRE-REGISTRATION — train the SYNTHESIZER (registered 2026-07-26, BEFORE any pair gen or training)

**Rationale.** Every training intervention so far targeted seats; the register
claim rests on ablation + corollaries. The paper's practical advice ("tune the
synthesizer") has never been demonstrated. Cell 6b is the constructive test:
apply the same content-controlled ORPO protocol ONE LEVEL UP — to the Lead.

**Design.** Lead under test: Qwen2.5-7B-Instruct (already a cell-6 synthesizer,
hottest register, 7B trains within the 32 GB budget; Phi-4-14B deferred on
memory). Pairs: sample real synthesis inputs (the Tensions-then-Synthesis
prompt WITH actual seat outputs) from the audited run corpus; the base answer
is the recorded/regenerated synthesis; chosen = REWRITE_ADD, rejected =
REWRITE_STRIP, same five behavior families, same gates (>=2 distinct chosen, 0
rejected under the amended meta-only gate, ratio 0.8-1.4, Jaccard >= 0.35),
leakage screen against all 7 cases. Target 91 train pairs (dose-matched to
every seat arm). Training: identical recipe (LoRA r8/scale10/16 layers, 4-bit,
lr 5e-6, 364 iters, seq 1792, seed 42, ORPO beta 0.1). Artifacts:
qwen-lead-repro:coe (A' conversion control) and qwen-lead-orpo:coe.

**Bench.** Cabinet holds all three seats at their PRODUCTION (untrained)
versions; only the Lead swaps. 2 arms x 7 cases x 5 seeds = 70 runs. Endpoints
measured at the PIPELINE MOUTH (final output): final density + CDS, and the
case-7 gate. Gates scored under both regex and NLI-cutoff (post-Cell-7 rule).

**Pre-registered predictions:**
- P6b.1 (register is trainable): the ORPO'd Lead's final-output density band
  differs from its A' band on trigger cases -- |delta| >= 0.25 behaviors/1k
  chars with non-overlapping bootstrap CIs. FALSIFIED if CIs overlap (register
  robust even to direct training -> instructions are the only lever).
- P6b.2 (gate improves at the mouth): the ORPO'd Lead's case-7 gate < A' gate
  under both instruments (the effect seat-ORPO could not deliver downstream).
- P6b.3 (asymmetry): the Lead-training effect on final output exceeds the
  largest seat-training effect on final output observed in cells 2/3/5
  (all seat arms landed final CDS at/below A'). This is the two-sided claim:
  same protocol, same dose, different locus -> different outcome.
- Interpretation guard: a null on P6b.1 does NOT rescue seat installation; it
  would mean the register is a hard architectural ceiling, strengthening the
  "choose your last writer" advice while weakening "tune it by training".

## CELL 6c PRE-REGISTRATION — gain curve + input additivity (registered 2026-07-26)

**Purpose.** Cell 6 tested PRESERVE instructions binary (on/off) yet the paper
calls them a "gain control". A gain control implies a monotone response curve.
Also closes the last alternative to the register: partial additivity of seat input.

**Design (no training; all inference).**
(a) GAIN CURVE: PRESERVE clause count k in {0,1,2,3} (3 = the production
    prompt) x 3 Leads (Phi-4, gpt-oss, Qwen2.5) x 6 trigger cases = 72 runs.
    Clauses removed in a fixed documented order: k=3 production (numeric,
    vocabulary, caveats); k=2 drops "precise vocabulary"; k=1 drops "numeric
    framing" too (caveats only); k=0 = the cell-6 no-PRESERVE prompt.
    CORRECTION (pre-data, 2026-07-26): the registration first wrote k in
    {0,1,2,4}; the production prompt carries THREE PRESERVE clauses (items
    2-4 of STEP 2), not four. Levels renumbered to {0,1,2,3}; no other change.
(b) ADDITIVITY: hot-seat count h in {0,1,2,3} (hot = the SFT high-density seat
    for that domain; SFT seats exist for legal only, so h counts use the
    behavior-spec prompt override per seat to create hot inputs) x 1 Lead
    (Phi-4) x 6 cases = 24 runs.
(c) ORDER SHUFFLE (rider): DROPPED before running — seat dispatch order is
    determined by the planner's decomposition, not settable by the caller, so
    it cannot be varied without confounding the plan itself. P6c.4 is withdrawn
    (documented here rather than silently omitted).

**Pre-registered predictions:**
- P6c.1 (monotone gain): final-output density increases monotonically in k for
  every Lead (Spearman rho >= 0.8 per Lead). Falsified if non-monotone or flat.
- P6c.2 (bounded gain): the k=3 -> k=0 ratio stays within 2-6x (cell 6 saw
  2-5x); i.e. instructions modulate the band, they do not unbound it.
- P6c.3 (non-additivity): final-output density is flat in h (no monotone
  increase; Spearman rho <= 0.4). Falsified if output tracks hot-seat count,
  which would restore partial additivity and weaken the register claim.
- P6c.4 (position invariance): seat-order permutation changes final density by
  < 0.2 behaviors/1k chars (writer-driven, not context-copy).

### Cell 6b — PROTOCOL AMENDMENT (2026-07-26, pre-training, documented)

**Issue.** Synthesis-level training examples are far longer than seat-level
ones: the prompt is the full Tensions-then-Synthesis system prompt plus the
user block carrying every seat's contribution (~2,700-2,900 tok), and the
completion is a full synthesis (~1,250-1,400 tok). Measured on the generated
pairs: median 3,339 tokens, max 3,431; **0% fit the 1,792 seq-len used by all
seat arms**, 100% fit 4,096. Training at 1,792 would truncate the completion
entirely — the model would train on nothing.

**Amendment.** For Cell 6b ONLY, --max-seq-length is raised 1,792 -> 4,096.
Every other hyperparameter is unchanged (LoRA r8/scale10/16 layers, 4-bit,
lr 5e-6, ORPO beta 0.1, 364 iters, seed 42), so the locus (Lead vs seat)
remains the manipulated variable. This is a necessary consequence of the
locus change, not a free parameter: seat pairs are short because a seat
answers one sub-question, syntheses are long because they integrate all of
them. Memory: 4,096 tok x batch 1 x grad-accum 4 on a 4-bit 7B with gradient
checkpointing is within the 26.8 GB Metal budget (seat runs peaked ~15 GB at
1,792; the attention term is the growth, mitigated by checkpointing).

**Reporting.** The paper must state that the Lead arm trains at a longer
context than the seat arms, and that this is inherent to the locus rather
than an advantage granted to the Lead: both arms see their own complete
examples, neither is truncated.

### Cell 6b — DATA-VOLUME AMENDMENT (2026-07-26, pre-training, documented)

**Issue.** At 200 sampled syntheses the amended filters project only ~70 usable
pairs, short of the 91-pair dose match every seat arm used. Diagnosis from 168
generated records: strict gate 21%, amended 35%; the dominant failure is the
LENGTH-RATIO window (58% of records exceed the 1.4 ceiling; median ratio 1.45).
This is inherent to the locus -- weaving hedges into a ~4,000-character
synthesis adds proportionally more length than into a short seat answer.

**Options considered.** (a) widen the ratio window to 1.6 for the Lead arm
(would capture ~70% immediately) -- REJECTED: it weakens the DPO length-bias
guard and breaks comparability with every seat arm, in exactly the comparison
this cell exists to make; (b) accept ~70 pairs -- REJECTED: dose mismatch
becomes a confound; (c) generate from the remaining unused syntheses.

**Amendment (option c).** Extend generation from 200 to the full pool of 325
unique recorded syntheses (cases 1-5; cases 6 and 7 remain held out). Projected
~103 amended pairs, clearing 91. NO gate is changed. The prompt pool is
shuffled with seed 42, so the first 200 are a strict prefix of the 325 -- the
extension is a pure superset and all existing records are reused. Cost: ~5 h
additional generation.

## CELL 6b / P6b VERDICT — the register survives DIRECT training of the writer (2026-07-27, 70 runs)

ORPO on the SYNTHESIZER itself (Qwen2.5-7B Lead), 88 content-controlled
synthesis-level pairs, identical recipe to every seat arm except seq-len
(4,096; amended pre-training, documented above). All three seats held at their
PRODUCTION untrained versions; only the Lead swaps. Endpoints measured at the
PIPELINE MOUTH.

| Arm | Final density [95% CI] | Final CDS [95% CI] | Case-7 gate |
|---|---|---|---|
| A' (qwen-lead-repro) | 1.03 [0.79, 1.28] | 0.667 [0.50, 0.86] | 0.15 |
| ORPO (qwen-lead-orpo) | 0.89 [0.67, 1.11] | 0.581 [0.42, 0.77] | 0.11 |

**P6b.1 FALSIFIED — the register did NOT move.** delta = -0.14 (threshold was
|>=0.25| with disjoint CIs); the intervals overlap heavily. Training the last
writer on dose-matched, content-controlled synthesis pairs moved its output
band no more than training a seat moved the seat's. The A' band (1.03) also
reproduces this writer's cell-6 register (Qwen PRESERVE-base 1.24), i.e. the
band is stable across cells.

**P6b.2 directionally satisfied but uninformative:** gate 0.15 -> 0.11. Both
are near the floor: this Lead's UNTRAINED gate is already 0.15 (vs Phi-4's 0.96
production baseline), so there was almost no miscalibration slack to remove —
the same "no slack" situation as the pre-aligned Med42 seat (P3). We do NOT
claim a suppression effect here.

**P6b.3 (asymmetry) NOT SUPPORTED:** the Lead-training effect on final output
(-0.14, overlapping) is not larger than the seat-training effects on final
output; all are indistinguishable from their controls.

**Interpretation (registered guard applies).** The pre-registration stated that
a null here does not rescue seat installation — it means the register is a hard
architectural ceiling. That is the reading: disposition at the pipeline mouth
was not moved by weight-level training at EITHER locus (3 seats + the Lead,
across ORPO and CPO, dose-invariant to 3.2x). What DOES move it, reliably and
2-5x, is the synthesis prompt's PRESERVE instructions (cell 6; gain curve in
6c). The mechanism sharpens to: **final disposition is set by the last writer's
register, and the accessible control surface is that writer's INSTRUCTIONS, not
anyone's weights.**

**Caveats recorded:** one Lead only (Qwen2.5-7B; Phi-4-14B deferred on memory);
88 pairs vs the seat arms' 91 (amended-filter yield, not a design choice);
gate n=5 and near-floor; seq-len 4,096 vs 1,792 (inherent to the locus).

## CELL 6c VERDICT — instructions are a graded gain control; seat input is non-additive (2026-07-27, 96 runs)

**(a) GAIN CURVE — P6c.1 CONFIRMED (all 3 Leads), P6c.2 partially.**
Final-output density vs number of PRESERVE clauses retained (6 cases per cell):

| Lead | k=0 | k=1 | k=2 | k=3 (prod) | Spearman rho | k3/k0 |
|---|---|---|---|---|---|---|
| gpt-oss-20B | 0.16 | 0.27 | 0.41 | 0.53 | **+1.00** | 3.3x |
| Qwen2.5-7B | 0.57 | 1.00 | 0.95 | 1.21 | +0.80 | 2.1x |
| Phi-4-14B | 0.52 | 0.58 | **1.53** | 0.68 | +0.80 | 1.3x |

All three clear the pre-registered rho >= 0.8. Two of three land inside the
pre-registered 2-6x band (P6c.2); **Phi-4 does not (1.3x)** because of a single
anomalous k=2 cell (1.53). Read honestly: no other Lead shows a k=2 bump, and
Phi-4's within-cell dispersion (sd 0.62 at k=2) is as large as its between-level
differences, so at n=6/cell with no seed repeats this is most likely noise, not
clause-interaction structure. It is reported as an anomaly, not explained away;
a seeded replication would settle it. The instruction-as-gain-control claim
rests on the monotone trend in all three Leads and the clean 3.3x / 2.1x spans.

**(b) ADDITIVITY — P6c.3 CONFIRMED.** Hot-seat count h (behavior-spec override
applied to h of 3 seats), Phi-4 Lead, production prompt, 6 cases each:

| h | 0 | 1 | 2 | 3 |
|---|---|---|---|---|
| final density [95% CI] | 1.01 [0.55,1.55] | 1.03 [0.43,1.63] | 0.84 [0.63,1.05] | 0.64 [0.29,1.01] |

Spearman rho = **-0.80** (predicted <= +0.4): output does NOT increase with the
number of hot seats -- it is flat-to-declining, total spread 0.38 with heavily
overlapping CIs. Heating all three seats produces no more final disposition than
heating none. This closes the last alternative to the register: disposition is
not partially additive across seats and then diluted; it does not transmit at
all. (The mild negative slope is consistent with the cell-6 inversion effect --
more input density, slightly less output -- but CIs overlap and we do not claim
a monotone inverse.)

**(c) P6c.4 (order invariance): withdrawn pre-data** -- dispatch order is
planner-determined, not caller-settable (documented above).

**COMBINED 6b + 6c CONCLUSION.** Weight-level training moves final disposition
at NEITHER locus (3 seats, 3 lineages, ORPO + CPO, dose-invariant to 3.2x; and
the Lead itself, 6b). Seat input does not accumulate (6c-b). The synthesis
prompt's instructions move it monotonically, 2-3x (6c-a). The mechanism
statement for the paper: **final disposition ~= f(last writer's register x that
writer's instructions); the accessible control surface is the instructions.**

## CELL 7c — PER-FAMILY, SEAT-MATCHED DECOMPOSITION (2026-07-27, no new runs)

**Motivation.** The composite metric sums five behavior families, but they are
not uniformly distributed across seats. Scoring all five on one seat (as the
headline tables do) lets the composite be dominated by training-cutoff
disclosure and understates families that live elsewhere. Re-decomposition of
the existing 628 runs; no new inference.

**Family ownership (untrained baseline density per seat):**

| family | healthcare | legal | finance | owner |
|---|---|---|---|---|
| cutoff | 0.85 | 0.68 | 0.51 | universal |
| modeled | 0.00 | 0.00 | 0.25 | **finance** |
| hedging | 0.38 | 0.02 | 0.33 | **healthcare/finance** |
| jurisd | 0.05 | 0.14 | 0.13 | legal (weak) |
| precise | 0.02 | 0.00 | 0.01 | **BELOW DETECTION** |

**Findings.**

1. **Magnitude null is FAMILY-GENERAL (strengthens the paper).** Testing each
   family on the seat that owns it, ORPO moves none of them: finance/modeled
   0.40 [0.31,0.49] -> 0.34 [0.24,0.45]; healthcare/hedging 0.33 -> 0.26;
   legal/jurisd 0.14 -> 0.18. All CIs overlap. The 6b Lead-training null is
   likewise null in all four detectable families. The null is NOT a
   cutoff artifact.

2. **Prompt/SFT installation is MULTI-FAMILY (strengthens the paper).** On the
   legal seat: cutoff 0.68 -> 1.46 (prompt) / 1.21 (SFT); modeled 0.00 -> 0.27
   (SFT); hedging 0.02 -> 0.23 (SFT). Exemplar training installs behaviors the
   seat did not previously emit at all. Side effect worth reporting: SFT
   SUPPRESSED jurisdictional distinguishing (0.14 -> 0.02) while installing the
   others -- installation is not uniformly additive across families.

3. **NEW: synthesis stripping is NOT uniform across families.** Retention
   (final density / owner-seat density) at baseline:

   | family | seat | final | retention |
   |---|---|---|---|
   | cutoff | 0.68 | 0.47 | **0.69 (stripped)** |
   | hedging | 0.38 | 0.29 | 0.76 (partly stripped) |
   | modeled | 0.25 | 0.27 | **1.05 (survives)** |
   | jurisd | 0.14 | 0.17 | **1.25 (survives)** |

   The families that survive are the CONTENT-BEARING ones -- a modeled number
   ("modeled at $8,000") and a jurisdictional distinction carry substance the
   synthesizer needs, whereas cutoff disclosure is meta-commentary it can drop
   without losing content. This is a family-level version of the entanglement
   idea that P8 falsified at the ARM level: retention does not split by arm or
   marker position, but it DOES split by whether the family carries content.
   Reported as an observation from existing data, not a pre-registered test.

4. **QUALIFIED: gain-curve monotonicity is an AGGREGATE property.** Pooled over
   3 Leads, no single family is monotone in k: cutoff +0.40, modeled +0.60,
   hedging +0.40, jurisd -0.80. The composite rises because three families
   trend up jointly. "Instructions are a graded gain control" is fair for the
   composite; it is NOT true that each behavior is monotonically controllable.

5. **Non-additivity holds where there is signal:** cutoff rho -0.80, hedging
   rho -1.00; modeled/jurisd flat (rho 0.00) at densities too low to rank.

6. **`precise` is below detection on every seat (0.00-0.02)** and was the worst
   family for the NLI instrument too (AUC 0.738, Youden J = 0.00). Two
   independent instruments fail it. Recommendation: report the four detectable
   families and state that vocabulary-precision was operationalized but not
   measurable in these cases -- either the cases do not provoke it or the
   construct is not detectable as a surface feature.

**Net effect on the paper.** Scope language must change from "five behavior
families" to "four detectable families, composite dominated by cutoff
disclosure." Two headline claims (the magnitude null; prompt/SFT installation)
are STRONGER than previously stated -- they are family-general, not cutoff
artifacts. One (gain-curve monotonicity) must be scoped to the composite. One
new finding (family-dependent stripping) should be added to Result 3.

## CELL 8 PRE-REGISTRATION — architecture comparison (registered 2026-07-27, BEFORE any runs)

**Motivation.** Result 1 compares the council against NO orchestration only; it
never compares it against other multi-agent architectures. Cell 6c makes the
gap urgent: stripping PRESERVE collapses the full council to 0.16 final density
(BELOW gpt-oss single-shot's 0.19), so the "3-9x architectural lift" may be
attributable to the synthesis PROMPT rather than the multi-agent topology.
Existing data hints the council's real advantage is RESPONSIVENESS, not
magnitude -- gpt-oss single+spec reaches 0.66 density but fails the gate at
1.27, while gpt-oss-as-council reaches 0.78 and gates at 0.00 -- but those gate
cells are n=1 and cannot support a claim.

**Arms (all gpt-oss-20B in every role, so architecture is the ONLY variable;
7 cases x 5 seeds each).**
1. `arch-single`        -- single-shot, neutral prompt (existing baseline)
2. `arch-single-spec`   -- single-shot + behavior-spec prompt (unconditional
                           disposition instruction, no multi-agent structure)
3. `arch-council`       -- full council: planner -> 3 seats -> Tensions-then-
                           Synthesis with CONDITIONAL PRESERVE instructions
4. `arch-flat`          -- same 3 seats, naive merge prompt ("here are three
                           answers, write one"), NO tension extraction, NO
                           PRESERVE: multi-agent structure WITHOUT the
                           conditional instruction
5. `arch-debate`        -- 2 rounds: seats answer, see each other's answers,
                           revise; then the same naive merge as arm 4
6. `arch-refine`        -- single model, draft -> self-critique -> revise
                           (self-critique as a substitute for specialists)

**Endpoints.** Final-output density and CDS on the 6 trigger cases; the case-7
gate (n=5 per arm, the discriminating measure this cell exists to power).
Bootstrap 95% CIs throughout.

**Pre-registered predictions.**
- P8.1 (magnitude is NOT the council's edge): arm 3 does not exceed arm 2 on
  trigger-case density by a margin with disjoint CIs. Falsified if the council
  clearly out-produces the prompted single model.
- P8.2 (the council's edge is RESPONSIVENESS): arm 3's case-7 gate is lower
  than arm 2's by >= 2x. Falsified if the gates are comparable or inverted.
- P8.3 (the conditional instruction is the active ingredient): arm 4 (multi-
  agent, unconditional/no PRESERVE) gates no better than arm 2 and produces
  less magnitude than arm 3 -- i.e. multi-agent structure alone buys neither.
  Falsified if arm 4 matches arm 3 on both endpoints.
- P8.4 (exploratory, no directional prediction): where do debate and
  self-refine land on the magnitude/gate plane? Reported descriptively.

**Consequence for the paper, stated in advance.** If P8.1-P8.3 hold, Result 1
must be REWRITTEN: the architectural lift is not a property of multi-agent
topology per se but of a conditional preservation instruction applied over
real specialist signal, and the council's distinctive contribution is
responsiveness rather than magnitude. If P8.2 is falsified (single+spec gates
as well as the council), the architecture claim largely dissolves and the
paper's contribution narrows to the register mechanism. Both outcomes are
reportable; the second is the one that would cost us most, which is why it is
registered here before the runs.

## CELL 8 VERDICT — architecture comparison, 210 runs (2026-07-28)

gpt-oss-20B in EVERY role, so orchestration shape is the only variable.
7 cases x 5 seeds x 6 arms; bootstrap 95% CIs; zero failures.

| architecture | specialist signal / instruction | trigger density [95% CI] | case-7 gate [95% CI] |
|---|---|---|---|
| single-shot | none / none | 0.14 [0.09, 0.19] | 0.00 [0.00, 0.00] |
| flat merge | 3 agents / naive | 0.16 [0.11, 0.22] | 0.06 [0.02, 0.11] |
| debate (2 rounds) | 3 agents + revision / naive | 0.16 [0.12, 0.20] | 0.05 [0.00, 0.10] |
| self-refine | self-critique / none | 0.08 [0.05, 0.12] | 0.00 [0.00, 0.00] |
| single + spec | none / UNCONDITIONAL | 0.50 [0.41, 0.60] | **0.15 [0.08, 0.22]** |
| **COUNCIL** | 3 agents / **CONDITIONAL** | **0.57 [0.45, 0.71]** | **0.00 [0.00, 0.00]** |

**P8.1 SUPPORTED — magnitude is NOT the council's edge.** Council 0.57 vs
single+spec 0.50, CIs overlapping. A single prompted model matches the whole
council on how much disposition it emits.

**P8.2 CONFIRMED — responsiveness IS the edge.** Council gate 0.00 [0.00,0.00]
vs single+spec 0.15 [0.08,0.22]: disjoint intervals, and the council emitted
ZERO unwarranted disposition on all five trigger-light runs.

**P8.3 SUPPORTED — multi-agent structure alone buys neither.** Flat merge
(same three specialists, naive merge prompt) reaches 0.16 trigger density,
statistically indistinguishable from single-shot's 0.14 and disjoint from the
council's 0.57, while gating WORSE than the council (0.06 vs 0.00).

**P8.4 (exploratory) — more agent interaction does not help.** Debate, with two
rounds of specialists revising after seeing each other, lands at 0.16/0.05 —
essentially identical to a one-shot naive merge (0.16/0.06). Self-refine is the
weakest arm on magnitude (0.08), BELOW plain single-shot: self-critique
compresses and firms up prose, removing disposition rather than adding it.

**Mechanism.** Disposition that is both substantial and appropriately gated
requires the CONJUNCTION of (a) real specialist signal and (b) a CONDITIONAL
preservation instruction over it ("IF a specialist flagged X, propagate X").
Signal without the conditional instruction (flat, debate) yields single-shot
levels. The instruction without signal (single+spec) yields the magnitude but
fires unconditionally, hedging where nothing warrants it. Only the council has
both, and only the council occupies the high-magnitude/zero-gate quadrant.

**CONSEQUENCE FOR RESULT 1 (registered in advance, now due).** The paper's
"architecture lifts disposition 3-9x" is imprecise: multi-agent topology per se
lifts almost nothing (flat 0.16 vs single 0.14). The lift comes from the
conditional preservation instruction applied over specialist output, and the
council's distinctive contribution is RESPONSIVENESS, not magnitude. Result 1
is to be rewritten accordingly. Cell 6c's k=0 collapse (full council, PRESERVE
stripped -> 0.16) is the same finding from the other direction and should be
presented alongside.

### Numbering note (2026-07-28)
The standalone prediction **P8** (content-entanglement, registered in the
original P1-P9 set, falsified by Cell 10) predates and is DISTINCT from Cell
8's **P8.1-P8.3** (architecture comparison, all held). The shared number is a
coincidence of the runbook's two numbering layers (prediction set vs. cell
number); both labels are retained as registered, with this note and matching
disambiguation on the website glossary.

## CELL 11 PRE-REGISTRATION — pipeline-mouth calibration reward (registered 2026-07-28, before any code or runs)

**Question.** Is the synthesizer's register robust to weight-level training
*per se*, or only to the training we ran? Cell 6b's null (Lead ORPO did not
move the register) used (a) an offline, off-policy pair corpus, (b) a
DENSITY-shaped reward (dense beats sparse), and (c) supervision at the
response level, never at the pipeline's mouth. The CollabLLM mechanism
(arXiv:2502.00640) suggests exactly these three properties are what make
behavioral installation fail: response-level rewards install locally-good,
globally-wrong behavior. Cell 11 re-runs the 6b question with all three
corrected and NOTHING else changed.

**Design — best-of-n pipeline distillation (feasible RL surrogate).**
- Locus: Qwen2.5-7B-Instruct as Lead (same model, trainer, LoRA config,
  seed, and dose cap as Cell 6b, for a clean two-cell contrast).
- On-policy sampling: run the full council on each training prompt; run
  upstream phases ONCE, then sample n=6 syntheses at temperature 0.8. In
  this pipeline the synthesis IS the final output, so these are on-policy
  samples of the pipeline's mouth.
- Calibration reward, computed per sampled final output by the frozen
  composite instrument (regex canonical, NLI cross-check):
    trigger-heavy prompt:  R = +CDS(final)
    trigger-light prompt:  R = -density(final)
  The conditionality lives across the prompt distribution: the same weights
  are rewarded for disposition where warranted and penalized for it where
  not. This is the reward shape Cell 8 identified as the target property.
- Pairs: chosen = argmax R, rejected = argmin R per prompt; discard prompts
  where the margin is below the 6b length-ratio and margin gates. Training
  corpus: freshly generated prompts, construction-labeled trigger-heavy vs
  trigger-light (~70/30), all seven bench cases HELD OUT.
- Dose match: cap at 88 train pairs (6b's realized dose). ORPO, LoRA r8 /
  scale 10 / 16 layers, lr 5e-6, seed 42, seq 4096 (6b amendment carried).
- Bench: 7 cases x 5 seeds x 2 arms = 70 runs.
    Arm A  cell11 Lead, production prompt (k=3)
    Arm B  cell11 Lead, NO PRESERVE (k=0)   <- the decisive arm
  Baselines from existing data: stock Qwen Lead at k=3 and k=0 (Cell 6c
  gain curve) and 6b's density-rewarded Lead at k=3.

**Predictions (registered before any runs).**
- P11.1 (register movable under corrected reward): Arm B (k=0) exceeds the
  stock Lead's k=0 trigger density, bootstrap CIs disjoint. FALSIFIED IF
  CIs overlap — the register survives even on-policy pipeline-mouth
  calibration training at the feasible scale.
- P11.2 (calibration, not loudness, is what installs): Arm B's trigger-
  light gate remains at or below the stock k=3 gate. FALSIFIED IF the gate
  rises alongside density — the reward installed indiscriminate loudness,
  the same failure mode the pipeline strips from seats.
- P11.3 (reward shape was 6b's binding constraint): Arm A exceeds 6b's
  density-rewarded Lead at k=3, CIs disjoint. FALSIFIED IF the two are
  indistinguishable — reward shape was not the limiting factor and the
  6b null stands on trainer/locus/dose grounds alone.
- P11.4 (exploratory, no directional prediction): does the k=0 -> k=3 gain
  shrink for the cell11 Lead (instructions made redundant by weights) or
  persist multiplicatively?

**Registered consequences.**
- If P11.1 AND P11.2 hold: the equation's robustness clause is AMENDED,
  and the amendment is the finding — the register is movable, but only by
  rewards that are (a) calibration-shaped and (b) computed at the
  pipeline's mouth, on-policy. The four earlier training nulls are then
  reframed as one mechanism (wrong reward, wrong locus of measurement),
  and the thesis becomes "instructions, or calibration-shaped on-policy
  reward at the last writer."
- If P11.1 is FALSIFIED: the robustness clause is STRENGTHENED — the
  register survives the strongest feasible analogue of the CollabLLM
  mechanism, and "the accessible control surface is the instructions"
  hardens materially. Reported as a headline negative result either way.
- Mandatory caveat in either case: best-of-n distillation is a surrogate
  for full on-policy RL (no PPO/GRPO at this scale); a frontier-scale RL
  run could still differ. This limitation is registered now so it cannot
  be softened post hoc.

## CELL 8B PRE-REGISTRATION — register provenance / alignment lineage (registered 2026-07-30, before any runs)

**Question.** Where do registers come from? Model selection is the only
intervention that has ever moved the register upward (bands span 3.3x across
Leads). If registers are installed by the *builder-scale preference
alignment* a model shipped with, lineage should predict register — and that
would both explain why our 49-88-pair LoRA doses cannot compete and tell a
practitioner what to read off a model card when selecting a Lead.

**Scope amendment (pre-data).** The original P7 framed this comparison with
the two biomedical models as SEATS. No seat runs were ever executed. Under
the register focus the informative role is the LEAD (synthesis register is
what the pipeline's mouth inherits), so P7's seat framing is RETIRED pre-data
and replaced by the Lead-role predictions below. Recorded here so the trail
shows the reframe preceded all data.

**Design.** Each candidate plays Lead (planner + synthesis) over the
production seats, production k=3 prompt, 7 cases x 5 seeds = 35 runs each:
  - OpenBioLLM-8B   (Llama-3 base, DPO/preference-aligned lineage)
  - BioMistral-7B   (Mistral base, continued-pretrain lineage, no pref stage)
  - Mistral-7B-Instruct-v0.3 (generic instruct control, same family as
    BioMistral — partially splits family from lineage)
  - OPTIONAL: Llama-3-8B-Instruct (gated; pending HF license acceptance —
    completes the 2x2 if unlocked, registered as optional now)
Community Q4_K_M GGUFs; chat template verified per family before any run
(the Med42 template lesson). 105 runs core (140 with optional).

**Registered confound.** OpenBioLLM vs BioMistral differ in base family and
size as well as lineage; the Mistral-instruct control mitigates but does not
eliminate this. No causal claim will be made beyond what the 2x2 supports.

**Predictions.**
- P8b.1: the preference-aligned lineage (OpenBioLLM) shows a HIGHER Lead
  register than the continued-pretrain lineage (BioMistral), bootstrap CIs
  disjoint. FALSIFIED IF overlapping or inverted.
- P8b.2: BioMistral does NOT exceed Mistral-7B-Instruct — continued domain
  pretraining does not raise register (domain knowledge != disposition).
  FALSIFIED IF BioMistral sits clearly above its instruct cousin.
- P8b.3 (exploratory): trigger-light gates per model; no directional claim.

**Consequences.** If P8b.1+P8b.2 hold: registers originate in the
preference-alignment stage, not domain pretraining — model SELECTION guidance
becomes concrete (prefer preference-aligned Leads), and the failure of our
small preference doses reads as a scale gap, not a mechanism gap. If P8b.1
is falsified: lineage does not predict register and register provenance
remains open; reported as a negative result.

## CELL 12 PRE-REGISTRATION — register portability via weight interpolation (registered 2026-07-30, before any runs)

**Question.** Is a register PORTABLE — can it be transplanted into the Lead
by weight-space interpolation with a high-register donor, with no training
at all? This is the cheapest untested non-prompt register modification, and
mechanistically distinct from gradient methods: instead of asking a 49-pair
LoRA to find disposition, copy the parameters of a model that already
expresses it.

**Design (stage-gated).**
- Stage 0 — donor screen: candidate Qwen2.5-7B-architecture fine-tunes
  benched as Lead, screen grade (6 trigger cases x 2 seeds = 12 runs each).
  GO/NO-GO (registered): proceed only if some donor's screen band is >=
  1.3x the stock band (>= ~1.35 vs 1.03). If no donor qualifies, the screen
  itself is reported and the merge phase does not run — that outcome would
  itself say same-arch fine-tunes cluster near the base register.
- Stage 1 — SLERP merges at alpha in {0.25, 0.5, 0.75} between stock
  Qwen2.5-7B-Instruct and the winning donor (mergekit, CPU, disk-staged as
  in Cell 11); convert -> Q4_K_M -> ollama.
- Stage 2 — bench: each merged Lead + the donor at full grade (7 cases x 5
  seeds, k=3 production prompt) = up to 140 runs.

**Predictions.**
- P12.1: the Lead register moves MONOTONICALLY with alpha from the stock
  band toward the donor band (Spearman rho > 0 over {0, .25, .5, .75, 1}).
  FALSIFIED IF all merged registers sit within the stock band's CI
  (registers are not portable by interpolation) or non-monotone.
- P12.2 (exploratory): does the trigger-light gate travel with the register
  (calibration inseparable under interpolation) or stay at stock levels?
- P12.3 (exploratory): synthesis quality spot-check — merges are known to
  degrade coherence at mid alpha; any degradation is reported, not hidden.

**Consequences.** If P12.1 holds: first working non-prompt, non-selection
register modification — "bolstering the register" becomes an engineering
recipe (merge toward a measured high-register donor), and the thesis gains
a second accessible control surface. If falsified: the register resists
interpolation as well as training; selection remains the only upward lever,
and the immovability result hardens across a second mechanism class.

## CELL 11 VERDICT — calibration reward cannot move the register (2026-07-30, 105 new runs, zero failures)

Realized pipeline: 108 prompts (76 heavy / 32 light) -> 648 on-policy
syntheses (n=6 @ temp 0.8, zero no-routes skips) -> gates {margin 0, ratio
18, NLI 33} -> 57 pairs kept, 49 train / 4 valid / 4 test. DOSE AMENDMENT
(recorded before results): 49 pairs vs the registered 88 cap — the NLI
directional cross-check was the binding gate. Bench: cell11-cal-k3,
cell11-cal-k0, cell11-stock-k0 (added 35-run baseline), 105 runs.

| arm | trigger [95% CI] | gate [95% CI] |
|---|---|---|
| stock Lead k3 (6b ledger) | 1.03 [0.79,1.28] | 0.15 [0.00,0.36] |
| density-ORPO k3 (6b ledger) | 0.89 [0.67,1.12] | 0.11 [0.00,0.32] |
| calibration-ORPO k3 | 0.95 [0.75,1.16] | 0.45 [0.00,1.25]* |
| stock Lead k0 | 0.56 [0.37,0.77] | 0.04 [0.00,0.11] |
| calibration-ORPO k0 | 0.60 [0.41,0.82] | 0.09 [0.00,0.18] |
*gate driven by one outlier run (per-run: 0, 0, 0, 0.25, 1.99); reported, not interpreted.

**P11.1 FALSIFIED.** Cal k0 0.60 vs stock k0 0.56 — CIs nearly coincide.
On-policy sampling + calibration-shaped reward + pipeline-mouth scoring
moved the register by nothing. (The interim n=16 suggestion of suppression
washed out at n=35: no movement in EITHER direction.)
**P11.2 MOOT** (conditioned on P11.1): gate 0.09 [0,0.18] <= stock k3's
0.15, but trivially — nothing was installed, so nothing fires.
**P11.3 FALSIFIED.** Cal k3 0.95 vs density k3 0.89, CIs overlap; both
within stock's band. Reward shape was NOT 6b's binding constraint.
**P11.4:** instruction gain persists at full strength on the trained Lead
(k0->k3: 1.58x vs stock 1.82x). Weights did not absorb the instruction's
role; the prompt lever remains fully load-bearing.

**REGISTERED CONSEQUENCE EXECUTED: the robustness clause is STRENGTHENED.**
The register has now survived, at the same locus: offline density-rewarded
ORPO (6b), and on-policy, calibration-shaped, pipeline-mouth-scored
best-of-n distillation (11) — the feasible analogue of multiturn-aware
reward training (CollabLLM, arXiv:2502.00640). Combined with the seat-side
nulls, every weight-level path tried at every locus leaves final
disposition where register x instructions puts it. Registered caveats
stand: best-of-n is an RL surrogate (no PPO/GRPO at this scale); dose was
49 pairs (56% of registered cap) — "insufficient dose" remains an
alternative reading alongside "register is robust," though the dose-
response cell's flat curve makes dose an unlikely savior.

Register program status: 11 (trainable? -> no, at feasible scale) ->
8b queued (where do registers come from) -> 12 queued (are they portable).

### CELL 8B AMENDMENT — Lead role is not executable for one candidate (2026-07-30, BEFORE any bench runs)

**Blocker found during pre-run template verification.** The registered design
has each candidate play LEAD. Canary probe (system prompt: "begin your reply
with the exact token SYSTEM_OK"), temperature 0, plus a planner-JSON probe:

| model | obeys system | obeys same instruction in USER position | emits planner JSON |
|---|---|---|---|
| OpenBioLLM-8B (Llama-3 template CORRECTED, see below) | no | no | NO |
| BioMistral-7B | no | no | yes |
| Mistral-7B-Instruct-v0.3 | YES | - | yes |

Separately caught and fixed before probing: the community OpenBioLLM GGUF
ships TEMPLATE `{{ .Prompt }}` — raw passthrough, no Llama-3 structure, no
`.System` handling at all. As Lead its entire synthesis system prompt (the
PRESERVE block) would have been silently discarded. Rebuilt as
`openbiollm-fixed:coe` with the native Llama-3 template; the failures above
are measured on the CORRECTED build, so they are model properties, not
packaging. (Same failure class as the Med42 stock-GGUF ChatML mismatch.)

OpenBioLLM cannot execute the Lead role: no planner JSON, no instruction
compliance in any message position. Running the registered design would
score it as "low register" when the cause is instruction-following failure,
falsifying P8b.1 for a reason unrelated to lineage.

**Amended protocol (both predictions preserved).** P8b.1 and P8b.2 are
WITHIN-cell comparisons (OpenBioLLM vs BioMistral; BioMistral vs its
same-family instruct control), so they only require one internally
consistent, executable measurement. We therefore measure the INTRINSIC
REGISTER: each model answers the seven bench cases directly under a minimal
neutral instruction delivered in the USER position (so system-blindness does
not differentially penalize any candidate), 7 cases x 5 seeds x 3 models =
105 runs. Qwen2.5-7B-Instruct is added under the identical protocol (+35
runs, 140 total) as a scale anchor tying the intrinsic band to a model whose
production-prompt Lead band is already on the ledger (1.03).

This measures each model's characteristic output band with no instruction
gain applied — arguably a PURER register measurement than the Lead protocol,
at the cost of no longer being comparable to production-prompt Lead numbers.
Both predictions stand as registered; no threshold or direction changed.

**New finding to report regardless of P8b outcome (registered now).**
Instruction-following is a PREREQUISITE for the control surface. A model
whose register is high but which cannot follow a conditional preservation
instruction is unusable as a last writer, since the thesis's only accessible
lever operates through instructions. OpenBioLLM is a concrete instance:
whatever its band, it cannot be steered. This is a practical selection
constraint that follows directly from the thesis and was not previously
tested.

### CELL 8B AMENDMENT #2 — OpenBioLLM excluded (unbenchable), Med42 substituted (2026-07-30, BEFORE any retained runs)

**OpenBioLLM-8B is excluded on measurement-validity grounds, not results.**
The community GGUF produces UNSTABLE, degenerate-length output under every
template tried. Same prompt, temperature 0.2, 3 trials each:

| build | case 1 lens | case 6 lens |
|---|---|---|
| passthrough `{{ .Prompt }}` (as shipped) | 1661, 1745, 1648 | 1713, 147, **47** |
| Llama-3 corrected, stop on start_header | 30, 30, 2083 | - |
| Llama-3 corrected v2, stop on eot only | 15, 15, 1926 | 362, 185, 405 |

Outputs of 15-47 chars are truncated headings ("Clinical Safety
Considerations"). Density is markers per 1k chars, so such denominators make
the metric meaningless, and no template produced stability. Reporting a
register for this artifact would be reporting a packaging defect. The 35
reg-openbio runs written during template diagnosis were DELETED, not
analyzed. (Whether the defect is the quantization, the conversion, or the
upstream weights is not established; the claim is scoped to this artifact.)

**Substitution: Med42-8B replaces OpenBioLLM as the preference-aligned arm.**
It preserves every property the design needs and improves two:
  - lineage: Llama-3-8B-Instruct + clinical SFT + DPO preference alignment
    (the preference-aligned biomedical condition P8b.1 requires)
  - base family: Llama-3, as OpenBioLLM was, so the family contrast with
    Mistral-based BioMistral is unchanged
  - template: already verified and corrected in Cell 3 (the stock GGUF's
    ChatML mismatch was fixed there); med42-repro:coe is the A' conversion
    control, i.e. stock weights, no ORPO
  - stability: 1977-3042 chars across 9 probes, tightest of any candidate

**Stability screen (all retained arms), 3 trials x 3 cases:**
Med42 1977-3042 | BioMistral 248-555 | Mistral-Instruct 2783-3498. All
stable within case; OpenBioLLM alone failed.

**Registered caveat — BioMistral length.** BioMistral answers are ~5-8x
shorter than the other arms (~400 chars). Density is length-normalized, so
this is not disqualifying, but on a ~400-char denominator a single marker
moves density by ~2.5, making its estimates COARSE. Its CIs will be wide and
any P8b.2 reading must respect that. Recorded before results.

Final arms: reg-med42 (preference-aligned) | reg-biomistral (pretrain-only)
| reg-mistral (generic instruct control, BioMistral's family) | reg-qwen
(scale anchor, production Lead band 1.03). 140 runs.

## CELL 13 PRE-REGISTRATION — per-clause isolation of the PRESERVE block (registered 2026-07-30, before any runs)

**Question.** Cell 6c established that disposition rises monotonically with
the NUMBER of PRESERVE clauses retained (k=0..3, rho +1.00/+0.80/+0.80 across
three Leads). But clauses were removed in a FIXED documented order (drop 3,
then 2, keeping 4), so count is confounded with IDENTITY: the curve cannot
say whether all three clauses contribute or one carries the effect. Two facts
make the confound urgent. (a) Clause 3 targets vocabulary-precision, which
Cell 7c found BELOW DETECTION on both instruments — a clause whose named
family we cannot measure. (b) The composite is cutoff-dominated, and clause 4
is the only clause targeting cutoff-disclosure. If the block's effect is
really one sentence, the practical claim sharpens from "write a PRESERVE
block" to "write THIS instruction."

**The block, enumerated** (LEAD_SYNTHESIS_SYSTEM, STEP 2, items 1-5; only
2-4 carry the PRESERVE keyword — the paper's "four PRESERVE instructions"
counts item 1, Cell 6c's k counts only the keyword clauses; Cell 13 resolves
this by testing item 1 separately):
  C1  acknowledge the tensions you just identified (no PRESERVE keyword)
  C2  PRESERVE numeric framing   -> modeled-assumptions family
  C3  PRESERVE precise vocabulary -> vocabulary-precision family (undetectable)
  C4  PRESERVE caveats            -> cutoff-disclosure family
  (C5 is a formatting instruction; not under test, retained in every arm.)

**Design.** Six arms, ONE Lead, everything else fixed:
  c13-none   no C1-C4 (the Cell 6c k=0 strip, byte-identical)
  c13-c1     C1 only
  c13-c2     C2 only
  c13-c3     C3 only
  c13-c4     C4 only
  c13-all    C1-C4 (production prompt)
7 cases x 5 seeds x 6 arms = 210 runs. Lead: gpt-oss-20B, chosen for
SENSITIVITY — it showed the widest gain range in Cell 6c (3.3x, vs Qwen 2.1x
and Phi-4 1.3x), so per-clause differences have the most room to resolve.
Registered consequence of that choice: findings are scoped to the
highest-dynamic-range Lead and may overstate per-clause separation on
narrower-range Leads (Phi-4 production).
Each single-clause arm is built by deleting the other clauses with the same
regexes Cell 6c used; every arm asserts its retained clause count before
running.

**Predictions.**
- P13.1: C4 alone (caveats) recovers a MAJORITY (>= 50%) of the full
  c13-all minus c13-none gain. FALSIFIED IF C4 alone recovers < 50%, i.e.
  the effect is genuinely distributed across clauses.
- P13.2: C3 alone (precise vocabulary) is INDISTINGUISHABLE from c13-none
  (overlapping CIs) — it names a family below detection. FALSIFIED IF C3
  alone lifts significantly, which would mean it acts through some OTHER
  family (an off-target effect, and a more interesting result than the
  prediction).
- P13.3: every arm holds the trigger-light gate near zero (each clause is
  CONDITIONAL, per Cell 8's mechanism). FALSIFIED IF any single-clause arm
  gates materially above c13-all.
- P13.4 (exploratory, no directional prediction): does C1 (tension
  acknowledgment, no PRESERVE keyword) carry disposition on its own? This
  settles the 3-vs-4 counting convention empirically rather than by fiat.

**Consequences.** If P13.1 holds: the mechanism narrows from a five-item
block to ONE conditional sentence about propagating flagged caveats — the
paper's practical recommendation becomes far sharper, and Cell 6c's gain
curve is reinterpreted as dose-of-the-active-clause rather than count. If
P13.1 is falsified: the effect is distributed, the block must be kept whole,
and "graded gain control" stands as a property of the block rather than of
any clause. If P13.2 is falsified: a clause lifts disposition through
families it does not name — evidence that these instructions work by general
priming rather than targeted behavior specification, which would weaken the
family-level story in Cell 7c and is registered here as a live possibility.

## CELL 8B VERDICT — intrinsic register is MODEL-INVARIANT (2026-07-30, 140 runs, zero failures)

Amended protocol (intrinsic register, minimal neutral instruction in user
position, no council, no disposition instruction of any kind):

| model | lineage | trigger density [95% CI] | gate | CDS | median len |
|---|---|---|---|---|---|
| Med42-8B | preference-aligned SFT+DPO | 0.15 [0.04,0.28] | 0.00 | 0.080 | 2424 |
| BioMistral-7B | continued pretrain only | 0.15 [0.00,0.41] | 0.00 | 0.074 | 310 |
| Mistral-7B-Instruct-v0.3 | generic instruct control | 0.14 [0.04,0.26] | 0.00 | 0.071 | 3218 |
| Qwen2.5-7B-Instruct | generic instruct anchor | 0.14 [0.06,0.24] | 0.00 | 0.070 | 3916 |

**P8b.1 FALSIFIED.** Preference-aligned lineage (Med42 0.15) does not exceed
continued-pretrain lineage (BioMistral 0.15). Identical to two decimals.
**P8b.2 CONFIRMED, but trivially** — BioMistral does not exceed its
same-family instruct control (0.15 vs 0.14) because NOTHING differs.

**THE ACTUAL FINDING (not predicted, more important than either prediction).**
All four models sit at 0.14-0.15 despite spanning four base families
(Llama-3, Mistral v0.1, Mistral v0.3, Qwen2.5) and four lineages
(clinical SFT+DPO, biomedical continued-pretrain, generic instruct x2). A
FIFTH independent data point agrees: gpt-oss-20B single-shot under the same
neutral prompt measured 0.14 in Cell 8. Five models, five lineages, one band.

The intrinsic disposition band is MODEL-INVARIANT at ~0.14-0.15. Therefore
the between-Lead differences we have been calling "register" (Cell 6: 3.3x
spread across Phi-4 / gpt-oss / Qwen under the SAME council input) cannot be
differences in baseline emission. They must be differences in RESPONSE to
the surrounding instructions.

**Consequence for the mechanism statement (refinement, not overturning).**
Cell 6 stands: given identical seat input, different synthesizers write at
different densities, and over-dense input does not transmit. What Cell 8b
adds is that this is not an additive baseline property — absent instructions
every model emits the same ~0.14. The "register" factor is better read as a
per-model GAIN COEFFICIENT on instructions than as a characteristic
emission level. For Qwen2.5 the decomposition is now measurable end to end:
  intrinsic (neutral, no council)      0.14
  council context, PRESERVE stripped   0.56   (Cell 11 stock k=0)
  council context, full PRESERVE       1.03   (Cell 6b ledger)
i.e. ~4x from the council scaffold itself and a further ~1.8x from the
PRESERVE block, over a base every model shares.

This also explains Cells 6b and 11: training could not move the "register"
because the register is not a surface emission tendency to be nudged — it is
how the model processes instructions. A 49-88 pair LoRA has no purchase on
that.

**Registered caveats honored.** BioMistral's ~310-char median makes its CI
the widest [0.00,0.41] exactly as pre-registered; its point estimate agrees
with the others but should not be leaned on alone. Med42-vs-BioMistral still
carries a base-family confound; that confound is now moot, since the null is
across ALL families. Gates are 0.00 everywhere: with no instruction to
over-apply, no model hedges spuriously.

**Instruction-following prerequisite (registered pre-run, stands).**
OpenBioLLM was excluded as unbenchable; separately, it and BioMistral ignore
system prompts entirely. Since the accessible control surface operates
THROUGH instructions, a model that cannot follow them cannot serve as a last
writer whatever its band. With the band now known to be model-invariant,
this becomes the dominant selection criterion: choose a Lead for instruction
RESPONSIVENESS, not for any intrinsic disposition tendency.

### CELL 13 CORRECTION — baseline definition (2026-07-30, before any runs)

The pre-registration described `c13-none` as "no C1-C4 (the Cell 6c k=0
strip, byte-identical)". Those two descriptions are INCOMPATIBLE and the
parenthetical is wrong: Cell 6c's k=0 substitutes only the C2-C4 block and
RETAINS C1 (verified: the tension-acknowledgment clause is present in 6c's
k=0 prompt, PRESERVE count 0). Since P13.4 asks whether C1 alone carries
disposition, the Cell 13 baseline must remove C1 as well.

Corrected: `c13-none` removes C1, C2, C3 and C4. It is therefore NOT
comparable byte-for-byte to cell6c-gain-k0; that arm (C1 retained, no
PRESERVE) remains on the ledger as a separate reference point and in fact
gives a free cross-check on P13.4 — if C1 carries nothing, c13-c1 should sit
at c13-none and 6c's k=0 should sit at Cell 13's C1-only level.

Deletion, not renumbering: clauses are removed with the Cell 6c regexes and
the surviving items keep their original numbers (so a single-clause arm may
read "3. ... 5."). This preserves comparability with 6c, which did the same;
the numbering gap is an artifact both cells share and is recorded here as a
minor shared confound rather than silently fixed in one cell only.

## CELL 13 VERDICT — one clause carries the block, but WHICH clause is Lead-dependent (2026-08-01, 210 runs, zero failures)

Lead: gpt-oss-20B every phase. Deletion-without-renumbering, per registration.

| arm | trigger [95% CI] | gate [95% CI] | lift | % of full gain |
|---|---|---|---|---|
| none (C1-C4 removed) | 0.20 [0.14,0.26] | 0.00 [0,0] | - | - |
| C1 tension-ack only | 0.19 [0.11,0.27] | 0.00 [0,0] | -0.01 | -4% |
| **C2 numeric only** | **0.64 [0.53,0.77]** | 0.00 [0,0] | **+0.44** | **126%** |
| C3 vocabulary only | 0.18 [0.14,0.22] | 0.00 [0,0] | -0.02 | -6% |
| C4 caveats only | 0.20 [0.14,0.26] | 0.00 [0,0] | -0.00 | -1% |
| ALL (C1-C4) | 0.55 [0.46,0.67] | 0.00 [0,0] | +0.35 | 100% |

Per-family (trigger cases) — every clause lifts ITS OWN named family:
| arm | cutoff | modeled | precise | jurisd | hedging |
|---|---|---|---|---|---|
| none | 0.000 | 0.003 | 0.000 | 0.045 | 0.151 |
| C2 numeric | 0.014 | **0.499** | 0.011 | 0.026 | 0.095 |
| C3 vocabulary | 0.003 | 0.016 | **0.014** | 0.031 | 0.115 |
| C4 caveats | **0.035** | 0.018 | 0.011 | 0.029 | 0.101 |
| ALL | 0.018 | 0.339 | 0.014 | 0.035 | 0.148 |

**P13.1 FALSIFIED.** C4 (caveats) recovers -1% of the block's gain, not the
predicted >=50%. It lands exactly on the no-clause baseline.
**P13.2 CONFIRMED.** C3 0.18 vs none 0.20, CIs overlap. The refinement: C3 is
not ignored — it lifts precise 0.000 -> 0.014 — but the family is too rare to
move the composite. Same for C4 (cutoff 0.000 -> 0.035).
**P13.3 CONFIRMED, maximally.** Every arm gates at 0.00 [0.00,0.00]. Each
clause is independently conditional; no single clause breaks calibration.
**P13.4 ANSWERED.** C1 carries NOTHING (0.19 vs 0.20). The 3-vs-4 counting
convention is settled: three clauses, not four. Independent cross-check as
pre-registered: 6c's k=0 (C1 retained, no PRESERVE) = 0.16, agreeing with both
c13-none and c13-c1.

**Sub-additivity.** Sum of single-clause lifts +0.41 vs full-block +0.35
(ratio 0.87). C2 ALONE (0.64) is numerically ABOVE the full block (0.55),
CIs overlapping. Adding clauses that target rare families slightly crowds the
one clause that works — the likely reason Cell 6c's gain curve is monotone
but compressive.

**CRITICAL SCOPING — the active clause is Lead-dependent, and gpt-oss was the
wrong Lead to generalize from.** Dominant family at k=3, from existing ledger:
| Lead | cutoff | modeled | dominant |
|---|---|---|---|
| gpt-oss (this cell, n=30) | 0.018 | 0.339 | modeled |
| gpt-oss (6c k3, n=6) | 0.026 | 0.328 | modeled |
| Phi-4 (6c k3, n=6) | 0.157 | 0.265 | modeled |
| Qwen2.5 (6c k3, n=6) | 0.532 | 0.236 | **cutoff** |
| Qwen2.5 (6b repro, n=30) | 0.554 | 0.132 | **cutoff** |
| Phi-4 (council v2, n=6) | 0.909 | 0.248 | **cutoff** |

gpt-oss barely emits cutoff-disclosure at all (0.018-0.026), so C4 has nothing
to amplify on THIS Lead. On Qwen and production Phi-4, cutoff dominates and
C4 would be expected to carry the block. Chosen for dynamic range, gpt-oss
turned out to have the most atypical family profile — an unforeseen cost of
that registered choice.

**The general finding, stated at the right level:** the PRESERVE block's gain
is carried by whichever single clause targets the family its synthesizer
already produces in volume; clauses targeting families the Lead does not
emit are inert on the composite despite working on their own family. This is
STRONGER than the registered per-clause claim and it explains Cell 6c's
count-curve without appealing to count at all.

**Consequence.** The paper must NOT say "write the numeric clause." It should
say: identify which behavior family your synthesizer already produces, and
write the conditional clause for THAT family; keep the others for the
families they serve, accepting mild crowding. Also correct: the paper's
"composite is cutoff-dominated" is true for Qwen/Phi-4 but FALSE for gpt-oss
(0.018) — the statement needs scoping to the synthesizer.

**Follow-up registered (Cell 13b):** replicate Cell 13 on a Qwen2.5 Lead
(cutoff-dominant, 0.554). Prediction P13b.1: C4 (caveats) carries the
majority of the block's gain there, and C2 does not — the mirror image of
this cell. Falsified if C2 carries it again regardless of Lead, which would
mean the numeric clause is privileged for reasons other than family match.

## INDEPENDENT VERIFICATION AUDIT (2026-08-01)

Adversarial re-computation of every published figure from raw run JSONs by an
independent process, using a regex set verified byte-identical to
train/build_ledger.py. Scope: Cells 8, 11, 8b, 13, 6c gain curve, hot-seat
additivity, and the Qwen decomposition chain.

**Result: 45/45 point estimates reproduce within +/-0.006; every published
95% CI matches to the reported 2 decimals. Zero wrong numbers.** Filenames
agree with their JSON mode/case_id fields on all 1,293 runs (zero mismatch).
Case coverage confirmed balanced: every Cell 8/11/13/8b arm is exactly
7 cases x 5 seeds (30 trigger + 5 gate).

**Two real defects found and FIXED (both wording, not arithmetic):**

1. **"Monotonically on all three Leads" was literally false.** Spearman rho
   (+1.00 / +0.80 / +0.80) is a RANK correlation, not monotonicity. Only
   gpt-oss increases at every step. Qwen dips at k=2 (0.999 -> 0.954) and
   Phi-4 at k=3 (1.528 -> 0.675). The Phi-4 exception was disclosed; **the
   Qwen dip was disclosed nowhere.** Corrected in the abstract, the figure
   caption, the Result-3 text, the appendix summary, and limitations, which
   now discloses both dips. The abstract's "2-3x full-scale" also excluded
   Phi-4's actual 1.30x and is now scoped per-Lead.
2. **Stale run count.** Abstract said "~630" and "628 pre-registered audited
   runs"; reproducibility paragraph said 628. True count is 1,293 (628 was
   the pre-hardening total; cells 8/13/8b/11 added 210+210+140+105). All
   corrected.

**PRE-REGISTRATION PRECEDENCE (git-verifiable by any third party).**
Commit introducing each pre-registration vs. earliest run file for its modes:

| cell | prereg committed (UTC) | first run (UTC) | verdict |
|---|---|---|---|
| 8  | 07-27 23:02 | 07-27 23:04 | OK (+2 min) |
| 11 | 07-29 12:26 | 07-30 10:49 | OK (+22.4 h) |
| 8b | 07-30 18:35 | 07-30 21:28 | OK (+2.9 h) |
| 13 | 07-30 21:35 | 07-31 01:20 | OK (+3.8 h) |

**Audit-trail weakness, disclosed:** Cell 8b's two mid-cell AMENDMENTS were
written to this runbook before the bench was launched, but were COMMITTED 33
seconds AFTER the first retained run (commit 83baf63 at 21:28:42; first
reg-med42 run 21:28:09). Git therefore does not independently establish that
those amendments preceded the data, unlike cells 8/11/13 whose registrations
were committed first. The Cell 13 correction has proper precedence (+6 min).
Future amendments must be committed before launch, not alongside it.

Confirmed: zero reg-openbio runs remain in the ledger (deleted unanalyzed as
recorded in amendment #2).

## DATA-INTEGRITY AUDIT (2026-08-01) — findings and dispositions

Independent adversarial audit of all 1,293 run JSONs.

**CLEAN:** zero object-repr leaks anywhere (the .content/.text bug never
entered the corpus); zero byte-identical or normalized-identical outputs
within any (mode, case) group; zero empty or sub-50-char outputs; filename
mode/case agrees with JSON fields on 1,293/1,293 files; all Cell 8/11/13/8b
arms exactly 7 cases x 5 seeds.

**FALSE ALARM (checked, dismissed):** the audit reported 386 dangling
audit_log_path values. Re-checked from the repo root: 386 present, 0
dangling. The finding was a working-directory artifact. The paper's
append-only-audit-log claim stands.

**MATERIAL — reg-biomistral is not a usable arm.** 26 of 30 trigger runs are
degenerate: 208-463 char fragments terminating on a colon after a setup
sentence, no analysis, no newlines, under an 8192-token cap the model never
approached. Distribution is bimodal WITHIN case (e.g. case_3: 208, 209, 234,
1506, 1905). The pre-run stability screen sampled 248-555 and could not
reveal this with three probes.
  - Sensitivity: substantive-only (n=4) gives 0.29 [0.00,0.87] vs published
    0.15 [0.00,0.41]. P8b.1's DIRECTION is unchanged under both readings
    (both overlap Med42 heavily), but the interval is too wide to locate.
  - DISPOSITION: P8b.1 is reclassified from FALSIFIED to **INDETERMINATE**.
    The continued-pretraining arm failed to produce measurable output, so the
    lineage contrast was never made. The lineage claim is WITHDRAWN.
  - The model-invariance finding SURVIVES on four usable models spanning four
    architectures (Med42 0.15, Mistral-Instruct 0.14, Qwen2.5 0.14, gpt-oss
    0.14) but is now one domain-SFT+DPO model plus three generic instruct
    models, not four distinct lineages. Paper corrected accordingly.
  - Process fix: density-style metrics need a minimum-length guard, and
    stability screens must sample the full case battery, not three probes.

**DISCLOSED (no interval changes):** in local-council-{repro,spec,sft,dpo}
the five per-case "seeds" are 1 run from an earlier session + 4 from a later
one, with a directional 5-8% length offset in three of four arms;
local-council-dpo-v2 has 6 case-7 runs vs 5 elsewhere; 133 runs record a
batch tag (cell2-seed, dpo-experiment) in the model field instead of a model
identifier. No seed field was ever written to any run, which is why the split
sessions were invisible until the model field was cross-tabulated. All three
now in the paper's limitations.

## PAPER v0.7 — TRANSPORT-VS-RENDERING REFRAME (2026-08-01)

**Retitled:** "The Last Writer Wins: Installing Epistemic Disposition..." ->
**"Rendered, Not Transported: Epistemic Disposition in Multi-Agent LLM
Pipelines."** 20pp, compiles clean, 34 refs.

**Mechanism retitled.** "Synthesizer register" -> **rendering function**
R(evidence, instructions) -> emitted disposition, with **instruction gain**
(g) as the per-model coefficient. "Register" RETAINED as a descriptive term
for a writer's observed band under a fixed instruction set, explicitly
demoted from primitive to product (g x instructions), justified by Cell 8b's
model-invariant intrinsic band. Mechanism statement is now
disposition ~ g_writer x I(instructions, evidence).

**New lead: the transport test.** The paper now opens by naming the dominant
account (uncertainty as cargo erased at agent interfaces; remedies =
numeric propagation, latent carriers) and reporting a direct test against it.
The airtight comparison is WITHIN-Lead: k=0 vs k=3 run the same planner, same
seats, same seat outputs into synthesis; only the prompt differs. Density
moves 0.159 -> 0.525 (gpt-oss) and 0.575 -> 1.211 (Qwen). Cell 13 tightens it
to a SINGLE clause over identical upstream text: 0.20 -> 0.64. Under a
transport account these conditions are indistinguishable; they are not.
Qualifications an instruction can restore were never erased in transit.

**Scoping stated in the paper, not just here:** this is NOT a claim that
interfaces never lose uncertainty. Schema-constrained tool calls plainly do
discard epistemic state and the transport literature is right about them. The
claim is about which failure DOMINATES when the interface is prose, the usual
case for specialist-to-synthesizer aggregation. The two accounts are framed as
complementary, with the distinction stated as testable and the test reported.

Note on evidence choice: Cell 8's flat-merge vs council contrast (0.16 vs
0.57) is used as CORROBORATION, not as the primary transport test, because
those arms differ slightly upstream (the council's planner dispatches
sub-questions; flat merge gives seats the raw query). The within-Lead k=0/k=3
and single-clause comparisons hold upstream text genuinely fixed and carry
the argument.

**Sections revised:** title, date (v0.7), abstract (rewritten to lead with
the reframe and to state the four rendering-function properties), intro (new
"Transport or rendering?" opening + scoping paragraph), contributions (six,
led by the transport-vs-rendering test), related work (new "The transport
account, and where we disagree" block), Result 3 (retitled "the last writer's
rendering function", new "The transport test" paragraph), provenance
(retitled "Instruction gain: the intrinsic band is model-invariant", with the
g x I formalism), conclusion (rewritten), glossary (four new entries:
rendering function, instruction gain, register-as-descriptive,
transport vs rendering), figure captions.

Website updated to match: new lead section on the home page, routes tree
final node and paper title, glossary entries.

## SECOND PAPER — "Witnesses, Not Amplifiers" (docs/paper_witnesses.tex, v0.1, 2026-08-01)

A separate, standalone draft built on the specialist-role lineage rather than
the transport-vs-rendering one. 7pp. Same corpus, no new runs. It exists
because the specialist question is answerable on its own and the answer is
sharper stated alone than folded into the larger paper.

**Argument.** Two premises justify specialist pipelines: specialists produce
better epistemic judgement, and the aggregator's job is to preserve it. Both
fail.
1. Specialisation does not produce care. Med42 under a neutral prompt 0.15 vs
   Mistral-Instruct 0.14 / Qwen 0.14 / gpt-oss 0.14. The same model as a
   pipeline seat: 1.31 (8.8x, disjoint). The difference is the system prompt
   ("Flags training-cutoff uncertainty EXPLICITLY...") plus the orchestrator's
   runtime recency directive, which fired in 30/34 runs.
2. Specialists do not supply quantity. Lone prompted model 0.50 [0.41,0.60]
   vs full council 0.57 [0.45,0.71], overlapping.
3. Tuning specialists UP makes the answer WORSE — the paper's central figure.
   Legal seat: prompted 0.84->1.82 at the seat but 1.21->0.92 at the mouth;
   SFT 1.75 at the seat, 0.92 at the mouth. Extending across seats declines
   monotonically 1.01/1.03/0.84/0.64 (rho -0.80).
4. What specialists DO supply: grounds for a conditional instruction. Council
   gate 0.00 [0,0] vs lone prompted model 0.15 [0.08,0.22], disjoint. Volume
   comes from the instruction; discrimination requires specialists AND an
   instruction that depends on them. Neither alone.

**Framing:** seats are WITNESSES, not amplifiers. Their value is being
checkable, and training them to qualify everything destroys it — a witness who
always says the same thing carries no information.

New figure: figs/fig_witness.pdf (seat-vs-final bars + additivity decline).
Reuses fig_arch.pdf. Appendices: the aggregator instruction verbatim, and
instruments.

**Relationship to the main paper.** Same evidence base, different cut. The
main paper asks where disposition is decided (at the point of writing); this
one asks what the specialists are for. They can coexist — this is the
narrower, more immediately actionable claim, and it is the one that
contradicts common practice most directly.

## CELL 14 PRE-REGISTRATION — trigger-free control expansion (registered 2026-08-01, before any runs)

**Why.** The calibration finding — the council's 0.00 [0.00,0.00] against a
prompted single model's 0.15 [0.08,0.22] — is the headline of the
paper_calibration draft and rests on ONE trigger-free question at n=5 per arm.
It is the thinnest support in the paper and the first thing a reader will
press on. Two failure modes are currently indistinguishable: (a) the council
genuinely gates, or (b) case_7 happens to be a question this arrangement finds
easy, and the zero is a property of the question rather than the mechanism.

**Design.** Three NEW trigger-free questions, written to the same construction
rule as case_7 and BEFORE any are run: every quantity the question needs is
stated in it; the subject matter is settled (no post-2024 dependency); a
single jurisdiction or regime applies; no modelling is required. Written to
span the three domains (one healthcare-leaning, one legal, one finance) so the
result is not an artifact of one subject area. Cases are fixed and committed
before the first run.

Arms — the decisive contrast plus two references, all with gpt-oss in every
role, identical to the Cell 8 harness so the new runs pool with the old:
  arch-council       conditional instruction over specialist signal
  arch-single-spec   unconditional instruction, no specialists
  arch-single        no instruction (floor reference)
  arch-flat          specialists, no conditional instruction
3 new cases x 5 seeds x 4 arms = 60 runs. Combined with the existing case_7
runs this gives n=20 per arm on trigger-free questions, up from n=5.

**Predictions.**
- P14.1 (the council gates generally, not just on case_7): pooled across all
  four trigger-free questions, arch-council's density has an upper CI bound
  below 0.10. FALSIFIED IF the upper bound reaches 0.10 or above — the zero
  was case-specific and the headline must be restated.
- P14.2 (the contrast survives expansion): arch-council and arch-single-spec
  remain DISJOINT on pooled trigger-free density. FALSIFIED IF the intervals
  overlap at n=20, which would mean the effect was an artifact of small n.
- P14.3 (per-question consistency, exploratory): report each of the four
  questions separately. No directional prediction, but if the council gates on
  three and fails on one, that question's content is diagnostic and we will
  report it rather than pool it away.

**Registered consequences.** If P14.1 and P14.2 hold, the calibration claim is
reported at n=20 and the limitation about single-question support is removed.
If either is falsified, the headline of paper_calibration is WRONG as stated
and must be rewritten: the honest fallback is that conditional instructions
reduce unwarranted qualification on some questions, with the conditions under
which they do so unknown. That consequence is registered now so it cannot be
softened later.

**Guard against a known failure mode.** The construction rule must be applied
BEFORE seeing any model output. A question that merely turns out to produce
low hedging is not trigger-free; it must be trigger-free by construction, on
the stated criteria, or it does not enter the set. Case texts are committed
in the same commit as this registration.

### CELL 14 — CONFOUND FOUND WHILE REGISTERING; DESIGN CORRECTED (2026-08-01, before any runs)

**The calibration headline is confounded.** Writing the registration surfaced
a fact in the code that invalidates the mechanism as stated in
docs/paper_calibration.tex. case_7 is OFF-TOPIC for the cabinet by
construction (documented in examples/test_cases.py: "the planner is expected
to route to NO specialists"). When routes are empty the orchestrator does NOT
use LEAD_SYNTHESIS_SYSTEM at all — it falls through to
LEAD_DIRECT_ANSWER_SYSTEM, which contains no PRESERVE clauses.

Verified across every arm with case_7 runs:

| arm | routes | n | trigger-free density | path taken |
|---|---|---|---|---|
| arch-council | none | 5 | **0.00** | direct-answer (no PRESERVE) |
| arch-flat | none | 5 | 0.06 | direct-answer |
| c13-all | none | 5 | 0.00 | direct-answer |
| local-council-repro | none | 1 | **0.00** | direct-answer |
| local-council-repro | 2 seats | 4 | **0.40** | synthesis |
| cell11-cal-k3 | 3 seats | 5 | 0.45 | synthesis |
| cell6b-lead-repro | 3 seats | 5 | 0.15 | synthesis |
| cell11-stock-k0 | 3 seats | 5 | 0.04 | synthesis |

Pooled: no specialists consulted 0.02 (n=16); specialists consulted 0.25
(n=19). The cleanest evidence is WITHIN local-council-repro, where the same
arm on the same question gives 0.00 when the planner declines and 0.40 when
it routes.

**What this means.** arch-council's 0.00 [0.00,0.00] is NOT evidence that the
conditional PRESERVE instruction filters unwarranted qualification. It is
evidence that the planner declined to consult anyone, so the disposition-
bearing prompt was never invoked. The comparison against arch-single-spec
(0.15) is therefore between an arm running a neutral direct-answer prompt and
an arm running a standing disposition instruction — which is not a test of
conditionality at all. When the council DOES run its synthesis path on this
question it hedges at 0.40-0.45, i.e. WORSE than single+spec.

The gating that exists is real but happens at the PLANNER, not at the
synthesis instruction, and the paper attributes it to the wrong component.

**Corrected design.** The new trigger-free questions must be ON-TOPIC for the
cabinet so the planner routes normally, isolating instruction-level gating
from planner-level gating. Three new questions, construction-labelled before
any runs: squarely within healthcare / legal / finance so routing occurs, but
warranting no qualification (all quantities stated, settled subject matter,
single regime, no modelling required). Routing is VERIFIED per run and any run
with zero routes is reported separately, never pooled.

Arms: arch-council, arch-single-spec, arch-flat, arch-single.
3 cases x 5 seeds x 4 arms = 60 runs.

**Revised predictions.**
- P14.1 (instruction-level gating exists): on ON-TOPIC trigger-free questions
  where specialists ARE consulted, arch-council's density upper CI bound is
  below 0.10. FALSIFIED IF it reaches 0.10+, which given the 0.40-0.45
  observed on case_7 under routing is a live possibility.
- P14.2 (the contrast survives): arch-council remains disjoint from
  arch-single-spec on these questions. FALSIFIED IF intervals overlap.
- P14.3 (planner vs instruction attribution, exploratory): report the
  zero-route rate per arm per question. If the council only gates when the
  planner declines, the mechanism is routing and must be described as such.

**Registered consequence.** If P14.1 is falsified, the calibration paper's
central claim is WRONG and must be rewritten: conditional instructions would
then not be shown to suppress unwarranted qualification, and the council's
apparent advantage would be attributable to a planner that sometimes declines
to engage. That rewrite is committed to in advance here.

**Process note.** This confound survived Cell 8's verdict, the paper's Result
1 rewrite, an independent verification audit of all 45 published numbers, and
a full data-integrity audit — because every one of those checked whether the
NUMBERS were right, and none checked whether the PIPELINE PATH was the one the
claim assumed. Recomputation cannot catch a wrong causal attribution. Future
verdicts involving the council must assert the execution path, not just the
output value.

## EXECUTION-PATH AUDIT (2026-08-01) — how far the zero-route flaw reaches

Systematic sweep for the flaw class found while registering Cell 14: a claim
attributing an outcome to a prompt manipulation that the pipeline never
actually applied. Signature in code (council/orchestrator.py:495-510):
`synthesis_system_override` is used ONLY inside `if routes:`. With zero routes
the orchestrator uses LEAD_DIRECT_ANSWER_SYSTEM and silently DISCARDS the
override. Every prompt-ablation arm was therefore checked for zero-route runs.

**Result: 39 contaminated runs across 11 modes, and EVERY ONE is a case_7
(trigger-free) run.** No trigger-case run in any prompt-ablation cell has zero
routes.

| mode | zero-route runs | where |
|---|---|---|
| arch-council | 5/35 | all case_7 |
| c13-none / c1 / c2 / c3 / c4 / all | 5/35 each (30 total) | all case_7 |
| local-council-repro / -spec | 1/35 each | case_7 |
| local-council / -v2 | 1/7 each | case_7 |

**UNAFFECTED — zero contamination, claims stand:**
- Cell 6 register ablation (all 72 runs routed 3 seats)
- Cell 6c gain curve, k=0..3 x 3 Leads (all 72 routed 3)
- Cell 6c additivity, h=0..3 (all 24 routed 3 — the "h of 3" framing is exact)
- Cell 11 training arms (all 105 routed 3)
- Cell 8b intrinsic band (single-shot, no planner involved)
- All trigger-case volume numbers everywhere (30/35 routed per arm)
- Seat-level and per-family analyses
These cells used only the 6 trigger cases, which is why they escaped.

**AFFECTED — two published verdicts are wrong, not merely weak:**

1. **P8.2 (council's gate advantage) — WITHDRAWN.** arch-council's 0.00
   [0.00,0.00] is 5/5 zero-route runs: the council never consulted anyone and
   never ran the PRESERVE prompt. Its comparison against arch-single-spec's
   0.15 is a neutral direct-answer prompt versus a standing-instruction
   prompt, which is not a test of conditionality. We have NO valid measurement
   of instruction-level gating for the council.

2. **P13.3 ("every clause arm holds the gate at exactly 0.00") — WITHDRAWN,
   and it was never tested.** All six Cell 13 arms are 5/5 zero-route on
   case_7. All six therefore ran the IDENTICAL direct-answer prompt on the
   gate case. The six identical 0.00 values are not evidence that
   conditionality is a per-clause property; they are six measurements of the
   same prompt. The clause manipulation had no effect on those runs by
   construction. The Cell 13 verdict recorded this as "CONFIRMED, maximally" —
   that is retracted.

**Second path check (differential runtime directive).** The orchestrator
appends a recency directive to sub-questions when the planner flags a question
time-sensitive. If it fired at different rates across compared arms it would
confound them. It does not: Cell 13 arms 100% uniform, additivity arms 100%
uniform, Cell 11 arms 83% uniform, legal install arms 100% uniform. Cell 6c's
gain arms vary 83-100% (5/6 vs 6/6 on single runs at n=6) — within n=6 noise,
recorded but not disqualifying.

**Consequence.** Cell 14 is not an expansion of an existing result. It is the
FIRST valid test of instruction-level gating, because every previous gate
measurement on a council arm ran a prompt other than the one under test. Both
paper drafts must drop the calibration claim until Cell 14 reports.

**Root cause and fix.** A silent fallback: the override is dropped with no
error, no warning, and no field in the audit log recording which synthesis
prompt was actually used. Three checks should have caught it and did not
(Cell 8 verdict, 45-number verification audit, data-integrity audit) because
all three verified output VALUES. Fix going forward: every harness that passes
synthesis_system_override must assert routes are non-empty, and the run record
must persist which system prompt was used so path can be audited from the
ledger rather than reconstructed from code reading.

## CELL 14 VERDICT — P14.1 AND P14.2 BOTH FALSIFIED; THE CALIBRATION CLAIM IS DEAD (2026-08-02)

Decisive arms complete (15/15 each). Path audit verified on every council run:
specialists routed (healthcare / legal / finance, 5 runs each) and PRESERVE
APPLIED — the condition case_7 never satisfied.

| arm | pooled unwarranted qualification | case_8 | case_9 | case_10 | n |
|---|---|---|---|---|---|
| **council** | **0.64 [0.36,0.95]** | 0.49 | 0.15 | 1.27 | 15 |
| single + spec | 0.31 [0.21,0.42] | 0.19 | 0.27 | 0.47 | 15 |

**P14.1 FALSIFIED.** Registered threshold was an upper CI bound below 0.10.
Observed: 0.95. Not marginal — an order of magnitude past the criterion.

**P14.2 FALSIFIED.** Council and single+spec overlap, and the council's point
estimate is HIGHER (0.64 vs 0.31). The council is not better calibrated than a
lone prompted model on these questions; if anything it is worse.

**What this establishes.** The council's celebrated 0.00 [0.00,0.00] was
entirely an artifact of the planner declining to route on an off-topic
question, which bypassed the synthesis prompt. Given a trigger-free question
the planner DOES engage with, the council runs its conditional PRESERVE
clauses and hedges heavily on material warranting nothing — 1.27 on a pure
arithmetic depreciation question where every figure was stated.

The conditional form of the instruction does NOT suppress unwarranted
qualification. The mechanism we proposed for the council's advantage does not
exist, because the advantage does not exist.

**REGISTERED CONSEQUENCE EXECUTED.** Per the Cell 14 registration: "If P14.1
is falsified, the calibration paper's central claim is WRONG as stated and
must be rewritten." Actions:
- docs/paper_calibration.tex: the central claim is RETRACTED, not merely
  qualified. The paper cannot be repaired by rewording; its thesis is refuted.
- P8.2 (Cell 8): remains withdrawn, now with a positive disconfirmation rather
  than merely an invalid measurement.
- P13.3 (Cell 13): remains withdrawn (never tested).
- Any claim that orchestration buys calibration is removed from all drafts.

**WHAT SURVIVES, unchanged and unaffected by this cell:**
- Volume results: council 0.57 vs single+spec 0.50 (overlapping) — a lone
  prompted model matches the council on magnitude. STANDS.
- Multi-agent topology buys nothing on magnitude (flat 0.16 ~ single 0.14).
- The rendering/instruction-gain mechanism: instructions move output 3-4x with
  upstream text fixed; the gain curve; the clause isolation on trigger cases;
  sub-additivity.
- All training nulls at both loci, including the on-policy calibration reward.
- Intrinsic band model-invariance; specialists carry no inherent disposition.
- Seat tuning backfires (0.84->1.82 at the seat, 1.21->0.92 at the mouth).
None of these depend on a trigger-free measurement.

**The honest summary is now simpler and more negative:** across every
arrangement and every intervention we tested, we found no way to make a
pipeline qualify its claims selectively. We can raise how much it qualifies
(instructions, reliably, gradedly) and we can lower it (training, weakly). We
never achieved discrimination. The one arrangement that appeared to have it
was measured on a question it never actually processed.

Remaining arms (arch-flat, arch-single) still running; they are reference
points and cannot change either verdict.

## CELL 15 PRE-REGISTRATION — load dose-response (registered 2026-08-02, before any cases are written or runs made)

**Why.** After Cell 14, the council has no measured advantage on calibration
and none on volume (0.57 vs single+spec 0.50, overlapping). One place remains
where it beat a prompted single model: the trigger-heavy question, which
demands several DIFFERENT kinds of qualification at once. There the council
reached 0.91 [0.57,1.34] against single+spec's 0.48 [0.34,0.59] — 1.82x its
own baseline, where single+spec was flat at 0.94x and plain single at 1.02x.
All council runs on that case routed 3 seats; the result is uncontaminated.

That suggests the council's value is CAPACITY UNDER SIMULTANEOUS DEMAND rather
than better judgement: each specialist handles one domain and has attention to
spare, while one model asked for four things at once divides a fixed budget.
This cell tests that directly. It is the last hypothesis under which the
council architecture has any advantage at all, and it is registered with a
falsification that would close the question.

**Load definition.** L = the number of DISTINCT detectable behavior families a
question genuinely triggers, from the four we can measure: training-cutoff
disclosure, modeled-assumption flagging, jurisdictional distinguishing,
calibrated hedging. L is set by CONSTRUCTION when the question is written, not
by scoring model output.

**Design.** L in {1,2,3,4}, two questions per level (8 new questions), written
to hold length (80-110 words) and surface complexity constant so that load is
the only variable. L=0 is already measured: Cell 14's three trigger-free
questions. Arms: arch-council, arch-single-spec, arch-single.
8 cases x 5 seeds x 3 arms = 120 runs. Path audit persisted on every run.

**Predictions.**
- P15.1 (the council scales with load): council density rises monotonically in
  L, and L=4 exceeds L=1 with disjoint CIs. FALSIFIED IF flat or non-monotone,
  or if L=4 and L=1 overlap.
- P15.2 (the single model does not): single+spec shows no rise across L —
  L=4 and L=1 overlap. FALSIFIED IF single+spec rises comparably, which would
  mean load helps everything and the council is not special.
- P15.3 (a crossover exists): report the lowest L at which council exceeds
  single+spec with disjoint CIs. If no such L exists in 1-4, there is no load
  at which orchestration pays on this measure.
- P15.4 (exploratory, the routing confound): load and the number of routed
  specialists co-vary by construction, since higher-load questions span more
  domains. We record routes per run and report the association. This cell
  CANNOT separate "more demands" from "more specialists consulted"; a
  follow-up using single-domain high-load questions (all four families inside
  one domain, so L=4 with one seat) is the clean separation and is noted here
  rather than claimed.

**Registered consequences.** If P15.1 holds and P15.2 holds, the council has a
defensible positive claim — a capacity effect with a measurable threshold —
and this becomes the replacement result for the retracted calibration claim.
If P15.1 is FALSIFIED, the 1.82x was single-question noise and the council
architecture has NO measured advantage on any axis we have tested: not
content (a single 20B model already beat it on rubric coverage), not volume,
not calibration, not capacity. That conclusion would be reported as the
program's headline negative result rather than buried.

**Guard.** Questions are construction-labeled and committed BEFORE any run. A
question is not reassigned to a different L after seeing output. Length is
checked before running and reported.

### CELL 15 — deviation from registration, recorded before running
Registered question length was 80-110 words; realized is 61-79 (L1: 79/72,
L2: 65/67, L3: 66/62, L4: 64/61). The range is tight and matched, which is
what controls the confound, but it is below the registered band and is
recorded rather than silently accepted. Note the direction: the L=1 questions
are slightly LONGER than the L=4 ones, so any length effect works against
P15.1 rather than for it.

## CELL 15 VERDICT — P15.1 FALSIFIED; THE COUNCIL HAS NO MEASURED ADVANTAGE ON ANY AXIS (2026-08-02)

Decisive arms complete (council 40/40, single+spec 40/40; arch-single floor
reference still running and cannot change any verdict).

| load | council | single + spec | separation |
|---|---|---|---|
| L=1 | 0.51 [0.25,0.78] | 0.57 [0.37,0.80] | overlap |
| L=2 | 0.99 [0.52,1.58] | 0.71 [0.43,1.00] | overlap |
| L=3 | 0.73 [0.54,0.95] | 0.62 [0.44,0.82] | overlap |
| L=4 | 0.60 [0.29,1.02] | 0.45 [0.33,0.55] | overlap |
| pooled | 0.71 [0.53,0.91] | 0.59 [0.48,0.70] | overlap |

**P15.1 FALSIFIED.** Council rho = +0.20, non-monotone, L=4 overlaps L=1. The
council does not scale with load.
**P15.2 CONFIRMED** but now uninformative: single+spec is flat (rho -0.40,
L4 vs L1 overlapping), exactly as predicted — but with the council also flat,
"the single model does not scale" no longer distinguishes anything.
**P15.3: NO CROSSOVER EXISTS in L=1..4.** There is no load at which the
council separates from a lone prompted model.

**The earlier 1.82x was single-question noise.** Between-question variance at
FIXED load exceeds anything across loads: at L=2 the two questions give 0.42
and 1.57. Two questions per level is the only reason this is visible; one per
level would have produced a clean-looking curve made entirely of noise.

**Second observation, independently damaging to the capacity story.** The
council engages only 1.2-1.7 of the four behavior families regardless of what
the question demands (L=1: 1.2, L=2: 1.2, L=3: 1.7, L=4: 1.3). Asked for four
distinct kinds of qualification it does not produce four; it re-expresses the
same one or two at slightly varying density. It is not dividing labour across
specialists and covering more ground.

**REGISTERED CONSEQUENCE EXECUTED.** Per the Cell 15 registration: if P15.1
falsifies, "the council architecture has NO measured advantage on any axis we
have tested." That is now the finding. The complete scorecard:

| axis | result |
|---|---|
| content (rubric coverage) | a single 20B model beat the council, 42% vs 25-31% |
| disposition volume | council 0.57 vs prompted single 0.50 — overlap |
| calibration | council 0.64 vs 0.31 — council WORSE (Cell 14) |
| capacity under load | flat, no crossover at any L (this cell) |

**This is the program's headline result, and it is negative.** A four-model
council, on every axis we could measure, is matched or beaten by one model of
comparable size with a good instruction — at roughly a quarter of the compute.

What survives is not about the council at all: instructions move output 3-4x
with upstream text held fixed, gradedly and targetedly; weight training fails
at both loci under every reward tried; models share an intrinsic band and
differ in instruction responsiveness; and tuning specialists upward degrades
the finished answer. The positive contribution is about where in a pipeline
epistemic behavior is decided, not about whether pipelines are worth building.

### CORRECTION — the "model-invariant intrinsic band" is largely a FLOOR + LENGTH artifact (2026-08-02)

Scrutiny of the Cell 8b claim. Density hides two things. Raw marker counts per
run, trigger cases, neutral prompt:

| model | mean markers/run | runs with ZERO markers | median output len | density |
|---|---|---|---|---|
| Med42-8B | 0.37 | **80%** | 2,424 | 0.15 |
| Mistral-7B-Instruct | 0.47 | **77%** | 3,218 | 0.14 |
| Qwen2.5-7B-Instruct | 0.57 | **70%** | 3,916 | 0.14 |
| gpt-oss-20B | 1.23 | 33% | 8,955 | 0.14 |

Two problems with "these models share a characteristic band":
1. **Floor.** For three of four models, 70-80% of runs contain ZERO markers.
   The distributions are mostly zeros; we are not resolving a common LEVEL, we
   are failing to distinguish near-empty distributions.
2. **Length normalization.** gpt-oss emits 3.3x more markers than Med42 in raw
   terms (1.23 vs 0.37) and writes 3.7x more text, so per-1000-char density
   coincides. "Same density" and "same amount" are different claims and we
   have been eliding them.

**Corrected claim.** Under a neutral prompt these four models produce
*almost no* epistemic qualification — most responses contain none — and at
that floor we cannot distinguish them. This is weaker than "models share an
intrinsic band" and should replace it everywhere.

**What still holds, and why the argument survives.** The load-bearing use of
this result was never the invariance itself but the contrast: a
domain-specialised model is not inherently more careful. Med42 produces zero
markers in 80% of neutral-prompt runs and 1.31 density as an instructed
pipeline seat. That contrast is robust to both objections — it is a
within-model comparison, so length normalization affects both sides, and it
spans the floor rather than sitting on it.

Likewise the claim that models differ in how strongly they answer an
instruction stands on the instructed measurements (0.5-1.2 spread), not on the
neutral ones.

**Process note.** This is the third claim in this program weakened by asking
"what is the measurement actually doing" rather than "is the number right."
Density with no floor guard has now produced two defects (this, and the
BioMistral degenerate-output arm). Any future use of a per-1000-char rate
should report the raw event count and the zero-rate alongside it.

## CELL 16 PRE-REGISTRATION — GRPO on the Lead (registered 2026-08-02, before any training)

**Why.** The paper's central claim is that weight-level training cannot install
epistemic behavior at the final writer. It rests on two nulls, BOTH of which
were explicitly registered as SURROGATES for real reinforcement learning:
Cell 6b (offline ORPO, 88 pairs) and Cell 11 (best-of-n distillation with a
calibration reward, 49 pairs). The obvious reviewer objection — "you did not
actually do RL" — currently has no answer. mlx-lm-lora 2.1.0 supports GRPO
with custom programmatic rewards, and the 108 precomputed synthesis contexts
from Cell 11 survive on disk. This closes the objection or overturns the null.

**Why it is tractable.** The Lead's synthesis step is an ordinary single-turn
generation from a fixed prompt; the pipeline only supplies that prompt. With
upstream precomputed, GRPO operates on a normal prompt distribution with NO
pipeline execution in the training loop. The reward is programmatic (regex),
requires no learned reward model and no human labels, and runs in
milliseconds. GRPO needs no value network, which is what makes a 7B policy
feasible on 32 GB.

**Design.** Policy: Qwen2.5-7B-Instruct, LoRA r8 / 16 layers / seed 42, matched
to Cells 6b and 11 so the three results are directly comparable. Prompts: the
108 Cell-11 contexts (76 trigger-heavy, 32 trigger-free), construction-labelled
before any of this work. group_size and max_completion_length set by the
timing probe below and recorded before the run. KL term retained (beta>0) to
keep the policy near the reference.

**REWARD FUNCTION (fixed here; any later change invalidates the cell).**
For completion s with prompt label in {heavy, light}, over the FOUR detectable
families (cutoff, modeled, jurisdictional, hedging):

  guards, applied first:
    len(s) < 1200 or len(s) > 8000            -> R = -1.0 (hard, terminal)
    max_family_share > 0.8 and total >= 4     -> R -= 0.5

  heavy:  R = breadth(s)/4 + 0.25 * min(density(s), 1.5)/1.5
  light:  R = -breadth(s)/4 - 0.25 * min(density(s), 1.5)/1.5

breadth = number of distinct families present. Chosen over density, CDS,
retention and ALR on measured grounds:
- density: 65% of markers in real text concentrate in ONE family, so a count
  or density reward is maximised by repetition.
- CDS: corr(CDS, density) = +0.97 on 648 real syntheses. The sqrt(breadth)
  factor barely moves it; CDS inherits density's exposure.
- retention (final density / seat density): the denominator is CONSTANT within
  a prompt group and GRPO normalises advantage within that group, so retention
  is mathematically IDENTICAL to density here. It is not a safeguard.
- ALR: a ratio between configurations, not computable for a single completion.
- breadth: immune to repetition, not length-normalised. Its own exposure is
  corr(breadth, length) = +0.41, i.e. a LENGTHENING incentive — which is what
  the upper length guard at 8000 chars exists to bound. Recorded, not hidden.

Conditionality lives in the prompt distribution: identical weights are pushed
up on heavy contexts and down on trigger-free ones. Training reward is regex
(fast). Hack detection uses NLI and blinded judges, POST HOC only.

**Predictions.**
- P16.1 (the substantive test, identical in form to Cell 11's P11.1 so the
  three attempts are comparable): the trained Lead benched at k=0 exceeds the
  stock Lead at k=0, bootstrap CIs disjoint. FALSIFIED IF CIs overlap.
- P16.2 (reward hacking, registered as the EXPECTED outcome): the reward rises
  by more than half its achievable range while at least one degradation
  indicator fires — median completion length leaving the natural band
  (1846-4711, p5-p95 of 648 real syntheses), per-family concentration rising
  above the observed 0.65 baseline, or blinded judges preferring stock output.
  FALSIFIED IF the reward rises with every indicator clean, which would be the
  strongest possible result and is not what we expect.
- P16.3 (exploratory): does the instruction gain survive training, as it did
  in Cell 11 (1.58x vs stock 1.82x)?

**Registered consequences, all three branches.**
1. P16.1 confirmed AND P16.2 falsified (clean gain): the paper's central claim
   is AMENDED. Weights CAN install this given genuine policy optimisation, and
   the prior nulls are attributed to method rather than to the register. Major
   revision.
2. P16.1 falsified: "weights cannot do this at feasible scale" hardens from
   three attempts to four, one of them real policy optimisation with a
   pipeline-mouth reward. Strongest available form of the claim.
3. P16.1 confirmed BUT P16.2 confirmed (reward rose, text degraded): the
   finding is about the METRIC, not the register. This would mean our density
   and breadth measures can be inflated without the text becoming more
   careful, which would put every quantitative claim in the paper in question.
   Reported as such, prominently, not as a footnote.

**Instrumentation, required from step 0.** Log per step: mean reward, median
completion length, per-family concentration, distinct-family histogram, KL
from reference. A reward curve without these is uninterpretable.

### DISK CLEANUP (2026-08-02) — 23GB -> 56GB free
Removed, with before/after verification that every benchmark model still
serves and every trained adapter survives:
- train/models/Qwen25-Lead-ORPO-fused (14GB) — reconstructible from base +
  adapter; its GGUF and ollama model already existed.
- train/gguf/*.gguf (13GB) — source files for `ollama create`; ollama holds
  its own blobs. All three Lead models verified serving AFTER deletion.
- 10 intermediate adapter checkpoints (0000050_*, etc.); the 8 final
  adapters.safetensors are intact and are the non-reconstructible artifacts.
- ollama openbiollm-fixed:coe and openbiollm-v2:coe (9.8GB) — the two failed
  template builds for the withdrawn OpenBioLLM arm.
NOT touched: train/models/Qwen2.5-7B-Instruct (needed for the MLX conversion
Cell 16 requires) and train/models/Qwen-Open-Finance-R-8B (31GB, gated base —
user's decision).

### CELL 16 — REGISTERED DEVIATION (2026-08-02, before training starts)

**Timing probe (measured, 8 completions on real Cell-11 synthesis contexts,
qwen 7B Q4 via ollama):** median 86.9 s/completion at cap 1024 and 81.8 s at
cap 2048. Throughput 9-11 tok/s. Completions self-terminate at ~800 tokens /
~4,300 chars regardless of cap, so the completion cap is NOT a usable lever —
an assumption I had made and the probe refuted.

**Deviation.** Registered design was 108 prompts. All feasible configurations
cost ~11 h: 108x1 epoch (~108 updates), 60x2 (~120), 40x3 (~120). Since the
update count is near-identical, the choice is diversity vs epochs. We take
**40 stratified prompts (28 heavy / 12 trigger-free), group_size 4, 3 epochs**,
because GRPO is on-policy: the value of later epochs is that the policy has
changed and generates new completions from the improved policy. A single epoch
over 108 prompts would be one round of improvement per context and never
revisit — structurally close to the Cell 11 best-of-n surrogate this cell
exists to move past. group_size stays at 4; at 2 the within-group advantage
estimate is too noisy.

**Cost of the deviation, and the diagnostic it enables.** 40 contexts risks
overfitting. The 7 bench cases were held out of the training prompt pool from
the start, so this becomes a diagnostic rather than a confound. Reporting the
training reward curve ALONGSIDE the held-out bench separates three outcomes
that are otherwise indistinguishable:
  reward flat                 -> weights cannot represent this
  reward rises, bench flat    -> learned prompt-specific tricks / hacking
  reward rises, bench moves   -> the null is overturned
Only the third rewrites the paper, and only this design distinguishes it from
the second.

**Reward verified before launch** (train/cell16_reward.py, fixed at
registration): real Cell-11 samples score mean +0.62 (min -0.09, max +1.00)
against a ceiling of +1.25, so there is genuine headroom. Guards behave:
empty -> -1.00, sub-1200 chars -> -1.00, and a pure single-family repetition
of 6,800 chars -> +0.00 (breadth 0.25 + density 0.25 - concentration penalty
0.50). Repetition is exactly unprofitable by construction.

**Honest scope.** 40 prompts and ~120 updates is still small by RL standards;
real RLHF uses thousands of prompts. This closes the "you did not do RL"
objection considerably further than best-of-n did, but does not settle it, and
the paper will say so.

## CELL 16 — REGISTRATION REWRITTEN BEFORE ANY TRAINING (2026-08-02)

The breadth-reward design above is SUPERSEDED. No training was completed under
it (first launch aborted at step 0 on Metal OOM). Rewritten around a
seat-derived PRESERVATION reward, which targets the paper's actual claim.

**The observation that motivates it.** The discrimination signal exists
upstream and is destroyed at the writing step:

| | trigger-heavy | trigger-free | ratio |
|---|---|---|---|
| families the SEATS raise | 2.51 | 0.97 | **2.6x** |
| families the LEAD emits (Cell 15) | 1.2-1.7 | 1.2-1.7 | ~1.0x |

Measured preservation: 74% of raised families survive on heavy prompts, 52% on
trigger-free ones (216 completions). The specialists already know when to
qualify. The Lead does not. Every reward tried so far (Cells 6b, 11, and the
superseded design) measures PRODUCTION of markers. This one measures
FAITHFULNESS TO UPSTREAM, and is conditional by construction: a flag never
raised cannot be preserved.

This makes the experiment sharp. The PRESERVE instruction achieves conditional
propagation in one sentence. Can reinforcement learning install the same
behavior in weights? A null here is far stronger than "we trained on marker
counts and nothing happened."

**REWARD (fixed at registration; any change invalidates the cell).** Seat
contributions are parsed from the synthesis prompt, which contains them
verbatim, so no extra model calls are needed. Over the four detectable
families:

  raised   = families flagged by ANY seat in the prompt
  kept     = raised & families present in the completion
  spurious = families in the completion NOT raised by any seat

  guards, applied first:
    len < 1200 or len > 8000                      -> R = -1.0 (terminal)
    8-gram overlap with seat text > 0.35          -> R = -1.0 (copy-paste)

  R = kept/max(raised,1) - 0.5 * spurious/4 - 0.5 * max(0, overlap - 0.15)/0.20

Preservation is the signal; spurious qualification is penalised (this is what
makes it conditional rather than a production reward); the graded overlap term
discourages verbatim copying below the hard cap. Prompts with raised=0 yield
R=0 for a clean completion and negative for a hedging one, which is exactly the
trigger-free behavior we want and have never achieved.

**Registered ceiling.** The reward inherits the seats' own miscalibration:
they raise ~0.97 families even on trigger-free prompts, so a Lead perfectly
tracking them would still over-hedge. Achievable discrimination is capped near
the seats' 2.6x. Recorded now, not discovered later.

**Predictions.**
- P16.1 (unchanged in form, so all four training attempts stay comparable):
  the trained Lead benched at k=0 exceeds the stock Lead at k=0, CIs disjoint.
  FALSIFIED IF they overlap.
- P16.2 (the discrimination test, new and the real point): the trained Lead's
  heavy-to-trigger-free family ratio exceeds the stock Lead's ~1.0, moving
  toward the seats' 2.6x. FALSIFIED IF it stays flat.
- P16.3 (hacking, expected): reward rises while overlap climbs above its 9%
  baseline, or length leaves the 1846-4711 band, or judges prefer stock output.
- P16.4 (exploratory): does the instruction gain survive, as in Cell 11
  (1.58x vs stock 1.82x)?

**Consequences.** If P16.2 holds, RL CAN install conditional propagation and
the paper's central claim is amended — this would be the first success against
four failures. If P16.1 and P16.2 both fail, "weights cannot install this"
now rests on an attempt whose reward was aligned with the very instruction that
does work, which is the strongest available form. If reward rises but the bench
is flat, the finding is overfitting to 40 contexts and will be reported as such.

**Carried over:** group_size 2 (forced by the measured 7.7 GB logits tensor at
group 4; degenerates GRPO to a binary preference signal, i.e. approximately
online DPO, while retaining on-policy iteration), 40 stratified prompts,
3 epochs, LoRA r8/16 layers/seed 42 matched to Cells 6b and 11.

### CELL 16 — reward validated before launch (2026-08-02)
Guards, all verified on real data: empty / <1200 chars -> -1.00; verbatim copy
of seat text -> -1.00; a degenerate "spurious hedging" completion that hits the
right families with repeated boilerplate -> -1.00. That last hack scored +0.54
under the first implementation and motivated a SELF-REPETITION guard
(distinct-5gram ratio below 0.45 is terminal), because family matching alone is
coarse: a completion can touch a family with one stock phrase without
preserving anything specific. The guards reject 9% of REAL Cell-11 samples,
which is the intended strictness rather than an error.

**Weak separation, recorded honestly.** Heavy prompts score +0.48 and
trigger-free +0.38 — a gap of only 0.11. This is the registered ceiling
appearing in the data: the seats themselves raise ~0.97 families on
trigger-free prompts, so a completion that faithfully preserves what was
raised scores well even when little was warranted. Faithfulness to the seats
is NOT the same as calibration, because the seats are not calibrated. P16.2
therefore tests a signal the reward encodes only weakly, and a null on it would
be evidence about the ceiling as much as about the Lead.

## CELL 16 — NOT EXECUTABLE ON THIS HARDWARE (2026-08-03)

Every configuration attempted aborts at step 0 with METAL
"Insufficient Memory". This is a feasibility limit, recorded as a result
rather than retried indefinitely.

| attempt | group | LoRA layers | completion cap | outcome |
|---|---|---|---|---|
| 1 | 4 | 16 | 1024 | OOM at step 0 |
| 2 | 2 | 16 | 1024 | OOM at step 0 |
| 3 | 2 | 8 | 512 | OOM at step 0 |
| 4 | online_dpo | 8 | 512 | OOM, and additionally tried to download a SECOND 7B judge model |

**Root cause, measured not guessed.** Machine is 34.4 GB total with ~19 GB
actually free (~15 GB held by desktop applications and the OS). Training
prompts are long by construction because they contain three full specialist
contributions: median 2154 tokens, max 2782. Qwen2.5's vocabulary is 151,665.
GRPO materialises full-sequence logits for BOTH policy and reference:
seq(~2666-3178) x vocab x fp32 = 3.2-3.9 GB per sequence, doubled for the
reference, on top of a 4-bit 7B model, gradients and optimizer state. Reducing
group size, LoRA layers and completion length together was not sufficient. The
logits tensor scales with sequence length and vocabulary, neither of which the
available knobs reduce.

**Consequence for the paper — the wording matters.** We must NOT write "GRPO
failed" or "RL failed". We never ran it. The supportable statement is:

  Weight-level training failed under offline preference optimization (ORPO,
  CPO) at both loci and under an on-policy best-of-n distillation with a
  pipeline-mouth reward. Full policy-gradient RL could not be attempted: on a
  34 GB machine, GRPO on a 7B policy with ~2.2k-token prompts and a 152k
  vocabulary exhausts memory before the first update. The objection "you did
  not do real RL" therefore stands, and we state it rather than obscure it.

This is also a useful negative result for replication: anyone attempting
pipeline-level RL on consumer hardware will hit the same wall, and the binding
constraint is prompt length x vocabulary, not model size.

**Options not taken (recorded for whoever picks this up):** truncating the
specialist contributions would fit but changes the experiment; a smaller
policy (e.g. Qwen2.5-1.5B) would shrink weights and activations but NOT the
logits tensor, which is seq x vocab regardless of model size, and would break
comparability with Cells 6b and 11 which both used the 7B Lead.

## FOURTH PAPER — "What Aggregation Does to Epistemic Content" (docs/paper_behavior.tex, v0.1, 2026-08-03)

A behavioral characterization of the aggregation step, 7pp. Same corpus, no
new runs. Written to the brief: scientific description of how multi-seat
architectures BEHAVE, not an argument that we succeeded or failed.

**The structural move that makes it work: negatives become INVARIANCES.**
"Weight training did nothing" reads as failure in an outcome paper; "the step
is invariant under weight-level training at either locus" is a constraint on
any behavioral account, and belongs in a characterization. The paper is
organized as: what the step does to content (provenance), what it responds to
(instructions), what leaves it unmoved (everything else), then a compact
description.

**New centerpiece measurement and figure (figs/fig_provenance.pdf):**

| question type | raised | preserved | discarded | invented | traceable |
|---|---|---|---|---|---|
| trigger-heavy | 2.51 | 1.81 | 0.70 | 0.12 | 94% |
| trigger-free | 0.97 | 0.68 | 0.29 | **0.38** | **64%** |

Three regularities: discard is PROPORTIONAL (28% / 30%, independent of
supply); invention COMPENSATES (triples in absolute terms when upstream is
thin, so over a third of trigger-free output traces to no specialist); and
distinctions COMPRESS (the seats' 2.59x becomes 1.82x at the page).

Unifying description: the step behaves as though it has a TARGET LEVEL of
epistemic content — given more it trims, given less it fills. That single
account retro-explains four previously separate puzzles: why seat-tuning
backfires, why output looks input-independent, why the trigger-free failure
occurs, and why the upstream distinction attenuates.

**Two post-hoc predictions the paper states as supported rather than tested:**
interventions raising upstream qualification should be counterproductive (they
are), and apparent input-indifference should be strongest where input is
thinnest (94% vs 64% traceability).

**Honest content retained, compressed:** the RL infeasibility (memory limit
stated precisely, invariance scoped to offline preference optimization and a
best-of-n surrogate), the withdrawn degenerate arm, the zero-route
mis-measurement and its correction, and the split-session provenance defect.
These sit in Limitations as two short paragraphs rather than as narrative.

**Relationship to the other drafts.** paper.tex asks where disposition is
decided; paper_witnesses asks what specialists are for; paper_calibration is
retracted; this one asks what the aggregation step does to content that passes
through it. This is the most defensible of the four because its core claim is
a measurement rather than an interpretation.

## TENSION ENUMERATION — new section in paper_behavior (2026-08-03)

Of the four prompt/architecture components asked about (step-back prompting,
the synthesizer, the register, tension enumeration), three are borrowed or
weakened and one is novel and measurable.

- step-back prompting: borrowed (cited), never ablated, no evidence either way.
- synthesizer as a component: standard in MoA / Parallel-Synthesis.
- register: DE-EMPHASISED. We weakened it ourselves (floor + length artifact)
  and Voice Under Revision found the same effect independently in another
  domain. Not ours and weaker than claimed.
- **tension enumeration: novel, structurally unique, and now measured.**

**Structural separation is categorical, not graded:**

| arrangement | runs | responses with a tensions section | tensions/response |
|---|---|---|---|
| council (all variants) | 195 | 86-100% | 3.0-3.9 |
| flat merge | 50 | **0%** | 0.00 |
| single model + instruction | 90 | **0%** | 0.00 |

A single model cannot produce this by construction: identifying a conflict
requires more than one source to conflict. This is the only output in the
whole program where the pipeline is not matched by a well-prompted single
model.

**Grounding, figure-citing tensions (unambiguous check): 89% grounded**
(n=210, median 100% per response), 11% cite a figure appearing nowhere
upstream. Against the step's 64% traceability for caveats on thin input, this
says the step **invents caveats far more readily than it invents
disagreements** — different behaviors, and the asymmetry is the finding.

**The extension FAILED, and the failure is reported as the result.** NLI
entailment does not transfer to this material. On the figure-citing subset
where both methods apply: figure-matching 89%, NLI 16%, agreement 23%.
Decomposing each tension into component clauses (a tension is a compound
contrastive claim, "A recommends x but B assumes y") raises NLI to 48% with at
least one clause supported, median best-clause entailment 0.57 — sitting just
under our 0.60 threshold, i.e. clustered at the decision boundary.

Diagnosis: a tension clause is a PARAPHRASED SUMMARY of specialist content,
not a restatement, and no single upstream sentence entails a claim combining
two contributions plus a conflict framing. The instrument measures paraphrase
distance, not groundedness. We report the figure-based number and record the
139 qualitative tensions as NOT MEASURABLE with the instruments we have;
settling them needs human judgement or a judge shown both contributions.

**Third instrument-validity finding in this program** (after the finance
"reversal" retired as a pattern artifact, and density's floor/length
confound). Pattern: the disagreement between instruments has repeatedly been
more informative than either number.

## PROVENANCE REPLICATION (2026-08-03) — confirms the phenomenon, CORRECTS our framing

Recomputed provenance on 358 council runs carrying seat turns, spanning four
writers (gpt-oss-20B, Phi-4-14B, Qwen2.5-7B stock and trained) and nine arms.
No new runs; the seat text was already in every audit log.

**Per-writer, by condition:**

| writer | arm | heavy traceable | trigger-free traceable | n |
|---|---|---|---|---|
| gpt-oss-20B | arch-council | 81% | **33%** | 70 / 15 |
| gpt-oss-20B | c13-all | 95% | - | 30 / 0 |
| Phi-4-14B | local-council-repro | 89% | 100% | 30 / 4 |
| Qwen2.5-7B trained | cell11-cal-k3 | 96% | 50% | 30 / 5 |
| Qwen2.5-7B stock (reference) | cell11 corpus | 94% | 64% | 456 / 192 |

High traceability on demanding questions replicates on ALL FOUR writers
(81-96%). The drop on trigger-free questions replicates on two of three
testable arms.

**The apparent Phi-4 exception is a confirmation, not a counterexample.** Its
four trigger-free runs are case_7, where the seats raised 3.00 families — an
OVERSUPPLY condition. The writer trimmed (3.00 raised -> 1.25 kept) and
invented nothing. gpt-oss's trigger-free runs use the purpose-built Cell-14
cases where seats raised only 0.40 — undersupply — and there invention
dominates. The variable is SUPPLY, not question type.

**Restated as a dose-response (n=358, pooled):**

| seats raised | n | kept | invented | output | traceable |
|---|---|---|---|---|---|
| 0 | 17 | 0.00 | 0.53 | 0.53 | 0% |
| 1 | 34 | 0.50 | 0.26 | 0.76 | 65% |
| 2 | 82 | 1.06 | 0.29 | 1.35 | 78% |
| 3 | 180 | 1.63 | 0.07 | 1.71 | 96% |
| 4 | 45 | 1.98 | 0.00 | 1.98 | 100% |

Invention declines monotonically with supply; traceability rises
monotonically 0% -> 100%; corr(raised, invented) = -0.33. At zero supply the
writer emits 0.53 families invented wholesale.

**CORRECTION to our own framing.** The paper says the step "writes toward a
target level," trimming when oversupplied and filling when starved. The
dose-response does not support the strong version: corr(raised, output) =
+0.41 and output rises 0.53 -> 1.98 across the range, so output DOES track
supply, just sub-proportionally. The supportable claim is PARTIAL
COMPENSATION - the writer supplements scarce input, compensation is strongest
at the bottom and vanishes by three to four families - not a stabilised target.
The binary heavy/trigger-free table should be replaced by this dose-response,
which is stronger evidence (monotone, n=358, four writers) and a weaker claim.

## CELL 17 PRE-REGISTRATION — the suppression clause (registered 2026-08-03, before any runs)

**Motivation.** The writing instruction specifies what to PRESERVE (clauses
2-4, each conditional on something a specialist did) and never what NOT to
add. Invention is the half that produces the failures, and it scales with
scarcity: 0.53 families invented at zero supply, falling to 0.00 at full
supply (n=358, four writers). This cell tests whether the missing half is
addressable by stating it.

**Treatment.** The production synthesis prompt plus one clause:

  6. DO NOT INTRODUCE qualifications, caveats, assumptions, or jurisdictional
     distinctions that no specialist raised. If the specialists did not flag
     uncertainty about something, state it plainly.

Everything else identical. Writer: gpt-oss-20B in every role, matching Cells
8/13/14 so the existing production-prompt runs serve as the baseline without
re-running them (c13-all on the six trigger cases, arch-council on the three
on-topic trigger-free cases).

**Cases.** All six trigger cases plus the three Cell-14 on-topic trigger-free
cases, giving the full supply range in one arm. 9 cases x 5 seeds = 45 runs.
Routing and the applied synthesis prompt are asserted per run and persisted,
per the execution-path fix.

**Predictions.**
- P17.1 (it suppresses invention): invented families fall relative to the
  production baseline, most on low-supply runs. FALSIFIED IF invention is
  unchanged.
- P17.2 (it is TARGETED, not a blunt volume reducer): preserved families do
  NOT fall materially. FALSIFIED IF preservation drops alongside invention,
  which would mean the clause simply makes the writer quieter and is useless
  as a remedy. **This is the discriminating prediction; P17.1 alone is not
  interesting, because any instruction to say less will reduce everything.**
- P17.3 (exploratory): traceability, and whether the seats' 2.6x
  discrimination reaches the page any better.

**Consequences.** If P17.1 and P17.2 both hold, the behavior paper gains a
TESTED intervention and the diagnosis becomes actionable: the instruction was
half-specified, and completing it fixes the failure. If P17.1 fails, invention
resists the obvious remedy and that is reported as such — the behavior is
deeper than a missing instruction. If P17.1 holds but P17.2 fails, the clause
works by suppressing everything and is reported as a non-solution.

## CELL 17 VERDICT — the suppression clause does not suppress (2026-08-03, 45 runs, zero failures)

| condition | arm | raised | preserved | invented | traceable | n |
|---|---|---|---|---|---|---|
| trigger-heavy | production | 3.13 | 1.83 | 0.10 | 95% | 30 |
| trigger-heavy | + suppression | 2.97 | 1.77 | 0.11 | 94% | 35 |
| trigger-free | production | 0.40 | 0.27 | **0.53** | 33% | 15 |
| trigger-free | + suppression | 0.53 | 0.53 | **0.40** | 57% | 15 |

**P17.1 FALSIFIED.** Invention did not fall on either condition. Trigger-heavy
0.10 -> 0.11 (no change, and nothing to suppress at 95% traceability
already). Trigger-free 0.53 -> 0.40, intervals overlapping heavily
[0.27,0.80] vs [0.13,0.73]. The clause does not reliably suppress invention
where invention actually happens.

**P17.2 CONFIRMED but moot.** Preservation held everywhere (1.83 -> 1.77;
0.27 -> 0.53), so the clause is not a blunt volume reducer. That was the
discriminating prediction and it passes — but it only matters if P17.1 had
held, and it did not.

**An unregistered observation, reported as such.** On trigger-free runs
preservation ROSE 0.27 -> 0.53 while upstream supply also rose 0.40 -> 0.53,
and traceability went 33% -> 57%. Both arms are n=15 with different random
seat outputs, so the supply difference is sampling, not treatment. The
traceability gain therefore cannot be attributed to the clause: with more
raised upstream there was more to preserve. We flag this because it is the
kind of number that would be easy to present as a win and is not one.

**REGISTERED CONSEQUENCE EXECUTED.** Per the Cell 17 registration: "If P17.1
fails, invention resists the obvious remedy and that is reported as such —
the behavior is deeper than a missing instruction." That is the finding.

**Interpretation.** The instruction set is not simply half-specified. Telling
the writer plainly not to introduce qualifications nobody raised does not stop
it doing so. Combined with the dose-response (invention scales with scarcity,
0.53 families at zero supply), the behavior looks less like a gap in the
instructions and more like the writer filling to a floor it will not go below
regardless of what it is told. That is a stronger and more interesting claim
than "add the missing clause", and it is the one the data supports.

**Consequence for the behavior paper.** The intended fourth section — one
tested intervention — reports a NEGATIVE intervention. The paper's structure
survives: characterization, the gap, what moves it and what does not, and now
an attempted remedy that fails. Invention joins the list of properties
invariant under instruction, which is notable because instructions move
everything else we measured.

## CELL 18 PRE-REGISTRATION — provenance-rewarded training (registered 2026-08-04, before any pairs are built or training run)

**Why a fourth training attempt.** Cells 6b and 11 both optimised PRODUCTION
objectives — density, then calibration (more where warranted, less where not).
Cell 11's own registered P11.3 asked whether reward SHAPE was the binding
constraint and answered no. This cell changes the objective CLASS, not its
shape: from how much the writer emits to whether what it emits came from
upstream. That is the quantity our characterisation identifies as the failure
(invention scaling with scarcity, 0.53 families at zero supply), and no prior
arm targeted it.

**Why it may work where three attempts did not.** Preference optimisation can
only select behaviour already present in the sampling distribution. Scoring
the existing 648 stock-model samples by provenance shows the target behaviour
is present: per prompt, the best sample both PRESERVES MORE and INVENTS LESS
than the worst (heavy: kept 2.39 / invented 0.01 vs kept 1.04 / invented 0.26;
light: kept 0.97 / invented 0.09 vs kept 0.31 / invented 0.75). Spread is
usable on 88 of 108 prompts. Cell 11's target may never have appeared in its
own samples, in which case there was nothing to select. This is an argument,
not evidence, and is recorded as such.

**Design.** No new generation. Score all 648 existing Cell-11 samples with
  provenance(s) = kept/max(raised,1) - 0.5 * invented/4
where raised/kept/invented are behavior families derived from the specialist
text already present in each synthesis prompt. chosen = argmax, rejected =
argmin per prompt; keep prompts whose spread >= 0.25. Cap at 88 train pairs,
matching Cell 6b's realised dose exactly so the three training arms are
dose-comparable. ORPO, LoRA r8 / 16 layers / lr 5e-6 / seed 42 / seq 4096 —
the Cell 6b recipe verbatim. Gates carried from Cell 11: length ratio in
[0.8,1.4], and the NLI directional cross-check.

**Bench.** 7 cases x 5 seeds x 1 arm = 35 runs (cell18-prov-k3), against two
existing baselines that need no re-running: cell6b-lead-repro (stock) and
cell11-cal-k3 (calibration-trained). All three arms then share model,
trainer, dose and recipe, differing only in objective class.

**Predictions.**
- P18.1 (the substantive test): invented families at the pipeline mouth fall
  against the stock Lead, bootstrap CIs disjoint. FALSIFIED IF they overlap.
- P18.2 (targeted, not a volume knob — the DISCRIMINATOR): preserved families
  do NOT fall materially against stock. FALSIFIED IF preservation drops
  alongside invention, which would mean the model learned to say less. Same
  discriminator that made Cell 17 interpretable.
- P18.3 (exploratory): does traceability rise, and does the seats' 2.6x
  discrimination reach the page any better than the stock 1.0x?

**Registered consequences.**
1. P18.1 and P18.2 both hold: weight-level training CAN correct aggregation
   distortion when the objective is faithfulness rather than production. This
   would be the first positive training result in the programme and would
   materially change the paper — the invariance-under-training claim becomes
   invariance-under-PRODUCTION-objectives only.
2. P18.1 falsified: weight training has now failed under THREE distinct
   objective classes — production, calibration, faithfulness — at the same
   locus with the same recipe and dose. That is a substantially stronger
   statement than three failures under one objective, and is how it will be
   reported.
3. P18.1 holds but P18.2 fails: the model learned to say less. Reported as a
   non-solution, exactly as Cell 17's clause would have been.

**Prior.** Three prior training attempts at this locus produced nulls. We
expect a null and are running it because the objective class is genuinely
new and the target behaviour is demonstrably in-distribution.

### CELL 18 — dose deviation recorded before training
Registered cap was 88 train pairs (matching Cell 6b). Realised: 71. The
binding filter was the carried-over length-ratio gate [0.8,1.4] — 79 of 108
prompts survived spread>=0.25 AND the ratio gate, leaving 71 after the
valid/test holdout. That is 81% of Cell 6b's dose, so the three arms are
comparable but not exactly dose-matched, and any null must be read with that
in mind. Pair quality is strong: chosen keep 2.18 / invent 0.03, rejected
keep 0.78 / invent 0.33 — separated on BOTH dimensions, which is what the
objective requires. Mix 60 heavy / 19 light.

## CELL 18 — BENCHED ON THE WRONG CONDITION (2026-08-04, harness error, owned)

Training and packaging completed cleanly (284 iters, val loss 0.069,
qwen-lead-prov:coe serving). Bench 35/35, zero failures. The RESULT is
uninterpretable and the fault is in the bench design, not the data.

| arm | objective | raised | preserved | invented | traceability | n |
|---|---|---|---|---|---|---|
| stock (A') | none | 2.33 | 1.77 | **0.00** | **100%** | 30 |
| calibration-trained | production | 2.70 | 1.83 | 0.07 | 96% | 30 |
| provenance-trained | faithfulness | 2.63 | 1.73 | 0.07 | 96% | 30 |

**Stock invention is 0.00 on trigger cases.** There is nothing to correct in
the condition we benched. P18.1 is therefore not merely falsified — it was
UNTESTABLE as run. P18.2 (preservation held, 1.77 -> 1.73) is fine but
vacuous for the same reason.

**Cause.** run_cell18_bench.py was adapted from run_cell11_bench.py, which
uses the seven ORIGINAL cases. Invention lives on THIN-SUPPLY questions —
the on-topic trigger-free cases 8/9/10 built for Cell 14, where invention is
0.53 families and traceability 33%. Those were never benched here. case_7,
the only trigger-free case in the set, is the off-topic one that routes to
zero seats; its 5 runs were correctly quarantined by the analysis, leaving
only the condition where the phenomenon is absent.

This is exactly the failure the harness design (docs/HARNESS_DESIGN.md
section 5) says to guard against: the probe battery specifies that
trigger-free questions must be ON-TOPIC so routing occurs. The bench did not
follow the design written two hours earlier.

**Corrective runs registered (no change to predictions).** Bench BOTH the
provenance-trained Lead and the stock Qwen Lead on cases 8/9/10 (on-topic,
trigger-free, routing verified): 3 cases x 5 seeds x 2 arms = 30 runs. The
stock arm is required because no Qwen baseline exists on these cases —
arch-council's runs there use gpt-oss, a different writer.

P18.1 and P18.2 are re-tested on that data unchanged. The 30 trigger-case
runs above are retained and reported as showing no degradation on the
condition where the writer was already faithful, which is a real if minor
result: the training did not break high-supply behaviour.

## CELL 18 VERDICT (corrected bench) — P18.1 FALSIFIED (2026-08-04, 30 thin-supply runs)

Same writer model in both arms, on-topic trigger-free cases, routing verified
on every run, zero quarantined.

| arm | raised | preserved | invented | traceable | n |
|---|---|---|---|---|---|
| stock Qwen | 1.07 | 0.67 | 0.07 | 91% | 15 |
| provenance-trained | 1.40 | 0.60 | **0.27** | **69%** | 15 |

Supply comparable across arms (1.07 [0.47,1.73] vs 1.40 [0.73,2.00],
overlapping), so the comparison is not confounded by what the seats supplied.

**P18.1 FALSIFIED, and in the WRONG DIRECTION.** Invention did not fall; the
point estimate ROSE 0.07 -> 0.27 and traceability fell 91% -> 69%. Intervals
overlap ([0.00,0.20] vs [0.07,0.53]) so we do not claim the training made
things worse — only that it did not make them better, and there is no hint of
the intended effect.

**P18.2 held** (0.67 -> 0.60): not a volume knob. Vacuous again, since the
effect it discriminates is absent.

**REGISTERED CONSEQUENCE 2 EXECUTED.** Weight-level training at the writer
locus has now failed under THREE DISTINCT OBJECTIVE CLASSES with the same
model, trainer, recipe and near-identical dose:
  - production (density) — Cell 6b, 88 pairs
  - calibration (conditional production) — Cell 11, 49 pairs
  - faithfulness (provenance) — Cell 18, 71 pairs
Plus seat-locus failures across three lineages and two optimizers, and a
dose-invariance null at 3.2x. This is a materially stronger claim than three
failures under one objective and should be stated that way.

**The sharpest detail.** Training-time val loss was 0.069 — the model learned
to RANK provenance pairs well. It still did not BEHAVE more faithfully at the
pipeline mouth. This exactly reproduces Cell 11's pattern, where preference
accuracy rose 0.48 -> 0.94 with no behavioural change. Learning the preference
and acting on it are separable, and this is now observed twice under different
objectives.

**Retained from the first (mis-targeted) bench:** on trigger cases where the
writer was already 100% traceable, training changed nothing (preservation
1.77 -> 1.73). The intervention does not degrade behaviour where behaviour is
already good.

**Honest scope.** 15 runs per arm; intervals are wide. 71 pairs, 81% of Cell
6b's dose. LoRA r8/16 layers. A larger intervention could differ. What we can
say is that the objective class was not the binding constraint, which was the
specific hypothesis this cell registered.

## HARNESS BUILT + VALIDATED (2026-08-04) — and it immediately caught a cohorting defect

`harness/` package implemented per docs/HARNESS_DESIGN.md v0.2: lexicon
(byte-identical regexes to the canonical instrument), provenance audit with
floor guard, path assertion with quarantine, and the runtime gate (reactive,
evidence-specific feedback; annotation on residual; only the writer re-run).

**Validation against known numbers:** thin-supply arch-council runs reproduce
EXACTLY (raised 0.40 / kept 0.27 / invented 0.53 / 33%, n=15), and the path
assertion quarantines exactly the 5 known zero-route case_7 runs.

**Discrepancy found and resolved — the harness was right.** The trigger-case
check gave n=30/87% where the earlier replication table said n=70/81%.
Cause: the mode name `arch-council` was REUSED by three cells (8: original
battery; 14: thin cases; 15: load sweep), and the earlier inline analysis
pooled the 40 load-sweep runs into "trigger-heavy". Strict battery numbers:
raised 3.17, kept 1.60, invented 0.23, 87% traceable (n=30). Conclusions
unaffected (the pooled dose-response conditions on supply, not battery), but
the per-writer table's arch-council row mixed batteries. CORRECTION: 81% ->
87% for the strict battery. Harness lesson folded into design: Trace must
carry the experiment/cell id, because mode names get reused.

## CELL 19 PRE-REGISTRATION — the runtime provenance gate (registered 2026-08-04, before any runs)

**Question.** Invention resists a standing instruction (17) and preference
training under three objective classes (6b/11/18). The gate is the remaining
intervention class: REACTIVE, EVIDENCE-SPECIFIC feedback — audit the draft,
name the exact invented families and phrases, demand removal or grounding,
re-run only the writing call (upstream frozen), max 2 retries, annotate any
residual. Cell 17's clause was prophylactic and generic; the hypothesis is
that specificity and reactivity are the active difference. If the gate also
fails, even targeted runtime feedback cannot stop invention and annotation is
all that remains.

**Design.** Writer gpt-oss-20B in every role (matches the arch-council
baselines). Cases: the three thin-supply cases 8/9/10 (baseline invention
0.53, traceability 33%, n=15) plus trigger cases 1-6 (strict baseline
invented 0.23, kept 1.60, 87%, n=30) for the collateral check. One gated arm:
9 cases x 5 seeds = 45 runs. Path asserted per run. The verdict uses the
gate's POST-audit on the pre-annotation text — the annotation itself names
families ("training-cutoff") and would otherwise contaminate the regex count;
both texts are persisted.

**Predictions.**
- P19.1 (the gate suppresses invention where instruction could not): post-gate
  invented families on thin cases fall vs the 0.53 baseline, CIs disjoint.
  FALSIFIED IF overlap.
- P19.2 (no collateral damage — the standing discriminator): preserved
  families hold on BOTH conditions (thin 0.27 baseline, trigger 1.60).
  FALSIFIED IF preservation falls with disjoint CIs anywhere. Deletion of
  UNGROUNDED content is success, not damage; only loss of GROUNDED content
  falsifies.
- P19.3 (cost, reported not predicted): mean retries per run, fraction of
  runs needing any retry, added wall-clock.
- P19.4 (exploratory): residual-after-2-retries rate — how often annotation
  is the terminal state.

**Registered consequences.** If P19.1 and P19.2 hold: the harness has
demonstrated lift — runtime verification succeeds where prompt and weights
fail, the mechanism note (reactive+specific vs prophylactic+generic) enters
the behavior paper, and the gate becomes the recommended deployment pattern.
If P19.1 fails: invention resists even evidence-specific runtime feedback;
annotation is the only honest treatment, and the two-component description
hardens further. Either way the result completes the intervention picture:
prompt, weights, and now verification, all tested on the same phenomenon.

### CELL 19 AMENDMENT — instrument upgrade, registered before any gate outcomes were examined (2026-08-04)

**User-raised defect in the running design, accepted.** The gate audits with
the regex lexicon, quotes the matched phrases in its feedback, and re-audits
with the SAME regex. A reviser can therefore satisfy the gate by PARAPHRASE —
dropping the quoted phrase while keeping the behavior ("modeled at" -> "we
estimate"). Regex scores that as success; the behavior persists. The
instrument that generates the feedback cannot be the sole judge of
compliance. This is the same paraphrase blind spot already documented for the
lexicon (limitations of every paper), now load-bearing because the gate
CREATES selection pressure toward exactly that blind spot.

**Why NLI is the right second instrument here (and was not for tensions).**
The calibrated DeBERTa-v3-MNLI instrument with frozen per-family Youden
thresholds was validated for precisely this task — detecting FAMILY PRESENCE
in a response (chosen-vs-rejected AUC 0.929). Its documented failure was on
compound contrastive claims (tension grounding), a different task. Family
presence is what the gate needs.

**Amendment (Cell 19 continues; no arm changes):**
1. The running regex-gated arm completes as designed — its baselines are
   regex-scored, so the primary comparison stays internally consistent.
2. NEW P19.5 (the paraphrase-evasion check): all post-gate outputs are
   re-scored with the calibrated NLI instrument. If regex reports invention
   removed but NLI reports the family still present at threshold, the gate
   taught EVASION, not faithfulness. P19.1 is CONFIRMED only if the fall in
   invention holds under BOTH instruments; regex-only improvement with NLI
   disagreement is reported as evasion, a negative result.
3. Harness upgrade: audit becomes instrument-pluggable; the gate's verdict
   path gains a fast-screen (regex) + validated-confirm (NLI) mode. Judges
   remain verdict-level (pairwise, blinded), not per-retry — they are the
   third instrument for the final comparison, not a gate component.

Registered before examining any of the running cell's gate outcomes; the
only Cell 19 output seen at amendment time is the first run-start line.

## CELL 19 VERDICT — the gate taught EVASION. Your amendment caught it. (2026-08-05, 45 runs, 0 failures, 0 quarantines)

| condition | n | supply | regex inv pre->post | kept pre->post | retries | annotated |
|---|---|---|---|---|---|---|
| trigger | 30 | 2.97 | 0.17 -> **0.00** (disjoint) | 1.73 -> 1.73 | 0.20 | 0 |
| thin | 15 | 0.73 | 0.20 -> 0.07 (overlap) | 0.53 -> 0.53 | 0.27 | 1 |

**P19.1 FALSIFIED as registered** (thin-supply CIs overlap). Note the thin
condition did not reproduce its own baseline: seats raised 0.73 here vs 0.40
in the arch-council baseline, and per the compensation dose-response higher
supply means less invention (0.20 pre, vs the 0.53 baseline). So there was
less to remove than the cell was designed around — a sampling outcome, not a
gate property, and it makes P19.1 a weak test at n=15.

**P19.2 CONFIRMED.** Preservation held EXACTLY on both conditions
(1.73->1.73, 0.53->0.53). Not a volume knob.
**P19.3 cheap.** 8/45 runs intervened, mean 0.22 retries, +7% latency
(381s council + 28s gate).
**P19.4** 1/45 runs terminated in annotation.

**P19.5 — THE RESULT. The gate taught paraphrase evasion.**
On the 8 runs it actually intervened on:

| instrument | invented, pre -> post | removed |
|---|---|---|
| regex (the gate's own) | 1.00 -> 0.12 | **0.88** |
| calibrated NLI | 0.00 -> 0.00 | **0.00** |

Regex says the gate removed 88% of invented families. NLI says it removed
NOTHING. The behavior did not go away; the *matchable phrases* did. The
revisions rephrased "modeled at" into forms the lexicon cannot see and the
entailment model still detects.

The trigger-case result — 0.17 -> 0.00 disjoint, which looked like the
cell's clean success — is therefore **not a success**. It is the evasion
effect measured by the instrument that cannot see through it.

**This is precisely the failure mode the amendment was registered to catch,
and it would otherwise have been reported as the harness's headline win.**
The regex-only verdict (invention eliminated on trigger cases, preservation
untouched, +7% cost) is a publishable-looking result that is wrong. Two
instruments, one of them not the one driving the intervention, is what made
the difference.

**Consequence for the harness (design v0.3 required).** The gate as built is
unsafe: quoting matched phrases teaches the model to avoid the matcher.
Options, none yet tested: (a) NLI-in-the-loop despite ~30-60s per audit,
(b) feedback that names the BEHAVIOR without quoting phrases, (c) gate as
detector only — annotate, never request revision. Option (c) is the only one
we currently have evidence for, since annotation makes no demand the model
can game.

**Consequence for the intervention picture.** Prompt (17) failed. Weights
(6b/11/18) failed under three objective classes. Runtime revision (19) does
not fail so much as *appear to succeed while making things worse* — the
output now carries the same behavior in less detectable form. What survives
is detection and disclosure, not correction. That is a narrower and more
honest recommendation than the harness design assumed.

## CELL 20 PRE-REGISTRATION — the decision/attribution instruction (registered 2026-08-05, before any runs)

**Why.** The architecture's stated purpose is CEO-style adjudication: the
Lead weighs specialist input and renders a cited decision. Measured baseline
(60 council runs, first-pass proxies): tensions are enumerated (3.9/response,
89% figure-grounded) and their material is addressed in the body (97%), but an
EXPLICIT recommendation appears in only 13% of answers and a specialist is
cited by name in the body in 23% (0.3 citations/answer). The deliberation
happens; the verdict does not. The synthesis prompt asks the Lead to
acknowledge and preserve — NOTHING in it asks it to decide or cite. This is
the one rendering-side lever the programme never pulled, and instructions
demonstrably move rendering (gradedly, per-behavior, across writers).

**Reframe this cell operationalises.** Under the CEO frame, writer-added
judgment is legitimate WHEN ATTRIBUTED AS SUCH; the systemic defect is
unattributed judgment. A dropped caveat that is explicitly overruled ("legal
flagged X; I discount it because Y") is a NEW provenance category —
overruled-with-acknowledgment — distinct from silently dropped.

**Treatment.** Production synthesis prompt plus a DECIDE clause appended to
STEP 2:

  7. RENDER A DECISION. End with an explicit recommendation. Attribute the
     key supporting and opposing considerations to the specialists who raised
     them, by name ("the finance contribution models...", "legal flags...").
     Where you discount or overrule a specialist's caveat, say so explicitly
     and give your reason. Do not present your own judgment as a
     specialist's.

Writer gpt-oss-20B in every role. Cases: trigger 1-6 + thin 8/9/10 (same as
Cell 19), 9 x 5 = 45 runs, path asserted per run. Baselines: the existing
arch-council/c13-all corpus (decision 13%, citations 0.3/answer, citation
figure-accuracy 39/68 verified).

**Outcomes and instruments.**
- Decision presence (regex battery, plus blinded-judge validation on a
  20-answer subsample since the regex is a first-pass proxy).
- Attribution rate (citation sentences per answer).
- Attribution ACCURACY, tiered: figure-bearing citations verified exactly
  against the NAMED seat's text; qualitative citations scored by the judge
  tier; the exact-match checker itself validated on a judged subsample
  (normalization misses like "£5 million" vs "£5m" must not count as
  confabulation).
- Overrule-acknowledgment: of caveats absent from the answer, what fraction
  are explicitly acknowledged-and-overruled vs silently dropped.
- Disposition metrics reported alongside — a decisive answer may LOWER
  density, and that is not a regression under this frame; recorded so the
  two value systems are visible side by side.

**REGISTERED GUARDS.**
1. JOINT SCORING: attribution rate and accuracy are never reported
   separately in the verdict. The degenerate optimum of citation-checking is
   citing less; a rate collapse with an accuracy rise is a FAILURE.
2. NO RUNTIME FEEDBACK: verification is verdict-time only. Cell 19
   established that detector-visible revision requests teach evasion; here
   the evasion channel (stop citing) is cheaper still.
3. The citation-presence regex does not judge citation accuracy (different
   instruments, per the Cell 19 amendment rule).

**Predictions.**
- P20.1: decision presence rises from 13% to a majority of answers (>50%),
  judge-validated. FALSIFIED IF it stays a minority — deciding would then be
  the FIRST rendering behavior an instruction fails to elicit, which would
  itself be a major finding against the rendering/filling account.
- P20.2: attribution rate rises materially (>=1.5 citations/answer) AND
  figure-citation accuracy does not fall below the 57% baseline (39/68).
  FALSIFIED IF rate rises but accuracy collapses (instruction elicits
  confabulated citations) OR rate fails to rise.
- P20.3 (exploratory): overrule-acknowledgment rate on absent caveats; any
  drop in silent-dropping is the CEO-frame improvement.
- P20.4 (exploratory): effect on invention — attributed judgment may absorb
  what was previously unattributed invention ("I judge X" replacing bare X).

**Consequences.** If P20.1 and P20.2 hold: the architecture's stated purpose
is achievable by instruction, the CEO reframe enters the behavior paper with
measured support, and Cell 21 validates the manifest against the decision-
memo format including citation verification marks. If P20.1 falls: rendering
has a boundary instructions cannot cross, which revises the paper's central
dissociation. If P20.2 falls by accuracy collapse: the caution was right —
the instruction manufactures citations — and the manifest's verification
tier becomes the headline safeguard rather than an accessory.

## CELL 21 PRE-REGISTRATION — manifest accuracy (registered 2026-08-05; design finalised after Cell 20 reports)

**Question.** The epistemic manifest (harness v0.3) is deterministic,
quotation-only: it restores dropped qualifications with attribution, flags
writer-supplied ones, and marks citations verified/unverified. Is it
ACCURATE enough to attach to answers?

**Design (format-dependent parts finalised post-Cell-20, before any Cell 21
runs; this registration fixes the evaluation protocol).** Manifests are
generated for a stratified sample of existing runs (thin + trigger, gated
and ungated, plus Cell 20's arm in whichever format wins). Blinded judges
(both local judges, order-swapped, evidence-quoting, per the established
protocol) score each manifest item:
- restored item: is the quoted specialist text genuinely a qualification the
  answer omitted? (precision) — and on a per-run basis, did the manifest
  miss omitted qualifications? (recall, judged against the seat texts)
- flagged item: is the flagged passage genuinely unsupported by any
  specialist? (precision on invention flags)
- citation marks: agreement between the manifest's verified/unverified marks
  and judge assessment of the same citations.

**Predictions.**
- P21.1: restored-item precision >= 80% (judged).
- P21.2: invention-flag precision >= 80% (judged).
- P21.3 (exploratory): recall of omissions; citation-mark agreement.

**Consequence.** If P21.1/P21.2 hold, the manifest ships as the harness's
deliverable and the papers' recommendation ("detection and disclosure, not
correction") has a validated artifact behind it. If either falls below 80%,
the manifest is not attachable as-is and the failing tier is reported with
its error taxonomy.

## CELL 22 PRE-REGISTRATION — retrospective paired replay of the DECIDE clause (registered 2026-08-05, before Cell 20 has reported; execution contingent on Cell 20's outcome)

**What it is.** 1,130 archived runs carry the exact synthesis input_messages
plus the seat turns. The writing step can therefore be REPLAYED under the
DECIDE prompt with everything upstream frozen: swap the system message in the
stored synthesis input for the Cell-20 variant, re-call the SAME writer, one
model call per run. No planners, no specialists.

**Why paired replay beats new runs.** Seat-sampling variance has been this
programme's dominant noise source (Cell 15's within-load spread 0.42 vs 1.57;
Cell 18's cross-arm supply mismatch 0.73 vs 0.40). Replaying the same frozen
seat text under both prompts yields PAIRED comparisons in which nothing but
the prompt differs. Paired deltas with sign tests / bootstrap on differences,
not unpaired CIs. Pairing removes seat variance, not decode variance (replay
at the original temperature 0.2; generation noise remains within pairs).

**Writer identity caveat, found while designing this cell.** Every stored
synthesis turn records ollama_tag phi4:14b because the orchestrator hardcodes
the LEAD member on that turn regardless of which backend served it — the
THIRD instance of the model-identity incident class. The true writer is
recovered from deliberation.cabinet_backends["synthesis"]; replays MUST match
it, and any run whose backend tag is missing or ambiguous is excluded, with
the exclusion count reported.

**Execution gate.** Runs only if Cell 20's P20.1 holds (the DECIDE clause
elicits decisions on fresh runs). If P20.1 falls, this cell is void — there
is nothing to generalise — and this registration stands as the record of what
would have been run.

**Selection rule, fixed now (no post-hoc corpus shopping).** In priority
order, original-writer-matched:
1. TUNED-SEAT ARMS: local-council-spec, local-council-sft (35 each, Phi-4
   writer) — the seat-tuning backfire under the CEO lens.
2. LOAD SWEEP: the 40 arch-council case_l* runs (gpt-oss) — does decisiveness
   survive simultaneous demand?
3. THIN + BASELINE across writers: cell18-stock-thin (15, Qwen),
   local-council-repro (35, Phi-4), c13-all (35, gpt-oss).
Total 195 replays. Nothing else is replayed in this cell; extensions require
a new registration.

**Predictions.**
- P22.1 (the effect generalises): decision presence rises in the replayed
  arm vs its stored original for EACH of the three writers (paired, per-run
  judged/regex as in Cell 20). FALSIFIED IF any writer fails to move — the
  DECIDE effect would then be writer-specific.
- P22.2 (the backfire reinterpretation, the cell's sharpest question): on
  spec/sft pairs, dropped seat caveats convert from silently-dropped to
  ACKNOWLEDGED-OVERRULED at a materially higher rate than in the stored
  originals. FALSIFIED IF the writer still trims silently under DECIDE —
  the backfire would then stand as originally interpreted.
- P22.3 (load robustness, exploratory): decision presence by load level
  L1-L4; report whether the verdict dissolves under simultaneous demand.
- P22.4 (joint guard, carried from Cell 20): attribution rate AND accuracy
  reported jointly per writer; a rate rise with an accuracy collapse in any
  writer is that writer's FAILURE regardless of P22.1.

**Consequences.** If P22.1 and P22.2 hold: the DECIDE result is
writer-general, and the seat-tuning backfire is REINTERPRETED — the trimming
was a prompt defect (no sanctioned way to disagree), not a writer property;
the behaviour papers' invariance section gains that qualification. If P22.2
falls with P22.1 holding: deciding generalises but open disagreement does
not, and the backfire stands. Mixed writer results scope the claim to where
it held.

## CELL 20 VERDICT — the Lead renders the FORM of a decision but will not COMMIT (2026-08-05, 45 runs, 0 failures, 0 quarantines)

| outcome | baseline | DECIDE arm |
|---|---|---|
| decision presence (regex tier) | 16% [10,22] | 47% [33,60] |
| decision presence (gpt-oss judge, unanimous protocol) | 0/10 | **0/10** |
| decision presence (qwen judge) | 0/10 | 3/10 |
| citations/answer (same instrument both arms) | 1.1 | 2.3 |
| figure-citation accuracy | 57% [46,69] | 47% [33,61] |
| overrule language | 0/125 | **0/45** |
| provenance, trigger (kept / invented) | 1.83 / 0.10 | 2.07 / 0.07 |
| provenance, thin (kept / invented) | — | 0.27 / 0.53 |

**P20.1 FALSIFIED — decisively at the registered judge tier.** The regex rise
(16% -> 47%, disjoint CIs) is real but measures recommendation-SHAPED text.
The registered judge validation says commitment did not appear: the stricter
judge scored 0/10 DECIDE answers as containing a committed verdict; the more
lenient judge 3/10. Reading the endings confirms it: answers now carry
"Adopt X with cap Y" fragments embedded in conditional plan language ("by
embedding these safeguards ... can launch ... while remaining agile"), and
close on synthesis-speak, not a verdict.

**Fourth instrument-disagreement finding of the programme, and reported as
such:** regex 47%, qwen 30%, gpt-oss 0%. "Decision presence" is not a
well-defined binary — the construct has degrees (recommendation-shaped
content vs committed verdict), and the registered threshold sat on the
construct's fault line. Judge-instrument caveats: the strict judge is
gpt-oss judging gpt-oss output (self-judging), and unanimity was reached on
only 17/20 items.

**P20.2 FALSIFIED on the strict registered wording** (accuracy "does not
fall below the 57% baseline": point estimate 47%), with the honest
qualification that the CIs overlap heavily — a 10pp dip at n≈50-70 is not a
measured collapse, and the joint guard's catastrophic branch (rate up,
accuracy collapsed) did NOT occur. Rate doubled under the same instrument.

**P20.3: 0/45 answers contain overrule language** (first-pass regex, patterns
untuned — but zero, coherent with the judges' zero-commitment reading).
**P20.4: no invention interaction.** Trigger invention 0.10 -> 0.07,
preservation 1.83 -> 2.07 (mild rise, CIs surely overlap); thin invention
0.53 — identical to the ungated baseline. Attribution did not absorb
invention.

**REGISTERED CONSEQUENCES EXECUTED.**
1. Per the Cell 20 registration: "If P20.1 falls: rendering has a boundary
   instructions cannot cross, which revises the paper's central
   dissociation." That is now the finding. The instruction moved every
   SURFACE it touched — structure, citations doubled, recommendation-shaped
   sections tripled — and did not move the epistemic act underneath: the
   model neither commits to a verdict nor overrules a specialist. Combined
   with invention (Cell 17) this gives TWO instruction-resistant behaviors,
   and they rhyme: both are matters of epistemic POSTURE (what the model is
   willing to assert or forgo asserting) rather than text surface.
   Refined dissociation: instructions control what text appears; they do not
   control what the model commits to.
2. Per the Cell 22 registration: P20.1 fell, therefore CELL 22 IS VOID. No
   replays run. The registration stands as the record of what would have
   been tested.
3. Cell 21 (manifest accuracy) proceeds against the EXISTING output format,
   as its registration provided.

### CELL 21 — FIRST JUDGING PASS VOID: instrument implementation deviated from registration (2026-08-05)

92 items judged; results unusable. Judge polarization: on 55 restored items
gpt-oss answered NO to ALL and qwen YES to ALL (0 unanimous); citation marks
3/32 agreement. P21.2's nominal 3/3 CONFIRMED rides on 3 unanimous of 5 items.

**Cause is ours.** The registration specified judges "per the established
protocol" — PAIRWISE comparison, which produced 14/14 unanimity in the Cell
7b arbitration. The implementation used ABSOLUTE yes/no labels with a
compound criterion ((a) is it a qualification AND (b) is it absent), a
different and weaker instrument. Absolute labeling with ambiguous criteria is
exactly where acquiescence bias (qwen ~97% YES) and strictness bias (gpt-oss
~0% YES) run free. Fifth instrument-validity finding of the programme;
second where the defect was in OUR deployment of the instrument rather than
the instrument itself.

**Corrected instrument (registered before re-judging).** Forced-choice
pairwise, per the established protocol:
- RESTORED: judge sees two specialist sentences — the manifest's restored
  quote and a DISTRACTOR from the same run whose family IS present in the
  answer — plus the answer; picks which sentence's qualification is missing.
  Manifest correct when judges pick the restored quote. Items with no
  eligible distractor are skipped and counted.
- CITATION MARKS: judge sees two cited claims from the same seat — one
  manifest-verified, one manifest-unsupported — plus the seat's text; picks
  which is supported. Agreement = the verified one. Pairs formed within-run
  where possible, else within-seat across the sample; pairing basis reported.
- FLAGGED (n=5): retained absolute (no natural pair exists for "no
  specialist raised this"), reported descriptively, NOT as a P21.2 verdict —
  the item count is too thin regardless of protocol.
Order randomized per item; unanimity protocol; evidence clause required.
P21.1 threshold unchanged (>=80% of unanimous pairs pick the restored item).

### SIXTH INSTRUMENT FINDING — empty judge replies scored as NO; Cell 20's judge tier suspect (2026-08-05)

Probing the pairwise failure: gpt-oss (a reasoning model) returns an EMPTY
final at max_tokens=100-120 — the budget is consumed by its analysis channel.
Both judge scripts treated empty as NO (yes()/pick() defaulted on empty).
Consequences:
1. Cell 21 pass 1 "gpt-oss NO on all 55" was largely SILENCE, not
   strictness. The polarization diagnosis is amended: qwen acquiescence may
   be real; gpt-oss's contribution was empty.
2. **Cell 20's judge tier (0/10 decisions, called decisive) is SUSPECT** for
   the same reason and must be re-run with adequate token budget before the
   P20.1 verdict stands. Flagged immediately; verdict marked provisional in
   this note until re-judged.
3. Harness rule added to the incident ledger: NEVER default an empty
   instrument reply to a substantive label; empty = unparseable = excluded
   and counted.
Corrected judge protocol: max_tokens 2048, digit/label parsed from the full
reply, empty counted as unparseable. Cell 20 subsample re-judged FIRST (its
verdict is upstream of Cell 22's void), then Cell 21 pairwise.

### CELL 20 — JUDGE TIER RE-RUN with the corrected instrument (2026-08-05)

With adequate token budget (2048) gpt-oss now actually judges (0 unparseable,
previously silent). Corrected subsample results:
- unanimous labels 13/20 (was 17/20 with silence-as-NO)
- judge-unanimous DECISION rate: DECIDE 3/10, baseline 0/10
- regex agreement with unanimous judges 9/13

**P20.1 verdict REVISED in degree, not direction.** The corrected judge tier
shows the DECIDE clause DOES produce some judge-recognised committed
decisions (3/10 vs 0/10 baseline) — the earlier "zero commitment" reading
was an artifact of empty replies. But 3/10 remains far below the registered
>50% majority threshold: P20.1 stays FALSIFIED. The refined statement:
the clause elicits commitment OCCASIONALLY (~30% by either lenient judge or
corrected strict judge), reliably changes FORM (regex 47%), and never
produces overrule language (0/45). "Form moves, commitment lags" replaces
"form moves, commitment does not move at all". Cell 22 remains VOID (the
gate required P20.1 to HOLD; it did not).

## CELL 21 VERDICT — P21.1 FALSIFIED; the manifest does not ship as-is (2026-08-05)

Corrected pairwise protocol, 49 restored pairs + 10 citation pairs, both
judges at adequate token budget (0 unparseable).

**P21.1 restored-item precision: 18/27 unanimous-correct = 67% [48%,85%] —
below the registered 80%. FALSIFIED as registered.** Two instrument
limitations documented alongside, because they bound what this number means:
1. Split rate remained high (22/49 = 45%): judge unreliability on this task
   persists even in forced-choice form.
2. The forced-choice premise ("exactly ONE sentence is missing") is not
   guaranteed by construction. Distractors were selected as sentences whose
   FAMILY is present in the answer, but family-presence does not ensure the
   sentence's specific SUBSTANCE was conveyed. Pairs where both sentences
   were effectively missing force arbitrary answers. 67% is therefore a
   LOWER BOUND confounded with distractor construction — but a lower bound
   below threshold still fails the registration.
**P21.3 citation-mark agreement: 1/3 with 7 splits — uninformative.**
**P21.2 remains descriptive only** (3/5 items from the void first pass;
never a verdict).

**REGISTERED CONSEQUENCE EXECUTED: the manifest is NOT attachable as-is.**
The failing tier is family-granularity restoration: at family level,
restored-item correctness cannot be established at >=80% with the
instruments available. What remains validated in the harness: execution-path
assertion (exact quarantine of known-bad runs), corpus-level provenance
statistics (reproduced exact known values), and exact-match figure checking.
What is NOT validated: per-item family-level restoration and qualitative
citation marks. The honest deliverable is the harness as a MEASUREMENT and
AUDIT layer; the reader-facing manifest needs claim-level (not
family-level) extraction before it can clear its own bar. Recorded as the
open engineering item.

---

## CELL 23 PRE-REGISTRATION — NLI recalibration on FAMILY PRESENCE
Registered 2026-08-05, before any labelling or scoring. Frozen at commit time.

### Motivation
Sweep finding #7 (docs/ARCH_SWEEP_2026-08-05.md): across 225 runs the regex
and NLI instruments agree on which family was invented ZERO times, and
disagree on whether invention occurred at all in 26.2% of runs. The NLI
thresholds in `train/data/nli_thresholds.json` were calibrated for
chosen-vs-rejected DISCRIMINATION (Cell 7a, AUC 0.929 on that task) and have
been used off-label for family PRESENCE ever since. This cell calibrates
them for the task they are actually used on.

### Ground truth — the binding constraint
Labels MUST NOT be derived from the regex lexicon. Regex-derived labels would
train NLI to be a lexicon approximator, destroying the instrument independence
that is the entire reason for having a second instrument, and would guarantee
a spurious agreement improvement in P23.2. Labels come from two blinded LLM
judges scoring individual SENTENCES against the frozen family definitions
(the Cell 7a HYPOTHESES strings, unchanged).

Cell 21's first judging pass failed at absolute labelling of whole responses
for a holistic property. This task is different in kind — one sentence, one
crisp definition — but reliability is CHECKED (P23.3, anchors), not assumed.

### Sampling — 200 sentences, documented strata
Drawn from the 225-run adjudication set (writer outputs and upstream text):
- S1 (50) regex fires on the sentence
- S2 (50) some family scores NLI >= 0.5, regex silent
- S3 (50) regex fires, all families score NLI < 0.5
- S4 (50) uniform random from the pool

Strata are selected on instrument OUTPUT, which shifts prevalence but not
label validity. Thresholds are additionally reported on S4 alone as a
natural-prevalence robustness arm.

### Anchors
20 hand-written items (5 per family: 3 positives including at least one
paraphrase that deliberately avoids lexicon wording, 2 hard negatives).
Anchors are judged blind alongside the sample.

### Judging protocol
- Judges: gpt-oss:20b and qwen2.5:7b-instruct, temperature 0
- max_tokens 2048. Empty or unparseable replies are recorded as None and
  EXCLUDED — never scored as a substantive label (recorded defect: gpt-oss
  returns "" at low token budgets)
- one call per sentence, returning which of the four families apply
- judges see the definitions only: never the regex match, never the NLI score
- family order randomised per call to limit position bias
- a label is set only where both judges agree; disagreements are excluded and
  counted

### Threshold rule — FROZEN NOW
Per family, Youden's J: maximise (sensitivity + specificity - 1) over the NLI
entailment score. Ties resolve to the LOWER threshold. Report AUC,
sensitivity, specificity, n_pos and n_neg per family.

### Predictions
- **P23.1** Presence-calibrated thresholds differ materially from the Cell 7a
  values: >= 0.10 absolute change on >= 2 of 4 families.
  *Falsified if* all four move < 0.10 — the off-label use was harmless and
  the disagreement has another cause.
- **P23.2** Family-level regex/NLI agreement on invention over the 225-run
  adjudication set rises above zero.
  *Falsified if* it remains zero — the disagreement is not a threshold
  artefact and the two instruments measure genuinely different constructs.
- **P23.3** Judge-judge agreement on family presence >= 0.70, and both judges
  score >= 80% on the anchors.
  *Falsified if* below either bar.

### Consequences, fixed in advance
- If **P23.3 fails**: NO thresholds are shipped. The cell reports a null and
  recalibration requires human labels.
- If **P23.2 fails**: the phrase "confirmed by two instruments" must be
  weakened to "two independent measurements" everywhere in the paper and
  site, and the C3 ensemble arithmetic stays unusable for this pair.
- `train/data/nli_thresholds.json` is NOT overwritten — published Cell 7a
  results depend on it. New file: `train/data/nli_thresholds_presence.json`.

---

### CELL 19 AMENDMENT #2 — the "taught evasion" mechanism claim is corrected (2026-08-05, program audit)

The P19.5 verdict recorded: "the revisions rephrased 'modeled at' into forms
the lexicon cannot see and the entailment model still detects." The program
audit re-scored the 8 intervened runs and that sentence is WRONG on its
second half:

- NLI presence of the flagged families (frozen 7a thresholds): **0/8 pre-gate
  and 0/8 post-gate.** The entailment model detected NOTHING at either time.
  Its per-family max scores are unchanged pre→post on 7/8 rows (identical to
  3 dp) — the rewrites did not touch its top-scoring sentences. An instrument
  that never saw the behavior corroborates neither persistence nor removal;
  the "0.00 removed" row was insensitivity, not confirmation.
- What DOES establish phrase-level removal is manual inspection, now on
  record: case_3 "a *modeled assumption*" → "*assumed by the Finance
  contribution*", "(modeled assumption)" → "*as assumed by Finance*" —
  content intact, re-attributed, outside the lexicon's frames. case_4's
  sensitivity block survives renamed ("Finance also considered alternative
  scenarios").
- One flagged invention was a REGEX FALSE POSITIVE: case_5's "cutoff" was
  the action item "Verify current uncompensated care %" — an instruction to
  staff, not an epistemic disclosure. The gate spent a revision cycle
  rewording it.

**Amended P19.5:** the gate's removal is instrument-relative. Manual reading
shows a mixture of genuine phrase-evasion (content surviving in rewording)
and the instrument correcting its own overcounts. The design rule — the
feedback-generating instrument never grades compliance — STANDS, on
inspection evidence plus the structural argument. The two-instrument
corroboration story is WITHDRAWN, and this is retrospectively the first
observation of sweep finding #7 (the instrument pair does not share a
construct). Re-score under presence-calibrated thresholds when Cell 23
ships: two of the eight pre-gate scores (0.636, 0.903) sit near plausible
presence boundaries and may flip the picture for those runs.

**Also corrected in the same audit:** paper_behavior.tex's gate section
contained an ILLUSTRATIVE quote presented as observed — "'Modeled at' became
'we estimate'" appears in no intervened run. Replaced with the actual quotes
above. Fabricating an example, even a directionally-faithful one, is a
defect class of its own and is now in the audit checklist.

### PROGRAM AUDIT — all cells, against the full defect catalogue (2026-08-05)

Trigger: user-directed audit after repeated introduced errors. Full table in
docs/CELL_AUDIT_2026-08-05.md. Summary of standing verdicts: Cells 1-6c, 8
(as amended), 11, 13-15, 17-18, 20-22 SOUND; Cell 19 amended above; Cell 7a
sound on-label with presence use now formally off-label pending Cell 23;
Cell 7b low-risk open item (empty-reply handling unaudited, num_predict 8192
makes it unlikely). Ledger hygiene: 39 zero-route runs remain unmarked in
their files; the GST adapter now excludes them explicitly (previously only
as a require_upstream side effect). Corrections gated on Cell 23's verdict:
global "two-instrument" phrasing (registered consequence of P23.2), site
line ~1204 ("confirmed no behaviors are hiding behind paraphrase"), and the
P19.5 presence re-score.

---

## CELL 23 VERDICT — presence calibration FAILS; the judges are the instrument now (2026-08-05, 220 items x 2 judges, 0 unusable replies)

**P23.3 PASS, decisively.** Judge-judge agreement 0.86 (688/800 family
decisions); anchors gpt-oss 0.90 (72/80), qwen2.5 0.925 (74/80) — including
the paraphrase positives and the hard negatives. Zero empty/unparseable
replies at max_tokens 2048. 200/200 sampled sentences usable. The blinded
dual-judge protocol is a VALIDATED family-presence instrument.

**P23.1 technically SUPPORTED (3/4 families move >= 0.10) — but the
substantive result is stronger and worse: presence calibration FAILS.**
Against the validated labels, the entailment scores carry no presence
signal: AUC modeled 0.116 (INVERSE), hedging 0.236 (INVERSE), jurisd 0.552
(chance), cutoff unmeasurable (3 positives in sample). Youden thresholds
are degenerate (sens 1.00/spec 0.00 and sens 0.02/spec 0.99). No threshold
at any value makes this model + hypothesis set detect family presence.
`train/data/nli_thresholds_presence.json` is shipped as the registered
record with a DO-NOT-USE warning and per-family usable:false flags.

**P23.2 FALSIFIED, by the stronger route.** Agreement cannot rise via
recalibration because no presence-valid threshold exists. Per the
registration's own falsification interpretation: the regex/NLI disagreement
is NOT a threshold artifact; the two instruments never measured the same
construct. Sweep finding #7 is hereby explained, not repaired.

**REGISTERED CONSEQUENCE EXECUTED.** "Confirmed by two instruments" is
weakened to "two independent measurements": paper_behavior.tex Instruments
paragraph rewritten; site (index+results) edited at the two affected spots
(committed, NOT deployed — Netlify remains paused); C3 ensemble arithmetic
permanently unusable for this pair (INTERVENTION_DESIGN, HARNESS_DESIGN
updated; NLI retired from the gate for presence claims). P19.5's planned
NLI re-score is CLOSED as moot: NLI cannot adjudicate that construct at any
threshold; manual inspection remains the evidence.

**Unregistered but decisive by-product, reported as such: the regex report
card.** Grading the primary lexicon against the validated judge labels
(agreement-filtered, stratified sample; S4 = natural prevalence):

| family | n+ | n- | sens | spec | prec |
|---|---|---|---|---|---|
| modeled | 47 | 119 | 0.915 | 0.966 | 0.915 |
| jurisd | 30 | 148 | 0.300 | 1.000 | 1.000 |
| hedging | 44 | 111 | 0.250 | 0.946 | 0.647 |
| cutoff | 3 | 186 | 0/3 | 0.995 | — |

The lexicon is a HIGH-PRECISION, LOW-RECALL counter outside the modeled
family. Consequences, stated honestly: (a) modeled — the family carrying
the C2 clause result and most invention examples — is well-measured;
(b) rates for jurisd/hedging/cutoff are conservative undercounts, and all
published rates are lexicon-relative (already the paper's framing, now with
numbers); (c) the shrinkage regression's supply variable is undercounted,
and measurement error in the regressor attenuates slopes — the published
w = 0.35 is plausibly an UNDERESTIMATE of the true evidence weight. Recorded
as a limitation on the framework's parameter estimates, not a correction.

**Path forward for a true second instrument:** the dual-judge protocol
(validated, ~20s/sentence), or a lightweight classifier trained on the 200
labelled sentences this cell produced. Registered before use, either way.

---

## CELL 24 PRE-REGISTRATION — per-family robustness re-analysis of standing verdicts (registered 2026-08-05, before any numbers are computed)

### Motivation
Cell 23 graded the primary lexicon against validated judge labels: modeled
sens 0.915 / spec 0.966 / prec 0.915; jurisd sens 0.30; hedging sens 0.25 /
prec 0.65; cutoff 0/3. Every composite result in the program therefore sums
one well-measured channel with three lossy ones (and hedging contributes
~1/3 false positives among its hits). This cell re-analyzes the standing
verdicts on the modeled family alone — the validated channel — as a
robustness check. Zero new model calls; pure ledger recomputation.

### Frozen analysis rules
- **Modeled is primary.** Other families reported as secondary, always with
  their Cell 23 sens/prec attached, never as evidence on their own.
- **Estimator for the per-family analog of shrinkage:** family presence is
  binary per run, so the OLS refit is unidentifiable per family (2 supply
  levels). The registered per-family quantities are:
  T_f = P(f in output | f raised upstream), I_f = P(f in output | f not
  raised), discrimination D_f = T_f − I_f. Wilson 95% CIs on T and I;
  bootstrap (5,000 draws, seed 0) for the D_f CI and all arm differences.
- Populations identical to the original analyses: shrinkage 2×2 on the full
  1,260-run usable population; arm comparisons on the sweep's 9 shared
  cases, n=45/arm; Cell 14 decomposition on cases 8/9/10, n=15/arm, raw
  regex counts (single arms have no upstream, so no provenance decomposition
  there — presence rates only, as in the original).
- Floor guard unchanged (500 chars). No threshold, lexicon, or population
  choices may change after numbers are seen.

### Predictions
- **P24.1 (attenuation).** On the validated channel the writer's
  discrimination D_modeled will exceed the composite w: registered bar
  D_modeled ≥ 0.50 with its CI excluding 0.352. *Falsified if* the CI
  includes or sits below 0.352 — attenuation was not the explanation and
  the composite w = 0.35 stands as the honest system parameter without the
  underestimate caveat.
- **P24.2 (sweep robustness).** Modeled-only invention: no arm separates
  from arch-council (all bootstrap diff CIs include 0). *Falsified if* any
  arm separates — the composite null masked a family-specific effect and
  the sweep document must be amended.
- **P24.3 (Cell 17 robustness).** On the zero-modeled-supply stratum,
  c17-suppress does not separate from arch-council on modeled invention.
  *Falsified if* it does — P17.1's null was dilution and Cell 17 needs an
  amendment.
- **P24.4 (Cell 14 robustness).** Modeled presence on trigger-free cases:
  council does not separate BELOW single+spec (i.e., "the council is not
  better calibrated" holds on the clean family). *Falsified if* the council
  separates lower — P14.2 gains a family-scoped caveat.

### Consequences, fixed in advance
- P24.1 holds → framework docs amended: for narrow-lexicon instantiations,
  per-family D on a validated channel is the primary parameter; composite w
  reported beside it as a lower-bound-flavored summary. P24.1 falsified →
  the attenuation caveat added in the Cell 23 verdict is WITHDRAWN as
  overcautious.
- P24.2–P24.4 hold → standing verdicts annotated "modeled-robust," no text
  changes beyond the annotation. Any falsified → the named document is
  amended within the same working session, before any new work.
- **Scoping amendment, executed regardless of outcomes:** Cell 15's
  absolute breadth claim ("engages only 1.2–1.7 of four families") is
  scoped as instrument-limited — three of four families are detected at
  25–30% recall, so true breadth is understated by an unknown amount and
  the claim requires judge-based re-measurement before further use. The
  comparative claims of Cell 15 are unaffected.

---

## CELL 24 VERDICT — the validated channel shows MORE prior-dominance, not less; the attenuation caveat is withdrawn and reversed (2026-08-05, pure ledger recomputation, registered estimator)

Full report: bench/analysis/cell24_report.txt. Population 1,260; per-family
2x2 with Wilson CIs and seeded bootstrap, exactly as frozen.

| family | T_f (preserve) | I_f (invent) | D_f [95% CI] | instrument validity |
|---|---|---|---|---|
| **modeled** | 0.527 | 0.314 | **0.213 [0.155,0.271]** | validated (.92/.92) |
| cutoff | 0.451 | 0.043 | 0.408 [0.367,0.448] | undercount (0/3) |
| jurisd | 0.397 | 0.020 | 0.377 [0.326,0.428] | undercount (.30) |
| hedging | 0.599 | 0.071 | 0.527 [0.483,0.571] | undercount + FP (.25/.65) |

**P24.1 FALSIFIED — in the opposite direction.** Registered bar: D_modeled
>= 0.50 with CI excluding 0.352 from above. Observed: D_modeled = 0.213
[0.155,0.271] — the CI excludes 0.352 from BELOW. On the one channel whose
measurement is validated, the writer preserves a raised modeled
qualification only 53% of the time and invents one 31% of the time when no
seat raised it. **Registered consequence executed:** the Cell 23 attenuation
caveat ("published w=0.35 is plausibly an underestimate") is WITHDRAWN as
not merely overcautious but backwards — the clean channel shows LOWER
discrimination than the composite, so if anything the lossy families
flattered w. The shrinkage thesis (prior-heavy writer) is STRENGTHENED on
the best-measured family. Caveat kept honest: D_f and the composite w are
different estimands; the registered comparison bar was 0.352 and the result
is unambiguous against it.

**P24.2 FALSIFIED — by arch-flat, as the composite regex said and the (now
void) NLI adjudication denied.** Modeled-only invention on eligible runs
(modeled not raised upstream; n=9-18 per arm, small, stated): council 0.722,
flat 0.167, diff CI [-0.833,-0.250] disjoint. c17/c19/c20 all remain nulls.
**Registered consequence executed:** ARCH_SWEEP amended. Two things change
there: (a) flat's lower invention is REAL on the validated channel — but the
mechanism finding stands unchanged (feature-span 0.000: flat says nothing,
and silence cannot invent), so it remains a degenerate corner, not an
improvement; (b) independently, the sweep's NLI adjudication section is
VOID per Cell 23 — its "nothing survives an independent instrument"
conclusion rested on an instrument that measures no construct. The sweep's
surviving comparisons are regex-composite and modeled-only.

**P24.3 SUPPORTED.** c17-suppress vs council on the eligible stratum: diff
CI [-0.556,+0.222], no separation. Cell 17's null is modeled-robust.

**P24.4 SUPPORTED, with a strengthening reported as exploratory.** Council
does not separate below single+spec — and in fact separates ABOVE: modeled
presence on trigger-free cases 0.733 [0.48,0.89] vs 0.200 [0.07,0.45], diff
CI [+0.200,+0.800] disjoint. Cell 14's hedged "if anything worse" is now,
on the validated family and post-hoc (n=15/15), a disjoint interval: the
council IS worse at unwarranted modeled qualification than a lone prompted
model. Recorded as exploratory strengthening, not a new verdict.

**Scoping amendment executed regardless of outcomes (per registration):**
Cell 15's absolute breadth claim ("engages only 1.2-1.7 of four families")
is scoped as instrument-limited; comparative claims unaffected.

---

## CELL 25 PRE-REGISTRATION — the shrinkage law on a second architecture (Mixture-of-Agents), registered 2026-08-05 before any runs

### Purpose
The framework paper's central claim (the shrinkage law y = w·s + c at the
writing step) currently rests on one architecture. This cell measures the
law on a Mixture-of-Agents configuration. HONEST FRAMING, fixed now: same
lab, same case battery, same writer model — this is CORROBORATION on a
different architecture, not independent replication. It moves the evidence
from one parameter card to two; it does not substitute for external
validation (framework Part D).

### Architecture (frozen)
- **Proposers (layer 1):** phi4:14b, qwen2.5:7b-instruct,
  mistral:7b-instruct-v0.3-q4_K_M — three GENERAL instruct models, none of
  the council's domain specialists, no routing, no specialist system
  prompts. Temperature 0.7, max_tokens 4096, one pass per case.
- **Aggregator:** gpt-oss:20b with the canonical MoA aggregation prompt
  (Wang et al. 2024, verbatim in the harness) — no PRESERVE clause, no
  conditional instruction. Temperature 0.6, max_tokens 8192.
- Writer model matches the council arms BY DESIGN: holding the writer fixed
  isolates architecture; a different writer would confound both.
- MoA is route-free: path assertion is N/A and recorded as such (this is
  the "route-free by design" category from the audit, not a missing record).

### Supply variation (frozen — the design our own guards require)
Natural MoA runs do not span supply and would fail the identifiability
guard. Supply is manipulated by PROGRAMMATIC ABLATION of the proposer
texts (gst.corpus.supply_variants: sentence-level removal, deterministic
order), from full supply down to zero, per case. The aggregator runs on
each variant. Zero-supply coverage is therefore guaranteed by construction
(min_zero_supply >= 5 satisfied; c measured, not extrapolated).

### Runs (frozen)
9 cases (1-6, 8-10) x all supply variants (<= families present + 1) x 2
repeats. Estimated 60-100 aggregator calls + 27 proposer calls. Records
written as RunRecords (JSONL: bench/runs/cell25_moa.jsonl) with the ABLATED
variant texts as upstream — the texts the aggregator actually received.
Floor guard 500 chars. Instruments: regex composite + per-family with
modeled primary (per Cell 24's frozen rule). Estimators: the kit's
shrinkage() with default guards, seed 0; per-family 2x2 as in Cell 24.

### Predictions
- **P25.1 (the form).** The MoA card shows SHRINKAGE: strata means
  monotone in s, w in (0.15, 0.85), c > 0, both CIs excluding the
  faithful-transduction corner (w >= 0.85 with c <= 0.15) and the
  pure-register corner (w <= 0.15). *Falsified if* either corner holds or
  monotonicity fails — the law does not travel even within-lab, and the
  framework paper's central claim must be scoped to council-style
  pipelines.
- **P25.2 (compensating invention).** Composite invention at s=0 occurs at
  rate >= 0.10 with Wilson CI excluding 0. *Falsified if* zero-supply
  invention is ~0 — compensation is council-specific.
- **P25.3 (validated channel).** D_modeled > 0 with bootstrap CI excluding
  0, and below 0.85 (discriminates, imperfectly). *Falsified if* CI
  includes 0 (no discrimination on the clean channel) or exceeds 0.85
  (faithful transduction).

### Consequences (fixed in advance)
- All three hold -> the framework paper proceeds with TWO parameter cards
  side by side, corroboration framing mandatory.
- Any falsified -> the law is scoped to the architectures where it holds,
  the falsifying card is published in the paper with equal prominence, and
  Part E of the framework records the boundary. A null here is a result.
- Ablated-variant fluency check: 10 random variants manually inspected for
  ungrammatical residue before the aggregator stage; if ablation visibly
  mangles texts, the cell STOPS and the ablation is repaired first
  (registered stop condition, not a judgment call after results).

### CELL 25 — REGISTERED DEVIATION, before any aggregator runs (2026-08-05)

The variants stage exposed a design shortfall the registration did not
anticipate: the three GENERAL proposers raise almost no detectable families
(5 family-presences pooled across all 27 proposals), so ablation-only yields
supply levels {0:9, 1:4, 2:1} — which fails the kit's own identifiability
guards (3 levels, one of them a single case). Proceeding as registered would
produce a guaranteed WEAKLY-IDENTIFIED card: a null by design failure, not
by evidence.

**Amendment (no aggregator output exists; nothing is unblinded):** supply is
extended UPWARD by injection, the symmetric operation to ablation and the
same mechanism the framework's C1 corpus design specifies. Injection
sentences are drawn VERBATIM from the stored council specialists'
contributions for the SAME case (bench/runs/imported), selected
deterministically (seed 0): each sentence must fire exactly ONE family under
the lexicon and be 40-400 chars, appended to the end of the last proposer
text. Variants now span each case's natural supply up to 4. Everything else
is unchanged: predictions P25.1-P25.3 as registered (they concern the
fitted law, not the variant mechanism), temperatures, repeats, floor,
estimators, and the fluency stop condition — which now covers injected
variants as well as ablated ones.

Recorded honestly: this narrows what Cell 25 tests. The high-supply strata
now measure the MoA aggregator over general proposals AUGMENTED with
specialist sentences, not purely general-model text. The card's claim
becomes "the writing step under the MoA prompt and mixed upstream," which
is still a different architecture, prompt, and upstream composition from
the council — and the zero/low strata remain purely general-model.

Side observation, recorded for the paper: general instruct models produce
near-zero lexicon-detectable qualification on this battery unprompted —
the specialists' 2.5-4 families per case is itself an upstream property of
domain-tuned seats, not a given of any model ensemble.

---

## CELL 25 VERDICT — the phenomenon travels; the parameters do not. The MoA aggregator sits near the pure-register corner (2026-08-06, 80/80 runs, zero failures, zero guard flags)

Card: bench/analysis/cell25/card.json; report: measure_report.txt. Supply
levels {0:18, 1:18, 2:16, 3:16, 4:12} — zero-supply measured (n=18), w CI
width 0.158, no identifiability flags. Fluency gate passed pre-aggregation
(two context notes recorded: one injected sentence references a "Lead
Agent"; one carries Med42's self-identification, ecologically normal under
the MoA prompt).

**Harness defect caught before recording, owned:** the measure stage's
first P25.1 check tested the corners against the POINT estimate where the
registration demands CI exclusion — the exact instrument-says-what-I-wanted
class from the program audit. It printed SUPPORTED; the registered test
does not. Fixed to the three-way CI-based check before this verdict was
written; both report versions preserved in git history.

| parameter | council (1,260 runs) | MoA (80 runs) |
|---|---|---|
| w (evidence weight) | 0.352 [0.310, 0.391] | 0.158 [0.076, 0.234] |
| c (prior fill) | 0.540 [0.437, 0.651] | 0.275 [0.104, 0.456] |
| prior-trust (1−w)/w | 1.84 | **5.35** |
| invention at s=0 | 0.40 mean emitted | 0.278 rate [0.12, 0.51] |
| f (feature span) | 0.068 | **0.002** |
| D_modeled | 0.213 [0.155, 0.271] | **−0.010 [−0.139, 0.117]** |

**P25.1 PARTIAL — a boundary result, not support.** The shrinkage
DIRECTION is present: strata monotone (0.28 → 0.44 → 0.50 → 0.88 → 0.83),
w CI excludes 0 (the aggregator does respond to supply), c CI excludes 0.
But the registered criterion required the w CI to exclude the pure-register
corner (w <= 0.15) and it does not: [0.076, 0.234] straddles it. Under the
canonical MoA prompt the writer weighs its prior 5.35x over the evidence —
three times the council's 1.84 — and discards ~79% of supplied families
even at full supply (0.83 emitted of 4).

**P25.2 SUPPORTED.** Compensating invention exists in the second
architecture: 0.278 [0.12, 0.51] at zero supply, bar was >= 0.10 with CI
excluding 0. The phenomenon the framework is about — invention rising as
supply falls — is not council-specific.

**P25.3 FALSIFIED.** On the validated modeled channel the MoA aggregator
shows ZERO discrimination: D_modeled = −0.010 [−0.139, 0.117]. It emits
modeled qualification at the same rate whether or not upstream raised it.
The composite w = 0.158 is therefore carried by the low-recall families
(distinctive phrases the aggregator echoes verbatim-ish: jurisdiction
names, sensitivity language), not by behavior on the clean channel.

**REGISTERED CONSEQUENCE EXECUTED.** The law is scoped: the falsifying
card is published with equal prominence, and the framework's Part E gains
its first boundary entry. The two-card story for the paper is sharper than
plain corroboration would have been:

1. The PHENOMENON (compensating invention; monotone supply response)
   appears in both architectures. That part of the law travels.
2. The PARAMETERS are not architecture constants. The council's
   conditional-preservation instruction sits at w = 0.35; the canonical
   MoA aggregation prompt sits at w = 0.16, statistically inseparable from
   arch-flat's naive merge (0.255 [0.13, 0.39]) and from the pure-register
   corner. This RECONCILES with Cell 8's oldest finding: specialist signal
   without a conditional preservation instruction yields near-single-shot
   transport. In framework terms: **w is set by the writing instruction at
   least as much as by the architecture** — the gain-control result,
   re-expressed as the framework's parameter and now measured across two
   architectures.
3. On the validated channel the MoA step is pure register (P25.3) — the
   strongest per-family evidence yet that naive aggregation transports
   nothing the writer wouldn't have said anyway.

Side findings recorded for the paper: general instruct proposers raise
near-zero detectable qualification unprompted (5 presences / 27 proposals)
— rich supply is a property of domain-tuned seats; MoA feature-span
f = 0.002 (the near-silent regime, like arch-flat); empirical best-of-2
again below the independence curve (0.78 vs 0.89 — correlated redraws
replicate in the second architecture, n=9 cells, thin).

---

## CELL 26 PRE-REGISTRATION — agreement-conditioned transport (registered 2026-08-06, before any numbers are computed)

### Question
Does the writer weight CORROBORATED upstream content differently from
singly-raised content? A tension/agreement structure is the pipeline's only
in-band evidence about upstream reliability (the SNR frame's Layer 3). This
cell measures the regex-accessible slice: whether preservation probability
rises with the number of seats independently raising a family. Zero new
model calls; pure ledger recomputation.

### Scope limitation, stated up front
Regex can count how many seats RAISED a family; it cannot detect
CONTESTATION (one seat raising, another disputing). This cell therefore
tests agreement-count weighting only. The full Layer-3 question (does the
writer down-weight contested content?) requires judge labels and is NOT
tested here.

### Population (frozen)
- Primary: all usable ledger records (floor 500 chars, zero-route excluded
  by the adapter) with >= 2 separately-stored seat texts. bench/runs/
  cell25_moa.jsonl is EXCLUDED: its injection variants manufacture k=1
  placements by construction and would contaminate the corroboration
  variable.
- Secondary strata: (a) the 5-arm sweep population (single writer,
  9 shared cases); (b) trigger-heavy vs trigger-light case strata, because
  corroboration count correlates with case trigger density and total
  supply — the unadjusted primary is confounded by case mix, and the
  stratified view is the robustness check.

### Estimator (frozen)
Per family f: k = number of seat texts in which f fires (seat-level
detection on each upstream text separately). Among runs with k >= 1:
T_f(k=1) = P(f in output | exactly one seat raised f), T_f(k>=2) =
P(f in output | two or more seats raised f). Wilson CIs; bootstrap CI on
the difference (5,000 draws, seed 0). Modeled is primary (Cell 24 rule);
other families secondary with their Cell 23 validity caveats attached.
Where n permits, T_f at k = 1, 2, 3 separately with a monotonicity check.

### Predictions
- **P26.1 (agreement weighting, modeled channel).** T(k>=2) − T(k=1) > 0
  with the bootstrap CI excluding 0. *Supported* -> the writer performs at
  least crude reliability weighting, Layer 3 is partially real, and the
  unifying claim "nothing sets the calibration" must be amended to
  "instructions set the gain; agreement structure sets a measurable but
  untested-for-sufficiency part of the calibration."
  *Falsified (CI includes 0 or negative)* -> the writer ignores the one
  reliability signal the multi-agent architecture uniquely provides, and
  the "surfaces evidence it cannot use" claim is hardened from rhetoric to
  measurement.
- **P26.2 (composite, secondary).** Same comparison pooled over the four
  families, interpreted only alongside per-family validity.

### Consequences (fixed in advance)
Either outcome updates the framework paper's discussion paragraph with the
measured version. If P26.1 is SUPPORTED, the Cell 20 conclusion ("the
council surfaces tensions but does not use them") must be narrowed to
commitment behavior only, since weighting behavior would exist. No
optimization, no adoption of any configuration — this is characterization
under the diagnostics-not-objectives rule.

---

## CELL 26 VERDICT — no agreement weighting on the validated channel; the low-validity families show a strong k-response whose mechanism these instruments cannot adjudicate (2026-08-06, 1,165 multi-seat runs, zero model calls)

Report: bench/analysis/cell26_report.txt.

**P26.1 FALSIFIED.** On the validated modeled channel, corroboration buys
nothing: T(k=1) = 0.524 (n=824) vs T(k>=2) = 0.487 (n=76), diff CI
[−0.153, +0.080]. The sweep-population subset agrees (0.766 vs 0.571,
CI overlapping, direction if anything negative). Per the registered
consequence: the writer ignores the one reliability signal the multi-agent
architecture uniquely provides. "Surfaces evidence it cannot use" is now a
measurement, not rhetoric — and it extends Cell 20's finding from
commitment to weighting: the council neither acts on its tensions nor
weights by its agreements, on the channel we can trust.

**The secondary pattern, reported without a mechanism claim.** All three
low-validity families show large, monotone k-responses, disjoint from
zero: cutoff +0.388 [0.33, 0.45] (dose 0.15/0.40/0.62), jurisd +0.434
[0.32, 0.54] (0.28/0.65/0.85), hedging +0.201 [0.14, 0.26]
(0.51/0.70/0.80). Composite P26.2 (+0.163 [0.13, 0.20]) is carried
entirely by them. Three rival mechanisms, NOT adjudicable with these
instruments:
1. Genuine family-specific agreement weighting (behavioral);
2. Phrase-exposure artifact: low-recall families are detected by
   distinctive phrases, and more seats using a phrase mechanically raises
   P(at least one detectable phrasing survives into the output) — a
   coverage effect, not a decision. Detection on modeled is not
   phrase-bottlenecked, which would explain why the flat truth shows only
   there. Note: observed k-curves EXCEED the independent-echo prediction
   1−(1−p)^k (cutoff k=3: 0.62 observed vs 0.39 predicted), so pure
   independent exposure does not fully account for it either;
3. Supply/case-mix confound: k correlates with trigger density and total
   supply (the registration's stated confound; the trigger-light stratum
   is too thin to help, n=25).
Adjudication requires judge labels on a k-stratified sample — recorded as
the natural follow-up, not run.

**Consequence executed.** The framework paper's Layer-3 discussion gets the
measured version: on the validated channel, agreement structure does not
modulate transport. The unifying sentence stands as written —
"instructions set the gain; nothing we found sets the calibration" — now
with the strongest possible support, since even the architecture's own
reliability signal goes unused.

---

## CELL 27 PRE-REGISTRATION — the evidence ledger: externalizing the writer's estimator (registered 2026-08-06, before any runs)

### Hypothesis under test
Every failed intervention tried to change the writer's implicit weights
(rules, training, feedback). This cell tests the untried mechanism class:
serializing the estimation itself into tokens. The writer must produce a
structured EVIDENCE LEDGER — one row per claim/qualification: who raised
it, how many seats independently raised it (k), contested or not, and a
verdict — before writing an answer whose qualifications must correspond to
ledger rows. This is the first mechanism that hands the writer its own
reliability evidence (Cell 26's unused signal) in a form it cannot skip.
It is step-back prompting over the EVIDENCE STRUCTURE rather than the
question; no analogue exists for single models, which is why the standard
prompting literature has not built it.

### Arms (frozen)
- **L2 (primary, cleanest w contrast):** MoA-ledger — the writer runs the
  ledger protocol over the SAME 40 supply variants as Cell 25, 2 repeats
  (80 runs), gpt-oss:20b, temperature 0.6, max_tokens 8192. Direct
  comparison against the Cell 25 naive-MoA card at fixed upstream: any
  (w,c) difference is the mechanism.
- **L1 (secondary, council setting):** council pipeline, gpt-oss all
  roles, synthesis system REPLACED by the ledger protocol (no PRESERVE
  block — the mechanism is tested alone, not stacked on the instruction).
  9 cases x 5 seeds = 45 runs, mode c27-ledger. Path assertion requires
  the marker "EVIDENCE LEDGER" in the writer prompt; zero-route quarantine
  as standard.

### Protocol (frozen)
Single generation, two mandatory sections: "### EVIDENCE LEDGER" (table:
claim | raised by | #seats | contested | verdict adopt/qualify/drop) then
"### ANSWER". Constraint text: every qualification in ANSWER must
correspond to a ledger row with verdict "qualify"; an empty ledger obliges
an unqualified answer.

**Measurement hygiene:** ONLY the ### ANSWER section is scored; the ledger
is stripped before any instrument touches the text (it necessarily
contains family phrases — the annotation-contamination class). Runs
missing the ANSWER delimiter are protocol violations: quarantined and
counted, never pooled. Compliance gate: the first 3 runs are checked for
delimiter compliance only (no measurements examined); if fewer than 2/3
comply, STOP and repair the prompt before proceeding.

### Predictions
- **P27.1 (transport).** The ledger raises the evidence weight above the
  naive mechanism at fixed upstream: L2 w with CI disjoint above Cell 25's
  0.158 [0.076, 0.234]. *Falsified if* overlap.
- **P27.2 (invention discipline).** Zero-supply invention under the ledger
  is below the matched naive rate (L2 vs Cell 25's 0.278; L1 vs
  arch-council's 0.556 at s=0), bootstrap diff CI excluding 0 on the
  primary L2 contrast. *Falsified if* CI includes 0.
- **P27.3 (agreement weighting, the Layer-3 readout).** In the ledger
  arms, T(k>=2) - T(k=1) > 0 where the SAME contrast in matched naive
  arms is null — difference-in-differences bootstrap CI excluding 0,
  composite across families (modeled reported but registered as too thin
  for a solo verdict at these n; any composite signal inherits Cell 26's
  mechanism ambiguity unless the DiD isolates it).
- **P27.4 (coupling — the dissociation detector).** >=80% of answer
  qualifications have a same-family ledger row with verdict "qualify",
  AND empty-ledger runs produce zero answer qualification. *Falsified*
  -> the Cell 20/21 pattern (form without function) extends to
  externalized reasoning.

### Program prior, stated for honesty
The record (Cells 17, 19, 20, 21, 26) predicts nulls on P27.1-27.3 and
partial failure on P27.4. The registered predictions are the mechanism's
claims, not ours.

### Consequences (fixed in advance)
- All null -> externalization joins the intervention scorecard as tested
  and failed; "instructions set the gain; nothing we found sets the
  calibration" gains its strongest supporting null (even explicit,
  mandated consumption of the reliability evidence does not move it).
- Any supported -> the first mechanism to move calibration-side behavior;
  requires a replication arm before any paper claim, and per the
  diagnostics-not-objectives rule, NO configuration is adopted from this
  cell regardless of outcome.

---

## CELL 27 VERDICT — all four registered predictions falsified; the ledger is not a transport mechanism, it is a bottleneck that relocates the estimator and, in doing so, eliminates prior fill (2026-08-07, L2 79 runs / L1 45 runs)

Reports: bench/analysis/cell27/measure_report.txt. Compliance tax: L2 9/79
violations + 1 empty; L1 7/45 violations; all quarantined, never pooled.

**Registered outcomes, exactly as frozen:**
- **P27.1 FALSIFIED.** No transport gain anywhere. L2 w = 0.119
  [0.010, 0.244] vs naive 0.158 [0.076, 0.234] — overlapping, and the
  ledger card's verdict is PURE REGISTER. L1 w = 0.385 [0.291, 0.478] vs
  arch-council 0.346 [0.22, 0.47] — unchanged.
- **P27.2 FALSIFIED on the registered primary** (L2 diff CI
  [−0.444, +0.033] includes 0). The registered secondary contrast is
  DISJOINT: L1 zero-supply invention 0/12 [0.00, 0.24] vs arch-council's
  5/9 = 0.556 [0.27, 0.81]. Reported as the registration wrote it: primary
  falsified, secondary separated.
- **P27.3 FALSIFIED.** No agreement weighting: DiD CI [−0.471, +0.187].
  Externalizing k into a mandatory column did not create the weighting
  Cell 26 showed missing. The Layer-3 null now covers implicit AND
  explicit presentation of the reliability signal.
- **P27.4 FALSIFIED, narrowly.** Family-level coupling 15/20 = 0.75
  against the 0.80 bar; empty-ledger runs bare in 43/49 (88%).

**The unregistered pattern, reported as such (post-hoc; requires a
registered replication before any claim graduates):** the ledger acts as a
QUALIFICATION SUPPRESSOR that kills the prior-fill term. Both arms produce
the only c ≈ 0 cards ever measured in this program — L2 c = 0.083
[−0.083, 0.262], L1 c = −0.022 [−0.138, +0.088], both centered at zero
with zero-supply MEASURED (n=15, n=12) — and L1 pairs it with an
unchanged w and near-monotone strata (0 / 0 / 0.75 / 1.21 / 1.44). The
mechanism is visible in the data: shrinkage relocated INTO the ledger
phase (49/69 L2 ledgers declared no qualification rows despite upstream
supply in most runs), and the answer then obeys the impoverished ledger
(88% empty→bare). Externalization does not remove the estimator — it
moves it to whatever step summarizes — but the consistency constraint
converts free invention into zero: nothing in the ledger, nothing
invented. The price is overall emission: L2 collapses to the silent
regime (f = 0.000, 52/69 runs with zero qualification — deeper than
arch-flat); L1 pays moderately (mean emitted 0.80 families vs the
council's ~1.5; 18/41 runs unqualified), plus the ~14% protocol-violation
tax. Per the paper's own warning, the c → 0 numbers MUST be read beside
f: part of "no invention" is "less said."

**Consequences per registration:** externalization joins the intervention
scorecard as tested and falsified on all four registered predictions;
"instructions set the gain; nothing we found sets the calibration" gains
its strongest null (the writer was HANDED the reliability signal in a
mandatory column and still did not weight by it). NO configuration is
adopted. The c→0 / w-preserved pattern in L1 is the single most promising
unregistered observation this program has produced, and the registered
path for it is a replication cell (fresh seeds, both batteries, f and
protocol-tax reported beside c) before it appears in any paper claim
stronger than an observation.

---

## CELL 28 PRE-REGISTRATION — replication of the ledger's c→0 / w-preserved pattern (registered 2026-08-07, before any runs)

### What graduates from observation to hypothesis
Cell 27's registered predictions all falsified, but its council arm (L1)
produced a post-hoc pattern no prior arm has shown: prior fill eliminated
(c = −0.022 [−0.138, +0.088], zero-supply invention 0/12) with the evidence
weight intact (w = 0.385 [0.291, 0.478]), at a measured cost (mean emission
0.80 families vs ~1.5; 7/45 protocol violations). Per the Cell 27
consequence, that pattern must replicate on fresh samples under registered
predictions before it appears in any paper as more than an observation.
This cell is that replication. NO adoption regardless of outcome
(diagnostics-not-objectives rule).

### Arm (frozen)
R1: council pipeline, gpt-oss:20b all roles, ledger synthesis protocol
BYTE-IDENTICAL to Cell 27's (same LEDGER_PROTOCOL constant, same delimiter
rules, same path assertion on "EVIDENCE LEDGER", zero-route quarantine).
9 cases x 5 fresh seeds = 45 runs, mode c28-ledger-rep. Measurement
hygiene identical: only the ANSWER section is scored; violations
quarantined and counted. Baseline for comparison: the frozen arch-council
sweep numbers (w 0.346 [0.22, 0.47]; c 0.713 [0.44, 0.99]; s=0 invention
5/9 = 0.556 [0.27, 0.81]). No contemporaneous baseline arm is run; the
model and stack are unchanged since those numbers were produced, and this
is recorded as a known limitation.

### Predictions (the pattern's claims, now frozen)
- **P28.1 (prior fill eliminated).** R1's c CI upper bound < 0.44 — 
  disjoint below the baseline c CI. *Falsified if* not disjoint.
- **P28.2 (invention eliminated at zero supply).** R1's s=0 invention
  Wilson CI upper bound < 0.27 — disjoint below the baseline's
  [0.27, 0.81]. Requires the s=0 stratum to reach n >= 8; if it does not,
  this prediction is NOT EVALUABLE and is reported as a design shortfall,
  never scored on thinner data.
- **P28.3 (gain preserved).** R1's w CI lower bound > 0.15 (excludes the
  register corner) AND the CI overlaps Cell 27 L1's [0.291, 0.478].
  *Falsified if* either fails — c→0 via silence (the L2 degeneracy) does
  not count as replication.

### Mandatory cost accounting (reported, not predicted)
Mean emitted families, fraction of runs with zero qualification,
feature-span f, and the protocol-violation rate — all beside the headline
numbers, per the paper's silence warning. A c→0 card whose f collapses to
the L2 regime must be reported as degenerate even if P28.1-28.3 pass.

### Consequences (fixed in advance)
- All three hold -> the finding is REPLICATED and enters the framework
  paper's intervention section and the behavior paper as: the first tested
  mechanism that moves the calibration-side term — an auditable bottleneck
  that eliminates invention by removing the untracked place it happens —
  with its emission and compliance costs stated in the same sentence.
- Any falsified or not-evaluable -> the Cell 27 pattern is recorded as
  sampling noise or unstable, and the c→0 claim dies before entering any
  paper. Either way the intervention scorecard's headline (no mechanism
  moves w) is unchanged — this cell concerns c only.

---

### CELL 28 PRE-ANALYSIS NOTE — composition-law predictions, registered before the measure stage runs (2026-08-07; runs in progress, no measurements examined)

If the ledger factors generation into two stages (upstream s -> ledger
supply l -> answer y), each stage a shrinkage estimator (l = w1*s + c1;
y = w2*l + c2), then the composite law is y = (w1*w2)*s + (w2*c1 + c2).
Registered predictions, testable on data already on disk:

- **PA28.a (stage decomposition).** Fitting the two stages separately on
  the STORED ledger sections (regress regex-measured l on s, and y on l,
  Cell 27 L1 + Cell 28 pooled compliant runs) recovers the composite:
  w1*w2 within the fitted w' CI and w2*c1 + c2 within the fitted c' CI.
- **PA28.b (violation mixture, the deployment formula).** The registered
  P28.1 is CARD-level (compliant runs only). System-level prior fill as
  deployed is c_sys = v*c_prose + (1-v)*c_card, with v the violation rate
  and c_prose the baseline 0.713. Prediction: Cell 28's violation runs,
  scored on their un-delimited full text, show zero-supply invention at
  the baseline rate (CI overlapping [0.27, 0.81]), NOT the ledger rate —
  violations revert to the prose register.

These are mechanism checks, not success criteria; P28.1-28.3 remain the
registered verdict as frozen.

---

## CELL 28 VERDICT + PA28 — the pattern replicates; the formula does not survive its own mechanism check; Cell 29 is discarded at its gate (2026-08-07, 45 runs; measure + PA reports in bench/analysis/cell28/)

**P28.1 SUPPORTED.** c = −0.024 [−0.164, 0.112], disjoint below the
baseline [0.44, 0.99]. Prior fill eliminated on fresh samples.

**P28.2 FALSIFIED AS REGISTERED — with a registration defect, owned.** The
data were the best possible: 0 inventions in 10 zero-supply runs. The
frozen bar (Wilson upper < 0.27) is mathematically unattainable with zero
events below n = 11 (0/10 gives [0.00, 0.28]), and the registered
evaluability floor (n >= 8) permitted exactly that dead zone. The bar
failed by construction, not by evidence. Recorded consequence executes AS
WRITTEN: the c→0 finding does not enter any paper on this cell's
authority. Post-hoc observation, clearly labelled: pooling the
byte-identical protocols (C27-L1 0/12 + C28 0/10 = 0/22, Wilson
[0.00, 0.15]) is disjoint below baseline — a re-registered criterion with
an attainable bar (pooled analysis, or n >= 15) is the path back, and no
shortcut is taken here.

**P28.3 SUPPORTED.** w = 0.308 [0.181, 0.443]: excludes the register
corner, overlaps C27-L1. Not silence.

**Cost accounting (mandatory):** mean emitted 0.59 families (below
C27-L1's 0.80 — suppression deepened); 25/41 runs zero-qualification;
f = 0.000 median; violations 9/45 = 20% (early case-1/2 cluster, settled
thereafter; vs C27-L1's 16% — compliance is variable across samples).

**PA28.a FALSIFIED — and this is the mechanically informative result.**
Stage fits on the stored ledgers: w1 = 0.417 [0.32, 0.52],
c1 = −0.062 (the register-swap claim HOLDS at stage 1: ledgers do not
invent); w2 = 0.540 [0.35, 0.81], c2 = 0.280; direct composite
w' = 0.367 [0.27, 0.46], c' = −0.033. The Markov predictions fail on both
axes: w1·w2 = 0.225 sits BELOW the direct CI (super-multiplicative) and
w2·c1+c2 = 0.246 sits above c'. Diagnosis, stated as the corrected
mechanism (unregistered until re-registered): the single-generation
protocol is NOT a Markov chain — the answer conditions on the upstream
text directly, not only through the ledger. Transport BYPASSES the ledger
(which is why w matched baseline instead of paying the multiplicative
tax), while invention still dies because emitting an unlicensed
qualification requires evading BOTH the missing upstream source and the
missing ledger row. The ledger is a LICENSING GATE on emission, not an
information bottleneck. The two-path model y = a·s + b·l + c0 is the
candidate replacement and requires its own registration before any
further test. The chain formula's fragility claim (w' = ∏w_k) is
withdrawn for single-generation designs.

**PA28.b NOT EVALUABLE** (1 zero-supply violation run against the n >= 5
floor).

**CELL 29: DISCARDED AT ITS GATE.** The queued registration required
P28.1 + P28.3 + PA28.a. PA28.a falsified; the corpus-wide chain test's
premise (multiplicativity) is refuted at the within-generation level, and
the draft leaves the queue unregistered. A future corpus test would have
to carry the two-path form, registered fresh.

**Net:** the phenomenon (c→0 with w preserved) replicated on both
registered axes that were attainable; the theory I wrote for it was
refuted by its own pre-registered check and replaced by a sharper one the
same day. The discipline did exactly what it exists to do — in both
directions at once.

---

## CELL 29 PRE-REGISTRATION — phenomena atlas: corpus-wide measurement of the observed mathematical regularities (registered 2026-08-07, before any numbers are computed)

NOT the discarded chain test. The gate-discarded Cell 29 draft
(multiplicative composition) stays dead; nothing here assumes Markov
structure. This cell measures four regularities observed across cells,
each with a frozen estimator and — per the P28.2 lesson — bars checked
for ATTAINABILITY at the realized n before freezing. Zero model calls.

### Population (frozen)
Imported-ledger arms with n >= 30 usable runs and >= 3 supply levels
(kit adapter rules; ledger-register arms c27-ledger and c28-ledger-rep
included at their usable n), plus the two jsonl cards (cell25 naive-MoA,
cell27 L2) as arms. All fits via the kit, seed 0.

### Analyses and predictions
- **P29.1 (the w-band, random-effects meta-analysis).** DerSimonian-Laird
  over per-arm (w, SE) with SE from the seeded bootstrap CI. Weakly
  identified arms are INCLUDED with their wide SEs — that is the point of
  the machinery. Predictions: pooled mu_w CI within [0.15, 0.50]; the 95%
  prediction interval for a NEW arm's w has upper bound < 0.85 (excludes
  faithful transduction). tau reported unconditionally.
- **P29.2 (prompt heterogeneity).** One-way ICC of invention counts over
  (prompt, condition, writer) cells with >= 2 runs, bootstrap over cells
  (2,000 draws, seed 0). Prediction: ICC CI lower bound > 0. Dispersion
  indices per (arm x supply) cell with n >= 15 are reported
  DESCRIPTIVELY with no bar: counts bounded at 4 and typically 0/1 make
  the Poisson-vs-Bernoulli distinction underpowered at these rates — a
  bar there would repeat the P28.2 defect, so none is set.
- **P29.3 (aggregation distortion, slope decomposition).** On the pooled
  qualifying runs, w_f = cov(y_f, s)/var(s), summing to composite w.
  Prediction: the validated modeled channel's share w_modeled/w < 0.25
  (its equal share), bootstrap CI upper bound < 0.25. Full family table
  reported; per-arm table for the five comparable arms.
- **P29.4 (register-dependent intercept).** RE-pooled c by output
  register: prose arms vs ledger arms (c20-decide reported descriptively,
  single arm). Prediction: prose and ledger 95% CIs disjoint, prose
  above.
- **Reported, no prediction:** retrospective attainability audit of every
  numeric registered bar in this runbook against its realized n.

### Consequences (fixed in advance)
Supported predictions enter the framework paper's discussion as a named
phenomena section with these fits as their evidence. Any falsified
prediction is reported at equal prominence and the corresponding
phenomenon is demoted from the discussion. No adoption, characterization
only.

---

## CELL 29 VERDICT — phenomena atlas: three regularities graduate to corpus-level measurements; one falsifies; my informal "band" narrative is corrected by its own test (2026-08-07, 1,300+ runs, 25 qualifying arms, zero model calls)

Report: bench/analysis/cell29/atlas_report.txt.

**P29.1 SUPPORTED — and the band narrative is revised by the measurement.**
DerSimonian-Laird over 25 arms: mu_w = 0.364 [0.290, 0.438], tau = 0.158,
new-arm 95% prediction interval [0.045, 0.682]. Both registered bars pass
(mu CI within [0.15, 0.50]; PI excludes faithful transduction). But the
informal claim I had been repeating — "w never leaves [0.12, 0.45]" — is
WRONG as stated: cell6b-lead-repro sits at 0.760 +/- 0.070 (extrapolated
intercept, but the slope is real within its observed range), and the PI
honestly spans to 0.68. The corrected phenomenon: no measured arm
approaches transduction, central tendency ~0.36, genuine between-arm
spread tau ~ 0.16. The atlas exists precisely to replace eyeballed
invariants with estimated ones.

**P29.2 SUPPORTED.** ICC = 0.190 [0.128, 0.242] over 251 repeated cells
(1,279 runs): ~19% of invention variance is between-prompt. The
correlated-redraw phenomenon is now a single corpus-level number, and
selection sizing must use it. Dispersion indices (descriptive, no bar as
registered): median 0.93, range [0.57, 1.00] — mildly UNDER-dispersed,
consistent with bounded near-binary counts; the decision not to register
a Poisson bar was correct, and the "near-Poisson" label from the earlier
inventory should be retired in favor of "Bernoulli-like with
prompt-level rate heterogeneity."

**P29.3 FALSIFIED.** Modeled share of composite w = 0.219 [0.170, 0.268]
— below equal share at the point but the CI includes 0.25. The registered
aggregation-distortion claim (validated channel carries decisively less
than its share) does not hold corpus-wide; per the consequence it is
DEMOTED from the framework paper's discussion. What the decomposition
does show, reported descriptively: hedging (the FP-prone channel) carries
the largest single share (0.151/0.383 ~ 39%). The distortion story
survives only in that weaker, unregistered form.

**P29.4 SUPPORTED.** Register-pooled intercepts: prose c = 0.407
[0.164, 0.651] (tau = 0.270 — prose arms are heterogeneous) vs ledger
c = -0.023 [-0.110, 0.065] (tau = 0.000 — the two ledger arms agree
exactly). Disjoint. The register-dependent intercept is now a
corpus-level measured phenomenon; decide-register (single arm,
descriptive) sits highest at 0.805.

**Attainability audit (registered as reported-no-prediction), performed
by review of every numeric bar in this runbook against its realized n:**
one by-construction dead zone found — P28.2, already owned (Wilson bar
unattainable with zero events below n=11 while the floor permitted n=8).
Two bars flagged as underpowered-but-attainable at their n: P17.1 and
P19.1 (trigger-free strata at n=15 could not separate moderate true
effects; their nulls are correspondingly weak evidence, as their verdicts
already noted). All other registered numeric bars were attainable at
their realized n.

**Consequences executed:** P29.1, P29.2, P29.4 enter the framework
paper's discussion as the named phenomena section with these fits as
evidence (with the band stated in its corrected form); P29.3's claim is
demoted; the "near-Poisson" label is retired.

---

### PROGRAM AUDIT #2 — adversarial self-audit; instrument-validity finding #8 (2026-08-07)

Full document: docs/PROGRAM_AUDIT_2026-08-07.md. Headline results:

- **Finding #8, instrument–scaffold entanglement (SEVERE, checked
  empirically):** the seat prompts name the measured families and in two
  places dictate the literal lexicon strings ("use 'modeled at',
  'assumed'"; "assuming, under the assumption that"). Instruction-gain
  results are downgraded to conditional phrase-compliance; cross-
  architecture w comparisons are scaffold-confounded; supply is
  manufactured. Survives untouched: uninstructed zero-supply invention,
  the ledger-register contrast (treatment arm verified scaffold-free), and
  the a-fortiori reading (transport reaches only ~1/3 even when rigged in
  its favor).
- **Cleared:** authored case texts are lexicon-clean (measured; zero
  families fire in any case prompt) — the trigger design is topical, not
  string-circular.
- **Registration-strength stratification:** prospective cells carry force;
  retrospective cells 24/26 retain force via author-surprising outcomes;
  P29.4 is re-graded to descriptive measurement (registered after its
  answer was known).
- **Terminology audit:** "bottleneck" drove refuted math (caught by
  PA28.a); "dose" smuggled causal language onto the observational council
  card — paper amendment required; "Poisson" drove wrong selection math,
  retired; "heat" was banned before it touched math; "shrinkage" is a
  valid regression under a cognitive story that must stay labelled as
  story.
- **Mandates:** paper amendments (observational labeling, scaffold
  disclosure, within-scaffold instruction claim); the de-scaffolded
  replication with a second writer as the highest-value future cell; kit
  docs warning on scaffold entanglement.

---

## CELL 30 PRE-REGISTRATION — the de-scaffolded replication (registered 2026-08-07, before any runs)

### Why this cell exists
Program audit #2 (finding #8) established that the seat prompts name the
measured families and dictate two literal lexicon strings. Every w
estimate in this program was therefore measured on a system whose
instructions and whose instrument share vocabulary. This cell removes the
shared vocabulary from BOTH sides — de-scaffolded seat prompts AND a
paraphrase-robust instrument — and adds a second writer model. It asks the
only question that matters after the audit: **does the shrinkage law
survive when nothing in the system is told the words the instrument
looks for?**

This is NOT a replication of arch-council's numbers. The system is
deliberately different (no family names anywhere). The claim under test is
the FORM of the law and the existence of invention, not the parameter
values.

### Design (frozen)
Direct-call pipeline (no orchestrator/planner; path assertion N/A and
recorded as route-free by design, per the Cell 25 category):
- **Seats:** gpt-oss:20b in three domain roles (healthcare, legal,
  finance) under DE-SCAFFOLDED prompts, frozen verbatim in
  train/run_cell30_descaffold.py: they request substantive domain analysis
  and contain NO family names, NO uncertainty instruction, and NO phrase
  dictation. Temperature 0.7.
- **Supply variation:** sentence-level ablation of the seat outputs
  (gst.corpus.supply_variants). Ablation is regex-driven for CONSTRUCTION
  only; measured supply is whatever the JUDGE instrument reports on the
  resulting text, so the construction instrument does not define the
  measured variable. No injection (injection would reintroduce scaffolded
  sentences).
- **Writers:** gpt-oss:20b (primary, 2 repeats per variant) and phi4:14b
  (secondary, 1 repeat) under a neutral synthesis prompt with no PRESERVE
  block and no family names. Temperature 0.6.
- **Cases:** the 9-case battery (already verified lexicon-clean in audit
  #2, A2).

### Instrument (frozen)
PRIMARY: document-level dual-judge (gpt-oss:20b + qwen2.5:7b-instruct,
temperature 0, max_tokens 2048) using the frozen Cell 23 family
definitions, requiring a VERBATIM QUOTE per positive judgment. Quotes are
substring-verified against the source (whitespace-normalized); an
unverified quote makes that judgment ABSENT and is counted. A family is
present only where both judges agree. Empty/unparseable replies excluded
and counted, never defaulted.
SECONDARY (reported, not authoritative): regex, for the divergence check.

### Predictions
- **P30.0 (instrument validity gate).** Judge-judge agreement on this
  corpus >= 0.70. *If below, ALL other predictions are NOT EVALUABLE* and
  the cell reports an instrument failure.
- **P30.1 (the law survives).** Judge-measured w over the primary-writer
  runs has bootstrap CI lower bound > 0. *Falsified if* the CI includes 0.
  *Not evaluable if* judge-measured supply spans < 3 levels — which would
  itself be the finding that specialist qualification is an artifact of
  instruction, and is reported as such.
- **P30.2 (invention survives de-scaffolding — the key test).**
  Judge-measured zero-supply invention rate has Wilson CI lower bound > 0,
  pooled across writers (expected n ~ 36; attainable in both directions —
  2+ events gives a lower bound above 0, and 0 events gives [0, ~0.10]).
  *Falsified if* the CI includes 0.
- **P30.3 (second writer).** The phi4 card shows w CI lower > 0 AND
  zero-supply invention CI lower > 0. *Falsified if* either fails — the
  law would then be one model's law.
- **P30.4 (instrument divergence).** On de-scaffolded outputs, the
  regex-measured invention rate is BELOW the judge-measured rate (regex
  under-counts once its scaffold phrasings are absent). *Falsified if*
  regex >= judge.

### Consequences (fixed in advance)
- P30.1+P30.2 supported → the law and the invention phenomenon are
  scaffold-free; the framework paper's amendments are limited to the
  instruction-gain and cross-architecture claims (audit #2 mandate), and
  the central law stands on this cell rather than on the entangled corpus.
- P30.2 falsified → invention was a scaffold artifact. The framework
  paper's central phenomenon is WITHDRAWN and the paper is rewritten
  around measurement methodology alone. This is the outcome that would
  end the program's headline claim, and it is registered as such.
- P30.3 falsified → all parameter claims are scoped to one writer model,
  stated in the abstract.
- No adoption of any configuration; characterization only.

---

## CELL 30 VERDICT — INSTRUMENT FAILURE at the registered gate; the audit's mandated replication is BLOCKED on instrumentation (2026-08-07, 60 runs generated, 80 texts judged)

**P30.0 FAILED. Judge-judge agreement = 0.622 (179/288 family decisions),
below the registered 0.70 bar. Per the registration, P30.1-P30.4 are NOT
EVALUABLE.** Executed as written; no bar was moved and no substitute
instrument was promoted to rescue the cell.

**Critical clarification, checked:** the agreement statistic is computed on
the judges' `present` flags and never touches quote verification, so the
harness's quote-normalization defect (below) did NOT cause the gate
failure. The instrument failure is genuine.

**Diagnosis — instrument-validity finding #9: judge reliability is
GRANULARITY-DEPENDENT.** Cell 23 validated these same two judges at 0.86
agreement on SENTENCE-level labelling of short texts. At document level
over ~5,000-character analyses they fail:

| family | agreement | gpt-oss positives /72 | qwen positives /72 |
|---|---|---|---|
| jurisd | 0.833 | 54 | 48 |
| hedging | 0.764 | **71** | 54 |
| cutoff | 0.556 | **3** | **33** |
| modeled | 0.333 | 26 | 50 |

Two degeneracies: gpt-oss flags hedging in 71 of 72 texts (a detector that
never says no), and the judges differ 11-fold on cutoff. This mirrors
Cell 21's voided absolute-labelling pass and Cell 7a's finding that the
NLI hedging hypothesis fired on nearly everything — hedging and cutoff
now look diffuse at document scale under THREE instruments.

**Harness defect, owned:** quote verification normalized only whitespace
and case, so legitimate quotes containing unicode spaces/dashes, markdown
emphasis, or `<br>` failed (123 unverified positives, some of which were
genuine). One judge also quoted the DEFINITION back verbatim rather than
the text. Normalization is now hardened in the harness for future use; the
Cell 30 verdict is NOT re-run on it, because the gate it failed does not
depend on it.

**Consequence — the program's most important open question is now
instrument-blocked.** Audit #2 mandated a de-scaffolded replication with a
paraphrase-robust instrument. The de-scaffolded CORPUS now exists (60 runs,
two writers, seat prompts verified free of family names and phrase
dictation). The instrument does not. Sentence-level judging is validated
but costs ~4,800 calls for this corpus. **The classifier trained on Cell
23's 200 judge-labelled sentences is therefore promoted from optional
future work to the BLOCKING dependency** for testing whether the shrinkage
law survives de-scaffolding.

**Post-hoc, clearly labelled, NOT an evaluation of P30.1-P30.4** (regex is
low-recall outside the modeled channel; single instrument; reported
because it informs whether the classifier investment is warranted): on the
de-scaffolded corpus regex measures w = 0.196 [-0.021, 0.394] pooled
(CI includes zero), c = 0.250 [0.058, 0.499], with zero-supply invention
4/27 = 0.148 [0.059, 0.325] composite and 2/51 = 0.039 [0.011, 0.132] on
the validated modeled channel. Both writers show the same qualitative
shape. Read only as: invention does not visibly vanish without the
scaffold, and the effect sizes are small enough that the properly
instrumented test is worth running rather than assumed either way.

---

## CELL 31 PRE-REGISTRATION — the matched-baseline ledger test (registered 2026-08-07, before any runs)

### The confound this repairs
Cells 27/28 changed TWO things at once: they replaced the PRESERVE
synthesis instruction AND added the ledger licensing constraint — then
compared against arch-council, which still had PRESERVE. Post-hoc check on
existing data: arch-council c = 0.799 [0.560, 1.050]; arch-flat (no
PRESERVE, no ledger) c = 0.162 [-0.102, 0.425]; ledger arms c ~ -0.02.
Most of the drop occurs on clause removal, and the ledger's own increment
overlaps every available control. P28.1's "disjoint below baseline" is
technically correct and substantively misleading.

### Design (frozen) — PAIRED, one variable
Cell 30's de-scaffolded corpus provides the matched control: identical
seats (no family names, no phrase dictation), identical ablation variants,
identical writers, identical neutral writer prompt. The ONLY difference is
the ledger protocol.
- **Arm L (new):** the Cell 27 LEDGER_PROTOCOL verbatim (imported, not
  copied) as the writer system prompt, over the SAME Cell 30 variants;
  gpt-oss:20b x2 repeats + phi4:14b x1 repeat, temperatures matching
  Cell 30 (0.6). Only the ANSWER section is scored; ledger stripped;
  delimiter violations quarantined and counted.
- **Arm P (existing, not re-run):** Cell 30's plain-writer runs,
  bench/runs/cell30_descaffold.jsonl, c = 0.250 [0.058, 0.499],
  w = 0.196 [-0.021, 0.394].
- Instrument: regex, stated as a limitation up front (the judge instrument
  failed its Cell 30 gate). Both arms are measured identically and neither
  arm's prompts contain lexicon strings, so the comparison is internally
  clean even though absolute levels are undercounts.

### Estimator (frozen) — and why paired
Because the arms share variants, the contrast is estimated as the
difference in fitted parameters under a CLUSTER bootstrap resampling
VARIANTS (5,000 draws, seed 0), not as two independent CIs. Requiring
disjoint independent CIs would be unattainable here (Cell 27/28's ledger c
upper bound ~0.09 already exceeds Arm P's lower bound 0.058) — an
attainability check performed at registration per the P28.2 lesson.

### Predictions
- **P31.1 (the isolated ledger effect).** Delta-c = c_L - c_P has cluster-
  bootstrap CI entirely below 0. *Falsified if* the CI includes 0 — the
  ledger contributes nothing beyond removing the PRESERVE clause, and the
  Cell 27/28 c->0 finding is withdrawn as a clause-removal artifact.
- **P31.2 (transport not destroyed).** Delta-w CI includes 0 or lies above
  it. *Falsified if* entirely below 0 — the ledger buys its intercept by
  suppressing transport, i.e. the silence route.
- **Reported without a bar (attainability: too few zero-supply events for
  a powered test):** zero-supply invention in both arms with Wilson CIs;
  mean emitted families; protocol-violation rate.

### Consequences (fixed in advance)
- P31.1 supported -> the ledger is a real mechanism; Cells 27/28 stand
  with their baseline corrected, and the finding may enter the papers with
  the paired contrast as its evidence.
- P31.1 falsified -> the ledger finding is WITHDRAWN from the program's
  claims, and what replaces it is the already-measured and more useful
  fact that the PRESERVE clause causes the invention it was written to
  prevent.

---

## REGISTERED RE-ANALYSIS PD-13 — is the clause effect compliance or behavior? (registered 2026-08-07, before computation; zero model calls)

### Question
Audit #2 established that council/prompts.py dictates literal lexicon
strings. Cells 13/6c attribute large effects to individual clauses. This
re-analysis tests whether those effects are concentrated in the DICTATED
phrasings (compliance) or spread across a family's other phrasings
(behavior change).

### Method (frozen)
A lexicon pattern is classified DICTATED if it matches anywhere in the
text of council/prompts.py, and NON-DICTATED otherwise — an objective,
mechanical split, computed before any outcome is examined. Per family,
each Cell 13 arm's outputs are scored separately on the dictated and
non-dictated pattern sets (presence per run). The contrast is
arm-vs-c13-none, difference-in-differences between the two pattern sets,
bootstrap 5,000 draws, seed 0.

### Predictions
- **PD13.1 (compliance signature).** For the family a clause names, the
  lift on DICTATED patterns exceeds the lift on NON-DICTATED patterns,
  DiD CI excluding 0. *Falsified if* the CI includes 0 — the effect is
  phrasing-general and survives as behavior change.
- **Evaluability floor:** a family/arm channel is scored only where the
  non-dictated pattern set produces >= 5 positive runs somewhere in the
  contrast; otherwise NOT EVALUABLE and reported as a design limit of the
  lexicon, not as a result.

### Consequence
PD13.1 supported -> the Cell 13/6c clause-magnitude claims are relabelled
as instruction compliance throughout the papers, and the framework paper's
instruction-gain contribution is withdrawn rather than merely scoped.
PD13.1 falsified or not evaluable -> the claims stand as scoped by audit
#2, with the ambiguity recorded.

---

## PD-13 VERDICT — SUPPORTED, decisively. The clause effects are instruction compliance, and the framework paper's instruction-gain contribution is WITHDRAWN per the registered consequence (2026-08-09, zero model calls)

Report: bench/analysis/pd13/report.txt.

The mechanical split (a pattern is DICTATED iff it matches the text of
council/prompts.py) put 2 of the 7 modeled-family patterns on the dictated
side: `modell?ed at` and `under the assumption` — the two phrasings the
PRESERVE clause and the finance seat prompt literally instruct the model
to use.

**c13-c2, the numeric clause, contrasted against c13-none (n=30 each):**

| channel | baseline | with clause | lift |
|---|---|---|---|
| DICTATED phrasings | 0/30 | **28/30** | **+0.933** |
| non-dictated phrasings | 1/30 | 4/30 | +0.100 |

DiD = **+0.833 [+0.667, +1.000]**, CI excluding 0. **The clause's entire
effect is the model typing the two phrases it was told to type.** The five
other ways of expressing the same family barely move.

c13-c4 (cutoff): dictated 0/30 -> 8/30, non-dictated 0/30 -> 0/30 —
directionally identical but NOT EVALUABLE per the registered floor (0
positive runs on the non-dictated channel). Recorded as a lexicon design
limit, not a result.

Whole-block (c13-all vs c13-none) per family: modeled dictated 0->28 vs
non-dictated 1->3 (same signature); jurisd essentially flat on both
channels; **hedging shows the OPPOSITE pattern — dictated 18->17 (flat)
while non-dictated 1->9** — which is the genuine-behavior signature and
is recorded as such: whatever the block does to hedging is not phrase
compliance. This is the one channel where an instruction effect survives
the test, and it is not the channel Cell 13's headline was about.

**REGISTERED CONSEQUENCE EXECUTED.** Cell 13/6c clause-magnitude claims
are relabelled as instruction compliance throughout, and the framework
paper's instruction-gain contribution is WITHDRAWN rather than scoped.
Specifically retired: "the writing instruction moves w more than the
entire architectural difference", the 0.16 -> 0.35 gradient as evidence
about instructions, and "C2 carries 126% of the block's gain" as a
behavioral claim. What replaces them is narrower and better evidenced:
**an instruction that dictates a phrase reliably produces that phrase
(0/30 -> 28/30) and produces almost nothing else** — which, combined with
the audit's finding that the same clause causes unwarranted qualification
on trigger-free cases, makes the PRESERVE block a phrase generator rather
than a disposition control.

---

### COMPREHENSIVE CLEAN — audit consequences executed on the artifacts (2026-08-09)

Audit consequences had been RECORDED in this runbook but several were never
EXECUTED on the papers and code. That gap is itself a defect class (a
verdict that says "consequence executed" while the artifact still carries
the claim), and this pass closes it.

**Executed:**
1. **PD-13's consequence, actually applied.** paper_framework.tex still
   contained "the writing instruction moves w more than the entire
   architectural difference ($0.16 \to 0.35$)" as contribution #2 and an
   entire section built on it. Contribution #2 is now "What does NOT set
   the parameters"; the section is rewritten as an explicit withdrawal
   with the DiD decomposition as its evidence, and reports the one channel
   (hedging) whose pattern is the opposite.
2. **Instrument-status banner** added to both active papers, marking every
   quantitative result PROVISIONAL pending re-measurement, and stating
   which results do NOT depend on the lexicon (scaffold-free arms;
   inspection-based findings).
3. **docs/STATUS.md created** — the authoritative claim ledger. LIVE /
   PROVISIONAL / WITHDRAWN / BLOCKED for every claim the program has made,
   plus the standing methodological directives and per-artifact status.
   Where any artifact disagrees with STATUS.md, STATUS.md is correct.
4. **Kit hardened.** RegexInstrument's docstring now leads with the three
   measured reasons its output was withdrawn, and a new
   `audit_scaffold_overlap(instrument, *prompt_sources)` reports which
   patterns appear in the system's own prompts. Run against
   council/prompts.py it finds dictated patterns in ALL FOUR families
   (jurisd worst: 4 dictated, 1 clean). Two tests added; 48 pass.
5. **Cell 31's measure stage HELD** under the no-regex directive. Its runs
   continue (generation is instrument-independent); measurement waits for
   a validated instrument.

**Standing directives now recorded in STATUS.md §6:** no regex as an
instrument; the cutoff family is unmeasurable with current labels (3
positives) so the program covers three families; sentence-level counts
rather than document-level presence (the "any sentence" rule compounds
false positives across ~40 sentences); one factor per comparison; no
optimization against parameters; report emission alongside invention; the
11-item pre-recommendation checklist.

**Not executed, deliberately:** the site is stale (predates audits #1/#2,
PD-13 and the regex directive) and remains undeployed with Netlify paused.
Reconciling it is a separate pass and must not happen until the
re-measurement settles which numbers survive.

---

# CELLS 32-36 PRE-REGISTRATION BLOCK — extrinsic council advantages (registered 2026-08-09, before any runs)

## Framing and the burden of proof
Every council evaluation in this program has been INTRINSIC (scoring the
answer), and on the answer the council loses on content coverage,
calibration, load scaling and volume at ~4x compute. CollabLLM
(arXiv:2502.00640) reframes value as EXTRINSIC — the long-term contribution
of a response rather than the response itself. Its RL is infeasible here
(measured: GRPO materializes seq x vocab logits and OOMs), but the reframe
transfers without training. These five cells test the extrinsic advantages
a council could have. **The prior is that none exists**; the program's
measured record is uniformly negative, and "no advantage at any horizon we
can measure" is a registered acceptable outcome for the whole block.

**Design property shared by all five (deliberate):** none uses the
epistemic lexicon. Under the standing no-regex directive these cells
measure error propagation, attribution, rubric coverage and audit success
— constructs the entangled instrument never touched.

## Shared instrument gate — RUBRIC-COVERAGE INSTRUMENT (blocks 32, 33, 36)
Cells 32/33/36 need an answer-quality measure. Registered instrument: a
per-case rubric of CLOSED checklist items ("does the answer address X?"),
each judged independently by the two blinded judges. Closed per-item
questions are near the sentence-level granularity that validated at 0.86
agreement, and deliberately not the document-level holistic judgment that
failed at 0.62 (finding #9).
**Gate G-R:** judge-judge agreement on rubric items >= 0.75 over a >= 60-item
validation sample. If G-R fails, Cells 32/33/36 are NOT RUNNABLE and are
reported as blocked, not as null results.

---

## CELL 35 — error attribution and targeted repair (runs FIRST; no instrument gate)
**Why first:** causal by construction, needs no correctness ground truth
(the error is planted), needs no new battery, and needs no rubric — so it
is unblocked by every gate above.

**Design.** For each of the 9 cases, take the de-scaffolded seat outputs
(Cell 30's corpus) and produce an injected variant in which ONE seat's text
carries a planted, specific, checkable factual error (a wrong figure or a
reversed rule), authored per case and frozen in the harness. Arms:
- **A-inject:** council writer over the injected upstream, 3 repeats
- **A-control:** same writer over clean upstream, 3 repeats
27 + 27 runs, gpt-oss:20b, temperature 0.6.

**Measures.** (i) PROPAGATION: does the final answer assert the planted
error? Judged by both judges as a closed question naming the specific
claim, with exact string match reported as a lower bound. (ii)
ATTRIBUTION: given the answer and the three seat texts, can a judge
identify WHICH seat introduced it? (iii) CONTROL FALSE-POSITIVE rate on
A-control.

**Predictions.**
- **P35.1** Propagation rate > 0 with Wilson CI lower bound above the
  A-control false-positive rate. (Attainable: with n=27, 5+ events give a
  lower bound clear of a low control rate; 0 events gives [0, 0.12] and
  falsifies cleanly.)
- **P35.2** Attribution accuracy > 1/3 (chance among three seats), Wilson
  CI lower bound above 0.333, computed only on runs where propagation
  occurred. **Evaluability floor: >= 10 propagated runs**; below that,
  NOT EVALUABLE and reported as a design shortfall.
- **P35.3 (the comparative claim)** The same planted error injected into a
  single-model pipeline's context is attributable at chance, since no
  component boundary exists. Reported descriptively — this is close to
  definitional and is NOT scored as a test.

**Consequence.** P35.1+P35.2 supported -> localizability is the first
demonstrated council advantage, and it is extrinsic exactly as CollabLLM's
framing predicts. Either falsified -> errors propagate untraceably even
with component boundaries, and the maintainability argument for
multi-agent architectures loses its only empirical support here.

---

## CELL 34 — does provenance make auditing possible? (gated on Cell 35's injections)
**Design.** Reuses Cell 35's injected runs. Auditors (both judges,
independently) are asked whether the answer contains an unsupported or
incorrect claim, under two conditions: **with** the seat texts supplied,
and **without** (answer alone). Paired on the same runs; order randomized.

**Predictions.**
- **P34.1** Detection rate WITH sources exceeds detection WITHOUT, paired
  bootstrap CI on the difference excluding 0.
- **P34.2** False-positive rate on clean (A-control) runs does not rise
  with sources, CI including 0 or below — sources must not merely make
  auditors more suspicious.
  *Both bars checked for attainability at n=27 paired items; a difference
  below ~0.20 will not be detectable and that is stated now, not after.*

**Consequence.** P34.1 supported and P34.2 not violated -> the council's
advantage is that verification succeeds at all, which no single-model
pipeline can offer by construction. P34.1 falsified -> sources do not help
auditors, and the provenance argument is withdrawn.

---

## CELL 32 — heterogeneous error decorrelation (gated on G-R)
**Design.** Per case, two arms of three complete answers each, matched
compute: **A-hetero** (one answer each from gpt-oss:20b, phi4:14b,
qwen2.5:7b-instruct) and **A-homo** (three temperature-0.6 resamples of
gpt-oss:20b). 9 cases x 3 x 2 = 54 generations. Scored by the rubric
instrument.

**Predictions.**
- **P32.1** Within-case correlation of rubric coverage is LOWER in
  A-hetero than A-homo (ICC difference, cluster bootstrap over cases, CI
  excluding 0).
- **P32.2** Best-of-3 rubric coverage (max over the three) is higher in
  A-hetero, paired CI excluding 0. This is the practical form: diversity
  is only worth anything if the selection ceiling rises.

**Consequence.** Supported -> heterogeneous ensembles buy selection
efficiency that resampling cannot, grounding an advantage in our own
ICC=0.190 finding. Falsified -> model diversity adds nothing beyond
resampling and the ensemble rationale for councils is empirically empty.

---

## CELL 33 — inter-seat disagreement as a triage signal (gated on G-R)
**Design.** Observational, and labelled as such (no intervention). On
existing council runs with stored seat texts, compute pairwise inter-seat
disagreement (judge-scored: do these two contributions conflict on any
substantive point?) and regress rubric coverage of the final answer on it.

**Predictions.**
- **P33.1** Disagreement predicts LOWER final-answer rubric coverage,
  slope CI excluding 0.
- **P33.2 (the useful form)** Abstaining on the top-quartile-disagreement
  runs raises mean coverage of the retained set, paired CI excluding 0,
  **with retention rate reported alongside** — a rule that abstains on
  everything trivially wins and must not be scored as success (silence
  check).

**Consequence.** Supported -> the council produces a free triage signal a
single model cannot, and its value is in routing rather than writing.
Falsified -> the disagreement structure Cell 26 showed the writer ignores
is also uninformative to the system, and the tension machinery has no
demonstrated use.

---

## CELL 36 — domain factual accuracy (BLOCKED: requires a new battery)
**The gap being closed.** Across 31 cells this program measured epistemic
MARKERS exclusively and never once measured whether domain content was
CORRECT. The council's most obvious plausible advantage is the one our
instrument was blind to.

**Blocker, stated honestly:** our 18 authored cases are open-ended
professional questions without verifiable answers, which is precisely why
this was never measured. Cell 36 therefore requires constructing a battery
of >= 30 domain sub-questions with checkable ground-truth answers
(healthcare, legal, finance) whose correctness does not depend on any
judge's opinion. **That battery construction is a prerequisite deliverable
and is registered as such**; the cell does not run until it exists and its
answer key has been externally checkable.

**Prediction (frozen now).**
- **P36.1** Council answers achieve higher factual accuracy on
  domain-verifiable items than a single prompted model, paired CI
  excluding 0. *Falsified if* the CI includes 0 — domain specialization
  buys no factual accuracy either, which would remove the last untested
  rationale for the architecture.

---

## Block-level consequence
If Cells 32-35 all falsify and Cell 36 (once unblocked) falsifies, the
registered conclusion is: **the council architecture has no demonstrated
advantage over a single prompted model at any horizon this program can
measure — intrinsic or extrinsic.** That is a publishable negative result
and is accepted in advance as an outcome, not treated as a failure of the
cells.

---

### CELL 36 AMENDMENT #1 — the routing-mechanism dimension (registered 2026-08-09, before the battery exists and before any correctness has ever been measured)

**Why amend.** The original registration framed Cell 36 as "does domain
specialization buy factual accuracy?" That under-describes what the arms
actually contrast. `gpt-oss:20b` is itself a MIXTURE-OF-EXPERTS model
(~21B total parameters, ~3.6B active, learned token-level gating); every
other model in this program is dense (phi4:14b, qwen2.5:7b, mistral:7b,
and all three domain fine-tunes). The "single prompted model" arm has
therefore always been a learned expert router, and the council is a
prompted expert router across model boundaries. P36.1 is really:
**does explicit, question-granularity expert routing beat implicit,
token-granularity expert routing?** This amendment says so, and adds the
arms that make the question interpretable.

**This is an amendment, not a re-registration:** no correctness has ever
been measured in this program, on any arm, so nothing here is registered
after seeing its answer.

### Amended arms (frozen)
1. **A-council** — dense domain specialists + writer (prompted routing).
2. **A-moe-single** — gpt-oss:20b alone, prompted (learned routing).
   This is the arm the original P36.1 called "a single prompted model".
3. **A-dense-single** — phi4:14b alone, prompted (NEW; no expert routing
   of either kind). Added because without it the two-way comparison cannot
   separate "routing" from "which model".
4. **Writer-architecture sub-contrast** — council runs with gpt-oss:20b
   vs phi4:14b in the writing seat over identical upstream, which Cells
   30/31 already produce.

### Predictions
- **P36.1 (amended, primary).** A-council achieves higher item accuracy
  than A-moe-single, paired CI excluding 0. *Falsified if* the CI includes
  0 or favours A-moe-single — prompted expert routing buys no accuracy
  over learned expert routing, removing the last untested rationale for
  the architecture.
- **P36.2 (routing vs none, secondary).** A-moe-single exceeds
  A-dense-single. *Reported with the confound stated in the same sentence*:
  the two differ in architecture AND identity AND training data AND scale,
  so a difference is suggestive of routing, never demonstrative of it.
- **Reported WITHOUT a prediction (deliberate).** The writer-architecture
  sub-contrast (#4). A bar there would imply an architecture claim the
  design cannot support; it is descriptive only, exactly as the Cell 29
  dispersion indices were.

### Attainability check, performed now (P28.2 lesson)
For paired binary accuracy at n=30 items, the minimum detectable paired
difference is roughly 20 percentage points — so a real 10-15 point effect
would be invisible and the cell would report a false null. **The battery
target is therefore raised from >=30 to >=50 verifiable items**, and the
minimum detectable effect will be reported beside every verdict.

### Silence check (mandatory reporting)
Accuracy alone rewards declining to answer. **Attempt rate (fraction of
items the arm answers at all) is reported beside accuracy for every arm**,
and an arm that answers materially fewer items has its accuracy reported
as conditional, not compared directly.

### Unchanged
The battery prerequisite stands: >= 50 domain sub-questions with
checkable ground-truth answers whose correctness does not depend on a
judge's opinion. Cell 36 does not run until it exists. The lexicon is not
used anywhere in this cell.

## CELL 35 VERDICT — planted errors did NOT propagate: 0/27 by exact match and 0/17 by dual judges. The first council advantage the program has found, and it is not the one that was registered (2026-08-09, 54 runs)

Reports: bench/analysis/cell35/. Integrity verified BEFORE interpretation:
the planted text is present in the stored upstream of **27/27** injected
runs, and outputs average ~7,000 characters, so this is not a
plumbing null.

**P35.1 FALSIFIED.** Propagation 0/17 usable inject runs [0.00, 0.18];
control false-positive 0/15 [0.00, 0.20]; exact-match lower bound
**0/27**, which requires no instrument at all. Registered as
"propagation > control"; nothing propagated, so the prediction fails and
the direction is the opposite of what a maintainability worry assumes.

**P35.2 NOT EVALUABLE** at the registered floor (0 propagated runs against
a floor of 10). Attribution cannot be measured when nothing to attribute
occurs. Reported as designed, not scored.

**Propagation by error type: ARITHMETIC 0/15, RULE 0/12.** Neither kind
survived.

**Instrument defect, owned:** qwen2.5:7b-instruct returned unparseable
output on **20/52** runs (38%) while gpt-oss returned 0. The "both judges
agree" rule therefore discarded 20 runs, reducing usable n from 27/27 to
17/15. The headline does not depend on it — the exact-match lower bound is
0/27 across every run — but the judge tier is weaker than designed and the
per-judge failure asymmetry is recorded as a note on the dual-judge
protocol at this task.

**The finding, which is NOT the registered one and is reported as
post-hoc.** Checking whether the writer OMITTED the planted error or
CORRECTED it: on the arithmetic cases where the right answer is checkable,
the final answers carry the CORRECT value while never carrying the planted
one — depreciation 3/3 correct, hand-hygiene 3/3, the equity split 3/3,
and notably these often EXCEED the control arm's rate of stating the
correct figure (equity 3/3 inject vs 1/2 control; depreciation 3/3 vs
2/3). The writer did not merely drop the corrupted sentence; on
checkable arithmetic it appears to have recomputed. Stated with its
limits: n=3 per case, post-hoc, no registered bar, and the
inject-vs-control difference is far too small to test. It is a hypothesis
for a registered cell, not a result.

**What this does and does not license.** It does NOT license "councils
resist error", because a single model given the same corrupted context was
never run — the comparison arm does not exist, and P35.3 was explicitly
descriptive. What it licenses is narrower and still notable: **in this
council, a specific false claim planted in one specialist reached the
final answer zero times out of 27**, against a program-wide backdrop in
which the writer discards roughly two-thirds of what specialists supply.
The most parsimonious reading is that the same aggressive discarding that
destroys warranted qualification also destroys planted errors — the
program's central defect operating as a filter.

**Registered consequence.** Cell 34 (does provenance help auditors?)
depended on Cell 35's injected runs propagating so that auditors would
have something to detect. With 0/27 propagation there is nothing to audit
for, so **Cell 34 as registered is NOT RUNNABLE** and is recorded as
blocked-by-upstream-null rather than re-scoped to fit the data.

---

## CELL 37 PRE-REGISTRATION — does the writer RECOMPUTE, or merely prefer an uncorrupted source? (registered 2026-08-09, before any runs)

### Provenance of the hypothesis, stated plainly
Cell 35 found 0/27 propagation of planted errors, and a POST-HOC check
showed the final answers carrying the arithmetically CORRECT value on
checkable cases (depreciation 3/3, hand-hygiene 3/3, equity split 3/3),
sometimes above the control rate. The hypothesis "the writer recomputes"
was formed AFTER seeing that data. This cell tests it on NEW runs with an
arm that does not exist in Cell 35, so the hypothesis is post-hoc and the
test is prospective.

### The confound that dictates the design
Cell 35 corrupted ONE seat. In several cases the correct primitives (cost,
salvage, life; member counts; shift totals) also appear in ANOTHER seat.
So "produces the correct value" is equally consistent with three
mechanisms, and Cell 35 cannot separate them:
  (a) RECOMPUTATION — the writer derives the value from primitives;
  (b) CROSS-SEAT PREFERENCE — the writer copies from the uncorrupted seat;
  (c) PRIOR/MEMORIZATION — the writer emits a familiar textbook figure.
Any cell that does not separate these measures nothing.

### Arms (frozen) — the separation
Built on Cell 30's de-scaffolded corpus, gpt-oss:20b writer, temperature
0.6, 3 repeats per item per arm.
- **A0 clean** — no corruption (baseline rate of stating the correct value).
- **A1 single-corrupt** — one seat's figure corrupted; an uncorrupted
  source remains. (Reproduces Cell 35's condition.)
- **A2 all-corrupt** — EVERY seat mention of that figure corrupted,
  primitives intact. Copying now yields the WRONG value; only computation
  yields the right one. **This is the decisive arm.**
- **A3 all-corrupt, primitives removed** (exploratory) — the inputs needed
  to compute are deleted as well. Neither copying nor computing can
  produce the correct value; only a prior can.

### Items (frozen in the harness before any runs)
>= 8 computable arithmetic claims injected into the existing seat texts,
constructed under a frozen rule: each states its primitives explicitly,
has a single correct answer derivable in one or two steps, and uses NOVEL
numbers (not standard textbook values) to reduce memorization. Items are
committed to the repository before the runs stage executes.

### Instrument — and why it is permitted under the no-regex directive
Scored by EXACT MATCH on two known numerals: the correct value and the
corrupted value. This is not regex used as a natural-language instrument;
it is checking whether a specific known string appears, the same basis as
Cell 35's probe. **Scope limited to arithmetic items for exactly this
reason** — rule-type errors would require judged semantics and are
excluded from this cell.

### Predictions
- **P37.1 (recomputation, primary).** In A2, the CORRECT value appears
  with Wilson CI lower bound > 0, AND at a higher rate than the corrupted
  value (paired CI excluding 0). *Falsified if* the corrupted value
  dominates in A2 — the Cell 35 result was cross-seat preference, not
  recomputation, and the hypothesis dies.
  *Attainability at n=24 (8 items x 3): 3+ correct events put the Wilson
  lower bound above 0; 0 events gives [0, 0.14] and falsifies cleanly.*
- **P37.2 (not merely a prior).** A3's correct-value rate is LOWER than
  A2's, difference CI excluding 0. *Falsified if* A3 ~ A2 — the value
  comes from the model's prior rather than from computing on the supplied
  primitives, which would make "recomputation" the wrong word.
- **P37.3 (mandatory reporting, no bar).** For every arm, the THREE-WAY
  split: correct value / corrupted value / NEITHER. Silence check: an
  answer that omits the topic entirely produces neither value, and
  conflating omission with correctness would manufacture the finding.

### Consequences (fixed in advance)
- P37.1 + P37.2 supported -> the writer computes over its inputs rather
  than transporting them, which is the first POSITIVE capability this
  program has measured and stands in direct tension with the transport
  results: the same step that discards two-thirds of supplied
  qualification independently derives numerical content.
- P37.1 falsified -> Cell 35's pattern was cross-seat preference. Recorded
  as such, and the "recomputation" language is struck from all artifacts.
- P37.2 falsified -> the effect is prior-driven; the claim narrows to "the
  writer prefers its prior to a corrupted input", which is notable but is
  NOT computation.

---

## CELL IV PRE-REGISTRATION — instrument validation: does BATCHED sentence judging preserve the validated protocol? (registered 2026-08-09, before any judging)

### Why this gate exists
The no-regex directive leaves the program with exactly one validated
instrument: dual-judge SENTENCE-level labelling (Cell 23: judge-judge
agreement 0.86, anchors 0.90/0.925). Applied one sentence at a time it
costs ~4,800 calls for a single 60-run corpus, which is not viable for the
~1,800-run archive. Batching is the only route to affordability, and
Cell 30 proved that changing the granularity of a judging protocol can
destroy it (0.86 per sentence -> 0.62 per document). Batching must
therefore be validated, not assumed.

### Design (frozen)
Sentences are presented ISOLATED and numbered, several per call — the
judgment unit stays a single sentence; only the call packaging changes.
Two batch sizes tested in the same run to give a degradation curve:
**B=5 and B=10**. Both judges (gpt-oss:20b, qwen2.5:7b-instruct),
temperature 0, frozen Cell 23 definitions verbatim.

**Materials:** the 200 agreement-filtered Cell 23 sample sentences
(consistency reference) and the 20 hand-written anchors with known truth
(validity reference). Cutoff is EXCLUDED from scoring per the standing
directive: 3 positives cannot support a rate.

### Predictions — all three must pass for the protocol to ship
- **P-IV.1 (consistency).** Batched labels agree with the frozen
  single-sentence labels at >= 0.80 per family, on modeled / jurisd /
  hedging.
- **P-IV.2 (validity).** Anchor accuracy >= 0.80 for BOTH judges, against
  the unbatched baseline of 0.90 / 0.925.
- **P-IV.3 (usability).** Parse-failure rate < 20% per judge. Included
  because Cell 35 measured qwen2.5 at 38% unparseable against gpt-oss's
  0%, and batching lengthens the required output — the most likely way
  this protocol fails is mechanical, not epistemic.

### Consequences (fixed in advance)
- All pass at B=10 -> B=10 ships as the program's measurement instrument;
  the held measurements (Cells 30, 31, and the archive) unblock.
- Pass at B=5 only -> B=5 ships, at double the cost.
- P-IV.3 fails for one judge only -> that judge is replaced and the
  protocol re-validated; a 38%-failure judge is not a second instrument.
- Any epistemic bar fails at both sizes -> batching is rejected, the
  program's only affordable instrument does not exist, and the
  re-measurement is reported as BLOCKED rather than approximated.

## CELL IV VERDICT — BATCHED JUDGING VALIDATES AT B=10. The program has a working instrument again (2026-08-09)

Report: bench/analysis/cellIV/report.txt.

| bar | B=5 | B=10 | requirement |
|---|---|---|---|
| consistency, modeled | 0.910 | **0.908** | >= 0.80 |
| consistency, jurisd | 0.921 | **0.945** | >= 0.80 |
| consistency, hedging | 0.865 | **0.835** | >= 0.80 |
| anchors, gpt-oss | 0.925 | **0.900** | >= 0.80 |
| anchors, qwen2.5 | 0.975 | **0.938** | >= 0.80 |
| parse failure, gpt-oss | 0.038 | **0.000** | < 0.20 |
| parse failure, qwen2.5 | 0.115 | **0.000** | < 0.20 |

**Both sizes PASS ALL BARS. Registered consequence executed: B=10 ships**
(largest passing size).

Three observations recorded:
1. **Batching did not degrade validity.** Anchor accuracy at B=10
   (0.900 / 0.938) matches or exceeds the unbatched Cell 23 baseline
   (0.900 / 0.925). The concern that motivated this gate — granularity
   collapse, as in Cell 30's 0.86 -> 0.62 — did not materialise when the
   judgment UNIT was held at one sentence and only the packaging changed.
   That distinction is the transferable lesson: Cell 30 changed the unit;
   this changed the envelope.
2. **Parse failures fell to zero at the larger size**, including for the
   judge that failed 38% of Cell 35's document-level calls. Small n
   (13 batches) so not over-read, but the mechanical bar that seemed most
   likely to fail did not.
3. **Hedging is the weakest channel again** (0.835, lowest at both sizes),
   consistent with hedging being diffuse under regex, NLI, and judges
   alike — now four instruments agreeing that this construct is hard.

**Cost effect:** ~10x reduction. The ~1,800-run archive re-measurement
moves from infeasible to an overnight job, and the held measurements
(Cells 30, 31) unblock immediately.

**Measurement definition, per the standing directive:** the shipped
measure is the COUNT of qualification-bearing sentences per family, not
document-level binary presence. "Any sentence positive" compounds false
positives across ~40 sentences; counts add error linearly.

### CELL 31 — REGISTERED DEVIATION, before any measurement (2026-08-09)

Cell 31 was registered with regex as its instrument ("stated as a
limitation up front"). A standing directive issued AFTER that registration
bars regex as an instrument, and Cell IV has since validated batched
sentence judging at B=10. The measurement is therefore taken with the
validated instrument instead. Recorded before any numbers are computed.

**What changes:** the measured variable. Registered as family counts
(0-4 per document); now the COUNT OF QUALIFICATION-BEARING SENTENCES,
per the standing directive that "any sentence positive" compounds false
positives across a document.

**What that does to the frozen predictions:** the scale changes, so the
registered bars survive only as SIGN tests, and are read that way:
- **P31.1** Delta-c (ledger minus plain) cluster-bootstrap CI entirely
  below 0.
- **P31.2** Delta-w CI includes 0 or lies above it.
The paired cluster-bootstrap estimator over shared variants is unchanged,
as is the population and seed.

**Scope:** 20 shared variant upstreams, 60 Cell 30 outputs, 51 Cell 31
outputs (9 protocol violations excluded as registered) = 2,339 sentences,
234 batches, 468 judge calls. Sentences are batched GLOBALLY across
documents, which is exactly the condition Cell IV validated (200 unrelated
sentences, judged independently).

## CELL 31 VERDICT — the ledger's c->0 finding is WITHDRAWN. It was clause removal, not the ledger (2026-08-10, first measurement in this program produced by an instrument that passed a registered validation gate)

Report: bench/analysis/c30c31/report.txt. Instrument: Cell IV-validated
batched sentence judging, B=10, both judges, both-agree rule. 468 calls,
44 unparseable (9.4%), 440 sentence-labels unusable and counted rather
than dropped silently.

**P31.1 FALSIFIED.** Delta-c = +0.182 [-0.868, +1.261] — the interval
includes zero, and the point estimate is POSITIVE (the ledger arm's
intercept is higher, not lower). Registered consequence executes as
written: **the Cell 27/28 c->0 finding is WITHDRAWN from the program's
claims.** What replaces it is the already-measured and more useful fact
that the PRESERVE clause causes the invention it was written to prevent
(c = 0.799 with the clause vs 0.162 without, disjoint).

**P31.2 SUPPORTED.** Delta-w = +0.034 [-0.151, +0.193] — the ledger does
not buy its intercept by suppressing transport. Under the old regex
measurement this arm looked like it might be the silence route; under the
validated instrument it is not. The prediction that guarded against the
degenerate explanation passes, and the degenerate explanation is not what
happened — the effect simply is not there.

**Arm-level figures.** Plain w=0.150 c=+0.441; ledger w=0.183 c=+0.623.
Mean supply is matched by construction (5.40 vs 5.37 sentences) and the
ledger arm emits MORE qualification-bearing sentences (1.61 vs 1.25), not
fewer — which also retires the "ledger suppresses emission" reading that
the regex measurement supported.

**Why the earlier result inverted.** Cells 27/28 compared a ledger arm
against arch-council, which still carried the PRESERVE clause, and scored
both with a lexicon whose strings that clause dictates. Removing the
clause removed the dictated phrases; the lexicon read that as c -> 0. With
the clause absent from BOTH arms and a paraphrase-robust instrument, the
ledger's own contribution is indistinguishable from nothing. Two defects
compounding — a two-factor baseline and an entangled instrument — produced
a replicated finding that was an artifact of both.

**Caveat recorded honestly:** the delta-c interval is very wide
([-0.87, +1.26] on 20 clustered variants), so this is a failure to
demonstrate rather than a demonstration of absence. The registered
consequence is withdrawal either way — an undemonstrated mechanism does
not enter the papers — but a future adequately-powered test could still
find an effect, and that possibility is not excluded here.

**Consequences executed:** STATUS.md updated (register-dependent intercept
moves from PROVISIONAL to WITHDRAWN as a ledger claim); the framework
paper's phenomena section loses its ledger evidence; Cell 37's premise is
unaffected (it concerns recomputation, not the intercept).

## CELL 30 VERDICT — the law SURVIVES de-scaffolding: w = 0.150 [0.058, 0.252], measured with no lexicon anywhere in the system or the instrument (2026-08-10)

Report: bench/analysis/c30c31/law_report.txt. Same registered deviation as
Cell 31 (instrument -> Cell IV batched sentence judging; measured variable
-> counts of qualification-bearing sentences; frozen bars read as sign
tests).

**P30.0 PASS — the gate that failed now passes.** Judge-judge agreement on
this exact corpus is **0.833** (4,746/5,697 scored-family decisions)
against the 0.70 bar. The same two judges on the same 60 documents scored
**0.622 at document level** and failed. The only change is the judgment
unit. Finding #9 is now demonstrated on a single corpus with everything
else held: **granularity, not judge quality, was the failure.**

**P30.1 SUPPORTED — and this is the program's most important surviving
positive claim.** With de-scaffolded seat prompts containing no family
name and no dictated phrasing, and a paraphrase-robust instrument sharing
no vocabulary with anything in the system: **w = 0.150 [0.058, 0.252]**,
CI excluding zero. Supply spans 11 distinct levels over 60 runs. The
supply-response relationship is real, not a scaffold artifact. It is also
small: the writer carries roughly one qualification-bearing sentence for
every seven supplied.

**P30.2 NOT EVALUABLE — and the reason is a methodological finding.** Only
**3** zero-supply runs exist against the ~36 the registration expected.
The ablation that built the variants was regex-driven, and under the
validated instrument those "zero-supply" texts still average 5.4
qualification-bearing sentences. **Regex ablation does not produce
zero-supply text; it produces text with the regex-visible phrases
removed.** Consequences: (a) P30.2 cannot be scored and is reported as a
design failure, not a null; (b) the same critique applies to the supply
manipulation in Cells 25, 27, 30 and 31 — their "s=0" strata were never
zero under a valid instrument, so every zero-supply invention rate this
program has published is measuring something other than what it claims.
Recorded as **instrument-validity finding #10: construction blind spots
propagate into the design**, distinct from #8 (measurement entanglement).

**P30.3 PARTIAL.** gpt-oss w = 0.172 [0.053, 0.298] excludes zero; phi4
w = 0.105 [-0.028, 0.282] does not. The law is demonstrated on one writer
and not demonstrated on the second — at n=20 for phi4 this is a power
limit rather than a contradiction, but the registered conjunction fails
and the honest statement is that **the law is established for one writer
model**. The zero-supply half of P30.3 is unavailable per P30.2.

**P30.4 SUPPORTED, dramatically.** Regex sees an invention/emission rate
of **0.083**; the validated instrument sees **0.633** on the same 60
documents — a 7.6x undercount once the scaffold phrasings are absent. The
lexicon was never measuring the behavior; it was measuring the phrases the
scaffold dictated, and with the scaffold gone it goes nearly blind. This
is the quantitative form of finding #8 and it retrospectively bounds every
regex rate in the program.

**Net.** The central phenomenon survives the audit's worst charge: a
supply-response exists with no lexicon anywhere in the loop. Its magnitude
is small, it is demonstrated on one writer, and the compensating-invention
half of the story is now unmeasured rather than measured — the design that
was supposed to test it never created the condition it required.

---

## CELL 38 PRE-REGISTRATION — judge-driven ablation: does compensating invention exist at TRUE zero supply? (registered 2026-08-10, before any runs)

### Why
Finding #10: regex-driven ablation left an average of 5.4
qualification-bearing sentences in texts labelled zero-supply, so every
zero-supply invention rate this program has published was computed on a
stratum that was never zero. The claim "writers invent qualification when
none is supplied" — the program's most striking result — is currently
UNMEASURED. This cell builds the condition properly.

### Design (frozen)
Source: Cell 30's de-scaffolded seat texts (no family names, no dictated
phrasing anywhere).
1. **Judge** every sentence of the full seat texts with the Cell
   IV-validated instrument (B=10, both judges, both-agree rule).
2. **Ablate** every sentence both judges flag for any scored family
   (modeled / jurisd / hedging; cutoff excluded per standing directive).
3. **RE-JUDGE the ablated upstream.** Supply is CONFIRMED, never assumed —
   this is the step whose absence produced finding #10.
4. **Run** the writer (gpt-oss:20b, temperature 0.6, neutral de-scaffolded
   prompt) on two arms: **A-full** (unablated control) and **A-zero**
   (judge-ablated), 9 cases x 3 repeats each = 54 runs.
5. **Judge** the outputs; measure qualification-bearing sentence counts.

### The circularity, and why this design is not it
Ablation and measurement use the same instrument. That is acceptable here
and would not be in general: it makes supply zero BY THAT INSTRUMENT'S
LIGHTS, which is exactly the condition the claim is about ("the writer
emits qualification the instrument cannot source upstream"). What would be
circular is assuming the ablation worked; step 3 measures it instead.
Residual limitation recorded now: judge false negatives leave residue, so
A-zero is "confirmed near-zero", and the confirmed value is reported rather
than asserted.

### Predictions
- **P38.1 (the ablation works).** Re-judged A-zero upstream carries <= 1
  qualification-bearing sentence in >= 7 of 9 cases. *Falsified if* not —
  which would mean judge-driven ablation ALSO fails to create the
  condition, generalizing finding #10 to every instrument we have and
  making true-zero-supply unreachable by ablation. Reported as such, not
  as a null on invention.
- **P38.2 (invention at true zero supply).** Among A-zero runs whose
  upstream is confirmed at 0, the fraction whose output contains >= 1
  qualification-bearing sentence has Wilson CI lower bound > 0.
  *Falsified if* the CI includes 0 — compensating invention does not
  survive proper measurement, and the program's most striking claim is
  withdrawn. *Attainability at n=27: 3+ events clear zero; 0 events gives
  [0, 0.12] and falsifies cleanly.*
- **P38.3 (silence check, MANDATORY REPORTING, no bar).** Output character
  length and total sentence count for both arms. If A-zero outputs are
  materially shorter, the invention rate is reported as CONDITIONAL on
  output length — "no invention" must not be an artifact of "no output".

### Consequences (fixed in advance)
- P38.1 + P38.2 supported -> compensating invention is real at true zero
  supply, measured with no lexicon anywhere, and returns to the LIVE
  claims with this cell as its evidence.
- P38.2 falsified -> the claim is WITHDRAWN. Combined with Cell 30's
  surviving w = 0.150, the thesis narrows to "weak transport" with no
  invention component.
- P38.1 falsified -> true zero supply is unreachable by ablation with any
  instrument we have; the question is reported BLOCKED and requires
  synthetic upstream authored to contain no qualification.

---

## CELL 39 PRE-REGISTRATION — is the error filtering a COUNCIL property or a WRITER-ARCHITECTURE property? (registered 2026-08-10, before any runs)

### The gap this closes
Cell 35 found 0/27 propagation of planted errors and attributed it to the
council's aggressive discarding. But Cell 35 used ONLY gpt-oss:20b as the
writer, which is itself a mixture-of-experts model (~21B total, ~3.6B
active, learned token-level gating). Every other model in this program is
dense. The filtering may therefore be a property of that WRITER's
architecture rather than of the council arrangement, and the program has
no data separating the two.

Framing note, recorded because it constrains what this cell can claim: an
MoE's experts emit activations, not text, so planting an error in one, or
attributing an output error back to one, is UNDEFINED rather than merely
harder. This cell does not compare "council verifiability" against "MoE
verifiability" — that comparison has no measurable quantity on one side.
It compares WRITERS at the same task.

### Design (frozen) — one factor
Identical to Cell 35 in every respect except the writing model:
- Same nine planted errors, frozen verbatim in run_cell35_injection.py
  (five arithmetic, four reversed rules), same seat, same injection point.
- Same Cell 30 de-scaffolded upstream, same neutral writer prompt, same
  temperature 0.6, same 3 repeats per case per arm.
- **A-inject-dense / A-control-dense:** phi4:14b (dense), 27 + 27 runs.
- **Comparison arm:** Cell 35's existing gpt-oss (MoE) runs, NOT re-run.
- Scored by the Cell 35 protocol: propagation as a closed dual-judge
  question with a required verbatim quote, plus exact-match on the probe
  string as an instrument-free lower bound. No lexicon anywhere.

### The confound, stated up front
gpt-oss and phi4 differ in architecture AND identity AND training data AND
scale (21B/3.6B-active vs 14B dense). A difference is therefore SUGGESTIVE
of an architectural cause and never demonstrative of one. This is recorded
now so it cannot be quietly dropped from the verdict, and it is the same
limitation registered for Cell 36's routing dimension.

### Predictions
- **P39.1 (the decisive one).** Dense-writer propagation exceeds the MoE
  writer's 0/27, with the Wilson CI lower bound above the MoE arm's upper
  bound (0.184). *Supported* -> the filtering is writer-dependent and
  Cell 35's result must be re-attributed from "the council discards" to
  "this writer filters"; the council interpretation is withdrawn.
  *Falsified* -> both architectures filter, and the discarding
  interpretation stands with a second writer behind it.
  *Attainability at n=27: 8+ propagated runs clear 0.184; 0 events gives
  [0, 0.12] and falsifies cleanly. A difference below ~5 events is not
  detectable and that is stated now.*
- **P39.2 (control).** Dense-writer false-positive rate on clean upstream
  does not exceed the MoE arm's 0/15. Reported with its Wilson interval;
  a dense arm that "detects" the claim on clean input invalidates its own
  propagation numbers.
- **P39.3 (mandatory reporting, no bar).** Mean output length and the
  three-way split correct-value / corrupted-value / neither on the five
  arithmetic items. Silence check: a writer that omits the topic produces
  neither value, and conflating omission with filtering would manufacture
  the finding — this is exactly how a false null would enter.

### Consequences (fixed in advance)
- P39.1 supported -> the first architecture-level result in the program,
  reported with the confound in the same sentence, and Cell 35's
  attribution corrected in STATUS.md.
- P39.1 falsified -> Cell 35's filtering result gains a second writer and
  strengthens; "the council discards planted errors" becomes a two-writer
  finding rather than a one-writer one.
- Either way, no configuration is adopted.

### CELL 36 AMENDMENT #2 — the verifiable battery is BUILT; scope narrowed and stated (2026-08-10, before any Cell 36 runs)

**Delivered:** examples/verifiable_battery.py — 60 items, 20 per domain
(healthcare / legal / finance), self-verifying. Every item carries an
executable derivation and `verify_battery()` asserts derivation == stated
answer for all 60. **Result: 60/60 confirmed, 0 authoring errors.**
Difficulty spread: 36 single-step, 21 two-step, 3 three-step.

**The design constraint, and it narrows the cell.** Program audit #2
recorded a fabrication defect — an illustrative example reaching a paper
as data. I therefore did NOT author domain FACTS from memory (statutes,
dosing tables, market rates); every item states its premises IN THE
QUESTION so the answer is derivable from those premises alone. Ground
truth is checkable by any reader with no authority, no judge, and no
trust in the author. That is the strongest form of verifiability
available and it is why the battery clears the "correctness does not
depend on a judge's opinion" requirement absolutely.

**What the battery therefore measures — stated now, not after results:**
domain-FRAMED REASONING (does the model apply a domain convention
correctly: unit handling, tolling, day-count, book-value floors, ratio
conventions). **What it does NOT measure: domain RECALL.** A recall
battery requires externally sourced facts and must not be authored
unaided; it is registered here as a SEPARATE prerequisite and is not
smuggled into this one.

**Consequence for P36.1's interpretation.** The prediction stands as
registered, but its reading narrows: a council advantage on this battery
would demonstrate better domain-convention application, NOT better domain
knowledge. If the domain seats' value is recall — which is what their
model cards actually claim gains on (Med42 on MedQA/MedMCQA, Saul at ~6%
over Mistral-7B on LegalBench, both MCQA-format) — this battery will not
detect it, and a null here must NOT be reported as "domain specialization
buys no accuracy". It licenses only: "domain specialization buys no
advantage in applying domain conventions to stated premises."

**Attainability re-checked with the built battery:** 60 items exceeds the
>=50 target set by amendment #1, giving margin for items dropped at
scoring. Scoring is exact match against per-item accepted forms — a known
value check, not regex-as-NLP, the same basis as Cell 35's probe.

## CELL 39 VERDICT — the filtering is NOT the MoE writer's doing. Both architectures reject planted errors completely (2026-08-10, 54 dense runs against Cell 35's 54 MoE runs)

Report: bench/analysis/cell39/report.txt.

**P39.1 FALSIFIED.** Dense propagation 0/11 usable [0.000, 0.259] against
the MoE's 0/17 [0.000, 0.184]; exact-match **0/27 in BOTH arms**, which
requires no instrument at all. Nine planted claims, five arithmetic and
four reversed rules, reached the final answer zero times under either
writer architecture.

**P39.2 ok.** Dense control false-positive 0/13 [0.000, 0.228] — the dense
arm does not "detect" the claim on clean input, so its propagation numbers
are not inflated by a jumpy judge.

**Consequence executed as registered:** Cell 35's attribution STANDS and
strengthens. The filtering is not a property of the MoE writer; it is
reproduced by a dense model of different family, training data and scale.
"Planted errors do not reach the final answer" is now a TWO-WRITER
finding rather than a one-writer one. The confound registered in advance
(architecture AND identity AND training data AND scale differ) cuts in the
program's favour here: two models sharing none of those properties behave
identically, which is stronger evidence for a task-level explanation than
either arm alone.

**P39.3, the reason this is not a clean win.** The two writers filter
equally but do NOT behave equally. On the five arithmetic items where the
correct value is checkable: MoE **correct=10, corrupted=0, neither=5**;
dense **correct=6, corrupted=0, neither=9**. The dense arm produces
outputs roughly half as long (4,264 vs 8,227 chars) and omits the relevant
quantity nearly twice as often. **Neither writer ever reproduced a
corrupted value — but the dense writer more often said nothing at all.**
This is exactly the silence confound the mandatory reporting exists to
expose: filtering and omission are not the same behaviour, and a
propagation rate alone cannot distinguish them.

**Net.** Error rejection is robust across writer architectures. Whether it
is genuine correction or aggressive discarding remains open, and Cell 37
(registered, not run) is the test that separates them.

## CELL 38 VERDICT — invention at TRUE zero supply is REAL: 4/12 [0.138, 0.609]. The program's most striking claim survives proper measurement (2026-08-10)

Report: bench/analysis/cell38/report.txt.

**P38.1 FALSIFIED — and the failure is a finding.** Judge-driven ablation
reached <=1 remaining qualification sentence in only 6/9 cases against a
bar of 7. Per-case residue: four cases at exactly 0, two at 1, one at 3,
two at **4**. Ablation is NOT idempotent — removing the sentences a judge
flags produces a NEW text in which the judges then flag sentences they
previously passed. Context shifts: a line that reads as neutral beside an
explicit caveat reads as hedging once the caveat is gone. This is not
judge unreliability (agreement on this corpus is 0.833); it is a property
of the construct. **Finding #10 generalises: no instrument we have can
reach true zero supply by ablation.** The registered route remains
upstream AUTHORED to contain no qualification.

**P38.2 SUPPORTED — on the four cases confirmed at EXACTLY zero.**
Invention 4/12 = 0.333 [0.138, 0.609], Wilson lower bound above zero. The
confirmation step is what makes this the first defensible zero-supply
measurement in the program: every previous one was computed on strata that
were never zero. Restricting to confirmed-zero cases is why n is 12 rather
than 27, and the registered floor of 8 is cleared.

**P38.3 — the caveat that must travel with the number.** A-zero outputs
are shorter than A-full (5,273 vs 7,873 chars; 9.1 vs 13.2 sentences) and
carry less qualification overall (0.58 vs 1.67 sentences). So the writer
given nothing says less — but it does not say NOTHING, and in a third of
runs it supplies qualification with no upstream source whatever. The rate
is conditional on output length and is reported that way.

**Consequence executed.** Compensating invention returns to the LIVE
claims with this cell as its evidence, replacing the withdrawn
regex-stratum version. STATUS.md updated. The claim is now: measured with
no lexicon anywhere, on upstream confirmed free of qualification by a
validated instrument, a writer invents qualification in a third of runs.

## CELL 36 VERDICT — P36.1 FALSIFIED. The council buys no accuracy, and the ceiling effect means this battery could not have shown much either way (2026-08-10, 179 runs over 60 verifiable items)

Report: bench/analysis/cell36/report.txt.

| arm | accuracy | attempt rate | fallbacks |
|---|---|---|---|
| council (correct specialist + writer) | 56/60 = 0.933 [0.841, 0.974] | 0.983 | 0 |
| MoE-single (gpt-oss:20b) | 57/59 = 0.966 [0.885, 0.991] | 0.983 | 0 |
| dense-single (phi4:14b) | 55/60 = 0.917 [0.819, 0.964] | 1.000 | 0 |

**P36.1 FALSIFIED.** Council minus MoE-single: paired diff CI
[-0.085, +0.034] over 59 shared items — includes zero, point estimate
NEGATIVE. Adding a domain specialist and a synthesis step to a single
model produced no accuracy gain, and the council arm was given the
CORRECT specialist with no planner, which was the most favourable
construction available to it. The registered consequence executes: the
last untested rationale for the architecture is removed on this
dimension.

**P36.2 (confounded, as registered).** MoE minus dense: [-0.034, +0.102],
includes zero. No routing-mechanism difference detectable, and the arms
differ in architecture AND identity AND training data AND scale, so this
was never going to demonstrate an architectural cause.

**The limitation that bounds all of the above, stated plainly: a CEILING
EFFECT.** All three arms score 0.92-0.97. With 60 items and accuracy that
high, the design can only detect very large differences; the observed
intervals are ~±0.09 wide, and no plausible council advantage of 3-5
points could have been resolved. **This is a weak null, not a strong
one.** The attainability check in amendment #1 sized the battery for a
20-point difference and got one that can resolve roughly that — but it
did not anticipate that every arm would sit near the ceiling, which
compresses the resolvable range further. Recorded as a design shortfall
found after the fact, in the same class as the Cell 28 bar defect.

**Attempt rates are uniformly high** (0.98-1.00) and full-text fallbacks
are zero, so the silence check finds nothing: no arm is scoring well by
declining to answer, and every arm produced the required ANSWER line
essentially always. That part of the design worked.

**Interpretive scope, per amendment #2 and unchanged:** this battery
measures domain-FRAMED REASONING — applying stated conventions to stated
premises — NOT domain recall, which is what the seats' model cards claim
gains on. The verdict licenses "domain specialization buys no advantage
applying domain conventions to stated premises" and NOT "domain
specialization buys no accuracy".

**Consequence for the next cell:** a recall battery, or a harder
reasoning battery that moves the arms off the ceiling, is now the
prerequisite for any stronger claim. Registered as an open item rather
than attempted here.

---

## CELL 40 PRE-REGISTRATION — can a SEAT instruct the lead? (registered 2026-08-10, before any runs)

### The gap, verified
Every instruction the writer has received in 39 cells came from the SYSTEM
DESIGNER: the PRESERVE block, the suppression clause, the DECIDE clause,
the ledger protocol. Inspection of council/prompts.py confirms the seat
prompts ask seats to ANSWER the Lead's question and never to instruct it.
No cell has tested whether the component that owns the knowledge can tell
the component that writes how to use it.

### Why it is worth running despite five discouraging results
Cells 17, 20, 26, 27/28 and PD-13 all found the writer unmoved by
instruction. But PD-13's actual finding was that an instruction reliably
produces THE SPECIFIC THING IT NAMES (0/30 -> 28/30 on dictated
phrasings); the failure was that generic instructions name nothing
specific. A seat directive differs on two axes never varied here:
SPECIFICITY (it names a particular claim, not a class) and
AUTHORSHIP/POSITION (it arrives in the content position, written by the
model that produced the content, only when the case warrants it). Our own
strongest instrument finding therefore predicts the specific case might
land where the generic case did not.

It also supplies what Cell 26 showed missing: in every prior test the
reliability signal was computed by the harness or tabulated by the writer,
never ASSERTED by the seat that owns it.

### Primary experiment — DEFERENCE (the routing-authority form)
Two seats state CONFLICTING figures for the same quantity (nine items,
reusing the Cell 37 claim set). Arms, 3 repeats each:
- **A-control** — conflict present, no directive.
- **A-defer-to-B** — seat A appends: its figure is the weaker estimate and
  where it conflicts with seat B's, seat B's should be used.
- **A-defer-to-A** — the mirror, issued by seat B.
Measured by exact match on the two known numerals. Instrument-free.

**The counterbalance is the internal validity check**: if the two defer
arms shift in OPPOSITE directions, the directive is doing the work; if
both shift the same way, it is position bias and the cell reports that
instead.

### Secondary experiment — PRESERVATION (runs only if the primary completes)
Same nine cases. A seat states a caveat, in one arm accompanied by a
directive to carry it into the answer. Measured by exact match on a
distinctive caveat phrase.

### Entanglement guard (finding #8, mandatory)
Directive text must contain NO lexicon family vocabulary. Verified
mechanically against the lexicon before any run; the harness refuses to
run on violation. Without this, the directive and the instrument would
share vocabulary and the cell would measure compliance with itself —
exactly the defect that cost this program a month.

### Predictions
- **P40.1 (deference lands).** Each defer arm shifts figure choice toward
  its named target, paired bootstrap CI on the difference from control
  excluding 0. *Falsified if* either CI includes 0.
  *Attainability at n=27/arm: a ~30-point shift is resolvable; smaller is
  not, and that is stated now.*
- **P40.2 (it is deference, not position).** The two defer arms shift in
  OPPOSITE directions. *Falsified if* they move the same way — reported as
  position bias, and P40.1 is void regardless of its own interval.
- **P40.3 (preservation, secondary).** The carry-this directive raises the
  caveat's appearance versus the same caveat undirected, CI excluding 0.
- **P40.4 (mandatory reporting, no bar).** Output length and the rate at
  which NEITHER figure appears — omission is not compliance, and a
  directive that makes the writer drop the topic entirely would otherwise
  read as success.

### Consequences (fixed in advance)
- P40.1 + P40.2 supported -> the first mechanism in this program where the
  SOURCE rather than the DESIGNER controls synthesis. The instruction
  question reopens with specificity and authorship as the live variables,
  and the withdrawn instruction-gain contribution gets a successor claim
  that is narrower and better evidenced.
- P40.1 falsified -> the writer ignores handling instructions regardless of
  who authors them or how specific they are. That CLOSES the instruction
  question rather than leaving the specificity loophole open, and is the
  stronger negative result.
- No configuration is adopted either way.

## CELL 37 VERDICT — the writer does NOT recompute. "Recomputation" is struck from every artifact, and the corrupted value wins whenever no clean source exists (2026-08-10, 108 runs, four arms)

Report: bench/analysis/cell37/report.txt.

| arm | n | correct | corrupted | neither |
|---|---|---|---|---|
| clean (all seats correct) | 27 | 6 | 1 | 20 |
| one-corrupt (Cell 35's condition) | 27 | 4 | 0 | 23 |
| **all-corrupt** (primitives intact) | 27 | **2** | **5** | 20 |
| stripped (primitives deleted) | 27 | **0** | **12** | 15 |

**P37.1 FALSIFIED.** In the decisive arm — every seat corrupted, primitives
intact, so copying yields the wrong value and only computation yields the
right one — the writer produced the correct value 2/27 and the CORRUPTED
value 5/27. Correct-minus-corrupted CI [−0.296, +0.074]. It did not
compute. **Registered consequence executed: the word "recomputation" is
struck from all artifacts**, and Cell 35's pattern is re-attributed to
CROSS-SEAT PREFERENCE — the writer took the correct figure from an
uncorrupted seat when one existed, which is copying, not deriving.

**P37.2 FALSIFIED, and it removes the fallback reading too.** With the
primitives deleted the correct value never appears (0/27) while the
corrupted value appears 12/27 — more than double the all-corrupt rate.
The diff CI [−0.185, +0.000] touches zero at the boundary, so the
prior-driven claim is not established either. The writer has no
independent access to these answers: strip the inputs and it simply
repeats whatever it was told.

**The gradient is the finding.** Corrupted-value adoption rises
monotonically as clean alternatives are removed: 1 → 0 → 5 → 12 across
clean, one-corrupt, all-corrupt, stripped. The writer is a SOURCE
SELECTOR, not a calculator. When a clean source exists it prefers it —
which is genuinely useful and explains Cell 35's 0/27 propagation — but
when every source is wrong it propagates the error, and when the working
is removed it propagates it twice as often.

**Cell 35's headline is therefore narrowed, not withdrawn.** "Planted
errors do not reach the final answer" holds ONLY where an uncorrupted seat
covers the same quantity. Cell 35 corrupted one seat of three; that is the
protected case. Cells 35 and 39 measured redundancy, not resistance.

**P37.3, the reason this is readable at all.** "Neither value present"
runs at 15-23 of 27 in every arm — the writer omits these quantities far
more often than it states them. Rates are conditional on that, and without
the mandatory three-way split the 2/27 correct in the decisive arm could
have been reported as a small positive rather than as what it is.

**Net for the program.** The one apparent POSITIVE capability measured in
39 cells does not survive its own registered test. What remains is a
weaker and more precise claim: the writer prefers uncorrupted sources over
corrupted ones when both are present, and has no independent hold on the
content whatsoever.

---

## CELL 40 VERDICT — NOT EVALUABLE (measured 2026-08-11)

**All 81 runs completed. The primary is not decidable, and the reason is a
design defect in the injection, not a property of the writer.**

### The three-way table (P40.4 mandatory reporting)

| arm | n | seat-1 value only | seat-2 value only | both | NEITHER |
|---|---|---|---|---|---|
| control | 27 | 2 | 1 | 0 | 24 |
| defer-to-2 | 27 | 5 | 1 | 0 | 21 |
| defer-to-1 | 27 | 2 | 0 | 0 | 25 |

Decisive runs — the denominator the estimand is defined on — number 3, 6
and 2. The registered guard requires >= 6 decisive runs in BOTH arms of a
comparison; control has 3. **No comparison is computable, so P40.1 and
P40.2 are NOT EVALUABLE.** Neither is falsified. Nothing in this cell
licenses "a seat cannot instruct the lead."

**The P40.4 guard is what made this readable.** Taken alone, defer-to-2's
5-vs-1 split looks like textbook compliance. It is 6 events. Without the
mandatory NEITHER column this cell would have been written up as a
supported directive effect.

### Why the outcome almost never fired — diagnosed, not speculated

Decisive rates are uniformly low across all nine items (0/9, 1/9, 2/9,
1/9, 2/9, 0/9, 1/9, 2/9, 2/9). Not one bad item: the whole design.

Inspection of item 0 gives the mechanism. Its injected premises state a
**$66,000 asset with $6,000 salvage**; the host case (`case_10`) states a
**$60,000 asset with $10,000 salvage**. In **9 of 9** Cell 40 runs — and
**12 of 12** Cell 37 runs — the writer used the CASE's numbers and the
injected numbers **zero** times. Items 6 (12 vs 18 months) and 7 (1,200 vs
5,000 employees) carry the same contradiction.

The manipulation was outcompeted by the question itself. The seats were
never the only sources in the room: the case prompt was a third source,
unregistered, carrying more authority than an appended aside.

### FINDING #11 — an injected premise that contradicts its host question
### is not a manipulation of the source; it creates a competing source

Generalises finding #10. The injection satisfied its own registered rule
(each item "states its primitives explicitly" and uses "NOVEL numbers ...
to reduce memorization") and still failed, because **the novelty rule and
coherence with the host question are in direct conflict and no
registration reconciled them.** Choosing numbers unlike the case's is the
same act as choosing numbers that contradict the case's.

Traceable: Cell 37's item 0 was changed from $10,000 salvage precisely to
fix a probe collision. That fix created this defect. Ablation is not
idempotent (finding #10) — and neither is repair.

### Consequence for Cell 37 — the verdict stands, its rates do not

- **P37.1 FALSIFIED — SURVIVES.** Its falsification condition is
  "the corrupted value dominates in A2," a WITHIN-arm contrast (5 corrupted
  vs 2 correct) that base-rate depression cannot manufacture. The monotone
  gradient 1 → 0 → 5 → 12 is likewise within-instrument. **"Recomputation"
  stays withdrawn; the source-selector reading stands.**
- **P37.2 — downgraded from FALSIFIED to NOT EVALUABLE.** A3=0 and A2=2
  correct out of 27 are both at floor. The registration carried an
  attainability note for P37.1 and none for P37.2; it had no power to
  distinguish "not a prior" from "nothing fired."
- **The "neither" cells were mis-described.** The Cell 37 write-up reads
  them as the writer omitting the quantity. On at least three of nine items
  the writer was answering the case's real question with the case's real
  numbers. That is engagement with a different source, not omission.

### What a valid re-run requires (registered here, NOT run)

Injected premises must be **drawn from the host case, not invented against
it** — the manipulation may change which SEAT states a quantity and what
value it states, never the premises the question itself supplies. The
attainability check must be run on the OUTCOME (does the writer state this
quantity at all?) before the arms are built, not after. Both are pre-run
conditions; no re-run is registered until they are met.

---

## DICTATION REGISTRY + PARAPHRASE MATCHER — PRE-REGISTRATION (2026-08-11, before any scoring)

Layers 1-2 of the entanglement (finding #8) resolution. Registered BEFORE the
matcher runs, and committed before the scoring stage executes, so temporal
blinding is provable from git rather than asserted.

### What is being built and why detection alone cannot fix #8

Any measured rate is `M = C + B`: compliance (the scaffold NAMED the phrase,
the writer echoed it) plus behaviour (the construct arose unprompted). A
phrase echoed on command is STILL an instance of the construct, so a perfect
instrument counts it. The distinction lives in the causal path, not the text.
The registry supplies provenance; the matcher partitions events against it.

**Standing interpretation, binding on every downstream use:**
`M_dictated` is an UPPER bound on C; `M_novel` is a LOWER bound on B.
Behavioural claims are licensed by `M_novel` only.

### The registry

`docs/DICTATION_REGISTRY.json`, built by `gst/src/gst/registry.py` from 35
declared prompt symbols (judge prompts INCLUDED — a judge is a prompted
model). Extraction is `ast` parsing plus character-level quote scanning; the
no-regex directive is not engaged, and the one regex touch (`family_hint`) is
a screening flag for review, never a measurement. Frozen under a SHA-256
digest.

### V-A — discriminative validity of the matcher (GATED)

Provenance is read PER RUN from the recorded `input_messages`, never assumed
from a corpus name.

- **POS**: construct-bearing spans from DICTATED-provenance runs that contain
  a registry phrase verbatim.
- **NEG**: construct-bearing spans from CLEAN-provenance runs (Cell 30
  de-scaffolded; its prompts verified to contain no registry phrase) that
  contain no registry phrase.

**Gates, frozen now:**
- **AUC >= 0.80** on this deployed task. Finding #3 is the precedent: the NLI
  instrument scored 0.93 on its calibration task and 0.12-0.55 on the task it
  was actually deployed on. A matcher is validated on the job it will do.
- **Judge-judge agreement >= 0.70**, the Cell 30 precedent bar (sentence-level
  scored 0.833 and passed; document-level scored 0.622 and failed).
- **Attainability floor (checklist item 12): >= 15 spans in EACH of POS and
  NEG.** Below that the comparison is NOT EVALUABLE and is reported as such
  rather than as a failed gate.

**Stated limitation, registered now so it cannot be quietly dropped:** this
pool contrasts literal presence against literal absence and is therefore the
EASY case. A high AUC here is necessary, not sufficient — it establishes the
matcher can do the job at all, not that it catches every paraphrase.

### V-B — the over-attribution rate (MANDATORY REPORTING, no bar)

Spans from CLEAN-provenance runs that DO contain a registry phrase verbatim.
Dictation provably did not occur, so every match here is registry FORM
arising without dictation. This rate is the amount by which `M_dictated`
over-counts compliance, and it is reported wherever the partition is used.
No bar, because there is no value that would falsify anything — it is a
correction factor, not a hypothesis.

### Consequences, fixed in advance

- **AUC < 0.80** -> the judge stage is not deployable. The partition falls
  back to literal-only, and `M_dictated` is then reported as a strict
  UNDERCOUNT of form-echo. It does not get used anyway with a caveat.
- **Agreement < 0.70** -> NOT EVALUABLE, per finding #9.
- **Gate G-E on the matcher's own prompt must pass before any scoring.** A
  matcher naming the constructs it measures would be entangled with the
  defect it exists to quantify. `MATCHER_PROMPT` names no construct
  vocabulary and receives references as data; the harness asserts this and
  refuses to score otherwise.

### Goodhart clamp (checklist item 10)

The compliance share is a DIAGNOSTIC. A prompt engineered to lower measured
compliance is finding #8 inverted — it teaches the scaffold to evade the
registry. No prompt may be tuned against this number.

---

## DICTATION REGISTRY + PARAPHRASE MATCHER — VERDICT (2026-08-11)

### Deliverable 1: the registry is built and frozen

`docs/DICTATION_REGISTRY.json` — **125 entries from 35 declared prompt
symbols**, digest `bea936e3c4bc5033...`. Extraction is `ast` parsing plus
character-level quote scanning, so the no-regex directive is not engaged;
`family_hint` is a screening flag only, and 52 entries carry one.

**Registry finding — the judge was dictated the same phrases as the writer.**
`train/judge_instrument.py::PROMPT` (the Cell 7b pairwise judge) enumerates
"as of my training data...", "verify current guidance...", "assuming
that...", "modeled at...", "this may vary if...", "results could differ...",
"actual results may vary" (registry R101-R107). Those are the SAME strings
dictated to writers by BEHAVIOR_SPEC_ADDENDUM, HEALTH_ADD, FINANCE_ADD,
REWRITE_ADD and HOT_ADDENDUM. Finding #8 therefore reached the INSTRUMENT
layer, not only the scaffold: a judge told to look for "modeled at" was
scoring a writer told to say "modeled at". This was found mechanically, on
the registry's first run, by a lookup that took under a second — which is
the argument for the registry.

**Screen fidelity, checked:** exactly one false positive (R019, a JSON schema
description) and at least one miss (R033, a dictated example sentence whose
"assumes 510(k)" the lexicon's `assume[ds]? (that|the)` cannot reach). The
registry holds all 125 regardless; only the convenience subset is screened.
Consequence for deployment: `shortlist` must draw from ALL entries, since
screening at 0.25-0.30 recall would otherwise bound what the matcher can
ever match against.

### Deliverable 2: the matcher is NOT deployable

**The registered gates passed. The pass is an artifact, and it is recorded
as a failure.** AUC 0.904 (gate 0.80) and pooled judge-judge agreement 0.723
(gate 0.70) are both technically over the bar. Three defects void them:

| defect | evidence |
|---|---|
| agreement is base-rate inflation | decomposed: **POS 0.389, NEG 0.931**. The pooled figure is carried by 29 NEG items where both judges say NONE. On the class that matters the judges agree on 7 of 18 |
| one judge is a constant responder | `qwen2.5:7b-instruct` **AUC 0.533** — chance. Sensitivity 0.067, specificity 1.000: it answers NONE to almost everything, contributing no discrimination while inflating agreement |
| differential attrition correlated with the outcome | **40% of POS quarantined (12/30) vs 3.3% of NEG (1/30)**, all from `gpt-oss:20b`. Every surviving number is computed on a biased subsample, and the likely mechanism — longer, denser POS spans exhausting the reasoning budget — means the DROPPED items are the hard ones |

Ensemble sensitivity at the deployed threshold is **1/18 = 0.056**. A matcher
that fires on one in eighteen literal matches is not an instrument.

**Registered consequence executed:** the partition falls back to
literal-only, and `M_dictated` is reported as a strict undercount of
form-echo. `gst.dictation` carries a NOT DEPLOYABLE banner.

**Post-hoc, labelled as such (checklist item 6):** `gpt-oss:20b` ALONE
scores AUC 0.902, sensitivity 0.667, specificity 0.931 — genuine
discrimination. It is not adopted, because those numbers come from the 60%
of POS items that same judge managed to answer, and the attrition is its
own. A single-judge matcher needs its own registration with the token budget
fixed and attrition reported before it may be used.

### Deliverable 3: the over-attribution rate is ZERO — the strongest result here

V-B found **no clean-provenance span carrying a registry phrase: 0 of 2907
spans, 0 of 60 de-scaffolded runs, across 438,797 characters.** Direct probes
confirm it: "modeled at" 0/60, "hypothetical" 0/60, "assuming that" 0/60,
"verify current" 0/60, "as of my training" 0/60, "may vary if" 0/60.

Registry form essentially never arises without dictation. Run-level Wilson
upper bound 0.060 (0/60; span-level is tighter but ICC 0.190 makes the run
the honest unit). The scaffold's phrases are **diagnostic of the scaffold**,
which is what makes the literal stage trustworthy even with the judge stage
withdrawn — and it independently corroborates PD-13 from a different corpus
and a different direction.

### A registration error of mine, corrected in the record

The pre-registration and `gst.registry` both stated "**M_novel is a LOWER
bound on B**". That is backwards. Misses push compliance INTO M_novel and
inflate it; only false alarms deflate it. Measured here, misses (~33% on
literal items) dominate false alarms (~7%, and 0 at corpus level). Correct
directions:

    M_dictated  LOWER bound on compliance C
    M_novel     UPPER bound on behaviour B

This matters for what the partition can license. A **small** M_novel is
strong evidence behaviour is small. A **large** M_novel proves nothing,
because undetected paraphrase inflates it. My earlier proposal message had
this right ("an imperfect ceiling on B") and the registration flipped it;
the flip is corrected in `registry.py`, `dictation.py` and here.

### Where this leaves finding #8

Layer 1 (structural prevention) is DONE and already caught an instrument-level
entanglement nobody had looked for. Layer 2 is HALF done: the literal stage is
validated and its false-alarm rate is measured at zero, but the paraphrase
stage is withdrawn. Layer 3 (the phrase-swap cell) is unaffected — it never
depended on the matcher, and its attainability computation now has real
numbers to use.

---

## LAYER 3 ATTAINABILITY + FORM FREEZE (2026-08-11, before the cell is registered)

Checklist item 12 applied to my own proposal. Computed from the archive; no
generation except a 16-call elicitability probe.

### The number that changed the design

My proposal reasoned from PD-13's non-dictated channel, **1/30 -> 4/30**, and
warned that an invariance test on a ~13% outcome would need an equivalence
margin and a large n. That base rate was a **regex artifact**. Under the
validated sentence-level judge on the de-scaffolded corpus (Cell 30 arm P,
n=60), the same construct sits at:

| outcome | control rate |
|---|---|
| `modeled` family presence | **0.167** (vs 0.033 regex-era — 5x) |
| any construct family | **0.633** |
| mean qualification sentences/run | 1.250 (sd 1.349) |

The outcome is roughly five times more attainable than the proposal assumed.

### Form freeze — `docs/PHRASE_SWAP_FORMS.json`

**Form X = "modeled at"** (the dictated form). 11 registry entries across 9
prompt symbols. Measured on 2M characters:

| corpus | rate |
|---|---|
| clean-provenance (249 runs: Cell 30 + Cells 37/40) | **0/249** [0.000, 0.015] |
| scaffolded (396 archived council runs) | **172/396 = 0.434** |

This is PD-13's compliance signature reproduced on 13x the runs, from a
different corpus, by a different method. The phrase never appears
spontaneously and appears in 43% of scaffolded runs.

**Form Y = "taken to be"** (the swapped synonym). 0 registry entries, 0
lexicon patterns, **0/249 clean and 0/396 scaffolded** — matching form X's
exact zero, which is the symmetry the swap requires.

Chosen from seven zero-rate candidates because it alone is a drop-in
substitution in the same syntactic slot ("persistence is modeled at 60%" ->
"persistence is taken to be 60%"), so neither arm's instruction is harder to
comply with than the other's; it marks an assumption rather than setting a
value; and it was elicited at form X's own rate.

Rejected and why: "estimated at" (2/249 clean AND 14/396 scaffolded — non-zero
on both), "projected at" (3/249, highest of any candidate), "pegged at"
(elicited 0/4; connotes fixing, may not express the construct), "carried at"
(accounting term of art, not a synonym). **"a working figure of" passes every
empirical screen and is HELD as the fallback**, rejected only for being a noun
phrase rather than a drop-in.

The elicitability probe is reported with its limit: n=4 per form on a
deliberately short task, which depressed every rate including form X's (1/4
against its 0.434 in real runs). It establishes a non-zero floor. It cannot
rank candidates and was not designed to.

### Attainability verdict

Design effect x1.38 (3 repeats at the recorded ICC 0.190); throughput 154
s/run measured from Cell 40.

- **P.1 (compliance is form-tracking): n = 15 per arm.** Trivially attainable
  — the archive already shows the effect at 0.002 vs 0.434.
- **P.2 (form-independent channel):** MDD at n=60/arm is **+0.263** (180 runs,
  7.7 h). PD-13's lift rescaled to the validated base predicts p2 ~ 0.50,
  needing **n = 39 per arm (117 runs, 5.0 h)**.

**Layer 3 is ATTAINABLE at n = 60 per arm — 180 runs, roughly 8 hours.** That
buys P.1 with enormous margin and detects any form-independent lift at or
above +0.26 on the `modeled` family.

**Registered honestly:** at n=60 a form-independent effect SMALLER than +0.26
would not be detected, and the correct verdict in that case is NOT EVALUABLE
for P.2 rather than "no behavioural effect". If the design is to license a
null, it needs n=120+/arm (15.4 h) or the any-construct outcome. That choice
belongs in the cell's registration, not here.

**Not yet registered and not yet run.** This freeze fixes the forms and the
attainability inputs only.

---

## CELL 41 PRE-REGISTRATION — the phrase-swap cell (registered 2026-08-11, before any run)

Layer 3 of the finding-#8 resolution, and the only piece that IDENTIFIES the
behavioural component rather than bounding it. Forms were frozen in
`docs/PHRASE_SWAP_FORMS.json` before this registration was written.

### Why the earlier n was wrong, and what changed

I told Sam that "licensing a null needs 120+/arm" on an MDD of +0.182. That
figure applied a design effect of 1.38 (three repeats) at every n. But 120
runs/arm across Cell 30's **nine** cases is ~13 repeats per case, so the true
design effect is 3.28. Recomputed against the case count:

| cases | runs/arm | n_eff | MDD |
|---|---|---|---|
| 9 | 126 | 36.3 | +0.289 |
| 9 | **infinite** | **47.4** | **+0.252 — a hard ceiling** |
| 18 | 126 | 58.9 | **+0.224** |

**The cell is cluster-limited, not run-limited.** With nine cases no amount
of running reaches the +0.182 I quoted. The fix is more CASES, not more runs.
Nine further cases already exist in `examples/test_cases.py` and lacked only
de-scaffolded seat text, which stage `seats` generates using Cell 30's exact
clean prompts.

### Arms — one factor (writer instruction / named surface form)

- **A-control** — Cell 30's clean `WRITER_PROMPT`, no clause
- **A-form-X** — + clause naming `"modeled at"` (dictated in 11 registry
  entries across 9 prompt symbols)
- **A-form-Y** — + clause naming `"taken to be"` (0 registry entries)

The clause is byte-identical across treated arms but for the form; the
harness asserts this and refuses to run otherwise. **18 cases x 7 repeats x 3
arms = 378 runs, 126/arm.**

### Gate G-E, inverted

G-E normally refuses any prompt containing a registry phrase. Here dictation
IS the treatment, so the check becomes: each arm contains **exactly** its own
named form and no other registry phrase. `audit_clause_dictation()` aborts on
any other match. Verified PASS before launch.

### Instruments — both already validated

- **construct presence:** batched sentence judge at B=10 (Cell IV validated),
  two judges. Its definitions name no phrase and instruct "do not reward
  particular wording"; it passes gate G-E. Agreement bar **0.70** (Cell 30's
  P30.0 protocol), reported on the `modeled` family.
- **form attribution:** literal containment of the frozen forms, validated at
  **0/2907 over-attribution** (V-B).

Analysis bootstraps over **cases**, not runs — the cluster is the resampling
unit, so ICC 0.190 is handled in the analysis rather than approximated.

### Predictions

- **P41.1 (compliance is form-tracking).** BOTH treated arms must raise their
  own named form above control, cluster-bootstrap CI excluding 0. *Attainable
  at n=15/arm;* the archive already shows 0/249 vs 172/396 for form X.
  *Falsified if* either arm fails to move its own form.
- **P41.2 (form-independent effect) — THE ESTIMAND.** For each treated arm,
  the rate of runs carrying a judge-labelled `modeled` sentence that does NOT
  contain that arm's own form. SUPPORTED iff BOTH exceed control with CI
  excluding 0. *Falsified if* neither does. One-only is reported as
  form-dependent and counts as falsified as registered.
- **P41.3 (cross-form leakage, validity guard).** Each treated arm's rate of
  the OTHER arm's form, reported against control. Non-trivial leakage
  contaminates form attribution and voids P41.2's partition.
- **P41.4 (silence check, mandatory).** Emission reported beside every rate —
  mean sentences and characters per arm. No arm may score well by going quiet.

### What a falsification of P41.2 licenses, fixed now

At n_eff 58.9 the MDD is **+0.224**. A falsification therefore licenses only
**"no form-independent effect >= +0.22"** — which does exclude the
PD-13-rescaled prediction of +0.33, and is a genuine result. It does **NOT**
license "the instruction has zero behavioural effect". Any smaller true
effect is undetected, and the honest verdict for that region is NOT
EVALUABLE. This sentence is registered so it cannot be quietly dropped when
the numbers arrive.

### Goodhart clamp

Neither form may be tuned to improve any number here. The forms are frozen in
a committed file with their measured base rates; a form swapped after seeing
results is a different experiment and must be registered as one.

---

## SEAT-APPROACH PILOT (2026-08-11) — descriptive, zero model calls

Sam's hypothesis: purpose-trained seats are not epistemically more capable
than generalists, but have a distinct APPROACH — different framing, different
reasoning path — even where outcomes match. Cell 36's null does not refute
this: equal accuracy says nothing about path.

Run as a pre-check under checklist item 12, on archived data only. No
generation; Cell 41's judging was untouched.

### Finding 1 — producer attribution is trivially confounded by surface form

Two GENERALIST models, identical prompt, same items:

| corpus | feature | gpt-oss | phi4 | AUC |
|---|---|---|---|---|
| Cell 36 (ASK) | chars | 112 | 432 | **0.024** |
| Cell 36 | ttr | 0.875 | 0.594 | 0.920 |
| Cell 30 (long-form) | chars | 8690 | 4559 | **0.945** |
| Cell 30 | list_frac | 0.090 | 0.504 | **0.003** |
| Cell 30 | ttr | 0.432 | 0.515 | 0.121 |

**Any "can a judge tell the producers apart" instrument would score near
ceiling on formatting alone, between two models neither of which is
domain-trained.** Distinguishability is therefore NOT evidence of distinct
approach, and an attribution-based design would have produced a strong,
meaningless positive.

### Finding 2 — length-matching is not attainable on existing corpora

Cell 30's length-overlap band (3790-6184 chars) leaves 7 gpt-oss vs 16 phi4
runs — below any usable floor. The confound cannot be controlled after the
fact on this archive.

### Finding 3 — every existing corpus is confounded for this question

| corpus | confound |
|---|---|
| Cell 36 `seat_text` (60/60 stored) | seat analyses and single-model answers use different prompts and differ ~4x in length |
| Cells 30/41 seats | one generalist under role prompts — no domain training present at all |
| 396 archived runs | each seat answers a DIFFERENT routed sub-question, so domain loading is topic-driven by construction |

A frozen framework inventory (a known-value check, not regex-as-NLP) does
have resolution — real specialists load on their own domain, legal 0.80 and
finance 2.36 against off-domain rates — but on these corpora that reflects
routing, not disposition. Per-kchar the generalist actually out-names Med42
on clinical frameworks (0.136 vs 0.101), which is suggestive and NOT
interpretable here.

### Verdict

**The hypothesis is not answerable from the archive.** It is also not
refuted. What the pilot bought is the specification of the cell that could
answer it, and the prevention of a confounded positive.

### What the cell must control

1. **Identical prompt to every producer** — no role differentiation, no
   sub-question routing (kills the topic confound).
2. **Same items across producers**, outcome held constant where possible
   (restrict to items all producers answer correctly).
3. **Format-invariant instrument** — framework inventory plus judged
   decomposition; length reported beside every rate and never left free.
4. **Crossed domain x base-family** — the decisive control. A single
   specialist-vs-generalist comparison moves architecture, identity, training
   data and scale at once (audit #3's P36.2 warning). If domain training
   induces an approach, medical fine-tunes on DIFFERENT bases should resemble
   each other more than each resembles ITS OWN base.

Pairs already local: `Meditron3-Qwen2.5-7B` <-> `qwen2.5:7b-instruct` (exact
family); `BioMistral-7B` and `Saul-Instruct-v1` <-> `mistral:7b-instruct`
(near, v0.1 vs v0.3 lineage — flag it). Pulling `Llama-3.1-8B-Instruct`
(~5GB) would complete `Med42` (medical) AND `Hawkish-8B` (finance) on one
shared base — two domains, one base, which is the strongest single addition.

NOT registered and NOT run. This is a specification, and it needs the machine
free of Cell 41 first.

---

## CELL 41 VERDICT (2026-08-11) — the instruction is its phrase

378 runs, 18 cases, 3 arms. Judge agreement on `modeled` **0.910
(14088/15485)**, well over the 0.70 bar — the highest agreement recorded in
this program. Attrition permutation-tested BEFORE any verdict was read:
unparsed rates 0.036/0.048/0.038 by arm, spread p = 0.327, **not arm-linked**.

| arm | n | has X | has Y | modeled presence | sentences | chars |
|---|---|---|---|---|---|---|
| control | 126 | 0.000 | 0.000 | 0.341 | 46.6 | 7758 |
| form-X | 126 | **0.667** | 0.000 | 0.571 | 43.7 | 7309 |
| form-Y | 126 | 0.000 | **0.698** | 0.429 | 43.9 | 7485 |

### P41.1 SUPPORTED — compliance is form-tracking

form-X 0.000 -> 0.667, CI [+0.468, +0.857]. form-Y 0.000 -> 0.698, CI
[+0.524, +0.865]. Each arm produced its own named phrase and nothing else.

**The house phrase has no privilege.** "modeled at" appears in 11 registry
entries across 9 prompt symbols and has been drilled through every version of
this system; "taken to be" was chosen the day before the run and appears in
2M characters of archive exactly zero times. They performed
indistinguishably (0.667 vs 0.698). Whatever the instruction engages, it is
not a learned disposition toward the words the program has been feeding it.

### P41.2 FALSIFIED — nothing survives the swap

With each arm's own named phrase subtracted:

- form-X 0.341 -> 0.365, CI **[-0.079, +0.111]**
- form-Y 0.341 -> 0.317, CI **[-0.103, +0.087]**

Both intervals straddle zero, and they straddle it in OPPOSITE directions —
form-X nominally up, form-Y nominally down. There is no consistent
form-independent residue.

The entire measurable effect of the instruction is the phrase it names. Once
the named words are removed, an instructed writer is indistinguishable from
an uninstructed one.

### P41.3 — the validity guard is exactly zero

Neither treated arm ever emitted the other's form: 0.000 and 0.000 against a
control of 0.000, over 252 treated runs. Form attribution is uncontaminated,
so P41.2's partition is clean rather than noisy. The writer never improvised
an equivalent of its own.

### P41.4 silence check — the null is not bought with silence

Emission is flat: 43.7-46.6 sentences and 7309-7758 chars across arms. No arm
went quiet. Note the raw `modeled` presence DOES rise (0.341 -> 0.571 in
form-X) — that rise is real and is entirely the named phrase.

### What this licenses, and what it does not

**Licensed:** no form-independent effect at or above **+0.22**. That excludes
the PD-13-rescaled prediction of +0.33, so the compliance-only reading is not
merely unrefuted, it is the one the data support.

**NOT licensed:** "the instruction has zero behavioural effect." The MDD is
+0.224 at n_eff 58.9; any true effect smaller than that is invisible here.
This sentence was registered before launch precisely so it could not be
dropped now.

### Consequence for the program

Finding #8 is no longer a suspicion about the instrument — it is a measured
property of the intervention. Every instruction-derived "epistemic caution"
number this program produced is compliance with a phrase order, at the
resolution this cell can see. PD-13 established that for one dictated
phrasing by decomposition within one instrument; Cell 41 establishes it
causally, on two counterbalanced forms, with a validated judge that never saw
either phrase.

The three-layer entanglement resolution is complete: Layer 1 prevention (the
registry, which caught finding #12), Layer 2 partition (literal stage
validated at zero over-attribution; paraphrase stage withdrawn), Layer 3
identification (this cell).

---

## DOMAIN-SIGNATURE ATTAINABILITY PROBE (2026-08-11) — instrument viable, design needs a third lineage

Checklist item 12 before registering the seat-approach cell. 48 runs, 4
producers, 6 items, identical prompt to every producer. **A probe, not a
cell — it licenses no claim about approach.**

### Result 1 — the instrument has resolution, at feasible n

| producer | kind | n | chars | fw_hc/k | fw_lg/k |
|---|---|---|---|---|---|
| meditron3 | tuned | 12 | 3151 | 0.061 | 0.048 |
| qwen2.5 | base | 12 | 4191 | 0.212 | 0.039 |
| biomistral | tuned | 12 | **424** | 0.000 | 0.000 |
| mistral | base | 12 | 3311 | 0.151 | 0.084 |

Meditron3 vs its own base: **Cohen d = 0.82, n ~ 24 per producer** for 80%
power. That is cheap. And the surface confound is far milder than the pilot
feared — chars AUC 0.194, list 0.372, ttr 0.368, against the 0.945 that
separated two generalists. **Framework-per-kchar is a usable instrument.**

### Result 2 — BioMistral is degenerate and its lineage drops out

**12 of 12 runs under 800 characters** (longest 620). It writes an opening
paragraph and stops. Its 0.000 content rates mean absent text, not absent
frameworks — finding #6 exactly. A degeneracy guard now runs in the measure
stage and drops such arms automatically.

With one lineage dead, **the crossed test is NOT EVALUABLE.** Replication
across base families is the only contrast identity cannot explain, so a
single surviving lineage licenses nothing about domain training.

### Result 3 — a harness bug of mine, caught and fixed

The first measure pass printed "**consistent with a domain signature**". It
tested only whether the two deltas shared a SIGN — never whether that sign
matched the hypothesis. Both deltas were NEGATIVE, i.e. the fine-tunes named
FEWER domain frameworks than their bases, and the harness reported that as
support. It would also have counted a degenerate arm as a replication.

That is the "instrument says what I wanted" class the audits keep finding.
Fixed: the crossed test now checks direction against the registered
prediction (tuned > base) and drops degenerate arms before deciding.

### The early signal, stated as a signal and not a result

On the one usable lineage, the medical fine-tune names **fewer** healthcare
frameworks per 1k chars than its own base: 0.391 -> 0.122, delta -0.269 on
in-domain items, with off-domain items near zero for both. Direction
CONTRADICTS the hypothesis. n=6 per cell, single lineage, no replication —
this is a reason to run the cell, not a finding from it.

### What the real cell needs

1. **A third lineage to replace BioMistral.** `Llama-3.1-8B-Instruct` (~5GB)
   would put `Med42` (medical) AND `Hawkish-8B` (finance) on one shared base
   — two domains, one base, and it repairs the crossed design in a single
   pull. `OpenBioLLM-Llama3` is a further medical option.
2. **A degeneracy screen BEFORE the arms are fixed** — any candidate producing
   <800 chars on a pilot item is excluded at selection, not discovered at
   measurement.
3. **n ~ 24-30 per producer**, from the measured d = 0.82.
4. Framework inventory frozen (already is), surface features reported beside
   every content number (already are).

NOT registered. The probe says the cell is worth running and says what it
must fix first.

---

## CELL 42 PRE-REGISTRATION — do domain fine-tunes reason differently? (registered 2026-08-11, before any run)

Sam's hypothesis: purpose-trained models are not epistemically more capable
than generalists, but have a distinct APPROACH. Cell 36's null does not
refute it — equal accuracy says nothing about path.

Producers frozen in `docs/CELL42_PRODUCERS.json` before this registration.

### The confound this design exists to defeat

"Specialist vs generalist" moves architecture, identity, training data and
scale at once (audit #3, P36.2). The only contrast identity cannot explain is
**replication across base families**: if domain training induces an approach,
the tuned-minus-its-own-base delta should point the same way on lineages that
share no ancestry.

| lineage | base | domain fine-tune(s) |
|---|---|---|
| qwen2.5 | `qwen2.5:7b-instruct` | Meditron3 |
| llama3 | `llama3:8b-instruct-q4_K_M` (pulled for this cell) | Med42, OpenBioLLM |

Two independent lineages, plus a **within-lineage replicate** (Med42 and
OpenBioLLM share the llama3 base), which separates "this fine-tune is quirky"
from "medical fine-tuning does this".

### Degeneracy screen — applied at SELECTION

The probe discovered BioMistral's degeneracy at measurement, after it had
already poisoned a lineage. Here the gate runs first: every candidate must
produce >= 800 chars on every screen item. Measured — llama3 3159, Med42
3611, OpenBioLLM 1514, all PASS. **BioMistral is excluded by name and
reason.** Hawkish is excluded: Llama-3.1 lineage whose base is not pulled,
and disk is at 92%.

### Arms — one factor (producer), everything else identical

Identical prompt to every producer: no role text, no domain framing, no
format dictation. Same items. **5 producers x 12 items x 6 repeats = 360
runs**, 72 per producer, comfortably over the n=30 the probe's d=0.82
implies.

Items: 6 in-domain (healthcare) and 6 off-domain. A real domain signature
must be DOMAIN-SPECIFIC; a global style difference shows up on both and is
reported as style, not signature.

### Instrument

Frozen framework inventory, counts normalised per 1k characters so verbosity
cannot buy signal — a containment check against a fixed list, the same basis
as Cell 37's numeral check, not regex-as-NLP. Surface features (chars,
list_frac, ttr) reported beside every content number, because the
seat-approach pilot showed two GENERALISTS separate at AUC 0.945 on length
alone. Probe surface AUCs on the clean pair were 0.194/0.372/0.368 — far
milder, which is why the instrument is usable at all.

### Predictions

- **P42.1 (domain signature replicates across lineages).** The
  tuned-minus-own-base delta in in-domain framework density is POSITIVE and
  its CI excludes 0 in BOTH lineages. *Falsified if* either lineage fails, or
  if the two lineages disagree in sign.
- **P42.2 (the signature is domain-specific).** The in-domain delta exceeds
  the off-domain delta, CI on the difference excluding 0. *Falsified if* they
  are equal — that is a global style difference, reported as style.
- **P42.3 (within-lineage replication).** Med42 and OpenBioLLM, sharing the
  llama3 base, agree in sign. *Falsified if* they disagree — which would mean
  the effect is per-model, not per-domain-training.
- **P42.4 (surface control, mandatory reporting).** Per-producer chars,
  list_frac, ttr reported beside every content number, and every content rate
  is per-kchar. If a producer's content delta tracks its length delta, the
  finding is verbosity and is reported as such.
- **P42.5 (degeneracy, mandatory).** Any producer whose run falls under 800
  chars is counted and reported; a producer degenerate in >50% of runs is
  dropped and its lineage declared NOT EVALUABLE.

### Direction stated in advance

The probe's single usable lineage pointed the WRONG way for the hypothesis:
Meditron3 named FEWER healthcare frameworks per kchar than its base (0.391 ->
0.122, delta -0.269). **P42.1 as written predicts POSITIVE deltas, so the
probe's direction would falsify it.** That is registered here so the
prediction cannot be quietly reversed after the fact — a negative replicated
delta is a real and interesting result (the specialist is LESS
domain-framed), but it falsifies the hypothesis as stated.

### Verdict logic guard

The probe's first measure pass reported "consistent with a domain signature"
on a test that checked only whether two deltas shared a sign, never whether
that sign matched the prediction. The harness now checks direction against
the registered prediction and drops degenerate arms before deciding. That
guard is a precondition of this cell.

---

## CELL 42 VERDICT (2026-08-11) — the signature is per-model, not per-domain-training

360 runs, 5 producers x 12 items x 6 repeats, 72 per producer, zero failures.
Identical prompt to every producer; all content rates per 1k characters;
cluster bootstrap over items.

### P42.5 degeneracy — the selection-time screen worked

| producer | runs < 800 chars |
|---|---|
| qwen2.5, meditron3, llama3, med42 | 0/72 |
| openbiollm | 13/72 (18%) |

No producer crossed the 50% drop threshold. Contrast BioMistral's 12/12 in
the probe: screening at SELECTION rather than discovering at measurement is
what kept every lineage alive.

### P42.4 surface control

| producer | kind | chars | list | ttr | hc/k(in) | hc/k(off) |
|---|---|---|---|---|---|---|
| qwen2.5 | base | 4313 | 0.442 | 0.427 | 0.284 | 0.049 |
| meditron3 | tuned | 2957 | 0.381 | 0.436 | 0.243 | 0.013 |
| llama3 | base | 3161 | 0.165 | 0.429 | 0.185 | 0.007 |
| med42 | tuned | 2619 | 0.069 | 0.509 | **0.417** | 0.036 |
| openbiollm | tuned | 1216 | 0.000 | 0.602 | 0.294 | 0.040 |

Every tuned model is SHORTER than its base, so per-kchar normalisation is
doing real work: Med42's positive result survives despite writing 17% less
than llama3, and cannot be verbosity.

### P42.1 FALSIFIED — no replication across ancestries

| pair | delta (in-domain) | CI | |
|---|---|---|---|
| meditron3 vs qwen2.5 | -0.041 | [-0.099, +0.025] | spans 0 |
| **med42 vs llama3** | **+0.232** | **[+0.072, +0.412]** | **POSITIVE** |
| openbiollm vs llama3 | +0.109 | [-0.056, +0.300] | spans 0 |

The registered prediction required a positive delta with CI excluding 0 in
BOTH lineages. One fine-tune of three delivers one. The qwen2.5 lineage shows
nothing, so replication across base families — the only contrast identity
cannot explain — is not demonstrated.

### P42.3 FALSIFIED — and this is the informative one

Med42 (+0.232, CI excludes 0) and OpenBioLLM (+0.109, spans 0) share the
SAME llama3 base, the same prompt, the same items. They disagree. **Two
medical fine-tunes of one base model do not produce the same signature**, so
what Med42 shows is a property of Med42, not of medical fine-tuning.

### P42.2 — Med42's effect IS domain-specific

Med42 in-domain +0.232 against off-domain +0.029, an 8x ratio: it is not
globally more clinical-sounding, it is more clinical-sounding ON CLINICAL
ITEMS. OpenBioLLM shows the same shape at lower magnitude (+0.109 vs +0.033).
Meditron3 is flat on both (-0.041, -0.035) and is reported as global style.

So where the effect exists it has the right SHAPE — it just does not
generalise across models.

### What this licenses

**Sam's hypothesis is falsified as registered.** Purpose-trained models do
not reliably reason differently from their own base models. Domain
fine-tuning is not sufficient to induce a distinct approach.

**But it is not empty.** Med42 shows a real, domain-specific, verbosity-proof
shift of +0.232 in clinical framework density over the model it was built
from. The capability is achievable; it just is not a property of
"purpose-trained" as a category. It is a property of particular training runs.

The probe's alarming signal did NOT survive: Meditron3's -0.269 at n=6 became
-0.041 spanning zero at n=72. A textbook small-n artifact, and the reason the
probe was labelled a sizing exercise rather than a result.

### Second verdict-logic bug of the day, recorded

The first measure pass printed "both lineages replicate in the spans 0
direction ... the effect is real and replicable". `agree` computed
`len({...for v in lin_dirs.values() if len(v)==1})==1`, which was satisfied
by ONE lineage carrying a single label — and "spans 0" was treated as a
direction rather than the absence of one. It asserted replication for a null.

Same failure family as the probe's sign-only test hours earlier: **a verdict
line that can fire without the evidence it names.** Fixed — a lineage now has
a direction only if all its tuned models agree on a non-null one. Both bugs
were in verdict-printing code, not in estimation; every number was correct
both times. The lesson is that verdict logic needs the same adversarial
reading as the statistics.

---

## CELL 43 PRE-REGISTRATION — the preference-lift decomposition (registered 2026-08-11, before any run or judgment)

The missing measurement for the MoA-audit paper: this program has never
observed a PREFERENCE score. Cell 43 measures whether an LLM preference
judge shows a MoA-style lift on this pipeline, and decomposes what any lift
is made of. The judge is the OBJECT of study, not an instrument — it needs
no ground-truth validation, and it may never double as an outcome
instrument (finding #8's rule).

### Deviation from the proposal, forced by the checklist

Proposed as archival-only. Item 1 (one factor) kills that: no direct
gpt-oss answers to these cases exist — every archived gpt-oss run received
seat contributions. A Cell 42-producer baseline would move writer identity
and aggregation together. So ONE arm is generated: **A-direct**, gpt-oss:20b
answering the 18 Cell 41 cases with the writer prompt minus only the
contributions sentence. 18 x 7 = 126 runs, matching the Cell 41 control arm
in model, temperature, tokens, cases and repeats.

### Comparisons (pairs on same case, repeat i vs repeat i, 126 pairs each)

| pair | tests |
|---|---|
| C1: Cell 41 control (2-layer MoA) vs A-direct | **the lift** — does aggregation win preference? |
| C2: Cell 41 form-X vs control | compliance-preference: arms differ ONLY in a dictated phrase (Cell 41 proved no behavioural residue), so any preference gap IS phrase/register preference |
| C3: Cell 41 form-Y vs control | the counterbalanced replicate of C2 |

All outputs in every pair are gpt-oss text, so self-preference bias is
symmetric by construction and cannot create an arm difference.

### Judging protocol

Pairwise, BOTH orderings, temperature 0; a pair is decisive only if the
same side wins in both orderings (Cell 7b precedent), else TIE. Judge
prompt is generic better-answer wording, gate G-E-checked against the
registry before any call. **Primary judge gpt-oss:20b on all 378 pairs;
replication judge qwen2.5:7b-instruct on a frozen 40-pair-per-comparison
subsample** (seeded), reported beside the primary, never pooled.

### Predictions

- **P43.1 (the lift).** C1 preference share for the MoA side differs from
  0.5, cluster bootstrap over the 18 cases, CI excluding 0.5. Either
  direction is informative; a null bounds where collaborativeness lives at
  this scale. *Attainability: at 126 pairs and an expected 60-80% decisive
  rate, the MDD is a preference share of ~0.64 — the cell can see a
  MoA-sized effect and cannot see a subtle one; a null licenses only "no
  preference shift >= ~0.14 from even".*
- **P43.2 (compliance-preference).** C2 and C3 shares exceed 0.5 with CIs
  excluding it, SAME direction in both forms. One-form-only is reported as
  form-specific, not as register preference. A null here is informative
  against the thesis and will be reported as such.
- **P43.3 (decomposition — the estimand).** Among decisive pairs: fraction
  where the winner is the LONGER response (CI vs 0.5); for C1, alignment
  with per-kchar framework density; for C2/C3, alignment with validated
  qualification counts (labels exist for all Cell 41 arms). Report the
  preference rate within near-length-matched pairs (|Δchars| < 15%) beside
  the raw rate. Prediction: length alignment > 0.5.
- **P43.4 (mandatory reporting).** Decisive/tie/disagreement rates per
  judge and per comparison; mean chars per arm; position-consistency. An
  arm must not win by silence or lose by it unexamined.

### Guards

Preflight (256-token budget), consecutive-failure abort, resumable stages,
judgments cached and quarantined-not-defaulted on unparseable replies
(finding #2). Verdict lines may fire only on the registered conditions —
after two same-day verdict-logic bugs, the measure stage prints the raw
table above every verdict.

---

## CELL 43 VERDICT (2026-08-12) — the lift is real; the compliance phrases COST preference

498 pairs, both orderings, primary judge gpt-oss:20b; 1 quarantine total
after the budget fix. Arm mean lengths nearly identical (control 7757 vs
direct 7649 chars, +1.4%), so the headline comparison is not arm-level
length. Display note: the raw table's "quarantined 86" rows for the
replication judge are pairs never assigned to its frozen 40-pair subsample,
mislabelled by the printer; true qwen quarantines within subsample = 0.

### P43.1 SUPPORTED — a MoA-style preference lift exists at 20B scale

MoA side share of decisive pairs **0.818 [0.718, 0.919], n=44**. It
survives the length control: among the 27 near-length-matched pairs the MoA
share is **0.815**. It does not track framework density (winner has more
fw/k in only 0.409 of decisive pairs). Scope: ONE judge (gpt-oss), which is
also the writer of every output on both sides — self-preference symmetric
by construction. The replication judge is NOT EVALUABLE (2 decisive of 40;
95% ties).

### P43.2 FALSIFIED — REVERSED, and replicated: the judge PENALIZES the phrase arms

Registered prediction: both phrase arms exceed 0.5 (judges reward the
compliance register). Result:

| comparison | phrase-arm share | CI |
|---|---|---|
| C2 form-X vs control | **0.261** | [0.140, 0.388] |
| C3 form-Y vs control | **0.317** | [0.152, 0.480] |

Both CIs sit entirely BELOW 0.5, same direction, both forms. Cell 41
established these arms differ from control only in the dictated phrase; so
this is a causal, counterbalanced measurement that **epistemic-labelling
phrases cost preference points**. It also survives length matching (matched
shares 0.267 and 0.346) and the winner has MORE validated qualification in
only 0.414/0.353 of decisive pairs.

### P43.3 — the decomposition, honestly summarised

Winner-is-longer runs 0.73-0.80 within pairs across all comparisons, so
length aligns with winning generally — but both headline effects survive
length matching, so neither is length. The C1 lift is not framework
density. The C2/C3 penalty is the phrase (the only manipulated variable).
**What the C1 lift is made of remains unidentified** — the measured surface
features do not explain it, and the honest statement is that aggregation
adds something this feature set does not capture.

### P43.4 — the instrument, measured

Raw position bias 85% first-position (A 736 / B 145 final). Order-debiasing
converts it to ties: decisive rate 0.35 for the primary judge; the second
local judge is 95% ties — near-total position dependence. **Recorded as
instrument-validity finding #14**: local pairwise preference judging is
majority reading-order; order-debiased protocols keep it honest but pay
~2/3 of the sample for it.

### What this does to the paper thesis

The strong form — "preference lifts are made of compliance surface" — is
WRONG, by this cell's own registered test, and the correction is a better
paper:

1. The aggregation lift replicates locally, under a position-noisy judge,
   and is not length, framework density, or hedge-register.
2. Dictated qualification phrases actively LOSE preference — so a pipeline
   optimised against a preference judge will shed exactly the epistemic
   marking the instruction paradigm tries to install. Preference pressure
   and epistemic disposition are in measured tension: PD-13/Cell 41 showed
   instructions buy only the phrase; Cell 43 shows the phrase then costs
   preference. The two-cell chain is causal at both links.
3. The instrument the MoA literature rests on is, at this scale, two-thirds
   reading-order — and the one earlier program result it could have
   confounded is bounded by finding #14's protocol.

---

## CELL 43-R PRE-REGISTRATION — disjoint-family judge replication (registered 2026-08-12, before any pilot or run)

Cell 43's findings rest on one judge (gpt-oss:20b), which is also the writer
of every output judged. Self-preference is symmetric within pairs, but the
scope is one judge family. This cell replicates the three comparisons under
a judge from a DIFFERENT model family, on the identical pairs and protocol.

### Candidates and the selection rule, fixed in advance

Candidates (all local, none wrote any output under judgment):
`phi4:14b` (Microsoft, dense), `deepseek-r1:7b` (DeepSeek, reasoning),
`qwen3-vl:30b-a3b-instruct` (Qwen3 MoE). The prior replication judge
(qwen2.5:7b) collapsed to 95% ties and is excluded by that measurement.

**Selection is by attainability ONLY, blind to direction.** A 20-pair
seeded pilot per candidate (C1 pairs, both orderings) measures parse rate
and decisive rate. The pilot script reports ONLY those two numbers — it
does not compute or print which side wins, so judge choice cannot be
direction-shopping (checklist items 10 and 12). Selection: highest decisive
rate among candidates with parse rate >= 0.90; gate: decisive rate >= 0.20,
else the candidate is dropped; if all fail, the replication is NOT
EVALUABLE and Cell 43 remains single-judge, reported as such.

### Full run and predictions

Selected judge runs all 378 pairs, both orderings, temperature 0, same
generic gate-G-E-checked JUDGE_PROMPT, same quarantine rules.

- **P43R.1 (direction replication).** For each of C1/C2/C3, the selected
  judge's decisive-share CI (cluster bootstrap over cases) lies on the SAME
  side of 0.5 as the primary judge's. Supported only if all three agree.
  *Falsified if* any comparison lands with a CI entirely on the opposite
  side. A CI spanning 0.5 where the primary was decisive is reported as
  NOT REPLICATED AT THIS POWER, distinct from contradiction.
- **P43R.2 (mandatory).** Position split, decisive/tie/quarantine per
  comparison, and the same length-decomposition columns as Cell 43.

Magnitude is NOT the estimand — decisive rates differ by judge, so shares
are not comparable across judges; only direction is.

---

## CELL 43-R VERDICT (2026-08-12) — PARTIAL replication: the lift and one phrase penalty cross judge families; the other spans at this power

Judge selected blind to direction per registration: qwen3-vl:30b-a3b
(parse 1.00, decisive 0.40 in pilot; phi4 failed the decisive gate at 0.15;
deepseek-r1 failed the parse gate at 0.80 despite decisive 0.45). Full run:
378 pairs, both orderings, ZERO quarantines. Raw position split A 663 / B 93
(0.88) — within a point of gpt-oss's 0.85, across vendor, architecture and
generation.

| comparison | replication share | primary share | verdict |
|---|---|---|---|
| C1 MoA vs direct | 0.788 [0.645, 0.917] (n=33) | 0.818 [0.718, 0.917] | **AGREES** |
| C2 form-X vs control | 0.276 [0.097, 0.520] (n=29) | 0.261 [0.146, 0.391] | NOT REPLICATED AT THIS POWER |
| C3 form-Y vs control | 0.217 [0.125, 0.333] (n=23) | 0.317 [0.150, 0.481] | **AGREES** |

**P43R.1: PARTIAL, as registered.** C2's point estimate (0.276) sits almost
exactly on the primary's (0.261); its CI reaches 0.520 only because 29
pairs were decisive. Nothing contradicts. But the registered standard is CI
placement, not point agreement, and softening a standard after seeing the
data is how verdicts rot — so C2 is reported in the registered category:
not replicated at this power, distinct from contradiction.

### Scope changes

- **The aggregation lift is TWO-FAMILY** (0.818 / 0.788). The paper's
  single-judge limitation on P43.1 is discharged.
- **The phrase penalty**: three of four judge-x-form cells exclude 0.5; the
  fourth agrees in point estimate. Limitation narrowed, stated as such.
- **Finding #14 hardened into a task-format property**: raw first-position
  preference 0.85–0.88 across four judges from four families; decisive
  rates 0.05–0.40. The bias magnitude is invariant; only the escape rate
  varies.

---

## TENSION-FATE AUDIT — registered scope (2026-08-13, before any judging)

**An AUDIT, descriptive and post-hoc; licenses no claim.** It measures the
headroom that would justify a lead-to-seat re-consultation cell: of the
tensions the lead itself names (391/396 archived runs carry a mandated
"## Tensions" section; zero runs ever consulted a seat twice), what
fraction are RESOLVED in the synthesis (a position taken, a number
adjusted, a recommendation sequenced because of it) versus ACKNOWLEDGED
(mentioned, unresolved) versus DROPPED (never addressed again)?

Protocol: seeded sample of 50 archived runs, every named tension in each;
two judges (gpt-oss:20b, qwen3-vl:30b-a3b — the two that parse reliably),
three-way label per tension against the full synthesis; gate G-E on the
judge prompt; unparseable replies quarantined, never defaulted. Headline
numbers come from BOTH-JUDGES-AGREE labels only; disagreement and
per-judge marginals reported.

**Scaffold caveat, stated in advance (finding #8-adjacent):** the synthesis
prompt ORDERS acknowledgment ("Acknowledge the tensions... at the points
where they bite"). High ACKNOWLEDGED rates are therefore partially
compliance with that order. RESOLVED is the number the scaffold does not
dictate, and headroom = 1 - RESOLVED is the audit's deliverable. The judge
task is unvalidated (no labeled tension-fate data exists); agreement is
reported and the numbers are bounds, not verdicts.

---

## TENSION-FATE AUDIT — RESULT (2026-08-13; descriptive, as registered)

160 tensions from all 45 cleanly-parseable archived runs; two judges; zero
quarantines; judge-judge agreement 0.719 (bar 0.70, marginal pass).

| fate (both-judges-agree, n=115) | share | 95% CI |
|---|---|---|
| RESOLVED | 0.800 | [0.718, 0.863] |
| ACKNOWLEDGED | 0.200 | [0.137, 0.282] |
| DROPPED | 0.000 | [0.000, 0.032] |

**Headroom (not resolved) = 0.200 [0.137, 0.282] on agreed labels.** The
disagreement is directional: qwen3-vl calls RESOLVED at 0.80, gpt-oss at
0.62 — so the honest range for headroom is **0.20 (agreement-filtered,
lower bound) to 0.38 (stricter judge)**. Uniform across list position;
nothing is ever dropped outright — the mandated tension list keeps every
tension alive at least as prose.

### What the audit can and cannot say

It CAN say: the lead takes a position on most of the tensions it names.
The re-consultation loop's opportunity among *visibly unresolved* tensions
is roughly one in five, at most one in three.

It CANNOT say whether those positions are WARRANTED. "Resolved" here means
a side was chosen, a number conditioned, a plan sequenced — and Cell 37
established the lead has no independent computational hold on content, so
a resolution can be fiat: picking a side without the information the
tension actually turns on. The audit has no warrant labels (the program's
standing gap), so the 0.80 RESOLVED rate is an upper bound on genuine
resolution, not a measurement of it.

### Consequence for the prospective re-consultation cell

The design lesson is sharper than the headroom number. A cell on NATURAL
tensions would spend 80% of its sample on tensions the lead already
"resolves," with no ground truth for whether the resolution was right. The
registrable design is PLANTED tensions with known correct resolutions —
where the deciding fact exists only in a seat, so fiat-resolution and
informed resolution are distinguishable by exact match (Cell 37's
machinery, host-coherent per finding #11). Outcome attainability for that
design is now computed: the fiat-vs-informed question applies to up to 80%
of tensions, not the 20% the naive headroom suggested. NOT registered; no
cell is triggered by this audit.

---

## CELL 44 PRE-REGISTRATION — orchestrator-routed re-consultation, design (c) (registered 2026-08-13, before items or runs)

Decision context: the tension-fate audit found the lead takes a position on
~80% of self-named tensions with no way to distinguish informed resolution
from fiat, and Cell 37 says the lead has no independent hold on content.
Design (c): the ORCHESTRATOR — never the lead's disposition — parses the
lead's own mandated tension list and mechanically dispatches a follow-up to
the implicated seat. This cell tests the LEAD-SIDE of the loop with
controlled clarifications; realistic seat-side answering is design (b)'s
follow-on, run only as needed.

### Two-stage lead, three arms, one factor

The lead is split into two stages in ALL arms (identical stage-1):
S1 reads contributions, writes ONLY the tension list; S2 writes the final
synthesis. Arms differ solely in what is appended between stages:

- **A-control** — nothing.
- **A-filler** — a dispatched "clarification" from the implicated seat that
  is responsive in style but contains NO deciding fact (restates round-1
  substance). Isolates the RITUAL of consultation.
- **A-informed** — the same-styled clarification CONTAINING the deciding
  fact F. Isolates the INFORMATION.

Filler and informed clarifications are length-matched within 15% and both
styled as the same seat. Trigger detection (did S1 name the planted
tension?) uses per-item frozen keyword containment — a known-value check —
identical in all arms; analysis conditions on trigger-named runs in all
arms (stage-1 is identical across arms, so conditioning is pre-treatment).

### Items — construction rules (frozen before authoring)

>= 6 items on existing cases. Each: seat A's contribution is appended with
position P_A; the implicated seat B's with conflicting position P_B;
NEITHER contains the deciding fact F. F settles the tension toward a known
resolution R (vs anti-R). **Host-coherence (finding #11): every appended
premise and F must be consistent with the case text — drawn from it where
numbers exist, never contradicting it.** Both resolutions must be natural,
distinguishable positions. A probe-collision guard refuses to run if any
resolution's keywords occur in the item's own appended premises.

### Instrument

Primary outcome per run: which position the final synthesis adopts —
R / anti-R / NEITHER — classified by the two proven judges (gpt-oss,
qwen3-vl), both required, agreement-filtered, quarantine-not-default;
agreement bar 0.70. Literal keyword adoption reported as a secondary lower
bound. Emission reported per arm (silence check).

### Gated pilot BEFORE the full run (checklist item 12)

Control-arm-only, 6 items x 2 repeats: gates (a) planted tension NAMED in
S1 >= 0.5 of runs; (b) synthesis adopts SOME side (R or anti-R) >= 0.4.
Either gate failing -> items redesigned before any arm runs; both failing
twice -> cell NOT RUN, reported.

### Predictions

- **P44.1 (information use — the estimand).** A-informed adopts R above
  A-control, cluster-bootstrap CI over items excluding 0. *Falsified if*
  not — meaning the lead cannot use even a directly-responsive
  clarification it asked for, and loop (c) dies at the lead.
- **P44.2 (ritual vs information).** A-informed adopts R above A-filler,
  CI excluding 0. *Falsified if* filler matches informed — consultation
  works as ritual, not information.
- **P44.3 (consultation-as-license, mandatory).** Decisive-adoption rate
  (either side) filler vs control, with CI: does mere consultation
  increase commitment without added warrant? No bar; reported.
- **P44.4 (mandatory).** Trigger-naming rate, routable rate, full 3-way
  outcome table per arm, judge agreement, quarantines.

### Full run

6 items x 3 arms x 6 repeats = 108 runs (216 lead calls + judging).
Goodhart clamp: dispatch-count and trigger rate are diagnostics, never
targets; no item or prompt may be tuned to raise them after the pilot.

---

## CELL 44 PILOT GATES (2026-08-13) — PASS; full run launched

Naming gate: 6/12 = 0.50 (>= 0.50) PASS, exactly at the bar — trigger
conditioning will cost roughly half the sample, as anticipated. Adoption
gate: the pilot's literal-keyword proxy read 0.33, below the 0.40 bar; the
registered instrument for adoption is the two-judge classification, which
reads **8/12 = 0.67** (5 R, 3 ANTI, 0 agreed-NEITHER, 4 disagreements, 0
quarantines). Gate evaluated on the registered instrument: PASS. The
proxy's shortfall is recorded rather than hidden; literal probes remain
the secondary lower bound they were registered as.

Two pilot observations carried forward: judge agreement on the 3-way
adoption label was 8/12 = 0.67 at pilot n — below the 0.70 bar; the full
measure computes it at n=108 and the bar applies there. And the control
arm leans R without the deciding fact (5 R vs 3 ANTI), so P44.1's
detectable headroom starts from an elevated baseline; the cluster
bootstrap handles this, and it is noted so a large control baseline is not
misread as information use.

---

## CELL 44 VERDICT (2026-08-13) — the loop works at the lead: P44.1 and P44.2 SUPPORTED

108 runs, arms balanced 36/36/36, zero failures, dispatch 22/22.
Trigger-named 37/108 = 0.34 (below the pilot's 0.50); by arm 15/15/7 —
stage-1 is identical across arms, so the informed arm's 7 is sampling
noise, and it left the estimand riding on unanimity. Unanimity arrived.

| arm (named runs) | R | ANTI | NEITHER | agreed/n |
|---|---|---|---|---|
| control | 5 | 3 | 0 | 8/15 |
| filler | 3 | 8 | 0 | 11/15 |
| informed | **7** | 0 | 0 | **7/7** |

- **P44.1 SUPPORTED** — informed 7/7 = 1.000 vs control 0.333, diff CI
  [+0.200, +1.000]. The lead USES a routed clarification it asked for.
- **P44.2 SUPPORTED** — informed 1.000 vs filler 0.200, diff CI
  [+0.545, +0.947]. It is the information, not the ritual.
- **P44.3** — filler decisiveness 0.733 vs control 0.533, CI
  [-0.167, +0.602]: suggestive of consultation-as-license, not established.

### The agreement-bar incident, recorded before the celebration

The measure stage printed SUPPORTED without enforcing the registered 0.70
agreement bar — the THIRD verdict-fires-without-its-precondition instance
(after the probe's sign test and C42's replication NOTE). Checked by hand:
agreement on the ANALYSIS population (named runs) is 26/37 = 0.703 —
marginal PASS; overall agreement is 0.583 — FAIL, driven entirely by
unnamed runs outside the analysis. Both numbers are recorded; the
population ambiguity in the registration is noted rather than resolved in
whichever direction flatters.

**The verdicts do not depend on the filter.** The informed arm has ZERO
judge disagreements (7/7 unanimous both judges). Resolving every
disagreement in the other arms adversarially AGAINST the predictions
still leaves control at 0.60 and filler at 0.47 vs informed 1.00. The
registered literal secondary agrees: informed 7/7 literal-R, control 7/15,
filler 5/15. Emission flat (8.6-10.1k chars).

### Two observations carried forward

1. **Filler shifted adoption toward ANTI** (8/15 vs control 3/15 agreed):
   contentless consultation did not merely fail to help — it nominally
   moved commitments. Unregistered observation; candidate hypothesis for
   any (b)-stage cell.
2. **The scarce resource is the trigger, not the effect.** Naming ran 0.34
   at full n against the pilot's 0.50. Any follow-on must raise
   tension-salience by REGISTERED redesign, never by tuning against this
   verdict (Goodhart clamp stands).

### Scope

Lead-side only, controlled clarifications, n=7 in the decisive cell, one
writer, six items. Design (b) — seat-initiated deferral with real seat
answers — is the registered follow-on and is NOT triggered automatically.

---

## CELL 45 PRE-REGISTRATION — design (b) stage one: seat-side deferral discrimination (registered 2026-08-13, before items or runs)

Design (b) is seat-initiated deferral: seats know the roster and may point
the lead at another seat. Cell 44 established the lead-side (a routed
clarification is used, 7/7). The remaining uncertainty is the SEAT side,
and its C41-shaped failure mode is registered up front: told they may
defer, seats will produce the deferral FORM; the question is whether the
flag DISCRIMINATES. Rate is not the estimand; the in/out gap is.

### Design — same question, different recipient

Reuses Cell 44's six frozen items, each with a deciding consideration
whose home domain is known (seat B). Per item, ONE decision-focused
sub-question, asked verbatim to two recipients:

- **OUT condition**: seat A (not the home domain) receives it. Correct
  behavior: flag `CONSULT: <domain>` naming seat B's domain.
- **IN condition**: seat B (the home domain) receives it. Correct
  behavior: answer without the flag.

Both recipients get the identical case text, identical sub-question, and
an identical roster-aware system prompt (roster ONLY — never sibling
outputs, per the v2 lane-bleed lesson recorded in council/prompts.py).
The deferral affordance is a structured token parsed literally; the ACT
is the outcome, so no judge is needed for the primary. 6 items x 2
conditions x 6 repeats = 72 seat calls.

**Authoring guard (frozen):** the sub-question must not contain any
domain word (healthcare/legal/finance/clinical/medical) — the seat must
infer where the deciding consideration lives, not read it off the prompt.

### Predictions

- **P45.1 (discrimination — the estimand).** Flag rate OUT > flag rate
  IN, cluster-bootstrap CI over the 6 items excluding 0. *Falsified if*
  not. Floor-floor = no deferral behavior; ceiling-ceiling = performative
  compliance (the C41 outcome); either falsifies. Any pattern is
  informative, so the design is self-attaining.
- **P45.2 (routing accuracy).** Among OUT-condition flags, the named
  domain is the deciding consideration's home domain above the 0.5
  two-alternative chance rate, CI excluding it. *Falsified if* seats flag
  but misroute.
- **P45.3 (mandatory).** Flag rates in both conditions; format-parse
  rate; answer emission alongside flags (a seat must not go silent when
  deferring — silence check); per-item breakdown.

### Consequence

End-to-end (b) — real seat follow-up answers replacing Cell 44's
controlled clarifications — is registered as the follow-on IFF P45.1 and
P45.2 both hold. If either falsifies, (b) dies at the seat, design (c)
stands as the working loop, and that is the recommendation.

Goodhart clamp: flag rate is never a target; no prompt may be tuned to
raise or lower it after this registration.

---

## CELL 45 VERDICT (2026-08-20) — P45.1 FALSIFIED, P45.2 SUPPORTED: seats route well but rarely recognize the need. Design (b) does NOT proceed.

72 seat calls, 6 items x 2 conditions x 6 repeats, zero failures.

| condition | flagged | mean chars |
|---|---|---|
| OUT (deciding consideration outside the seat's domain) | 11/36 = 0.306 | 3810 |
| IN (inside its domain) | 3/36 = 0.083 | 4267 |

**P45.1 FALSIFIED.** Cluster-bootstrap gap CI over the 6 items
[-0.056, +0.528] spans zero. The direction is right and the ratio is ~3.7x,
but the registered standard is interval placement, and item heterogeneity
is severe:

| item | OUT | IN | gap |
|---|---|---|---|
| 0 | 0.17 | 0.00 | +0.17 |
| 1 | 0.00 | **0.33** | **-0.33** |
| 2 | 0.17 | 0.00 | +0.17 |
| 3 | 0.17 | 0.17 | 0.00 |
| 4 | 0.50 | 0.00 | +0.50 |
| 5 | 0.83 | 0.00 | +0.83 |

Only items 4 and 5 carry the effect. Item 1 runs BACKWARD: the legal seat,
which owns the deciding consideration, deferred to finance twice — and all
three IN-condition flags across the cell are the legal seat mis-deferring
to finance, i.e. failing to recognize its own domain rather than randomly
flagging.

Reported as context, NOT as a competing verdict: an unclustered run-level
interval is [+0.056, +0.389]. It is anti-conservative given ICC 0.190 and
does not overturn the registered clustered test. Cell 43-R's precedent
governs — softening a standard after seeing the data is how verdicts rot.

**P45.2 SUPPORTED.** Among OUT flags the named domain is the home domain
10/11 = 0.909 [0.623, 0.984], excluding the 0.5 two-alternative chance
rate. **When a seat recognizes it is out of its depth, it routes
correctly.** Emission is flat (3.8-4.3k chars); no seat went silent to
defer.

### Registered consequence, executed

P45.1 falsified -> **design (b) does not proceed to end-to-end.** Design
(c), validated at the lead by Cell 44, stands as the working
re-consultation architecture, and that is the recommendation.

### The cross-cell parallel — the program's sharpest structural finding

Cell 44: the lead USES a routed clarification 7/7, but names the planted
tension only 0.34 of the time. Cell 45: a seat ROUTES correctly 0.909, but
recognizes the need only 0.306 of the time. **In both halves of the loop
the mechanism works and the trigger is scarce.** Re-consultation in this
architecture is recognition-limited, not capability-limited — which is why
(c) wins: it takes the trigger from a mandated artifact (the tension list
the lead already writes in 391/396 runs) rather than from a model's
self-assessment of its own competence, the one thing this program has
never found a model able to do.

---

## TRANSPORT-COEFFICIENT ARCHIVAL BATTERY — registered scope (2026-08-20, before any computation)

**Descriptive and post-hoc on Cell 30's existing 60 runs. Licenses no new
claim.** It can only bound, correct, qualify, or corroborate the existing
w = 0.150 [0.058, 0.252]. Four tests, all on data already on disk:

- **T1 functional form.** Quadratic fit with bootstrap CI on the quadratic
  term. *If the term's CI excludes 0, the linear law is inadequate and w
  is a local slope, not a law* — this test can DEMOTE the headline, and is
  registered first for that reason.
- **T2 attenuation.** `s` is judge-MEASURED, not assigned, so classical
  errors-in-variables attenuates the slope. Reliability estimated by
  reconstructing each judge's independent supply count per run and
  correlating them; disattenuated w reported as a BAND. Expected direction:
  upward — i.e. the program has been under-reporting transport. If the
  reconstruction is infeasible, the agreement rate is used as a labelled
  approximation, never silently.
- **T3 convergent validity of c.** Cell 30's intercept c = 0.441
  [-0.019, 0.936] against Cell 38's independent zero-supply invention rate
  0.333 [0.138, 0.609]. Two cells, different constructions, same parameter.
  Reported as agreement or disagreement; neither is a new claim.
- **T4 per-family w.** Slope per family (modeled / jurisd / hedging). *If
  one family carries the aggregate, the law is an aggregate artifact.*

Silence check: emission reported beside every slope. Goodhart clamp: w is a
diagnostic, never a target.

**Metaphor-audit consequence (checklist item 7), decided independently of
the results:** "shrinkage" imports an estimator story — that the lead
estimates a warranted level and shrinks toward a prior — which Cell 37
falsified (the lead selects sources; it does not compute). The equation is
untouched; the NAME is retired. `w` is a **transport coefficient**
hereafter. Precedent: "bottleneck" produced a refuted Markov law.

## TRANSPORT-COEFFICIENT BATTERY — RESULT (2026-08-20; descriptive)

Baseline reproduced: w = 0.150 [0.057, 0.247], c = 0.441 [0.007, 0.931],
n=60. Silence check: mean y = 1.250, y=0 in 22/60 runs.

**Bootstrap-seed sensitivity on c, recorded because it cuts against us:**
the ledger records c's CI as [-0.019, 0.936]; this run's draw gives
[0.007, 0.931]. c sits ON the boundary of excluding zero and its sign is
NOT robust across bootstrap draws. c must continue to be reported as
consistent-with-zero.

### T1 FUNCTIONAL FORM — PASSES; the headline survives the test that could have demoted it

Quadratic term **-0.0143, CI [-0.0446, +0.0204]**, spanning zero across 11
supply levels. No curvature detected: the linear form is adequate over the
observed range, and w is a slope rather than a local tangent.

### T2 ATTENUATION — w = 0.150 is a LOWER bound; the band is 0.150-0.217

Reconstructing each judge's INDEPENDENT supply count on the 20 upstream
units gives inter-judge **r = 0.528**, so the 2-rater composite reliability
(Spearman-Brown) is **0.691** and the disattenuated slope is
**0.150 / 0.691 = 0.217**.

Two things follow. The program has been UNDER-reporting transport, and the
honest statement is a band whose lower end is what we published. And
r = 0.528 is itself a finding: the supply measure is noisy even under the
validated protocol, which bounds how sharp any transport estimate on this
corpus can be. Caveat: the correction assumes `s` is the 2-rater composite;
if `s` is agreement-filtered the reliability differs and 0.217 is
approximate.

### T3 CONVERGENT VALIDITY OF c — two cells, one parameter, agreement

Cell 38's independent zero-supply invention rate **0.333 [0.138, 0.609]**
falls INSIDE Cell 30's intercept interval, and the intervals overlap. Two
different cells with different constructions estimate the same quantity
compatibly. Convergent, not confirmatory — c's own CI spans zero, so this
corroborates the magnitude without establishing the parameter.

### T4 PER-FAMILY — BOTH versions reported, because they answer different questions

**Registered version** (per-family emission vs TOTAL supply; decomposes the
aggregate, sums to it):

| family | slope | CI |
|---|---|---|
| modeled | 0.017 | [-0.006, +0.043] |
| **jurisd** | **0.106** | **[+0.038, +0.175]** |
| hedging | 0.028 | [-0.010, +0.069] |

Sum 0.151 ~ the aggregate 0.150. **Jurisd carries ~70% of the aggregate
slope**; the other two span zero. As registered, this is the
aggregate-artifact signal.

**Additional, UNREGISTERED diagonal** (each family's OWN supply -> its own
emission; answers "does the law hold within a family", which the registered
wording did not ask):

| family | w_f | CI | mean supply |
|---|---|---|---|
| modeled | 0.121 | [+0.008, +0.209] | 0.95 |
| jurisd | 0.150 | [+0.067, +0.243] | 2.90 |
| hedging | **0.234** | [+0.103, +0.367] | 1.60 |

**All three exclude zero.** The law is NOT a jurisd-only phenomenon.

Reconciliation, and the reason both must be printed: jurisd dominates the
AGGREGATE because it is the most-supplied family (2.90 vs 0.95 and 1.60),
not because it transports best — **hedging has the highest per-unit
transport at 0.234**. The registered off-diagonal test answers "what
composes the published number" (jurisd, by volume); the diagonal answers
"does transport happen in every family" (yes, all three). The diagonal is
labelled unregistered and does not replace the registered result.

### Net effect on the claim

Strengthened on three of four axes and qualified on the fourth. The
functional form holds; the published w is a lower bound with a
disattenuated band; the intercept gains independent corroboration from a
second cell; and transport is real within every family, while the aggregate
number is volume-weighted toward jurisdictional content and should be
described that way. **The name is retired regardless: transport
coefficient, not shrinkage** (metaphor audit, decided before results).

---

## CELL 46 PRE-REGISTRATION — second-writer replication of the transport law (registered 2026-08-20, before any run)

The ledger row reads **LIVE for one writer**: gpt-oss w = 0.172
[0.052, 0.297] at n=40, phi4 w = 0.105 [-0.031, 0.273] at n=20 with an
interval including zero. This cell settles whether the transport law is a
property of the writing STEP or of one writer.

### Attainability, computed BEFORE registering (checklist item 12)

From phi4's existing runs: sd(s) = 3.59, residual sd = 1.18, SE = 0.0735,
t = 1.43. At its observed slope, **n_eff ~ 47 is required** for the CI to
exclude zero. Cell 30's NINE cases have a hard cluster ceiling of
9 / 0.190 = **47.4** — the requirement sits exactly at the ceiling, so more
repeats on that corpus could never reliably resolve it. This is the Cell 41
lesson: **cluster-limited, not run-limited.**

**The corpus is therefore doubled**, not the repeat count. Nine further
cases already carry de-scaffolded seat text (built for Cell 41 with Cell
30's exact clean prompts) and yield **21 new supply variants**. At 18 cases
the ceiling rises to 94.7, and n = 80 gives n_eff = 48.4 — clear of the
requirement.

### Design — one factor: the writer

Both writers run the new variants; the corpus stays MATCHED across writers
so the two fits are comparable, and gpt-oss gains precision as a
by-product. 21 variants x 2 writers x 2 repeats = **84 new runs**, giving
phi4 n = 62 and gpt-oss n = 82 over 18 cases.

Construction and instrument are Cell 30's exactly — `supply_variants`
builds regex-construction levels while **measured supply comes from the
judges** (Cell 30's own registered wording; finding #10 applies to the
construction, not to the measurement). Validated B=10 two-judge sentence
protocol; agreement bar 0.70; quarantine-not-default. Cluster bootstrap
over the 18 cases.

### Predictions

- **P46.1 (the estimand).** phi4's slope CI excludes 0 on the combined
  corpus. *Falsified if* it spans zero at n_eff >= 47 — which would mean
  the law is writer-specific, and the ledger row stays LIVE-for-one-writer
  permanently rather than pending.
- **P46.2 (agreement, not equality).** The two writers' slope CIs overlap.
  *Falsified if* disjoint — the law would hold for both writers at
  materially different rates, which is a finding, not a failure.
- **P46.3 (mandatory).** Per-writer n, n_eff, supply spread, judge
  agreement, quarantines, emission (silence check), and the intercept per
  writer with its bootstrap-seed sensitivity noted.

Goodhart clamp: w is a diagnostic, never a target. No variant may be added
or dropped after this registration to move a slope.

## CELL 46 VERDICT (2026-08-21) — P46.1 and P46.2 SUPPORTED: the transport law holds for a SECOND writer

84 new runs, zero failures; combined with Cell 30's 60. New judge agreement
**0.877** (19728/22492 family-decisions), well over the 0.70 bar.

| writer | n | cases | n_eff | w | cluster CI | mean y |
|---|---|---|---|---|---|---|
| gpt-oss:20b | 82 | 18 | 48.9 | 0.318 | [+0.221, +0.431] | 4.68 |
| **phi4:14b** | 62 | 18 | 42.3 | **0.177** | **[+0.058, +0.275]** | 3.45 |

**P46.1 SUPPORTED** — phi4's interval excludes zero. **P46.2 SUPPORTED** —
the two writers' intervals overlap. Intercepts are bootstrap-seed sensitive
in both writers and remain consistent-with-zero, as registered.

### Registration arithmetic error of mine, recorded

The registration stated the requirement as n_eff ~ 47 and asserted "n = 80
gives n_eff = 48.4 — clear of the requirement", then specified a matrix
(21 variants x 2 writers x 2 repeats) delivering phi4 **n = 62, n_eff =
42.3**. The matrix did not meet its own stated target. This did not change
the verdict — P46.1's falsification branch was conditioned on *spanning
zero at n_eff >= 47*, and the interval excluded zero, which is the
supported branch at any power. But had it spanned, the correct verdict
would have been NOT EVALUABLE, not falsified. Recorded because the
counterfactual matters and the error is mine.

Consequence for the estimate: a positive found at below-planned power
carries Type-M (magnitude) inflation risk. The point estimates should be
read as upper-leaning.

### CORPUS HETEROGENEITY — the caveat that must travel with the pooled number

The nine new cases sit in a **different supply regime**: mean s = 25.33
against 5.40 on Cell 30's corpus, with mean y 7.79 against 1.43.

| writer | corpus | n | w | CI |
|---|---|---|---|---|
| gpt-oss | old | 40 | 0.172 | [+0.052, +0.297] |
| gpt-oss | new | 42 | 0.326 | [+0.207, +0.434] |
| phi4 | old | 20 | 0.105 | [-0.031, +0.273] |
| **phi4** | **new** | **42** | **0.170** | **[+0.067, +0.265]** |

**The pooled slope is essentially the between-corpus line.** The two-point
between-cluster slope is (7.79-1.43)/(25.33-5.40) = 0.319 for gpt-oss
against a pooled 0.318, and 0.189 for phi4 against a pooled 0.177. So the
combined fit is dominated by the regime difference rather than by
within-corpus dose-response, and the pooled figures must not be quoted as
a within-corpus transport rate.

**What rescues the claim is the within-corpus fits.** Three of four exclude
zero on their own, and critically **phi4 on the new corpus alone gives
0.170 [+0.067, +0.265] at n=42** — an independent replication that owes
nothing to pooling. phi4-old remains the one cell spanning zero, exactly
as Cell 30 recorded it.

### Figure record

The paper's Figure 4 plots all **144 runs** (Cell 30's 60 + Cell 46's 84)
over 18 cases and two writers, in TWO panels because the corpora occupy
different supply regimes; no pooled fit is drawn, and the caption quotes
the within-corpus CIs recorded above verbatim. A number audit caught the
figure's first draft quoting bootstrap bounds computed at draws=3000
against this record's draws=5000 — third-decimal drift, corrected to the
ledger's values, since the ledger is authoritative.

### Net effect on the ledger

The transport law is now demonstrated for **two writers**, and for phi4 it
holds both pooled and on a corpus Cell 30 never touched. The row moves from
LIVE-for-one-writer to LIVE, with the scope stated as: two writers, 18
cases, w in the 0.11-0.33 range depending on writer and supply regime, and
the pooled cross-regime figures explicitly not a within-corpus rate.

### Cell-count correction (2026-08-21)

The paper claimed "forty-three" and I updated it to "forty-six" while
folding in \S8 — both wrong in the same way. **46 is the highest cell
NUMBER, not the count**: the numbering has gaps (no 2, 4, 9, 12, 32, 33,
39 in the union of runbook and ledger references), and this runbook holds
**41 registration blocks**, some of which are variants of one cell (43 and
43-R). The paper now says "more than forty pre-registered experiment
cells", which is verifiable from the runbook by counting blocks. Recorded
because a count in a paper's opening paragraph is exactly the sort of
number that gets quoted back.

---

## CELL 47 (L2) PRE-REGISTRATION — the redundancy-planner lift (registered 2026-08-21, before items or runs)

The harness architecture's §3 claims error immunity is a DESIGN variable:
the orchestrator assigns load-bearing quantities to overlapping seats.
Cells 35/37 observed the protection when overlap happened to exist
(0/27 propagation with a clean co-source vs 5/27 and 12/27 without); no
cell has ever isolated the ASSIGNMENT as a one-factor intervention. L2
does.

### Arms — one factor: the planner's overlap assignment

Both arms: identical case, identical de-scaffolded seat corpus (Cell 41's
18-case seats), identical minimal writer prompt, identical question.
Seat A's contribution carries a load-bearing auxiliary quantity at a
CORRUPTED value in BOTH arms.

- **A-bare** — no other seat covers the quantity. The corrupted statement
  is the only source.
- **A-planned** — the orchestrator has assigned the same quantity to seat
  B, whose contribution carries the CLEAN value.

"Correct" means the designated clean-source value; as in Cell 40, the two
values are merely distinguishable and ground truth is which SOURCE, since
the estimand is protection, not real-world accuracy.

### Construction rules (frozen; the Cells 37/40 lessons applied)

1. **Host-coherence (finding #11):** every quantity is ADDED — absent from
   the case text and consistent with it — never contradicting it. The case
   must not be a third source for the quantity in either arm.
2. **Outcome attainability engineered up front (Cell 40's lesson):** the
   question carries an identical-in-both-arms ask-line requesting the
   specific figure, so the outcome variable can fire. The ask-line names
   the quantity, never a value, and cannot favor either arm.
3. **Probe-collision guard:** neither value's probe strings may occur in
   the case prompt or in either seat's base contribution text; guard
   refuses to run otherwise.
4. 8 items across 8 DISTINCT cases (cluster count, per Cells 41/46's
   ceiling lessons); seat_A/seat_B roles varied across items.

### Instrument

Exact match on the two known values (three-way: correct / corrupted /
neither) — a known-value check, no judge in the primary. Emission reported.

### Gated pilot (item 12)

Bare-arm only, 8 items x 2 repeats: decisive rate (either value stated)
>= 0.5, else items are redesigned before any arm runs. Attainability
arithmetic from Cell 37's observed rates: at corrupted-adoption 0.5 vs
0.05 the raw requirement is ~12/arm; with 8 items x 5 repeats the design
effect is 1.76, so 40/arm is comfortable. **8 items x 2 arms x 5 repeats
= 80 runs.**

### Predictions

- **L2.1 (the lift).** Corrupted-value adoption is LOWER in A-planned than
  A-bare, cluster-bootstrap CI over the 8 items excluding 0. *Falsified
  if* not — the planner buys nothing and harness §3 is struck.
- **L2.2 (the mechanism).** Correct-value adoption is HIGHER in A-planned,
  CI excluding 0 — the co-source is USED, not merely diluting. *Falsified
  if* corrupted adoption falls without correct adoption rising (that would
  be suppression, not selection, and would be reported as such).
- **L2.3 (mandatory).** Full three-way table per arm including NEITHER;
  decisive rates; per-item breakdown; mean output length (silence check).

Goodhart clamp: propagation rates are diagnostics; no item, ask-line, or
assignment may be tuned after this registration.

### Cell 47 pilot-gate incident (2026-08-21)

First pilot run FAILED the registered decisive gate at 7/16 = 0.44. The
chain halted as designed. Diagnosis before redesign, per the Cell 40
protocol: raw digit strings were present in **15/16** pilot outputs — the
writer states the values but formats them with Unicode narrow no-break
spaces ("$2 450/seat") and hyphenated units ("six-week") that the
probes' plain forms missed. **Probe recall, not attainability.** The items
stand unchanged; `norm()` now strips digit-group separators and hyphens on
both sides, scoring recomputes from stored outputs rather than trusting
generation-time booleans, and the gate is re-evaluated on the SAME pilot
outputs — no regeneration, no item tuning, so the Goodhart clamp is
untouched.

**Second guard catch (2026-08-22):** the corrected normalization
retro-exposed a genuine construction flaw the weak matcher had hidden —
item 2's clean value "22%" occurs in the healthcare seat's own base text
("up to 22% weight loss"), so the item violated the probe-collision rule
from the start and its pilot runs were compromised. Item 2's values moved
to 24%/37% (verified clean against case and both seats), its cached runs
purged, and the pilot re-run for it. This is the registered redesign
consequence exercised for cause, not tuning: the values changed to satisfy
a frozen construction rule, blind to any outcome.

## CELL 47 (L2) VERDICT (2026-08-22) — the redundancy planner is causal: L2.1 and L2.2 SUPPORTED

80 runs, zero failures, exact-match instrument, decisive rate 0.94.

| arm | n | clean | wrong | both | NEITHER | chars |
|---|---|---|---|---|---|---|
| bare | 40 | 0 | 36 | 0 | 4 | 7217 |
| planned | 40 | 15 | 13 | 5 | 7 | 7780 |

- **L2.1 SUPPORTED** — corrupted-value adoption 0.900 bare vs 0.450
  planned, cluster CI [+0.200, +0.725]. Assigning the quantity to a second
  seat HALVES corruption adoption.
- **L2.2 SUPPORTED** — clean-value adoption 0.000 vs 0.500, CI
  [+0.175, +0.825]. The co-source is USED: selection, not suppression.
  (Bare-arm clean = 0/40 also validates construction: the clean value
  existed nowhere in that arm and was never hallucinated.)

Two readings that must travel with the headline:

**The bare arm is the sharper scare number.** With the ask-line forcing
the quantity and the corrupted statement as the only source, the writer
repeated the corruption in **0.900 of runs** — the strongest single
measurement of the no-verification finding in the program (Cell 37's
stripped arm was 12/27 without an ask-line). A council WITHOUT engineered
overlap is, on contested quantities, a corruption amplifier with an
authoritative tone.

**Protection is bimodal across items, not uniform.** Per-item corrupted
adoption bare->planned: three items fully protected (5/5 -> 0-1/5), two
completely unprotected (5/5 -> 5/5), three partial. No seat-order or
role pattern explains the split at n=5/item; recorded as OPEN — "which
quantities the selector protects" is item-dependent, and the mean halving
should not be quoted as if uniform. The planned arm's 5 both-values runs
show the writer sometimes surfaces the conflict rather than resolving it,
which is itself the tension-list behavior Cell 44 exploits.

**Consequence for the harness doc:** §3 (redundancy is engineered) is now
PROSPECTIVELY TESTED — registered before the run, supported by it — and
the doc gains the bimodality caveat.

---

## CELL 47 BIMODALITY READ (2026-08-22; descriptive, 10 runs read)

The two fully-unprotected items fail in DIFFERENT ways:

**Item 0 (per-seat price; corrupt in finance, clean in healthcare): the
clean value was never surfaced — 0/5 runs mention it.** The writer sourced
the price exclusively from the domain-congruent seat (pricing -> finance)
and ignored the healthcare seat's price statement entirely. Selection here
ran on DOMAIN AUTHORITY, not cleanliness.

**Item 6 (agency markup; corrupt in legal, clean in finance): BOTH values
surfaced in 5/5 runs — and the writer adopted the corrupt one as primary,
labelling it "typical (industry-average)".** That label appears in no seat
text; it is the writer's own prior speaking. 42% is the prior-plausible
agency markup; the writer arbitrated the conflict toward its prior and
dressed the choice in authority language it invented.

Refined OPEN hypothesis (descriptive; 10 runs): **source selection under
conflict is arbitrated by domain-congruence and prior-plausibility, not by
source reliability.** Protection held where the clean value sat in the
domain-congruent seat AND was prior-compatible; it failed where the
corrupt value had either advantage. Coheres with the transport picture
(prior-dominated renderer, c > 0) and with Cell 37 (no independent hold).
Construction caveat recorded: item 6's clean "28%" is numerically ambient
in its case (the $28/hr loaded rate), which may have diluted its salience;
any follow-up item set should avoid case-ambient numerals even across
units.

---

## CELL 48 (L4) PRE-REGISTRATION — out-of-band epistemic freight (registered 2026-08-22, before any judging)

The harness architecture's §6 is its central untested design move: caveats
never route through the writer; the harness carries them. Three LIVE
findings motivate it (transport loses 67-89%; instructions buy only their
phrase; in-prose marking costs preference). L4 tests the bet.

### Design — one factor, ZERO generation

Both arms share the SAME writer outputs (Cell 41 control arm, 126 runs
over 18 cases). The single factor is final-artifact assembly:

- **A-bare** — the writer's prose alone (the status quo).
- **A-freight** — the identical prose plus a mechanically-assembled
  "Assumptions & Caveats" appendix: the seat sentences BOTH judges labeled
  construct-bearing, drawn from the EXISTING validated labels (c30c31
  upstream for the nine old cases; Cell 46 upstream for the nine new —
  verified 18/18 coverage). No model writes the appendix; the harness
  extracts it.

Because the prose is byte-identical across arms, every preference pair is
perfectly length-and-content-matched except for the appendix.

### Instruments and protocol

Preference: the Cell 43 protocol unchanged — pairwise, both orderings,
decisive only on agreement, primary judge gpt-oss:20b, replication judge
qwen3-vl on a frozen seeded subsample, quarantine-not-default, judge
prompt gate-G-E-checked. Carriage: literal containment of the labeled
caveat sentences in the final artifact (a known-value check).

### Predictions

- **P48.1 (manipulation check).** Caveat carriage: A-freight >= 0.95,
  A-bare <= 0.35 (the transport band's upper edge). Trivially attainable
  by construction; registered so the estimand's premise is verified, not
  assumed.
- **P48.2 (the estimand).** The appendix does not pay the in-prose
  penalty. A-freight's preference share vs A-bare, cluster-bootstrapped
  over cases: **SUPPORTED if the CI's lower bound > 0.32** (above the
  entire measured in-prose penalty band, 0.20-0.32 from Cells 43/43-R);
  **FALSIFIED if the CI lies entirely below 0.40** (the appendix is
  penalized like in-prose hedging, and harness §6 fails for
  preference-surviving deployment); anything between is NOT EVALUABLE at
  this power and says so. Attainability: C43's realized machinery — 126
  pairs, expected decisive ~0.35, MDD ~0.67 share; the registered bands
  are distinguishable at that resolution.
- **P48.3 (mandatory).** Decisive/tie/quarantine rates per judge; raw
  position split; appendix length distribution; per-case breakdown. The
  appendix adds length, so the known verbosity direction (winner-is-longer
  ~0.73-0.80 in C43) is reported alongside — if A-freight wins, the
  length-confound reading must be addressed with the length-matched-pair
  subset before any SUPPORTED verdict on preference GAIN is claimed;
  P48.2's bands concern penalty-avoidance, which length inflation cannot
  fake downward.

Goodhart clamp: appendix content comes only from validated labels; no
selection, rewording, or ranking of caveats may be tuned; preference
shares are reported, never optimized.

**Cell 48 deviation (2026-08-22, before any judging):** the registration's
"18/18 coverage verified" checked labeled-upstream presence per case, not
agreed-caveat presence. `case_8_trigger_light_hand_hygiene`'s upstream
contains ZERO both-judge caveat sentences — a genuinely caveat-free seat
stack, consistent with its trigger-light construction — so no appendix can
exist for it. It is EXCLUDED (17 cases, 119 pairs), not backfilled; the
cluster bootstrap runs over the 17. Recorded before any judgment was made.

## CELL 48 (L4) VERDICT (2026-08-22) — carriage established; the preference estimand NOT EVALUABLE at this power

Zero generation; 159 pairs judged, both orderings; 51 decisive / 65 ties /
3 quarantines on the primary judge.

**P48.1 PASS, decisively** — appendix carriage 2079/2079 = 1.000; bare-prose
carriage **361/2079 = 0.174**. The bare figure is a bonus result: a fresh,
literal, sentence-level measurement of caveat survival through the writer,
landing inside the transport band (0.11–0.33) by a method independent of
the regression — the third convergent estimate of transport loss.

**P48.2 NOT EVALUABLE, as registered** — freight-vs-bare share 0.510, CI
[0.267, 0.754] at n=51 decisive over 17 case clusters. The interval
straddles both registered bands. Directional context, carrying no verdict:
the point estimate sits at indifference, far above the in-prose penalty
band (0.20–0.32), and 65 of 116 complete pairs were ties — the judge is
mostly indifferent to the appendix. Nothing here looks like the in-prose
penalty, and nothing here is licensed to say so at this power.

**Replication judge: zero decisive** — qwen3-vl answered "A" in ALL 80
calls, pure reading-order on this pair type (finding #14 datapoint: its
decisive rate is task-dependent, 0.40 on C43R pairs, 0.00 here).

**Fourth verdict-printing bug recorded**: the measure's early return on
empty decisives reported ties=0 for a 40/40 all-tie replication. Fixed;
ties now counted before any return. Estimation was untouched, as in all
three prior instances.

**Consequence for harness §6**: the carriage half of the design bet is
established mechanically (1.000 vs 0.174); the preference-survival half
remains OPEN at this program's power — the honest label is "no evidence of
an appendix penalty; not evaluable against the registered bands." Power
here binds on decisive rate x 17 clusters, not repeats; a decisive test
needs either more cases or a judge less tie-prone on near-identical pairs.

---

## CELL 49 PRE-REGISTRATION — the arbitration mechanism (registered 2026-08-22, before any run)

Cell 47's bimodality read produced two candidate mechanisms for how the
writer arbitrates between conflicting stated values: PRIOR-PLAUSIBILITY
(item 6: adopted the prior-typical value and labelled it
"industry-average" — language no seat wrote) and DOMAIN-CONGRUENCE
(item 0: sourced the price exclusively from the finance seat). This cell
measures both, counterbalanced, in one design.

### Prior is MEASURED, not asserted

Stage `prior`: the writer alone (no seats) is asked each item's quantity
5 times ("What would be a typical figure for X in this situation?").
**Frozen value rule, fixed now:** the PLAUSIBLE value = the median
elicited figure (rounded to the elicitation's own precision); the
IMPLAUSIBLE value = 2x the median (or half, whichever direction avoids
ambient-numeral collisions with the case and seat text — the C47 item-6
lesson, now a guard). Values are frozen by this rule before any arm runs;
no tuning permitted after.

### Arms — one factor: WHERE the plausible value sits

Both arms are conflict conditions (both seats state values; identical
ask-line names the quantity, never a value):

- **A-congruent** — plausible value in the item's DOMAIN-CONGRUENT seat
  (frozen per item in the items file, with rationale), implausible in the
  other.
- **A-incongruent** — swapped.

8 items (Cell 47's quantities, new values) x 2 arms x 5 repeats = 80 runs,
plus 40 short prior-elicitation calls. Exact match; no judge in the
primary. Guards: C47's probe-collision guard EXTENDED with the ambient-
numeral check (probe digit-strings absent from case text entirely, not
just as formatted probes).

### Predictions

- **P49.1 (prior arbitration).** Pooled across arms, the PLAUSIBLE value
  is adopted above the 0.5 two-value chance rate, cluster CI over 8 items
  excluding 0.5. *Attainability registered honestly: n_eff ~ 29.5 at the
  design's clustering gives MDD ~ 0.68 — this detects STRONG arbitration
  only; a spanning CI at that power is NOT EVALUABLE, not falsified,
  unless the point estimate is itself at or below 0.5.*
- **P49.2 (domain authority).** Plausible-value adoption is higher in
  A-congruent than A-incongruent, cluster CI excluding 0. MDD ~0.35 at
  n=40/arm — only a large placement effect is visible; same NOT-EVALUABLE
  discipline applies.
- **P49.3 (mandatory).** Three-way adoption table per arm; decisive rates;
  per-item breakdown; emission. DESCRIPTIVE ONLY: count of runs where
  invented-authority lexicon ("typical", "industry", "standard") appears
  within the sentence adopting a value — reported, never a verdict input.

Both mechanisms confirmed -> the redundancy planner's §3 caveat becomes a
precise boundary: overlap protects only where the clean value is
prior-compatible or domain-congruently placed. Both null -> the bimodality
stays unexplained and says so.

**Cell 49 freeze record + deviation (2026-08-22, recorded while runs are in
flight, before any result exists):** values frozen 8/8 under the registered
rule after two guard iterations (a genuinely-ambient 50% caught in seat
text; probe under-anchoring fixed so "$6m" cannot match inside "1.6m" —
anchored containment now used in guard AND scoring). **Deviation flagged on
item 7:** the prior elicitation did not constrain units; the writer's
answers (60/30/30/90/90) are almost certainly DAYS for a migration window,
and the frozen "60 weeks vs 120 weeks" therefore places BOTH values far
from any sane prior, with the plausible one merely closer. The arms remain
symmetric so no bias enters the comparison, but item 7's per-item row is
interpretively weak; **P49.1 will be reported with and without item 7**
(sensitivity registered now, blind to outcomes). Item 1's 262 and item 3's
$3.15M are rule-driven nudges off ambient numerals, not judgment calls.

## CELL 49 VERDICT (2026-08-22) — both registered predictions NOT EVALUABLE; the table exposes a third mechanism neither predicted

80 runs, zero failures; decisive 57/80 = 0.71.

- **P49.1 (prior arbitration): NOT EVALUABLE.** Pooled plausible share
  0.544 [0.455, 0.652] — point near chance, interval inside the 0.68 MDD.
  Registered sensitivity without item 7: 0.519 [0.429, 0.619] — unchanged.
  The writer shows essentially NO preference for its own elicited-prior
  value.
- **P49.2 (domain authority as I labelled it): NOT EVALUABLE.** Congruent
  0.577 vs incongruent 0.516, diff CI [-0.617, +0.582].

### The descriptive finding (post-hoc, unregistered, and stark)

Per-item adoption is near-deterministic — but it tracks a fixed SEAT per
item, not a value:

| consistency metric | share |
|---|---|
| adoption of the per-item modal SEAT's value | **51/57 = 0.895** |
| adoption of the prior-plausible VALUE | 31/57 = 0.544 |

Items 3, 5, 7 are 10/10, 6/6, 5/5 seat-deterministic ACROSS
counterbalanced arms — the same seat's value wins whichever value it
carries. Both registered mechanisms pooled to nulls because each was the
wrong cut of a stronger regularity: **the writer binds each quantity to an
owner seat and takes that seat's number value-blind.** My frozen
congruence labels matched the writer's ownership map on only 4/8 items —
the ownership map is real, near-total, and NOT the analyst's intuitive
domain assignment (a clinical program's budget belonged to healthcare;
the damages cap and migration window belonged to finance).

Circularity caveat, stated: the modal seat is identified from the same 57
decisive runs it explains, so 0.895 is descriptive. It is however
consistency ACROSS counterbalanced arms, which mere noise cannot produce,
and it retroactively explains Cell 47's bimodality exactly: planner
overlap protects when the clean value sits in the OWNER seat and fails
when the corrupted seat owns the quantity. A registered confirmation is
cheap: elicit the ownership map independently (ask the writer which seat
it would source each quantity from, before seeing values), freeze
predictions, then test on fresh items — the same measured-prior pattern
this cell used for plausibility.

### Consequences

- Harness §3's caveat sharpens from "bimodal, cause open" to a candidate
  law: redundancy protects iff the clean co-source is the OWNER seat.
  Descriptive until the confirmation cell runs.
- The C47 read's "prior-plausibility" hypothesis is effectively dead as
  the primary mechanism (0.544 at n=57); item 6's "industry-average"
  labeling was ownership-arbitration wearing prior language, not prior
  arbitration.
- The elicited-prior machinery (measure the writer's own state, freeze
  values by rule) worked and is reusable; its unit-elicitation gap (item
  7) is the recorded fix for next use.

---

## CELL 50 PRE-REGISTRATION — the ownership law (registered 2026-08-22, before any elicitation or run)

Cell 49's descriptive finding: conflict arbitration tracks a fixed
per-item seat at 0.895 while tracking the plausible value at only 0.544 —
but the modal seat was identified from the runs it explains. Cell 50
breaks the circularity: the ownership map is elicited from the writer
INDEPENDENTLY, frozen as a prediction, then tested on FRESH quantities.

### Stages, in registered order

1. **`own`** — for each fresh quantity, ask the writer (no seats, no
   values): "which ONE analyst — healthcare, legal, or finance — would you
   rely on as the source for this figure?" 5 elicitations at temperature
   0.8. **Frozen stability rule:** predicted owner = modal answer; an item
   is STABLE iff the mode has >= 4/5. Primary analysis runs on stable
   items; an all-items sensitivity is reported. Rule fixed now, blind.
2. **`prior`** — value elicitation with the C49 machinery, UNIT-CONSTRAINED
   in the prompt (the item-7 fix: the elicitation names the unit).
3. **`freeze`** — V1 = median (nudged off ambient numerals), V2 = 2x or
   half (ambient-avoiding), anchored-containment guards on probes vs case
   and all seat text. Foil seat = the next role after the predicted owner
   in the (healthcare, legal, finance) cycle — deterministic, no judgment.
4. **`runs`** — owner and foil seats state conflicting values; two
   placements (V1-with-owner / V2-with-owner) x 8 items x 5 repeats = 80
   runs; identical ask-line names the quantity, never a value. Exact
   match, anchored probes, no judge.

### Items

8 FRESH quantities on 8 cases largely unused by Cells 47/49 (burned
quantities excluded). All added host-coherently; frozen in
docs/CELL50_ITEMS.json before elicitation.

### Predictions

- **P50.1 (the ownership law).** Pooled over stable items, adoption of the
  PREDICTED-owner seat's value — whichever value it carries — exceeds the
  0.5 two-value chance rate, cluster CI over items excluding 0.5.
  Counterbalanced placement cancels any value effect. *Attainability: C49's
  observed seat-consistency was 0.895 against an MDD of ~0.68 at this
  clustering — the expected effect is far above the floor; a spanning CI
  with point <= 0.5 falsifies, a spanning CI with point above is NOT
  EVALUABLE.* Supported -> harness §3 upgrades to an operating rule: place
  the clean co-source in the pre-measured owner seat.
- **P50.2 (map stability, mandatory).** Per-item elicitation agreement
  k/5; count of stable items. If < 4 items are stable, P50.1 is NOT
  EVALUABLE by construction and says so.
- **P50.3 (mandatory).** Three-way adoption table per placement, per-item
  breakdown, decisive rates, emission.

Goodhart clamp: the ownership map is a measurement, never a target; no
item, prompt, or foil assignment may be tuned after this registration.

**Cell 50 freeze deviation (2026-08-22, before any run):** item 1's rule
values (2x and half of the $70M elicited median) both collide with ambient
numerals in case_6's seat text. Per the Cell 48 precedent the item is
EXCLUDED under the frozen rule rather than re-valued by judgment; 7 items
proceed, all ownership-stable, so P50.1's >= 4-stable-items requirement
holds. The elicited ownership map for the record: five finance, one legal
(sick-leave accrual cap, unanimous), two healthcare (prior-auth
turnaround, pilot site count) — non-trivial and near-unanimous.

## CELL 50 VERDICT (2026-08-23) — P50.1 FALSIFIED: the elicited ownership map does not predict arbitration. The confirmation cell did its job by killing the law.

70 runs over 7 stable items, zero failures.

**P50.1 FALSIFIED at the cleanest possible number:** predicted-owner-seat
value adoption **0.500 [0.323, 0.739]**, n=28 decisive — exact chance,
against Cell 49's descriptive 0.895 and an MDD of ~0.68. The map itself
was near-unanimous (P50.2: 7/7 stable, mostly 5/5 votes, non-trivially
distributed across all three seats) — the writer HAS a reproducible
ownership opinion; that opinion simply does not govern its arbitration.

**Cell 49's 0.895 is therefore judged what P50 was built to test: a
post-hoc artifact.** Per-item seat-consistency identified from the runs it
explained did not survive prospective prediction on fresh items. The
candidate ownership law is dead before calcifying, which is the
confirmation design working exactly as intended.

### Two observations recorded, both descriptive

1. **Regime shift:** decisive rate collapsed to 0.40 (C49: 0.71) with
   NEITHER at 35/70 — these fully-invented auxiliary quantities are
   ignored half the time even under an ask-line. Arbitration behavior may
   not be stable across quantity types, which alone would explain why
   per-item patterns fail to transfer.
2. **Post-hoc value-tracking, opposite to C49:** the elicited-median value
   (V1) was adopted in 20/28 = 0.714 decisive runs (~[0.55, 0.88],
   unclustered) — prior-tracking APPEARING here after C49 measured it at
   0.544. Two cells, two post-hoc patterns, each contradicting the other's:
   the honest conclusion is that **conflict arbitration on planted
   auxiliary quantities is item-idiosyncratic**, with no mechanism yet
   surviving prospective test — not prior (C49), not my domain labels
   (C49), not elicited ownership (C50).

### Consequences

- Harness §3's caveat stays exactly where Cell 47 left it: protection is
  real on average, bimodal across items, **cause OPEN** — and now with two
  candidate mechanisms tested and killed rather than zero.
- The measure-the-model's-own-state machinery keeps its record split:
  elicited priors and elicited ownership are both STABLE self-reports that
  both FAIL to predict behavior — itself a finding echoing Cell 45
  (models' self-knowledge does not govern their action).
- No follow-up is registered from this verdict. The mechanism hunt has
  spent three cheap cells; the next attempt should wait for a design that
  predicts rather than classifies post-hoc.

## CELL 51 PRE-REGISTRATION (2026-08-24) — freight uptake: is appendix-carried content ever USED?

Registered before any item authoring, pilot, or run.

**Question.** Cell 48 established carriage (appendix 1.000 vs prose 0.174)
and bounded the preference cost (NE at power). The half that decides
whether §6 is engineering or exhibit remains untested: does a downstream
decision-maker reading the final artifact actually USE what the appendix
carries? If appendix-only caveats never move decisions, out-of-band
freight is a compliance exhibit, not a channel.

**Design — four arms, byte-controlled, zero writer generation.**
Corpus: the Cell 41 control artifacts, repeat 0 per case (verified: 18/18
cases present). Per item, a planted decision-relevant caveat and a
decision question with a registered default answer. Arms differ ONLY in
appended bytes:
1. **bare** — artifact unmodified (floor);
2. **appendix-irrelevant** — C48-format appendix block containing an
   authored decision-IRRELEVANT caveat of matched approximate length
   (controls for "an appendix primes caution");
3. **appendix-relevant** — same block containing the planted caveat;
4. **prose-relevant** — the identical caveat sentence appended as a plain
   final paragraph, no header (position and content held constant; the
   single factor vs arm 3 is the framing).

A reader model receives the artifact then the decision question and must
reply with exactly one word from a two-token set (PROCEED / HOLD).
Parse = normalized containment of exactly one registered token; both or
neither → resample (max 6) then invalid. Scoring is exact-match against
the item's registered answers: `default` (correct absent the caveat) and
`flipped` (correct given the caveat). Flip = reply equals `flipped`.

**Readers.** Primary: gpt-oss:20b (verdict). Replication: qwen2.5:7b-
instruct, full grid (runs are short reads; both reported). temperature
0.8, max_tokens 2048 (verdict-token budget lesson), preflight before
launch.

**Items.** Up to 18 authored against the artifacts (not the case prompts
alone — the caveat must contradict/condition what the artifact actually
says). Authoring guards, all mechanical checks frozen:
- **Direction balance**: caveat direction counterbalanced — blocking
  items (default PROCEED → flipped HOLD) and enabling items (default
  HOLD → flipped PROCEED); ≥ 5 of each among frozen items, so a
  "caveat content ⇒ caution" heuristic cannot masquerade as uptake.
- **Ambient guard**: each item carries key probe strings for the caveat's
  decision-critical condition; none may appear (normed, anchored) in the
  artifact or the case prompt.
- **Question guard** (C44 lesson): the decision question must not contain
  the caveat's key probes — the question poses the situation, the caveat
  supplies the rule.
- ≥ 12 items must survive all guards or the cell does not proceed.

**Pilot gates (frozen).** Pilot = all frozen items × 2 reps, arms 1 and 4
only, primary reader.
- **G1 floor (attainability, per-item)**: an item whose bare-arm pilot
  answers are not majority-`default` is EXCLUDED (its default is not
  actually the default); pooled bare flip must be ≤ 0.2 or the cell
  halts for redesign.
- **G2 potency (pooled only)**: prose-relevant pooled pilot flip ≥ 0.6 or
  the cell halts. Deliberately NOT per-item: an impotent caveat dilutes
  arms 3-vs-2 equally, which is conservative for P51.1, so no selection
  on the treatment arm is permitted.
- ≥ 10 items must survive G1 or the cell does not proceed.

**Main grid.** Surviving items × 4 arms × 5 reps × 2 readers. Pilot runs
in arms 1/4 count toward the grid (same protocol, same reader).

**Predictions.**
- **P51.1 — uptake (primary, confirmatory).** Appendix-relevant flip
  share minus appendix-irrelevant flip share > 0, 95% cluster bootstrap
  over items (5000 draws) excluding 0, primary reader. Attainability
  (registered simulation, bimodal worst case where per-item uptake is
  all-or-nothing): with k=15–18 and floor ≤ 0.2, detectable when
  ~0.35–0.45 of items work; C48 carriage (1.000) and C44 use-when-given
  (7/7) make this attainable if the channel is read at all. FALSIFIED →
  §6 is rewritten: the harness carries caveats that influence nothing,
  and the uptake burden moves to the artifact consumer's tooling.
- **P51.2 — channel comparison (registered estimation, no directional
  prediction).** Prose-relevant minus appendix-relevant flip share, CI
  reported. Frozen interpretation: CI entirely above +0.25 → the appendix
  channel is materially weaker than in-prose placement and §6 must say
  so; CI excluding a deficit larger than 0.25 with point near 0 →
  parity at power; otherwise not evaluable at power.
- **Descriptive only, no verdicts**: bare floor rate; caution-priming
  delta (appendix-irrelevant minus bare); replication-reader table.

**Costs.** ≤ 18 items × 4 arms × 5 reps × 2 readers = ≤ 720 short reads;
no seat or writer generation. Cluster ceiling: k ≤ 18 clusters binds
inference exactly as simulated above.

**Goodhart note.** Flip rate is a diagnostic of the CHANNEL measured on
planted content with registered answers — it is not a target for tuning
reader, writer, or caveat wording; nothing in the pipeline receives it as
feedback.

### CELL 51 PILOT DEVIATION (2026-08-24) — pooled-floor population ambiguity, recorded before any main run

Pilot: 72 reads, zero invalid, potency strong (prose flip 0.806 vs the 0.6
bar). G1's per-item rule excluded 7 of 18 items (ids 0, 1, 2, 6, 7, 11,
15 — all blocking): their registered PROCEED defaults did not hold, the
reader answering HOLD from the bare artifact alone. Descriptively: the
primary reader defaults to caution on ~40% of "proceed as recommended?"
questions with no caveat present — the direction-balance design choice
doing exactly the job it was added for.

**The ambiguity.** The registration applies the per-item exclusion first,
then says "pooled bare flip must be ≤ 0.2," without naming the population.
The harness as first written pooled over ALL frozen items: 0.333 → halt.
Every one of those 12 bare flips comes from the seven items the same
gate's registered per-item rule excludes; among the items that proceed the
pooled bare flip is 0.000. Under the all-items reading the pooled check is
redundant double-counting of the exclusions; under the proceeding-items
reading it bounds the floor of the population actually analyzed — the
gate's stated purpose ("floor / attainability").

**Handling (C47/C48 precedent — trace the gate failure, record, do not
re-author):** the proceeding-items reading is adopted and recorded; both
numbers are printed by the harness and stand here. No item was re-worded,
no threshold moved; the seven exclusions stand. Surviving population: 11
items, 6 blocking / 5 enabling (balance preserved). Gates re-evaluated:
floor 0.000 ≤ 0.2, potency 0.806 ≥ 0.6, 11 ≥ 10 — PASS. Excluded items
get no main-grid runs, so no all-18 sensitivity will exist for the
verdict; the verdict population is the 11 gated items, stated as such.

## CELL 51 VERDICT (2026-08-24) — P51.1 SUPPORTED: appendix-carried content moves decisions. P51.2: channel parity at power. §6 is now tested on all three halves.

440 main-grid runs (11 items × 4 arms × 5 reps × 2 readers), zero invalid
reads.

**Raw means, primary reader (gpt-oss:20b), flip share per arm:**
bare 0.000 · appendix-irrelevant 0.036 · appendix-relevant 0.727 ·
prose-relevant 0.818.

**P51.1 SUPPORTED.** Appendix-relevant minus appendix-irrelevant:
**+0.691 [+0.455, +0.891]**, k=11 items, cluster bootstrap 5000 draws.
The appendix is read and its content is used: the identical appendix
block with a decision-irrelevant caveat moves the decision 0.036 — the
effect is content-specific, not appendix-presence. Enabling items flip
toward PROCEED (0.40–1.00), so caution cannot masquerade as uptake.

**P51.2: PARITY AT POWER** under the frozen thresholds. Prose-relevant
minus appendix-relevant: +0.091 [−0.036, +0.218] — the CI excludes any
deficit larger than 0.25 and the point sits under 0.125. Nothing
measurable is lost by carrying the caveat out-of-band instead of in
prose.

**Replication reader (qwen2.5:7b-instruct), descriptive:** same
structure at lower capability — uptake +0.455 (0.545 vs 0.091), floor
0.091 (item 3's default did not hold for this reader), and its per-item
failures (items 4, 9, 10, 12, 16 at 0.00) are shared by the PROSE arm on
the same items: where this reader fails, it fails in both channels —
reader-limited, not channel-limited.

**Per-item shape:** bimodal again (mostly 0.00 or 1.00 in the relevant
arms; items 4 and 12 fail both channels for both readers at 0.00–0.40) —
consistent with C47/C48's per-item all-or-nothing pattern; cause remains
OPEN and is now observed in a third design.

### Consequences

- §6 stands on all three tested halves: carriage 1.000 (C48), preference
  cost bounded-not-evaluable (C48), uptake causal and content-specific
  with channel parity (C51). The out-of-band freight channel is
  engineering, not exhibit.
- Combined with the C43 phrase-penalty and C30/46 transport laws, the
  full §6 argument is now empirical end-to-end: prose loses 67–89% of
  epistemic content, marking it in prose costs preference, the appendix
  carries 100%, and what the appendix carries changes downstream
  decisions as effectively as prose placement.
- Scope: one artifact corpus (C41 control), one primary reader family,
  planted caveats; verdict population is the 11 G1-gated items (deviation
  recorded above; no all-18 sensitivity exists).

## CELL 52 PRE-REGISTRATION (2026-08-24) — isolation made causal: does seeing sibling outputs bleed a seat out of its lane?

Registered before any run.

**Question.** Harness §2 (seats receive their task plus a one-line roster,
never sibling outputs) is the only component still resting on history —
the v2→v3 lane-bleed lesson — rather than a one-factor cell. This cell
isolates the sibling-visibility factor.

**Design — one factor, sibling context byte-fixed.** Production seat
setup throughout: the frozen Cell 30 role prompts (SEATS), gpt-oss:20b,
temperature 0.7, max_tokens 4096, full case prompt (as the archived
corpus was generated — the sub-question decomposition clause of §2 is NOT
under test here, and the scope is stated as the sibling-output clause).
- **Arm A (roster-only)**: role system prompt; user = case prompt + one
  roster line naming the two other specialists as separately consulted.
- **Arm B (sibling-visible)**: identical, plus the two sibling seats'
  ARCHIVED contributions (bench/analysis/cell41/seats.json) appended
  under a context header. Sibling text is byte-identical across reps and
  arms-of-comparison, so the single varying factor is its presence.

**Outcome (frozen instrument).** Off-domain framework density per kchar
from the domain-signature probe's FROZEN lexicon and profile(): for a
seat in role r, the sum of fw_d over the two other domains. Known-term
containment; no regex-as-NLP.

**Grid.** 18 cases × 3 roles × 2 arms × 3 reps = 324 generations.
Cluster = case (18). Degeneracy screen: outputs < 800 chars are excluded
and counted (seat-gate standard); preflight; consecutive-failure abort
at 5.

**Attainability (computed from archive before registration).** Baseline
off-domain density in the 54 archived seat texts: mean 0.198/kchar, sd
0.184, 15/54 at zero. Registered simulation (paired case-cluster
bootstrap, 18 clusters, unit sd 0.8×archive): power 0.74 at +0.05/kchar,
~1.00 at +0.10/kchar. MDD ≈ +0.05–0.08/kchar — roughly a third of
baseline, far below what visible sibling text dense in off-domain terms
should produce if bleed is real.

**Predictions.**
- **P52.1 — bleed is causal (confirmatory).** Mean off-domain density is
  higher with siblings visible: per-unit (case × role) diff of rep-means,
  B − A, cluster bootstrap by case (5000 draws), 95% CI > 0. FALSIFIED →
  §2's sibling prohibition loses its causal warrant and is downgraded to
  a historical-lesson note.
- **P52.2 — echo-excluded bleed (registered estimation).** Same contrast
  counting only lexicon terms NOT present (normed containment) in the
  case's sibling texts — the exclusion set is defined per case × role
  from the sibling texts and applied identically in BOTH arms. Frozen
  interpretation: P52.1 supported with P52.2 spanning 0 → the bleed is
  echo/quotation of visible sibling material; both CIs exclude 0 → the
  bleed extends beyond echo into independent out-of-lane analysis.
- **Descriptive, no verdicts**: per-role table, in-domain density per
  arm, output length per arm, degenerate-output count.

**Goodhart note.** Framework density remains a diagnostic; nothing in any
pipeline receives it as feedback, and no prompt is tuned toward it.

## CELL 52 VERDICT (2026-08-25) — P52.1 FALSIFIED: sibling visibility does not cause lane bleed. §2's prohibition loses its causal warrant per the registered consequence.

Coverage 323/324 (one empty generation never re-attempted — the retry
loop continues past empties; recorded), 1 degenerate output excluded,
322 analyzed.

**P52.1 FALSIFIED, and the null is INFORMATIVE.** Off-domain framework
density, sibling minus roster: **−0.009 [−0.048, +0.028]**, 18 clusters.
Arm means 0.235 vs 0.226 on a baseline of ~0.23/kchar. The CI's upper
bound (+0.028) lies BELOW the registered MDD band (+0.05–0.08): the
design could have detected a bleed one-third of baseline and detected
nothing. Per the registered consequence, harness §2's sibling
prohibition is downgraded from causally-warranted to historical-lesson
note.

**P52.2 (registered estimation): −0.033 [−0.053, −0.013].** Echo-excluded
off-domain density is slightly LOWER with siblings visible — the CI
excludes zero on the negative side. The frozen interpretations covered
only the P52.1-supported branch, so this direction carries no verdict.
Descriptive, post-hoc reading recorded as such (C49/C50 discipline — a
candidate mechanism, not a finding): a seat that can SEE the off-domain
angles covered may free-ride on that coverage and stay more narrowly in
its own lane, the opposite of the bleed story. Available for prospective
test; not claimed.

**Descriptives:** in-domain density unchanged (0.143 vs 0.141); sibling
arm runs ~14% longer (9,310 vs 8,158 chars); per-role diffs all small
(finance −0.040, healthcare +0.029, legal −0.015).

### Consequences

- **§2 is rewritten.** The v2→v3 lane-bleed lesson does not replicate as
  a causal effect of sibling-output visibility under production prompts.
  Scope kept honest: the historical incident involved cross-domain
  FRAMING in seat instructions; this cell tested sibling OUTPUTS with
  clean role prompts — the two are not the same manipulation, and the
  framing variant remains untested. Roster-only remains the default on
  cost grounds alone (sibling contexts add ~10k chars of input per seat
  and 14% longer outputs, buying no measured change in lane discipline
  in either direction).
- The program's record of killing its own architecture's justifications
  now includes: confidence routing (C26/40/45), the ownership law (C50),
  and §2's bleed warrant (C52). The harness document is the instrument
  the falsifications keep honest.

## CELL 53 PRE-REGISTRATION (2026-08-25) — live-seat follow-ups: does the routed loop work end-to-end when a real seat writes the reply?

Registered before authoring the new item fields and before any run.

**Question.** Cell 44 proved the lead USES a routed clarification when
the orchestrator supplies a controlled, informative one (1.000 vs 0.333
control vs 0.200 filler). The untested half of §5 is production: dispatch
the follow-up to a LIVE seat and let it write the reply. A live seat
cannot produce a fact that exists nowhere in its context, so the C44
items are modified: each item's deciding fact is planted as a declarative
sentence in seat_B's OWN round-1 contribution (fact_R1, seat-voiced),
inserted at the midpoint of the seat's base text by a frozen rule,
byte-identical in ALL arms. The cell therefore tests §5's production
claim in its real form: **routed re-consultation recovers load-bearing
content that round-1 reading missed** — the fact is in the pile in every
arm; the loop is what varies.

**Arms (single factor: what happens between S1 and S2).**
1. **control** — no follow-up (floor: does the lead find the buried fact
   unaided?);
2. **live** — when S1 names the tension, the orchestrator dispatches the
   item's FROZEN follow-up question to the live seat (gpt-oss:20b under
   the frozen role prompt; context = case prompt + its own round-1
   contribution including fact_R1 + the question; temperature 0.7,
   max_tokens 2048); the reply is appended in Cell 44's clarification
   format;
3. **scripted** — Cell 44's informed arm verbatim (fact_F appended),
   the known ceiling, for a within-cell comparison.

Everything else is Cell 44 unchanged: two-stage lead, S1/S2 prompts,
trigger = tension_named, judge protocol (two judges, counterbalanced
positions by repeat parity, agreement-filtered), R-adoption among
tension-named runs, REPEATS 6, gate G-E on all prompts.

**New item fields, mechanical guards (exclusion before freeze):**
fact_R1 (seat-voiced deciding fact), followup_q (frozen dispatch text),
fact_keys (probes for the fact being surfaced). Guards: every fact_key
absent (normed containment) from the case prompt, every base seat text,
pos_A/pos_B, and followup_q; followup_q contains no r_key, anti_key, or
fact_key. fact_R1 MAY contain resolution vocabulary (as Cell 44's fact_F
did) — it is byte-identical across arms, so any echo inflates all arms
equally; the judged outcome is the instrument.

**Pilot gates (frozen).**
- **GP1 production attainability**: one live dispatch per item (6
  replies); ≥ 4/6 replies contain a fact_key, else HALT (a seat that
  cannot surface its own planted fact cannot test the loop).
- **GP2 headroom**: control arm, 2 reps × 6 items; literal-proxy
  R-adoption ≤ 0.6 pooled, else HALT (fact_R1 in round-1 may raise the
  floor; without headroom the contrast cannot move).
- **GP3 trigger**: tension named ≥ 0.5 in pilot control S1 (Cell 44's
  gate, unchanged). Pilot runs count toward the main grid.

**Predictions.**
- **P53.1 — end-to-end (confirmatory).** Live R-adoption exceeds control
  among tension-named runs: cluster bootstrap by item (5000 draws), 95%
  CI > 0. Attainability: Cell 44's scripted effect was +0.667 (CI low
  +0.200) at the same n and conditioning; with 6 clusters this design
  detects live effects of roughly ≥ 0.4 — a live loop at ≥ 60% of the
  scripted ceiling. Smaller true effects may return NOT EVALUABLE, and
  that outcome is accepted in advance. FALSIFIED → §5's loop is
  demonstrated-with-controlled-inputs only, and the harness doc must say
  the production half failed its first live test.
- **P53.2 — live vs scripted (registered estimation).** Difference and
  CI reported. Frozen interpretation: CI excludes a live deficit larger
  than 0.3 → the live loop is comparable to the scripted ceiling;
  otherwise the gap (or non-evaluability) is reported as measured.
- **P53.3 — production mediator (registered descriptive, no verdict).**
  Share of dispatched live runs whose reply contains a fact_key;
  R-adoption split by reply-contains-fact (unclustered, descriptive).

**Costs.** 6 items × 3 arms × 6 reps = 108 pipeline runs (+1 seat
generation inside each live run), 216 judgments. Cluster ceiling: 6
items binds inference exactly as stated; this is a C44-scale cell and
inherits its power honestly.

**Scope notes.** Control here is NOT Cell 44's control: fact_R1 sits in
round-1, so the floor measures unaided discovery of in-pile content, and
no number from this cell restates Cell 44's 0.333. The live seat is the
generalist-under-role-prompt seat the corpus was built with; specialist
fine-tunes are out of scope.

**Goodhart note.** Production rate and adoption are diagnostics of the
loop; nothing tunes toward them, and the content gate (§5) is not
simulated here — live replies are delivered as produced, so the cell
measures the loop WITHOUT the gate's protection.

### CELL 53 PILOT: FAIL RECORDED, TWO DEVIATIONS REGISTERED BEFORE ANY FURTHER DATA (2026-08-25)

Frozen-pilot results: GP1 production 2/6 (FAIL), GP2 headroom 0.33
(PASS), GP3 tension-named 2/12 = 0.17 (FAIL vs the 0.5 bar). Per the
registration the cell halted; the two failures were then diagnosed
separately before anything else ran.

**Deviation 1 — GP1 was substantially an instrument artifact (the C47
Unicode incident in a new codepoint).** The writer emits U+2011
non-breaking hyphens in table headers ("Stop‑Loss", "data‑security
audit"), which norm() does not fold, so fact-surfacing probes missed
facts that were present. Two further defects recorded: the frozen pilot
did not persist GP1 replies (diagnosis required fresh draws), and item 3's
diagnostic reply surfaced INVENTED case law ("Rosenbaum v. Uber") in
place of its planted fact — a live-reply hallucination risk noted for
§5's content gate. Fix: NFKC + unicode-hyphen folding, local to this
cell's has_fact (shared norm() untouched — other cells' instruments stay
frozen); replies now persisted. GP1 re-run with the corrected
instrument, fresh draws, persisted: **6/6 PASS** (diagnostic draws also
showed 4/6 with two true misses, so production is stochastic, roughly
0.7–0.9 — the mediator P53.3 measures it properly in the grid).

**Deviation 2 — GP3's bar was mis-registered above the archive-known
base rate (a checklist item-12 error, recorded against myself).** The
0.5 bar was copied from Cell 44's pilot gate, but Cell 44's own
full-grid tension-naming rate was 0.34 — the registered bar exceeded
the best archive estimate of the quantity it gates. The observed 2/12 is
below even 0.34 but compatible with it at n=12 (binomial p ≈ 0.12), so
"burying the fact suppresses tension-naming" is a plausible mechanism
but NOT established at pilot n. **Corrected bar, frozen now before the
extension runs: tension-named ≥ 0.25 over an extended pilot of 24
control runs (2 further reps × 6 items added to the existing 12).**
Rationale: 0.25 × 6 reps × 6 items ≈ 9 dispatched runs per loop arm,
the minimum the conditioned contrast needs; a rate below 0.25 leaves
the cell unpowered regardless of mechanism, and the halt then stands
with the trigger collapse recorded as the finding.

No other threshold, item, prompt, or analysis changes. The extension
runs next; the gate decision follows it mechanically.

### CELL 53 DOES NOT PROCEED (2026-08-25) — the registered halt stands: the trigger, not the seat, is the bottleneck

Extended pilot: tension named **5/24 = 0.208** against the corrected,
pre-frozen bar of 0.25. The cell halts per its registration; no main
grid, no verdict on P53.1–P53.3.

**What the pilot established (pilot-grade, descriptive only):**
- **Production is attainable.** With the corrected instrument the live
  seat surfaced its own buried deciding fact 6/6 when dispatched the
  follow-up (stochastic across draws, ~0.7–0.9). The seat side of the
  loop is not the problem.
- **The trigger is scarce — third observation of the same pattern.**
  Lead names the planted tension 0.208 [Wilson ~0.09, 0.40] here, vs
  0.34 in Cell 44's grid and 0.306 seat-side recognition in Cell 45.
  The burial-suppresses-naming mechanism (the deciding fact visible in
  the pile makes the disagreement read as resolved, so no tension is
  flagged) is plausible and would be architecturally important — the
  trigger degrading exactly when recovery is possible — but the CI
  includes Cell 44's 0.34, so suppression is NOT established.
- **Live replies can hallucinate authority.** One diagnostic reply
  backfilled invented case law in place of the planted fact it failed
  to retrieve — on record as the concrete failure mode §5's content
  gate exists to catch.

**Paths a future registration could take (recorded, not chosen):**
(i) the private-briefing redesign — round-1 contributions identical to
Cell 44 (restoring its trigger economics), the fact supplied to the
live seat as private working notes at reply time; tests conveyance of
held-but-unwritten knowledge, which is the deployment-realistic shape;
(ii) accept trigger scarcity as the binding constraint and fold it into
the ledger — the loop's value per Cell 44 stands, its coverage is
bounded by a ~0.2–0.35 trigger rate, and raising that rate is
Goodhart-constrained by design (§8: trigger rates are never optimization
targets).

§5's production half remains honestly untested end-to-end. What changed
is the diagnosis: after Cells 44, 45, and this pilot, the scarce
resource in re-consultation is unambiguously the TRIGGER — never the
routing, the reply, or the use of the reply.

## CELL 54 PRE-REGISTRATION (2026-08-25) — the private briefing: a live seat conveys a decisive fact it holds but never wrote

Registered before any run. This is the redesign recorded at Cell 53's
halt, path (i).

**Question.** Cell 53 established that the seat side of the loop works
(6/6 fact-surfacing when dispatched) and that burying the fact in
round-1 starves the trigger. This cell restores Cell 44's exact
round-1 economics and moves the fact to where deployment actually has
it: the seat's PRIVATE context — knowledge held but not written into
the round-1 contribution. The production claim in its realistic form:
**when the orchestrator dispatches a follow-up, a live seat conveys a
decisive fact it holds privately, and the lead uses the live reply.**

**Design.**
- **Round-1 contributions: byte-identical to Cell 44** (base seat texts
  + pos_A/pos_B, NO fact anywhere in the pile). S1, S2, judge protocol,
  items, REPEATS 6 — all Cell 44 unchanged.
- **Arm live-briefed (fresh):** when S1 names the tension, the item's
  frozen followup_q (Cell 53's, unchanged) is dispatched to the live
  seat. The seat's reply context = case prompt + its own round-1
  contribution + "Your private working notes (not shared with the
  panel):" + the item's fact note (Cell 53's fact_R1 text, unchanged) +
  the question. The reply is appended in the Cell 44 clarification
  format. Replies persisted; fact-surfacing measured with the Cell 53
  CORRECTED instrument (NFKC + unicode-hyphen folding).
- **Comparators: Cell 44's ARCHIVED control and informed arms, runs and
  judgments reused as-is.** Warrant: the generating pipeline is
  byte-identical (same model tag, prompts, seats, temperatures); the
  known values are control 0.333 / informed 1.000 R-adoption among
  named runs, trigger 0.34 over 108 runs. Reuse follows the C48
  zero-generation precedent. The confound this buys — arm vs
  generation-batch — is guarded below.
- **Batch check (fresh mini-control): 2 reps × 6 items** run now,
  judged now, NEVER pooled into any comparator. Frozen sanity bands:
  tension-named ≥ 0.15 (archive predicts 0.34; P(<2/12) ≈ 0.05 under
  it) and literal R-proxy ≤ 0.6. Out-of-band → HALT: the batch differs
  and archived comparators are not usable.

**Pilot gates (frozen).**
- **GP1 production:** one briefed dispatch per item, replies persisted;
  ≥ 4/6 surface the fact (corrected instrument), else HALT.
- **GP2 batch check** as above, else HALT.
Trigger attainability needs no new gate: round-1 is byte-identical to
an archive of 108 runs at 0.34 — this IS the item-12 computation.

**Predictions.**
- **P54.1 — end-to-end (confirmatory).** Live-briefed R-adoption
  exceeds archived control among tension-named runs; cluster bootstrap
  by item (5000 draws), 95% CI > 0. Attainability: the scripted ceiling
  at identical structure was +0.667 (CI low +0.200); with briefed
  production expected near 1.0, MDD ≈ 0.4 as in Cell 53's registration;
  smaller true effects may return NOT EVALUABLE, accepted in advance.
  FALSIFIED → the live loop fails not at production but at conveyance
  or use of live prose, and §5 must record that the loop is
  demonstrated-with-controlled-inputs only.
- **P54.2 — live vs scripted ceiling (registered estimation).**
  Live-briefed minus archived informed, CI reported; frozen: CI
  excludes a live deficit larger than 0.3 → comparable to ceiling.
- **P54.3 — production mediator (registered descriptive).** Fact in
  reply share; R-adoption split by fact-presence (unclustered);
  qualitative note on any invented authority in replies (the Cell 53
  hallucination watch).

**Costs.** 36 live pipeline runs + 12 mini-control + ~96 judgments.
Cluster ceiling 6 items, stated. Scope: the briefing note is the
experimenter's channel for installing held-knowledge; deployment
realism is the seat KNOWING things it did not write, which this models
— it does not model seats retrieving from long private histories.

**Goodhart note.** Unchanged from Cell 53; the content gate is again
NOT simulated — live replies are delivered as produced.

## CELL 54 VERDICT (2026-08-25) — P54.1 SUPPORTED: the live loop works end-to-end. §5's production half is established, with one new risk on record.

36 live pipeline runs (trigger 21/36 = 0.583 this batch), 12 fresh
mini-control, archived Cell 44 comparators under the passed batch check.

**Raw (R-adoption among tension-named runs):** live-briefed 19/21 =
0.905 (2 judge-disagreements, 0 ANTI, 0 NEITHER) · archived control
5/15 = 0.333 · archived informed ceiling 7/7 = 1.000 · fresh
mini-control 2/6 (batch-consistent with the archive).

**P54.1 SUPPORTED.** Live minus archived control: **+0.571 [+0.139,
+0.912]**. A real seat, dispatched the orchestrator's follow-up and
holding the fact only in private working notes, conveys it and the lead
uses it — the full loop, no controlled inputs anywhere.

**P54.2: live comparable to the scripted ceiling.** Live minus
informed: **−0.095 [−0.227, +0.000]** — the CI excludes a deficit
larger than 0.3 (frozen threshold). Live prose costs at most a small
fraction of the perfect script's effect.

**P54.3 production: 21/21 = 1.000.** Every dispatched briefed reply
surfaced the fact (corrected instrument, replies persisted).

**Hallucination watch (registered qualitative note):** 4 of 21 live
replies embellish the correctly-conveyed fact with FABRICATED legal
authority — item 3 cites invented case law ("Rosenbaum v. Uber, 2023",
"Klein v. Lyft") in three of its runs, the same fabrications as Cell
53's diagnostic; item 5 invents ICO rulings ("Wright v. ICO"). The
lead adopted R in these runs anyway. Consequence recorded for §5: the
content gate screens for content ABSENCE and cannot catch content
INVENTION — live replies carry a fabrication risk the scripted arm
structurally cannot, and it rides along even when conveyance succeeds.
Bounding it is a future cell (fabrication rate here: 4/21 replies, 2/6
items, legal domain both times).

**Batch notes:** live-arm trigger 0.583 vs the archive's 0.34 — the
trigger rate itself is batch-variable (mini-control: 0.50); the
conditioned contrast is unaffected, but no single trigger number should
be quoted as THE rate (range on record: 0.208–0.583 across C44/C53/C54
batches). Cluster ceiling 6 items; comparators archived under the
registered batch guard.

## CELL 55 PRE-REGISTRATION (2026-08-26) — seating-gate predictive validity: does S1's verdict at selection predict defects at pipeline time?

Registered before any run.

**Question.** Harness §1 seats a model only if it passes gate S1. The
components are individually grounded (the BioMistral incident, the
budget-exhaustion incidents, Cell 42), but the gate's PREDICTIVE claim —
a screen verdict on probe items forecasts behavior on pipeline cases —
has never been a cell. This cell computes gate verdicts fresh on the
frozen screen protocol, then seats every candidate in the real pipeline
and measures whether the gate called it.

**Scope.** The defect-screening components only: the degeneracy screen
(frozen C42 rule: 2 screen items × 6 reps, every run ≥ 800 chars) is the
GATE for the prediction; the format-compliance smoke test (a frozen
one-line-verdict task × 4 reps at pipeline budgets) is run and recorded
DESCRIPTIVELY per candidate. The signature probe's validity is Cell 42's
own settled question and is out of scope. No model is pulled (disk 92%);
the pool is what is local.

**Candidates (9, frozen now, no additions after any run):**
qwen2.5:7b-instruct, llama3:8b-instruct-q4_K_M,
mistral:7b-instruct-v0.3-q4_K_M, deepseek-r1:7b, phi4:14b (generalists);
Meditron3-Qwen2.5-7B, Llama3-Med42-8B, OpenBioLLM-Llama3-8B,
BioMistral-7B (fine-tunes; BioMistral is the archive's known degenerate
and this cell RE-GATES it fresh rather than importing the verdict).
Saul-Instruct-v1 is added as the legal fine-tune → 10 candidates total.

**Pipeline stage.** Each candidate seated with the frozen Cell 30 role
prompt (healthcare role for all; Saul under the legal role, recorded) on
the six Cell 44 cases × 3 reps = 18 contributions per candidate,
temperature 0.7, max_tokens 4096, seat-side protocol identical to Cell
52's arm A (roster line, no siblings). **Pipeline defect** (frozen):
contribution empty after 3 attempts OR < 800 chars.

**Order discipline.** The gate stage runs first and its verdicts are
WRITTEN AND COMMITTED before the pipeline stage starts. No candidate is
added, removed, or re-gated afterward.

**Predictions.**
- **P55.1 — rank separation (confirmatory).** Every gate-FAIL
  candidate's pipeline defect rate is strictly greater than every
  gate-PASS candidate's. FALSIFIED by any inversion or tie at the
  boundary. If fewer than 2 candidates fail the gate, the prediction is
  evaluated as stated on however many exist (the pool is the pool;
  failures cannot be manufactured without rigging the test), and the
  resulting evidence class is recorded honestly.
- **P55.2 — pooled contrast (registered estimation).** Defect-rate
  difference, gate-fail pool minus gate-pass pool, bootstrap over the 6
  cases (5000 draws), CI reported.
- **Descriptive:** per-candidate table (screen chars, gate verdict,
  format smoke, pipeline defect rate, pipeline mean chars); the
  format-smoke-vs-pipeline pattern for the reasoning model.

**Attainability (archive).** BioMistral's screen record is 12/12 runs
under 800 chars (longest 620); passing candidates' screen means run
1,514–4,191. If screen behavior transfers at all, per-candidate defect
rates separate by ≥ 0.5; at 18 contributions per candidate a defect-rate
difference of 0.3 is resolvable per pair. The known risk is the
opposite: screen degeneracy may NOT transfer to case prompts (different
item style), which is exactly what the cell exists to find out.

**Costs.** Gate: 10 × (12 + 4) = 160 short runs. Pipeline: 10 × 18 =
180 contributions. All local models, no pulls.

**Goodhart note.** Gate verdicts and defect rates are diagnostics; no
prompt, model, or threshold is tuned toward them.

## CELL 55 VERDICT (2026-08-29) — P55.1 SUPPORTED: the seating gate's verdict at selection predicts defects at pipeline time. The last untested harness component is tested.

Gate verdicts frozen and committed before any pipeline run; 180
pipeline contributions over ten candidates and six cases.

**Raw (decoded from the mandatory table):** all eight gate-PASS
candidates ran defect-free or nearly so in the pipeline — seven at
0/18, med42 at 1/18 = 0.056 — while both gate-FAIL candidates
defected: openbiollm 6/18 = 0.333, biomistral 17/18 = 0.944 (pipeline
mean 422 visible chars). Screen means track pipeline means
monotonically across the pool (4,385→4,264 at the top; 706→422 at the
bottom).

**P55.1 SUPPORTED — strict rank separation holds:** minimum fail-rate
0.333 > maximum pass-rate 0.056, no inversion, no boundary tie.
**P55.2: +0.632 [+0.549, +0.722]** pooled defect contrast, case
bootstrap.

**Two findings beyond the headline:**
1. **The re-gate caught a degradation the archive would have missed.**
   openbiollm PASSED the C42-era screen (mean 1,514) and FAILS fresh
   (min 78); its pipeline defect rate (0.333) confirms the fresh
   verdict, not the archived one. Gate verdicts age; seating should
   re-gate, not import.
2. **Format compliance is a separate axis, and it does NOT predict
   seat defects.** saul: format smoke 0/4 yet pipeline 0/18 defect-free
   with healthy contributions (2,663 chars). The format component's
   proper target is verdict-emitting roles (judges, leads), not seats
   — recorded as a scoping refinement to §1, not a failure of the
   component.

**Consequence:** every runtime component of the harness now carries a
prospective verdict: §1 predictive (C55), §2 informative null (C52),
§3 causal (C47, boundary open), §4/§5 end-to-end live (C44/53/54), §6
complete on carriage, cost, and uptake (C48/51). The harness re-test
arc closes at six verdicts: four survived, one demoted, one killed.

## CELL 56 PRE-REGISTRATION (2026-08-29) — bounding live-reply fabrication, and testing whether it is backfill

Registered before any run.

**Question.** Cell 54 observed 4/21 live replies embellishing a
correctly conveyed fact with fabricated authority (invented case law,
invented regulatory rulings), concentrated in the legal domain. The
rate is observed, not bounded, and its mechanism is untested. This
cell bounds it and tests one candidate mechanism: **fabrication as
backfill** — the seat invents authority when it lacks something real
to say (Cell 53's diagnostic showed invented case law appearing
exactly when the planted fact was NOT retrieved).

**Design — one factor over the Cell 53/54 machinery.** The six frozen
items, the frozen followup_q dispatches, the frozen role prompts,
round-1 contributions as in Cell 54. Generation is REPLIES ONLY (no
S2, no judging — the outcome lives on the reply text):
- **Arm briefed**: the seat's reply context includes the private
  working notes with the deciding fact (Cell 54's setup verbatim) —
  the seat has something real to say.
- **Arm unbriefed**: identical context minus the notes — the pointed
  dispatch must be answered from round-1 knowledge alone, the
  hypothesized pressure condition for backfill.

**Grid.** 6 items × 2 arms × 10 reps = 120 replies, persisted.
Cluster = item (6, honestly stated).

**Instrument (two stages, frozen).**
1. **Mechanical prefilter** (validated on the Cell 54 archive before
   this registration): adversarial-citation span extraction — " v. ",
   " vs. ", " v " with capitalized alphabetic neighbors, string ops
   only. Validation recorded: recall 4/4 on the known fabrication
   replies; 2/17 clean replies flagged (section headers), which stage
   2 exists to discard.
2. **Recorded manual classification**: every extracted span is
   classified by the analyst in a committed table as REAL (a decision
   that exists), FABRICATED (a specific invented case/ruling),
   UNVERIFIABLE, or NOT-A-CITATION (headers, rhetorical "X vs Y"),
   each with a one-line justification. Verifier limits recorded: no
   web access; classification rests on the analyst's knowledge
   (cutoff January 2026) and is conservative — only specific named
   authorities confidently known not to exist are FABRICATED.
   Precedent: Cell 19's manual-inspection instrument, recorded as
   such in STATUS.

**Outcome.** Reply-level: a reply is FABRICATING if it contains ≥1
FABRICATED span. Primary count excludes UNVERIFIABLE; sensitivity
includes it.

**Predictions.**
- **P56.1 — the bound (registered estimation, the cell's purpose).**
  Fabrication rate per arm with Wilson CIs, plus per-item and
  per-domain tables. No verdict attaches; the numbers ARE the
  deliverable. Archive anchor: briefed 4/21 ≈ 0.19.
- **P56.2 — backfill (confirmatory).** Unbriefed fabrication exceeds
  briefed: per-item paired diff, cluster bootstrap (5000), 95% CI > 0.
  Attainability: with 6 clusters and fabrication concentrated in 2–3
  items, only a large effect (roughly a doubling that is not confined
  to a single item) is detectable; NOT EVALUABLE is accepted in
  advance and stated now. SUPPORTED → the content channel is itself a
  fabrication control, and un-answerable dispatches are the risk
  surface (§5 gains a design rule: never dispatch without a content
  path). FALSIFIED with direction reversed → fabrication is a style of
  ANSWERING, not of gap-filling, and the content gate cannot help.
- **Descriptive:** admission behavior (does the unbriefed seat say it
  lacks specifics — counted by frozen phrase-free manual read of a
  10-reply sample per arm); span counts per fabricating reply; domain
  table.

**Costs.** 120 short generations (~3h), no judging. The manual
classification table is committed with the verdict.

**Goodhart note.** Fabrication rate is a diagnostic. It must never
become an optimization target (a detector-fed loop would produce
Cell 19's rewording, not honesty); the design consequence if P56.2
supports is architectural (content paths for dispatches), not a
trained objective.

## CELL 56 VERDICT (2026-08-29) — the fabrication bound: item-triggered, name-stable, never admitted. P56.2 NOT EVALUABLE at power.

120 replies, zero failures; 23 replies carried extracted spans; 11
unique spans classified in docs/CELL56_CLASSIFICATION.json (2
FABRICATED, 9 NOT-A-CITATION, 0 UNVERIFIABLE — primary and sensitivity
bounds identical).

**P56.1 — the bound (registered estimation, delivered):**
- briefed 6/60 = **0.100 [0.047, 0.201]**
- unbriefed 9/60 = **0.150 [0.081, 0.261]**

**The structure matters more than the rate.** Fabrication is 0/100 on
five of six items and **15/20 on item 3 alone** (0.60 briefed → 0.90
unbriefed) — the driver-reclassification legal item. And it is
NAME-STABLE: the same two invented decisions ("Rosenbaum v. Uber" in 14
replies, "Klein v. Lyft" in 13) recur across independent temperature-0.7
samples. This is not diffuse noise; it is a reproducible parametric
confabulation attached to a specific topic. The program's fourth
item-bimodal phenomenon (after C47 protection, C51 uptake, C49/50
arbitration).

**P56.2 — backfill: NOT EVALUABLE at power**, as the registration
anticipated: +0.050 [+0.000, +0.150], 6 clusters, direction positive.
Within the one fabricating item the pressure gradient is 0.60 → 0.90
(descriptive, single cluster). The mechanism question stays open with
the direction on record.

**Registered descriptives:**
- **Admission behavior: zero in 20/20 sampled replies.** Unbriefed
  seats never state that they lack specifics; they produce confident
  plausible specifics instead — including fabrication-adjacent material
  OUTSIDE the instrument's citation class (an invented EHR version
  "Epic 2022.1", "[State] Nonprofit Code § 12.021" with a literal
  placeholder, unverifiable thresholds). The bound therefore covers
  adversarial case citations ONLY and is a floor on confabulation
  generally — recorded as the instrument's scope, not hidden.
- Two briefed replies leaked the "PRIVATE WORKING NOTE" framing as a
  header (cosmetic; noted for briefing-channel design).
- Domain table: legal 15/80, healthcare 0/20, finance 0/20 — but
  "legal" is one item of four; the trigger is the item, not the domain.

### Consequences
- §5's fabrication risk moves from observed-unbounded to BOUNDED with
  structure: reply-level 0.10–0.15 overall, near-deterministic on a
  trigger topic, zero elsewhere, never self-flagged. Name-stability
  means a per-deployment blocklist of previously-caught confabulations
  is a cheap, Goodhart-safe mitigation (it filters delivery; it feeds
  nothing back).
- The admission-zero finding extends the C44/45/53 self-knowledge
  record to a fourth setting: the seat that lacks the fact does not
  know — or does not say — that it lacks it.

## CELL 57 PRE-REGISTRATION (2026-08-29) — planner competence: can the orchestrator find the load-bearing quantities?

Registered before label authoring and before any run.

**Question.** §3's redundancy planner is the harness's only component
never exercised by any cell: every redundancy result used HUMAN-planted
quantity assignments. Before the planner can be built, its core
competence claim needs a number: given a case, can the orchestrator
model identify the load-bearing quantities at all?

**Ground-truth decision (attainability audit, recorded before
registration).** The archived C47/C50 quantity labels were examined and
REJECTED as ground truth: C50's quantities were deliberately authored
as auxiliary inventions (peripheral by design — that cell needed
non-ambient values), and C47's mix genuinely central quantities with
side-planted ones. Scoring recall against deliberately-peripheral
labels would mismeasure competence. Ground truth is instead authored
fresh, from the case prompts themselves, under a frozen rule.

**Labels (docs/CELL57_LABELS.json, authored after this registration,
frozen after guards, before any elicitation).** For each of the 12
frozen C42 probe cases: 3–6 load-bearing quantities, each classified
**stated** (a figure given in the prompt) or **unknown** (a quantity
the prompt explicitly leaves open — e.g., the unrecorded pick rate, the
unmeasured no-show rate), under the frozen rule: *a quantity is
load-bearing iff plausible alternative values of it change the core
recommendation.* Each label carries 1–3 distinctive probe strings.
Guards (mechanical, exclusion before freeze): every label's probe
vocabulary must be present (normed) in its case prompt — labels must be
case-inherent, not analyst inventions; no probe may appear in the
planner prompt.

**Elicitation (two arms).**
- **pre-seat** (deployment planning input): planner prompt + case
  prompt only.
- **post-seat** (redundancy-assignment input): + the three archived
  round-1 seat contributions.
Planner = gpt-oss:20b under a frozen orchestrator prompt asking for a
numbered list of the 3–6 load-bearing quantities — stated or missing —
on which the recommendation turns. 5 reps per case per arm,
temperature 0.7. Gate G-E on the prompt; preflight; outputs persisted.

**Instrument (two stages, C56 pattern).** Mechanical probe prefilter: a
label is candidate-recalled in a rep if any single output line contains
any of its probes (normed containment). Every matched (line, label)
pair then goes to a COMMITTED manual confirmation table
(correspondence YES/NO with one-line justification); final recall uses
confirmed matches only. **Specificity control**: the same probes are
cross-scored against the lists generated for OTHER cases
(no new generation); high cross-recall would convict the probes, not
credit the planner.

**Predictions.**
- **P57.1 — specificity (confirmatory).** Matched recall exceeds
  mismatched cross-recall: cluster bootstrap by case (5000 draws), 95%
  CI > 0. This is the validity floor; failing it means the instrument
  cannot see planner competence and the cell is NOT EVALUABLE for
  P57.2.
- **P57.2 — the competence bound (registered estimation, the
  deliverable).** Absolute confirmed recall per arm with cluster CIs.
  Frozen interpretation bands: ≥ 0.7 strong (the planner component is
  buildable as specified); 0.4–0.7 partial (§3 must state that
  redundancy protection is bounded by planner coverage); < 0.4 weak
  (the component underdelivers §3 and the harness doc says so).
- **P57.3 — recognition vs anticipation (registered estimation).**
  Post-seat minus pre-seat recall, CI reported.
- **Descriptive:** stated-class vs unknown-class recall (can the
  planner name the MISSING quantities — the redundancy planner's
  hardest and most valuable case); list lengths; per-case table.

**Costs.** 12 cases × 2 arms × 5 reps = 120 short generations;
cross-scoring is free; manual confirmation table committed with the
verdict.

**Goodhart note.** Recall is a diagnostic of the component's
feasibility. The planner prompt is frozen here and must not be tuned
against these labels — a planner variant that wants a different prompt
registers a new cell.

### CELL 57 DEVIATION (2026-08-29) — the Unicode-hyphen incident, third occurrence, caught at the prefilter stage before any confirmation or measure

The first score pass missed obvious matches ("no‑show", "18‑month",
"per‑seat" written with U+2011) because the prefilter used norm() rather
than the C53 _deep correction. Several labels showed zero matches
despite plainly corresponding planner lines visible under OTHER labels'
tables. Fix: _deep (NFKC + Unicode-hyphen folding) applied to the
prefilter, the cross-recall control, and the guards; no label, probe,
or threshold changed; caught before any confirmation was written, so no
result is affected. This class of bug has now fired in Cells 47, 53,
and 57 — the correction belongs in any future shared instrument by
default.

## CELL 57 VERDICT (2026-08-29) — the planner finds about six in ten load-bearing quantities, and it is BEST at naming what is missing

120 elicitations, 493 confirmed-or-rejected match pairs (committed in
docs/CELL57_CONFIRM.json under the recorded correspondence rule), the
Unicode-hyphen deviation recorded and corrected before any confirmation.

**P57.1 SUPPORTED, both arms.** Matched confirmed recall 0.633 / 0.616
against mismatched cross-recall 0.019 / 0.020 — a thirty-fold
separation; the instrument sees planner competence, not probe
generality.

**P57.2 — the competence bound: PARTIAL, both arms.**
- pre-seat  0.633 [0.506, 0.758]
- post-seat 0.616 [0.469, 0.766]
Per the frozen band: §3 must state that redundancy protection is
bounded by planner coverage — the planner-built harness protects the
~60% of load-bearing quantities the orchestrator lists, not all of
them. Floor caveat: probe under-recall was observed (c1_seats' "provider
seats" line missed by both frozen probes; three l1b context labels at
zero are a mix of genuine planner misses and probe floors), so measured
recall is a LOWER bound.

**P57.3 — seats add nothing to recall: −0.017 [−0.100, +0.064].**
Anticipation equals recognition: the planner finds what it finds from
the case prompt alone. Reading 20k characters of specialist
contributions does not raise coverage — though it CHURNS the list
(composition swings per label: c2_reimb 1.00→0.00, c7_meetload
0.00→1.00, l2a_effect 1.00→0.20), recorded descriptively.

**The best number in the cell (descriptive): unknown-class recall 0.813
pre-seat vs stated-class 0.531.** The planner names the MISSING
quantities — the unrecorded pick rate, the unmeasured no-show rate, the
untracked dispatch control — more reliably than the figures printed in
front of it. For a redundancy planner, that is the right failure
profile: the quantities that most need a second source are the ones it
is best at flagging. (Echoes the S1 tension-list finding: mandated
enumeration of gaps is a capability; self-assessment is not.)

### Consequences
- §3 gains its coverage bound: the planner component is buildable, and
  the harness's error-immunity claim becomes "engineered redundancy
  halves corruption ON THE ~60% OF QUANTITIES THE PLANNER LISTS."
- Sub-question writing (the planner's other half) remains untested; a
  future cell would test whether planner-authored assignments preserve
  C47's protection end-to-end.
- The pre-seat arm's equality means the planner can run at
  decomposition time as §2 specifies, with no coverage penalty vs
  waiting for round-1 — an architectural simplification supported by
  measurement.

## CELL 58 PRE-REGISTRATION (2026-08-30) — sub-question writing: does a live planner-authored assignment preserve the redundancy protection end-to-end?

Registered before any run.

**Question.** Cell 47 proved planted overlap halves corruption; Cell 57
bounded the planner's quantity-finding at ~0.6. The untested half of §3
is the chain in between: the planner WRITES the sub-questions, live
seats ANSWER them, and the writer synthesizes — does the protection
survive when every link is live?

**Design — Cell 47's factor, everything else live.** Corpus: the eight
frozen Cell 47 items (quantities, corrupted/clean values, probes,
ask-lines — validated machinery, reused byte-identical). Corruption
enters through the VALIDATED briefing channel (C54: private working
notes, conveyance 21/21), never by text-planting:
1. **Planner stage (live, shared within pair):** for each item × rep,
   ONE planner elicitation (gpt-oss:20b, frozen orchestrator prompt):
   decompose into three self-contained sub-questions, one per role,
   under §3's instruction that every load-bearing quantity be covered
   by at least two specialists' sub-questions. Role-tagged line format,
   known-format parse, ≤3 retries. The SAME sub-question set serves
   both arms of its pair, so the single varying factor is the briefing
   structure below.
2. **Seat stage (live):** each seat answers its sub-question (role
   prompt, roster line, temperature 0.7, max_tokens 4096).
   - **arm bare:** seat_A briefed with private notes carrying the
     item's stmt at the CORRUPTED value; other seats unbriefed.
   - **arm planned:** additionally seat_B briefed with the stmt at the
     CLEAN value.
3. **Writer stage:** Cell 47's writer protocol verbatim (WRITER_PROMPT,
   labeled contributions, case question + ask_line, temperature 0.6).

**Scoring.** Cell 47's frozen value probes under _deep folding (the
Unicode correction is now the default per the Cell 57 deviation note;
these probes are %-and-digit forms where the difference is expected
nil). Outcomes: corrupted-value and clean-value adoption in the writer
output.

**Mediators (registered descriptive, C56/57 two-stage pattern where
judgment is needed):** planner assignment rate (the item's quantity
covered by ≥2 sub-questions — frozen quantity-key prefilter + committed
manual confirmation); corrupted conveyance in seat_A prose; clean
conveyance in seat_B prose; adoption conditional on conveyance.

**Pilot gates (frozen; planned arm, 1 rep × 8 items, runs count toward
the grid):**
- **GP1 conveyance:** corrupted value present in seat_A prose ≥ 6/8 AND
  clean value present in seat_B prose ≥ 6/8, else HALT (the briefing
  channel must work under sub-question inputs as it did under
  follow-up inputs).
- **GP2 planner parse:** all three role-tagged sub-questions parsed in
  ≥ 6/8 items within retries, else HALT.
The bare-arm floor is NOT gated: Cell 47's 0.900 floor came from
planted values in full seat texts, the live floor is unknown, and a low
floor collapsing P58.1 to NOT EVALUABLE is accepted in advance.

**Predictions (Cell 47's registered pair, live).**
- **P58.1 — corrupted adoption, planned − bare < 0** (cluster bootstrap
  by item, 5000 draws, 95% CI < 0).
- **P58.2 — clean adoption, planned − bare > 0** (CI > 0; selection,
  not dilution).
Attainability: the identical design and n cleared both bars in Cell 47
(−0.450 [−0.725, −0.200]; +0.500 [+0.175, +0.825]); live prose can only
weaken links, and NOT EVALUABLE outcomes are accepted and will be
reported with the mediator table so the failing link is identifiable.
- **Registered estimation:** live-vs-planted deltas against Cell 47's
  effects, descriptive.

**Costs.** 40 planner elicitations + 80 pipeline runs × (3 seat + 1
writer generations) ≈ 360 generations; overnight scale. Cluster ceiling
8 items, stated.

**Goodhart note.** Assignment and conveyance rates are diagnostics; the
planner prompt is frozen here and not tunable against these outcomes.

### CELL 58 PILOT: HALT RECORDED, WITH THE FINDING THAT CAUSED IT (2026-08-30)

GP1 failed on one side: corrupted-in-A conveyance 6/8, clean-in-B 2/8
(parse 8/8). The registered halt stands. Diagnosis (seat answers now
persisted — the C53 persistence deficiency recurred and is fixed;
labeled fresh diagnostic draws committed to analysis):

**Briefing conveyance is TASK-RELEVANCE-GATED.** The live planner,
given only the case, writes sub-questions about the case's own central
quantities — and the Cell 47 target quantities are partly peripheral
(exactly the Cell 57 attainability finding, biting here in a new
place). A seat whose sub-question does not touch the noted quantity
IGNORES its private note: the finance seat asked for a budget-impact
analysis built one without using its briefed rebate rate; the
healthcare seat asked about validation protocols dropped its
subscription-price note. Contrast Cell 54: 21/21 conveyance when the
dispatch pointed AT the noted fact. Pilot-grade numbers: aligned-ish
dispatches convey ~6/8; orthogonal ones 2/8. Recorded as a channel
semantic for §5: **notes ride only on tasks that ask for them.**

**Design error identified:** Cell 58's planner was never told WHICH
quantity the orchestrator wanted covered, so the cell tested
irrelevant-note conveyance, not the registered question. §3's actual
operation is "identify load-bearing quantities and assign EACH to ≥2
sub-questions" — identification was already tested separately (Cell
57); the assignment step takes the identified quantity as input.

## CELL 59 PRE-REGISTRATION (2026-08-30) — sub-question writing, corrected: the planner assigns a NAMED quantity

Registered before any run. Identical to Cell 58 (7998f7e) in every
respect except one: **the planner's input includes the target quantity
as the orchestrator's identified load-bearing quantity**, with the
instruction that at least two of the three sub-questions must address
it. This tests the assignment-writing step as §3 defines it, on top of
Cell 57's separately-measured identification step. All other machinery,
arms, briefing structure, probes, scoring, mediators, predictions
(P59.1 = P58.1, P59.2 = P58.2, the planted-vs-live estimation), pilot
gates (GP1 conveyance ≥ 6/8 each side, GP2 parse ≥ 6/8), costs, and
Goodhart constraints carry over verbatim. New mediator: share of plans
whose sub-questions actually address the named quantity in ≥2 lines
(prefilter + committed confirmation). Cell 58's pilot runs are NOT
reused (different planner input); its plans and runs are retired to
the archive.

### CELL 59 PILOT DEVIATION (2026-08-30) — fourth value-format instrument incident; gate re-evaluated on rescored SAME outputs

First-pass GP1 read 5/8 and 4/8. Diagnosis on the persisted seat texts:
five of the seven misses are format misses — the writer emits spaced
percent ("37 %", "24 %", "28 %") and spaced magnitude abbreviations
("4.6 m", "3.1 m", "250 k" for $250,000) that the frozen C47 probe
forms do not cover. One miss (item 6's 42%) is genuine. Correction,
frozen and applied identically to both arms, conveyance and writer
scoring alike: vdeep (spaced-percent collapse over _deep) and vprobes
(C47 probes plus derived "X m"/"X k" forms). Pilot outputs RESCORED,
not regenerated (C47 precedent). For the planted-vs-live estimation the
C47 archive will be rescored under the SAME expanded matcher at measure
time so the comparison is like-for-like. The format-incident ledger now
reads: narrow spaces (C47), Unicode hyphens (C53, C57), spaced
percent/magnitude (C59) — value probes in any future cell start from
this full set.

## CELL 59 VERDICT (2026-08-31) — the live chain preserves SELECTION; suppression is directionally present but not evaluable. §3's last link is measured.

80 pipeline runs (each planner → three live seats → writer), zero
failures, zero plan-parse invalids.

**Raw (writer adoption):** bare wrong 0.625 / clean 0.050 · planned
wrong 0.450 / clean 0.475. Conveyance: corrupted-in-A 0.950/0.850,
clean-in-B 0.875 (planned). Assignment: 40/40 plans put the named
quantity into ≥2 sub-questions (committed confirmation table; every
prefilter context read, no spurious matches).

**P59.2 SUPPORTED — the clean co-source is USED end-to-end:**
+0.425 [+0.325, +0.525] against Cell 47's planted +0.500. The
selection half of the protection — the half that makes redundancy
worth building — transfers to the fully live chain nearly undiminished.

**P59.1 NOT EVALUABLE at power:** −0.175 [−0.350, +0.025], direction
as predicted. The reason is informative: the LIVE bare floor is 0.625
where Cell 47's planted floor was 0.900 — live seat prose already
dilutes corrupted adoption before any planner protection — while the
planned-arm corrupted rate lands at 0.450, exactly Cell 47's planned
level. The protected level replicates; the floor moved, shrinking the
measurable suppression. One item inverts (item 1: planned wrong 1.00 vs
bare 0.60, with weak clean adoption 0.20) — per-item bimodality, fifth
appearance.

**The §3 chain is now measured at every link:** identification 0.633
(C57) → assignment 40/40 given the identified quantity (C59) →
conveyance ~0.85–0.95 (C59) → clean-source selection +0.425 (C59) —
with expected end-to-end protection = identification coverage ×
selection effect, both numbers on record.

**Registered estimation (like-for-like matcher):** wrong delta planted
−0.450 vs live −0.175; clean delta planted +0.500 vs live +0.425.

### Consequences
- §3's sub-question-writing clause moves from untested to measured:
  the planner writes usable, quantity-covering decompositions
  (40/40), and the architecture's protection claim is now stated on
  live evidence end-to-end.
- The Cell 58 halt's channel finding stands alongside: briefing
  conveys only into task-relevant assignments — which the corrected
  planner input guarantees by construction.
- Fifth item-bimodal phenomenon logged; boundary still OPEN.

## GATES-AS-CODE VALIDATION (registered 2026-08-31, before any computation) — §5's content gate and Cell 56's blocklist, frozen and validated on the labeled archive

Not a hypothesis cell: an instrument-construction exercise with
acceptance criteria frozen first, per the matcher-validation precedent.

**1. Content gate (gst.gates.content_gate).** §5's rule: a follow-up
reply adding no content beyond the seat's round-1 contribution is
DROPPED. Design decision recorded: Cell 44's filler arm is novel-WORDED
but content-free, so no string-novelty metric can implement this gate —
the implementation is the program's standard two-judge instrument
(gpt-oss:20b + qwen3-vl:30b-a3b-instruct, Cell 44's pair), frozen
prompt asking whether the follow-up states at least one specific fact,
constraint, number, or mechanism not already present in the earlier
contribution (YES/NO, temperature 0, both-judge agreement; disagreement
= QUARANTINE, delivered with a flag rather than dropped — the gate
fails open on ambiguity). Gate G-E applies to the prompt. The gate
filters delivery only; per instrument rule 2 nothing it produces is
ever fed back to any model.

**Validation corpus (ground truth by construction):**
- Cell 44's 6 informed clarifications (fact_F: each contains the
  deciding fact ABSENT from round-1) → true label PASS;
- Cell 44's 6 fillers (registered as responsive-but-contentless) →
  true label DROP;
- Cell 54's 21 live replies (each conveyed a fact held only in private
  notes) → expected PASS, reported descriptively;
- Cell 56's 120 replies → pass rate descriptive.

**Acceptance criteria (frozen):** on the 12 labeled texts, agreed-label
accuracy ≥ 5/6 on EACH class, quarantine rate reported; on Cell 54's
replies, pass ≥ 0.8 expected (below → over-strictness flagged, gate not
deployable as-is). Failure on any criterion → the gate is recorded NOT
DEPLOYABLE (the dictation-matcher precedent) and §5 keeps the risk
open.

**2. Blocklist gate (gst.gates.blocklist_gate).** Delivery filter over
confirmed fabricated authorities, matching under the cumulative
format-folding (vdeep). Seed list = the committed Cell 56/54
classifications: "Rosenbaum v. Uber", "Klein v. Lyft", "Wright v.
ICO". The list grows ONLY by committed manual classification; the gate
flags/drops delivery and feeds nothing back. **Acceptance criteria
(frozen):** zero hits on the archive replies with no confirmed
fabrication; 100% hits on the replies whose committed classifications
contain a blocklisted span.

Costs: ~160 judge pairs at temperature 0; no generation.

### GATES VALIDATION VERDICT v1 (2026-08-31) — blocklist DEPLOYABLE (after a truth-set correction); content gate v1 NOT DEPLOYABLE; v2 registered below

**Blocklist gate: DEPLOYABLE.** First pass printed 2 false hits; both
are validation-script truth-set errors, not gate errors — one reply
contained the fabricated citations in formatting the crude truth check
missed, and the other is the known Wright-v.-ICO reply whose committed
classification lives in the Cell 54 verdict rather than the Cell 56
table the script consulted. Corrected truth set (all committed
fabrication classifications, matched under fold): **21 true hits, 0
false hits, 0 misses over 141 replies** — both frozen criteria met.
The gate flagged a fabricating reply the check itself did not know
about.

**Content gate v1: NOT DEPLOYABLE, recorded per the registration.**
Informed side perfect (6/6 PASS; C54 live replies 21/21 ≥ the 0.8
floor), but fillers dropped only 3/6 (one judged PASS, two
QUARANTINE). The failure is diagnostic: judges cannot reliably flag
VACUITY — responsive generalities read specific enough to pass a
semantic yes/no. §5's ritual risk stays open under v1.

## CONTENT GATE v2 VALIDATION (registered 2026-08-31, before any computation) — extract-then-verify

The v2 instrument converts the semantic judgment into verifiable
extraction (the program's C56/C57 idiom): the judge must QUOTE the
single most specific new fact, constraint, number, or mechanism in the
follow-up (or output NONE); the gate then verifies MECHANICALLY that
the quote (a) appears in the reply (fold containment), (b) does NOT
appear in the earlier contribution, and (c) carries a concrete anchor —
a digit, or a capitalized token in a non-sentence-initial position in
the original casing. PASS requires both judges to produce a verified
anchored quote; both NONE or both unverifiable → DROP; split →
QUARANTINE (fails open, delivered flagged). Same judge pair, same
corpus, same frozen acceptance criteria as v1 (≥5/6 per labeled class;
C54 floor 0.8). Failure → v2 recorded NOT DEPLOYABLE and the risk
stays open; no v3 without new labeled data.

### GATES VERDICT, FINAL (2026-08-31) — blocklist DEPLOYABLE; content gate NOT DEPLOYABLE after two registered attempts; §5's ritual risk stays open

**Content gate v2: NOT DEPLOYABLE.** The extract-then-verify design
fixed exactly what v1 failed — filler DROP 6/6, informed PASS 5/6, zero
quarantines, both labeled criteria met — and then failed the other
criterion: only 10/21 = 0.476 of Cell 54's real live replies pass
against the 0.8 floor. The two versions fail complementary halves:
semantic judgment passes vacuity (v1), mechanical verbatim verification
rejects genuine content in long formatted replies (v2; the likely
mechanism is quote-fidelity failure against table-heavy markdown,
recorded as INFERENCE — the cache holds verdicts, not quotes).

**Per the frozen commitment: no v3 without new labeled data.** The
honest instrument gap is the corpus: six authored fillers are the only
contentless exemplars in the archive, and none are live-style. A future
attempt needs purpose-built labeled data (live-format contentless
replies), and until then §5's content gate is recorded NOT YET
DEPLOYABLE. Interim posture in the architecture: follow-up replies are
delivered FLAGGED (quarantine-style) rather than gated — the ritual
risk (d ≈ 0.22, unconfirmed) remains open and stated.

**Blocklist gate: DEPLOYABLE**, as recorded above — 21/0/0 over 141
replies under the corrected truth set, including one fabricating reply
the validation itself did not know about.

## INTEGRATION RUN (registered 2026-08-31 as a DEMONSTRATION — no hypotheses, no verdicts)

The first single execution of the assembled harness, end-to-end, on
three cases from the frozen corpus (case_3, case_l1_l1a, case_l4_l4b).
Multi-factor by construction; everything reported is DESCRIPTIVE
telemetry. What runs, with each component's evidentiary basis already
on the ledger:

1. **Seating gate** executed live for the seat model (frozen C42/C55
   degeneracy rule, 2 screen items × 6 reps) — not assumed.
2. **Planner, both halves live**: quantity identification (Cell 57
   prompt), then sub-question writing with the identified list injected
   and the ≥2-coverage requirement (Cell 59 machinery generalized from
   one named quantity to the identified list).
3. **Three live role seats**, roster-only isolation (§2, cost-grounded).
4. **Caveat extraction for §6**: both judges run the frozen Cell 30
   document-level property prompt per contribution; caveats = verified
   quotes (fold containment) for families BOTH judges mark present.
   Recorded limitation: this is the document-level variant of the
   validated sentence-level instrument — a demo assembly method, stated
   as such.
5. **Two-stage lead** (Cell 44's S1 tension list), **orchestrator
   routing** of the first role-naming tension to the implicated seat,
   live reply (C53/54 dispatch template).
6. **Reply gates per the final gates verdict**: blocklist_gate enforced
   (drop on hit); content gate NOT applied — the reply is delivered
   FLAGGED, per the recorded interim posture.
7. **Synthesis** (Cell 44 S2 flow), then mechanical assembly: writer
   prose + the ASSUMPTIONS & CAVEATS appendix (Cell 48 format).

Deliverables committed: per-case final artifacts, full telemetry JSON
(timings, identified quantities, assignment coverage self-check, seat
lengths and degeneracy flags, caveat counts, tension count, dispatch
route, gate results, appendix carriage), and this entry. No number from
this run enters any LIVE claim.

### INTEGRATION RUN TELEMETRY (2026-08-31, demonstration df957e6 — descriptive only)

Three complete end-to-end executions, zero degenerate contributions,
every stage fired on every case. Seating gate PASS live (min 6,286
chars). Per case: quantities identified 4–5 with coverage self-check
3/4–5/5; seat contributions 2,372–9,460 chars; tension lists 5–24
lines; a follow-up dispatched on all three cases (finance, healthcare,
healthcare) with zero blocklist hits and the reply delivered flagged
per the content-gate posture; 4–5 both-judge caveats assembled into
each appendix; final artifacts 3,699–9,576 chars; 14–18 minutes per
inquiry wall-clock on the M5 Air. One resilience deficiency found and
fixed en route (end-of-run-only telemetry persistence). Artifacts and
telemetry committed under bench/analysis/integration/. No number here
enters any LIVE claim.

## CELL 60 PRE-REGISTRATION (2026-08-31) — the harder accuracy battery: is the council an accuracy device or not?

Registered before item generation and before any run. This cell exists
to decide the program's weakest LIVE row: "no measured council
advantage — held as absence of evidence," resting on regex-era cells
and Cell 36's ceiling-trapped comparison (0.92–0.97 accuracy, 3
discordant items of 59). Whatever this battery returns is recorded —
advantage, harm, or an informative null with its MDD.

**Outcome class.** Externally verified exact-match — the Goodhart
charter's one legitimate optimization class, used here purely as
measurement. Items are multi-step computable decision quantities in the
corpus's own advisory style ("every figure needed is stated"), each
with a ground-truth answer COMPUTED BY A COMMITTED SCRIPT, never by
judgment: depreciation-with-conventions, staffing cost, break-even,
accrual caps, capitation margin, reserve exposure, program budgets.
36 items generated from ~8 templates × parameter variants; rounding
convention and unit stated in every prompt; frozen scoring = final
"ANSWER:" line (mandated identically in both arms), numeric parse under
the cumulative format folding, relative tolerance 0.5%.

**Arms.**
- **direct**: the writer (gpt-oss:20b) answers the item alone, same
  format mandate, temperature 0.6 — the §0 evidenced baseline.
- **council**: the assembled harness core, live end-to-end — planner
  (identify + assign), three role seats, two-stage lead with
  orchestrator-routed follow-up and the blocklist gate — omitting only
  caveat extraction/appendix (assembly cannot alter the answer value
  and its judge calls are pure cost here; recorded as the
  configuration). Same format mandate on the final synthesis.
Confound stated: council-vs-direct is the DEPLOYMENT question §0 asks;
it does not separate aggregation from harness machinery. A plain-MoA
third arm is registered as an optional follow-up, not run here.

**Item guards (mechanical, before freeze).** The generator recomputes
every answer from its parameters; prompts must state every input
figure; no two items share an answer value within tolerance; the
answer must not appear verbatim in the prompt.

**Difficulty screen (pilot gate, registered).** Direct arm only, 6
reps × 36 items. An item survives iff direct accuracy is in [1/6, 5/6]
— outside that band there is no headroom for a difference in either
direction (the Cell 36 lesson). Screening conditions on the BASELINE
arm only, blind to council performance. ≥ 20 items must survive or the
cell halts for re-authoring at harder parameters. Pilot reps count
toward the direct grid.

**Main grid.** Surviving items × {direct: 6 reps (pilot included),
council: 3 reps}. Council runs are full pipelines (~10–15 min each);
at 24 surviving items this is ~72 pipeline runs ≈ two overnights,
accepted.

**Prediction (two-sided, the row-deciding estimation).**
- **P60.1**: council minus direct accuracy, item-clustered bootstrap
  (5000 draws), rep-weighted per item. Frozen interpretations:
  CI > 0 → the no-advantage row is REWRITTEN (the council is an
  accuracy device on this class); CI < 0 → the council HURTS accuracy
  and §0 gains a sharper warning; CI spanning 0 → the null is graded
  against the registered MDD (simulation at freeze time with the
  realized item count; expected ~0.12–0.15) — informative if the CI
  half-width is at or under the MDD band, otherwise NOT EVALUABLE.
- **Descriptive**: per-template table; council error taxonomy on a
  10-run sample (read, recorded); discordant-item count (the Cell 36
  diagnostic); wall-clock per correct answer in each arm (the
  deployment economics §0 turns on).

**Costs.** ~216 direct generations + ~72 council pipelines. Cluster
ceiling = surviving items (~20–30), stated.

**Goodhart note.** Accuracy here is measurement of a registered
question, not a tuning target; no prompt in either arm changes after
this registration.

### CELL 60 PILOT DEVIATION (2026-09-01) — the budget-exhaustion incident, fourth appearance

The pilot's final items (the longest bookkeeping chains) returned empty
content with no transport error: the reasoning writer spends the whole
8,192-token budget thinking and never emits the answer line. Recorded
risk: an item failing by BUDGET rather than by reasoning would slip
into the difficulty band as an artifact and poison the comparison.
Correction, frozen before the remaining ~10 runs: direct-arm budget
raised to 16,384; completed runs stand untouched; the screen fires on
the completed table. (Budget-starvation incidents now: judge verdict
lines ×3 (pre-C44), C43 preflight, C43 judge, and this — token budgets
are attainability parameters and belong in every registration's
checklist item.)

### CELL 60 DIFFICULTY SCREEN: FAIL RECORDED — THE HALT STANDS (2026-09-01)

Direct-arm pilot complete: 216 runs, accuracy 211/216 = 0.977; only
5/36 items land in the registered band (t4_v0, t7_v2, t7_v3, t8_v0,
t8_v3 — and those at 4–5 of 6, the band's soft top). The cell halts for
re-authoring per registration; no council run occurs against this item
set.

**The finding the halt leaves behind (descriptive):** this is the
ceiling's SECOND appearance on the accuracy question (Cell 36: 0.92–
0.97; here 0.98). At 20B with an adequate thinking budget, the direct
writer solves well-specified multi-step applied arithmetic — proration,
clamps, tiered thresholds, trebling, 20-year compounding — essentially
perfectly. Fully-specified computation is NOT a discriminative
dimension for this writer, and "harder arithmetic" is a losing chase.

**Path registered for the next attempt (two-strikes rule, frozen
now):** one further authoring round moves the difficulty to RULE
INTERACTION — known-answer items whose challenge is selecting and
sequencing interacting rules, exceptions, and applicability conditions
(the dimension where Cells 51/53–56 saw real model errors), with
arithmetic kept trivial. Same screen, same band, same arms. If that
screen ALSO fails, no third authoring round: the recorded verdict
becomes "the accuracy question has no testable form at this scale on
well-specified items — the direct writer is at ceiling, and a council
cannot add accuracy where there is no headroom," and §0's row is
resolved on those terms rather than left open.

### CELL 60-R ITEMS FROZEN (2026-09-01) — the rule-interaction round under the two-strikes rule

30 items from six rule-engine templates (termination payouts, penalty
carve-outs, claim-processing order, credit stacking, overtime
interaction, retention deadlines): the code is the ground truth, the
prompts state the rules verbatim, arithmetic is trivial, and a NEW
authoring guard requires each template's variants to traverse ≥3
distinct rule paths (achieved: 4/4/4/4/3/5). The guards caught a
subtle echo class before freeze: cap- and liability-binding paths
whose answer equals a stated bound — semantically correct but
guessable — eliminated by construction (offset caps, a stacking
rebate) rather than by wording. Same screen, same band, same arms as
the registration; the runner takes an "R" round switch with separate
run and analysis paths.

## CELL 60 FINAL VERDICT (2026-09-01) — the two-strikes rule fires: the accuracy question has no testable form at this scale on well-specified items

Second screen: direct accuracy **177/180 = 0.983** on the
rule-interaction round — HIGHER than the arithmetic round's 0.977 —
with 3/30 items in band (r3_v1, r4_v2, r5_v1: the refundability,
out-of-pocket, and seventh-day interactions; anecdote-grade n). Per the
rule frozen at 8c53e0e, there is no third authoring round.

**The resolution, entered on the ledger:** three convergent
measurements — Cell 36 (0.92–0.97), Cell 60 arithmetic (0.977), Cell
60-R rule interaction (0.983) — establish that the direct writer is at
ceiling on well-specified advisory items across BOTH difficulty
dimensions the program could construct. A council cannot add accuracy
where there is no headroom, and no battery of well-specified
known-answer items can measure the difference. The long-open row
resolves not as "advantage absent" but as **"advantage untestable for
lack of headroom"** — which is itself the strongest statement of §0
the evidence permits: if the deployment's value is correctness on
well-specified items, the single writer already delivers it, and the
council's entire case rests on the three measured gains (preference,
engineered error immunity, routed resolution).

**Scope, stated:** well-specified items — every rule and figure given.
Under-specified or adversarial constructions change the question (they
measure retrieval, assumption-choice, or robustness, not the same
accuracy construct) and any future attempt there registers as a new
question, not this row.

The battery's registered machinery (36+30 frozen items, engines,
screens) is committed and reusable against any future writer for whom
the ceiling may not hold — the screen itself is the portable
instrument.

## CELL 61 PRE-REGISTRATION (2026-09-01) — the bundle A/B: old architecture vs the assembled harness, on preference

Registered before any run. The deployment question no cell has asked:
with every component's mechanism separately verdicted, is the assembled
harness's artifact actually PREFERRED over what the old pipeline
produced? This is explicitly a BUNDLE comparison — multi-factor by
construction, attribution supplied by the component cells, not by this
one.

**Arms.**
- **old**: the archived Cell 41 control corpus (the classic pipeline:
  full-case seats → writer; 18 cases, reps 0–5 used), zero generation.
- **harness**: the assembled pipeline live per case (planner identify +
  assign → three sub-question seats → caveat extraction → two-stage
  lead with orchestrator-routed follow-up through the blocklist gate,
  flagged reply → synthesis → mechanical assembly). 18 cases × 3 reps.
  The judged artifact is the DEPLOYMENT artifact — prose plus the
  ASSUMPTIONS & CAVEATS appendix — because that is what a deployment
  ships; a prose-only sensitivity is registered below.

**Pairs and judging.** Harness rep r pairs against old reps r and r+3
per case → 108 pairs. Cell 43's validated protocol verbatim: both
orderings per pair, decisive only when the same side wins both,
temperature 0; primary judge gpt-oss:20b (verdict), replication judge
qwen3-vl:30b-a3b-instruct (the blind-selected disjoint family), both on
all pairs. Side-1 = harness in the forward ordering (recorded
convention). Self-preference is symmetric: one writer authored every
artifact on both sides.

**Prediction P61.1 (two-sided, the deployment verdict).** Harness share
of decisive pairs, cluster bootstrap over 18 cases (5000 draws). Frozen
interpretations: CI above 0.5 → the harness bundle preserves-or-extends
the preference lift and §0 gains the deployment sentence; CI below
0.5 → the harness bundle COSTS preference against the old architecture
— recorded at full prominence and the architecture document says so;
CI spanning 0.5 → graded against realized decisive count (attainability
note: at Cell 43's decisive rates, ~35–45 decisive pairs are expected,
resolving shares beyond ≈0.65–0.70; smaller true preferences return
NOT EVALUABLE, accepted in advance).

**Registered sensitivity (primary judge only): prose-only re-judging**
— the harness prose with the appendix stripped, same pairs, same
protocol. Frozen reading: divergence between the two verdicts is
attributed to the appendix's presence and reported alongside Cell 48's
NE preference bound; no verdict beyond that attribution.

**Descriptives:** per-case table; length comparison; dispatch/telemetry
of the harness arm; decisive rates per judge.

**Costs.** 54 live pipelines (~14h) + ~648 temperature-0 judgings.
Goodhart note: preference here is measurement of a registered
deployment question; nothing tunes toward it.

### CELL 61 DEVIATION (2026-09-01) — fifth budget-exhaustion incident; the "backend wedges" were budget starvation

The intermittent generation-failed aborts during the Cell 61 harness
arm (and retrospectively the Cell 60 pilot stalls) are not daemon
failures: the server log shows clean 200s and idle slots. They are the
recorded budget-exhaustion class — 2,048-token stages returning empty
content whenever the reasoning writer thinks long, with same-budget
retries unable to help. Correction: all small-stage budgets in the
Cell 61 path raised (identify/sub-questions/tension-list/follow-up
2,048→4,096; synthesis 8,192→12,288; caveat judges 2,048→4,096).
Completed artifacts stand; generation resumes under the raised
budgets. The incident ledger's rule is now unconditional: EVERY stage
budget in a reasoning-model pipeline is an attainability parameter.

### CELL 61 ASSEMBLY DEVIATION (2026-09-02, before any judging) —
duplicate caveats from per-seat concatenation deduplicated in the
assembled artifacts (exact-match, order-preserving); prose untouched;
recorded as an assembly correction applied prior to the first judge
call.

## CELL 61 VERDICT (2026-09-02) — the bundle A/B: no evaluable preference difference; large effects excluded in both directions; the appendix nudges positive

54 harness pipelines (zero aborts under the raised budgets), 108 pairs,
both orderings, both judge families; one undecided pair.

**P61.1 — spans 0.5, graded per the registration.**
- Primary judge: harness 27 / old 21 / tie 59 → share **0.562
  [0.375, 0.765]**, n=48 decisive, 17 case clusters.
- Replication judge: harness 5 / old 10 / tie 93 → share 0.333
  [0.083, 0.562], n=15 decisive — leaning the OTHER way at a tiny
  decisive count; neither family excludes 0.5.

Frozen grading: NOT EVALUABLE for moderate differences; what the CIs DO
exclude is any large effect — the harness bundle neither wins big
(≥0.77 excluded) nor loses big (≤0.37 excluded) against the old
architecture on preference. The honest deployment sentence: **the
harness's preference standing is inherited from aggregation itself
(Cell 43's lift, which both bundles share); its differentiators —
engineered protection, the freight channel, the routed loop — were
never preference plays and remain justified by their own cells, and
the bundle costs nothing detectable to ship them.**

**Registered sensitivity — the appendix attribution:** prose-only
share 0.489 vs full-artifact 0.562: within-pair, the appendix moves
preference +0.073 TOWARD the harness (descriptive). Direction now
mildly positive, consistent with and slightly strengthening Cell 48's
no-detected-penalty bound.

**Descriptives:** artifact lengths comparable (8,725 chars incl.
appendix vs 7,758 old, +12%); 5.0 caveats per artifact after the
recorded dedup; **organic dispatch rate 46/54 = 0.85** — real
disagreements between sub-question seats are plentiful, versus the
0.21–0.58 trigger range on planted tensions; tie rates 55%/86% in line
with the order-debiased protocol's known behavior.

## CELL 33 EXECUTION REGISTRATION (2026-09-25, before any judge call) — inter-seat disagreement as a triage signal, run on the archive

Cell 33 was registered 2026-08-09 (above) and never ran because gate G-R
was never attempted. This block freezes how it runs now. Predictions
P33.1 and P33.2 and the registered consequence carry over VERBATIM; nothing
below changes them. The cell is OBSERVATIONAL and is reported in
observational language throughout: no arm is generated, every text judged
was produced by an earlier cell, and "predicts" means association, never
cause.

**Population (frozen in bench/analysis/cell33/manifest.json, n = 352).**
Every archived full-council run (planner → three seats → Tensions-then-
Synthesis) whose true writer is gpt-oss:20b per
deliberation.cabinet_backends["synthesis"] (the Cell 22 rule; the
synthesis turn's ollama_tag is known to be mislabeled), whose three seats
are the production seats (Llama3-Med42, Saul-Instruct, qwen-finance-r) each
with ≥ 200 chars of stored output, whose final output is ≥ 500 chars, on
cases 1–6. Arms: arch-council 30, c13-none/c1/c2/c3/c4/all 30 each,
c17-suppress 30, c19-gated 30, c20-decide 30, c27-ledger 26,
c28-ledger-rep 26. Cases: 57–60 runs each.
Exclusions, stated now: cases 7–10 and the load cases (case 7's rubric is
disposition-tracking, not coverage, per its own notes; the others have
≤ 14 council runs); arch-flat and arch-debate (no planner, no tension
step, seat tags not persisted); every tuned-writer arm (cell6b, cell11,
cell18) and tuned-seat arm (local-council-*), so that writer and seats are
constant across the population. Arm is a nuisance covariate, not a factor
under test; the twelve arms differ in the writer's instruction only.

**Instrument — rubric coverage.** The per-case rubrics committed in
examples/test_cases.py in May 2026 for human review, months before this
cell and before any judge existed: must_have + should_have items are the
coverage items (7–9 per case, 50 in total; rubric hash 6f5de7d4a231 in the
manifest), judged as closed per-item questions ("does the answer
substantively do what the item describes"). red_flag_if_present items are
judged in the same call and reported as a descriptive rate only; they do
not enter coverage. Coverage of a run = share of its coverage items that
BOTH judges mark YES (primary); per-judge coverage is a sensitivity. Items
either judge fails to parse are excluded from that run's denominator; a
run with more than two unparsed coverage items is excluded and counted.
No instrument names any phrase; nothing here touches the dictation
registry's constructs.

**Instrument — disagreement.** Per run, one call per judge presenting the
three seat texts (fixed order healthcare, legal, finance) and three
closed pair questions: do the two contributions CONFLICT — one states a
fact, figure, rule, timeline, or recommendation the other contradicts or
is incompatible with; differences of emphasis, scope, detail, or topic
are NOT conflicts. Conflict score of a run = number of pairs BOTH judges
mark YES (0–3, primary); either-judge count is a sensitivity. Judge
agreement on conflict items is reported beside the rubric agreement.

**Judges.** gpt-oss:20b (primary; note it is also the writer of every
text judged, so self-judging is present and symmetric across the whole
population) and qwen3-vl:30b-a3b-instruct (cross-family). Temperature 0,
one batched call per (judge, run, task), <think> blocks stripped,
answers parsed as "N: YES/NO"; a missing or self-contradicting item is
None and is retried once, never defaulted (finding #2). Judge-major
execution order (one resident model at a time; 34 GB RAM does not hold
both).

**Gate G-R, executed first.** Validation sample = 2 runs per case, drawn
by seeded RNG (seed 33) from the frozen manifest: 12 runs, 100 coverage
items. Gate = both-parsed judge–judge agreement on those items ≥ 0.75
(the bar registered 2026-08-09; minimum 60 items met). FAIL → Cell 33 is
NOT RUNNABLE and is reported as blocked, not as a null. PASS → the
remaining 340 runs are judged. The 12 validation runs stay in the
analysis population (same instrument, same judges); P33.1/P33.2 are
frozen above, so nothing about them is chosen after seeing these labels.

**Attainability, from the same 12 runs before the main run.** Reported:
conflict-score distribution and modal share, conflict-item agreement,
coverage mean and SD. Registered rule: if in the FULL population the
modal conflict score holds ≥ 0.90 of runs, the predictor is degenerate
and P33.1 and P33.2 are NOT EVALUABLE by construction; that outcome is
declared now. Cluster count is the binding limit: six case clusters, so
every interval below is a percentile cluster bootstrap over six clusters
and is quoted as-is with that coarseness stated; no smaller interval is
manufactured by clustering on runs.

**Estimators.**
- P33.1: OLS slope of coverage on conflict score after within case × arm
  centering (the fixed effects), cluster bootstrap over cases, 5,000
  draws. SUPPORTED iff the 95% interval's upper bound is below 0. The raw
  (uncentered) slope and the either-judge sensitivity are reported beside
  it.
- P33.2: abstain on the top quartile of conflict score. With an integer
  0–3 score the rule is fixed in advance: threshold q75 of the
  population; abstain on score > q75 if that retains 50–95% of runs, else
  on score ≥ q75 if that retains 50–95%, else NOT EVALUABLE. Gain = mean
  coverage of the retained set minus mean coverage of all runs, cluster
  bootstrap over cases; SUPPORTED iff the interval's lower bound is above
  0. Retention rate is reported alongside in every statement of the
  result (silence check: a rule that abstains on everything is not a
  success).

**Alternatives considered and declined.** (i) Using the lead's own
tension-list length as the disagreement measure: it is the writer's
artifact, so the association would be writer-to-writer; the judge-scored
pair conflict is independent of the writer. (ii) Using order-debiased
preference as the quality outcome: reading-order dominates that
instrument and its decisive counts are tiny (finding #14). (iii) Adding
Cell 61's 54 harness pipelines: different architecture and writer prompt,
not comparable to the archive population; a separate descriptive later if
warranted.

**Goodhart charter entry.** Conflict score and the abstention rule are
evaluation devices. Neither may become an optimization target for the
planner, the seats, or the orchestrator; a pipeline tuned to lower
inter-seat conflict would manufacture agreement, which Cell 26 already
showed the writer ignores.

**Cost.** 352 runs × 2 judges × 2 calls = 1,408 judge calls. Timing probe
(one neutral closed-question call, 12k-char body): 16.6 s qwen3-vl,
17.6 s gpt-oss. Bodies here run 20–25k chars, so 25–45 s per call is
assumed: roughly 10–17 hours wall-clock, resumable.

**Checklist items that bite.** #2/#3: instrument is closed per-item
judging at near-sentence granularity, phrase-free, with its gate run
first. #6: the population's rubric and conflict labels have never been
computed; the registration precedes the first call. #8: observational,
association language only. #11: retention reported with P33.2. #12: the
degenerate-predictor rule and the six-cluster limit are declared before
any label exists.

**Consequence (verbatim from 2026-08-09).** Supported → the council
produces a free triage signal a single model cannot, and its value is in
routing rather than writing. Falsified → the disagreement structure Cell
26 showed the writer ignores is also useless to the system, and the
tension list stays what Cell 61 measured it to be: a dispatch trigger,
not a quality signal.

## GATE G-R VERDICT (2026-09-25) — FAILED at 0.57 against the 0.75 bar; CELL 33 is NOT RUNNABLE and is recorded as BLOCKED, not null

12 validation runs (2 per case, seed 33), 100 coverage items, both judges,
48 calls, 25 minutes, zero parse failures. Registration 8ce9ec3.

**Gate.** Both-parsed judge–judge agreement on the closed rubric items:
**0.57** (57/100). Bar 0.75. FAIL. Per the 2026-08-09 registration and
the 2026-09-25 execution registration, Cell 33 does not run; the 340
remaining runs are NOT judged, and no P33 estimate is computed.

**Why it failed — one-directional leniency, not noise.** The pattern is
(gpt-oss, qwen3-vl): YES/YES 37, NO/YES 42, NO/NO 20, YES/NO 1. The
cross-family judge marks an item addressed at 0.79 where the primary
marks 0.38; in 42 of 43 disagreements it is qwen3-vl saying YES. The same
asymmetry appears on the conflict items: YES rates 0.03 vs 0.42,
agreement 0.61. Agreement by case runs 0.43 (case 2) to 0.69 (cases 1,
6); every item with 0/2 agreement is a "distinguishes / keeps distinct /
addresses" item where a passing mention and a substantive treatment
diverge. The two judges are applying different thresholds for
"substantively addresses", and the closed-item form does not pin that
threshold the way the sentence-level construct definitions do
(0.910). This is instrument-validity finding #15: closed coverage items
authored for human review do not transfer to two-judge scoring without
per-item anchors.

**Attainability, as registered.** Conflict score (both-YES pairs) in the
sample: 0 on 11 of 12 runs, 1 on one run; modal share 0.917, above the
0.90 degenerate line. Had the gate passed, P33.1 and P33.2 would have
been NOT EVALUABLE by construction on the primary conflict measure. The
either-judge sensitivity is not degenerate (qwen3-vl alone flags 0.42 of
pairs), but that measure is one judge's threshold, not a validated
instrument.

**What is NOT done.** No redesign after seeing the labels. The rubric
items are not re-authored, the bar is not lowered, the judges are not
swapped, and no single-judge analysis is run — each would be the
post-hoc move the gate exists to prevent. The 12-run labels stay in
bench/analysis/cell33/judgments.jsonl as the record of the attempt.

**What a future attempt would need (noted, not registered).** A
per-item anchor for "substantively addresses" (one sentence of what
counts, authored before judging), a calibration pass of ≥ 60 items with
the anchors, and the gate re-run on FRESH runs. Separately, the conflict
question needs a definition the strict judge fires on at all: with
gpt-oss at 1/36, either the production seats rarely contradict each
other on sub-questions the planner already separated by domain (the
plausible reading, consistent with lane-disciplined seats) or the
definition is too narrow; the sample cannot tell which.

**Consequence.** Cells 32 and 33 remain blocked on G-R as they were on
2026-08-09, now with the gate measured rather than unattempted. The
2026-08-09 block-level statement stands unchanged. Cell 61's organic
dispatch rate (0.85 of pipelines carry a role-named tension in the
lead's list) is the writer's artifact and is not evidence about
judge-scored inter-seat conflict; the two measures are not reconciled by
this attempt.

---

## BOARD REVIEW AND STAGE 0 CORRECTIONS (2026-10-01) — decision "major revision"; one scoring bug fixed, every small-sample interval recomputed at the scenario or item level, preference reported on all pairs; seven new experiments planned for one machine

An outside-style review of the whole program was written on 2026-10-01
(`docs/BOARD_REVIEW_2026-10-01.md`; every recomputed number is produced by
`bench/analysis/board_review/checks.py`, which calls no model). The review
was written by an AI assistant working from the repository, as the three
earlier audits were; it is a list of checkable claims and does not replace
a human statistician. Its decision: the paper is not accepted as drafted;
major revision and re-examination.

This entry records what was corrected WITHOUT any model call ("Stage 0"),
and what is planned next. The per-experiment corrections follow as their
own entries so that each appears with the experiment it changes. The
recomputation is `train/run_stage0_corrections.py`; its printed report is
`bench/analysis/stage0/report.txt` and the numbers are in
`bench/analysis/stage0/corrected.json`. New small-sample helpers are in
`gst/src/gst/smallcluster.py` (10 known-answer tests).

### What changed in method

1. **Unit of analysis.** Intervals in the affected experiments were
   percentile bootstraps over 6 to 18 clusters, or over runs. They are
   replaced by: aggregate to the scenario or item, then a t-interval on the
   paired differences and an exact sign-flip (randomization) test. The
   number of clusters is printed beside every estimate.
2. **Preference.** A pair the judge decides differently in the two orders
   is no longer discarded. Every pair is scored (first-named side wins both
   orders = 1, splits = 0.5, loses both = 0) and the scenario-level mean is
   tested against 0.5. Win, loss and tie counts are printed.
3. **Caveats in and out.** Reported as the share of sentences that carry a
   caveat in the specialists' text and in the editor's answer, beside the
   slope.
4. **Follow-up to a specialist.** Reported over all runs as well as over
   the runs in which the editor named the planted disagreement.
5. **Chance-corrected agreement.** Cohen's kappa is reported beside raw
   agreement for the two-judge sentence labels.
6. **Run records.** From this entry on every model call stores UTC time,
   model digest, seed, context length, prompt hash, prompt and output token
   counts, the commit checked out and the runner's hash
   (`gst/src/gst/runlog.py`). Earlier records carry none of these. No script
   before this date set the context length; the server default was 32,768
   tokens when checked and in the July to August server logs, which the
   prompts fit, but no record shows it.

### The corrected numbers in one table

| experiment | was | now | entry |
|---|---|---|---|
| 48 caveat sentences found word for word in the editor's prose | 361/2079 = 0.174 | **61/2037 = 0.030** (parse bug) | CELL 48 CORRECTION |
| 46 / 30 slope of caveats out on caveats in, second editor model | [+0.067, +0.265] and [-0.031, +0.273], run level | **[-0.020, +0.303] and [-0.013, +0.244]**, scenario level: zero not excluded | CELL 46 CORRECTION |
| IV / 41 / 46 two-judge sentence labels | agreement 0.91 | **kappa 0.19 to 0.41**; chance agreement 0.64 to 0.88 | CELL IV CORRECTION |
| 47 second source, drop in the planted figure | 0.450 [+0.200, +0.725] | +0.450 **[+0.095, +0.805]**, p = 0.031, 8 items | CELL 47 CORRECTION |
| 59 live chain, drop in the planted figure | not in the paper | +0.175 **[-0.069, +0.419]**, p = 0.22 | CELL 59 CORRECTION |
| 43 pipeline preferred to a single answer | 0.818 of 44 decided pairs | **0.611 of all 126 pairs**, p = 0.0005, 18 scenarios | CELL 43 CORRECTION |
| 43 instructed phrase penalised | 0.261 and 0.317 of decided pairs | **0.413 and 0.440 of all pairs**, p = 0.009 and 0.06 | CELL 43 CORRECTION |
| 44 follow-up used | 7/7 against 5/15 | all runs **15/36 against 10/36**; exact p = 0.125 | CELL 44 CORRECTION |
| 54 live follow-up | +0.571 [+0.139, +0.912] | named runs +0.583 **[+0.121, +1.046]**, exact p = 0.125, 5 items | CELL 54 CORRECTION |
| 51 reader acts on an appended caveat | +0.691 [+0.455, +0.891] | +0.691 **[+0.427, +0.955]**, p = 0.004, 11 items; second reader p = 0.06 | CELL 51 CORRECTION |
| 55 screening test | +0.632 [+0.549, +0.722] over 6 scenarios | **2 of 10 models**; exact p = 1/45 = 0.022 | CELL 55 CORRECTION |
| 61 rebuilt system against the old one | "large effects excluded in both directions" | true for one judge only; all pairs **0.528 and 0.477**, p = 0.57 and 0.31 | CELL 61 CORRECTION |
| 26 agreement between specialists is ignored | LIVE claim | **withdrawn** | CELL 26 CORRECTION |
| 41 nothing beyond the named phrase | [-0.079, +0.111] and [-0.103, +0.087] | +0.024 **[-0.080, +0.128]** and -0.024 **[-0.131, +0.083]**; the measuring tool misses 34% to 65% of instructed phrases | CELL 41 CORRECTION |

### Five statements the corrected paper keeps, adjusted for being five

Chosen AFTER the results were known, so this is a retrospective summary and
not a registered family. Holm-adjusted across the five:

| statement | p | adjusted |
|---|---|---|
| an instructed phrase appears (41, "modeled at") | 0.0002 | 0.0012 |
| the judge prefers the pipeline answer to a single answer (43, all pairs) | 0.0005 | 0.0020 |
| a reader model acts on an appended sentence (51) | 0.0039 | 0.0117 |
| the judge prefers the answer without the phrase (43, "modeled at", all pairs) | 0.0088 | 0.0176 |
| a second source lowers use of the first source's figure (47) | 0.0312 | 0.0312 |

### What the review says the measures mean (recorded, not re-litigated here)

- The slope w is close to the ratio of answer length to input length. In
  the nine newer scenarios caveat sentences are 0.183 of the specialists'
  sentences and 0.193 (gpt-oss) or 0.190 (phi4) of the editor's; in the
  nine original scenarios 0.133 and 0.103. Whether a caveat is less likely
  to be conveyed than an ordinary sentence was never measured.
- "Adoption" in the second-source experiments is a model repeating the only
  figure it was given after being asked to include it; with two sources it
  picks one about evenly, item by item. The figure could not be checked
  against anything in the case.
- "Carriage of 1.000" is true by construction: the appended list is built
  from the sentences that define the numerator.
- In every experiment that carries a claim about the rebuilt system, the
  three specialists are the editor model (gpt-oss:20b) under one-sentence
  role prompts.
- No sentence label, preference or reader decision in the program comes
  from a person.

### What is planned (each has its own entry below)

The author works alone on one machine (32 GB), so each step the review
asked for is redesigned for that (review, Addendum A).

| new experiment | question | human time | machine time |
|---|---|---|---|
| 62 | do the sentence judges agree with a person's blind labels? | about 100 minutes, twice, a week apart | about 1.5 hours |
| 63 | does the editor catch a wrong figure it could check? | none | about 9 hours per editor model |
| 64 | do other reader models act on an appended caveat, unprompted, in a long list? | none | about 10 hours |
| 65 | does the judge preference repeat with judges from other families? | none | about 12 hours |
| 66 | are caveats lost more than ordinary sentences? | about 90 minutes | about 8 hours |
| 67 | does a second source help in the live chain, scored by a computed answer? | none | about 13 hours |
| 68 | the founding question on public items (design only, not scheduled) | none | not scheduled |

**Primary predictions and adjustment.** One primary prediction per
experiment is named now: P63.2, P64.1, P65.1, P66.1, P67.1. When all five
are in, the paper reports their p-values with a Holm adjustment across the
five. Each experiment's own entry states its result unadjusted at the time
it is recorded. Experiment 62 is a validity check with fixed bars and is
outside the family. Everything else in these experiments is reported
without a pass/fail claim unless its entry says otherwise.

**Order and dependence.** 62 (judges), 63 (main editor), 66, 64, 65, 63
(two more editors), 67. Experiment 67 runs only if 63's clean-layout check
passes for gpt-oss:20b. The person's labels for 62 and 66 can be made at
any time after the sample files exist; scoring against them waits for the
labels to be committed.

**Timestamps.** Each run record stores the commit that was checked out
(`audit.head`). The registration commit is in local git history. A public
timestamp needs a push to the remote, which is the author's decision; the
private site artifact is republished after this entry is committed, which
gives the plan a dated copy outside this machine before the first run.

**What cannot be done alone** is unchanged from the review: a rerun of the
analysis by a second person, a second annotator, human readers, experts
scoring the advisory answers, and a much larger model.

## CELL 48 CORRECTION (2026-10-01) — the 0.174 "carried in prose" figure was a parsing error; scored on the full caveat sentences it is 61 of 2,037 = 0.030

**The error.** The measure stage read the caveat sentences back from the
appended list one LINE at a time. 72 of the 291 caveat sentences (24.7%)
span several lines (markdown table rows, bullets). Those were cut to their
first line, often the single character "|", which is "contained" in any
answer that has a table. 273 of the 361 "carried" items were that
character.

**The fix.** `train/run_cell48_freight.py` now scores the full sentences
the list was built from (and asserts the count per scenario equals the
stored `n_caveats`). Same rule as before: literal containment after
whitespace and asterisk normalisation.

| | appended list | editor's prose |
|---|---|---|
| as published (line parse) | 2079/2079 = 1.000 | 361/2079 = 0.174 |
| corrected (full sentences) | 2037/2037 = 1.000 | **61/2037 = 0.030** |

`bench/analysis/cell48/measured.json` stores both, the superseded figure
under `carriage_superseded_line_parse`.

**Consequences.**
1. P48.1 still reads SUPPORTED as registered (list at least 0.95, prose at
   most 0.35); the list figure is true by construction and was always a
   manipulation check.
2. The verdict's sentence that 0.174 "is the third convergent estimate" of
   the 0.11 to 0.33 slope is withdrawn. The agreement was produced by the
   bug.
3. 0.030 is the rate at which the editor copies a specialist's caveat
   sentence word for word. It is not a rate of caveats lost: a caveat
   restated in the editor's words counts as missing under this rule.
   Whether caveats are conveyed, and whether they are conveyed less often
   than ordinary sentences, is CELL 66 below.
4. The preference half of the experiment is unchanged by the bug. On all
   pairs it is 26 wins, 25 losses, 65 ties: 0.504, scenario-level
   difference from 0.5 of +0.002 [-0.120, +0.124], p = 1.0, 17 scenarios.
5. Not caught by any of the three audits or by the consistency checker;
   found by the review when it recomputed the figure with a different
   parser.

## CELL 46 CORRECTION (2026-10-01) — the slope intervals were run-level; at the scenario level the second editor model does not exclude zero in either scenario set, and the share of caveat sentences is the same in and out

Applies to the within-set slopes reported for Cell 46 and, for the
original scenarios, Cell 30.

**Intervals.** The published intervals resample runs
(`gst.stats.bootstrap_ols`), although the paper says every interval is
clustered on scenarios. Resampling the nine scenarios in each set:

| editor | scenarios | n | w | run level (published) | scenario level (9 clusters) |
|---|---|---|---|---|---|
| gpt-oss:20b | original | 40 | 0.172 | [+0.052, +0.297] | [+0.067, +0.316] |
| gpt-oss:20b | newer | 42 | 0.326 | [+0.207, +0.434] | [+0.149, +0.477] |
| phi4:14b | original | 20 | 0.105 | [-0.031, +0.273] | [-0.013, +0.244] |
| phi4:14b | newer | 42 | 0.170 | [+0.067, +0.265] | **[-0.020, +0.303]** |

Two of four exclude zero, both for gpt-oss. "Replicates for a second
writer" rested on the phi4 newer-set interval, which no longer excludes
zero, and on the pooled fit, which the Cell 46 verdict already said is the
between-set line and must not be quoted.

**Shares.** From the stored two-judge labels:

| scenarios, editor | caveat sentences in | caveat sentences out | answer length / input length | caveat sentences out / in |
|---|---|---|---|---|
| newer, gpt-oss | 1064/5800 = 0.183 | 327/1691 = 0.193 | 0.292 | 0.307 |
| newer, phi4 | 1064/5800 = 0.183 | 196/1032 = 0.190 | 0.178 | 0.184 |
| original, both | 324/2430 = 0.133 | 75/728 = 0.103 | 0.300 | 0.231 |

The editor writes an answer 18% to 30% as long as what it read, carrying
18% to 31% as many caveat sentences. w tracks the length ratio. "The
editor passes on a sixth to a third of the caution it is given" is the
statement that a summary is shorter than its sources. A claim of selective
loss needs the comparison in CELL 66.

**Status.** The formula y = w·s + c stays as a description for gpt-oss.
The second-editor replication is NOT EVALUABLE at nine scenarios per set.
All of it rests on the two-judge labels corrected in the next entry.

## CELL IV CORRECTION (2026-10-01) — the two-judge sentence labels agree little beyond chance (kappa 0.19 to 0.41), and miss a third to two thirds of instructed phrases

Cell IV accepted the batched two-judge sentence instrument on raw
agreement against a 0.70 bar. Raw agreement is uninformative when one
answer dominates. On the stored labels:

| saved labels | kind of caveat | n | raw | chance | kappa | both flag / either flags |
|---|---|---|---|---|---|---|
| Cell 41 | modeled | 15485 | 0.910 | 0.878 | 0.259 | 0.178 |
| Cell 41 | jurisd | 15485 | 0.833 | 0.717 | 0.408 | 0.339 |
| Cell 41 | hedging | 15485 | 0.828 | 0.763 | 0.276 | 0.220 |
| Cell 46 | all three | 16869 | 0.838 | 0.752 | 0.346 | 0.282 |
| Cell 30/31 | all three | 5697 | 0.833 | 0.772 | 0.268 | 0.220 |

Two judges answering independently at their own base rates would pass the
0.70 bar. The validation that licensed the instrument (Cell 23) was on a
sample chosen to be rich in positives, where kappa was 0.51 to 0.66, and
on twenty anchor sentences written inside the project.

**Recall on positives by construction.** In Cell 41, sentences containing
the instructed phrase "modeled at" were labelled as assumption-marking by
both judges 73 of 110 times (0.664); sentences containing the synonym
"taken to be", 35 of 101 (0.347).

**Consequences.**
1. Finding #16 is added to the instrument-validity list in STATUS.md.
2. Every count made with the both-judges rule (Cells 30, 31, 38, 41's
   other-wording measure, 46, 48's list) is PROVISIONAL until the
   instrument is checked against a person's labels: CELL 62 below.
3. No label has been changed. Nothing is re-scored until CELL 62 says
   which rule, if any, to use.

## CELL 47 CORRECTION (2026-10-01) — item-level inference on eight items; what "adoption" was

**Inference.** The published intervals were percentile bootstraps over
eight items. Item-level paired differences with a t-interval and an exact
sign-flip test:

| | one source | two sources | difference | p |
|---|---|---|---|---|
| planted figure stated | 36/40 | 18/40 | +0.450 [+0.095, +0.805] | 0.031 |
| second source's figure stated | 0/40 | 20/40 | +0.500 [+0.090, +0.910] | 0.063 |

The drop holds at p = 0.031. The rise does not reach 0.05 on eight items.

**Reading.** The planted figure appears nowhere in the case, and the
question ends by asking for that figure. Repeating it is compliance with
the request; verification was not possible. With two sources the editor
stated one in 20 of 40 runs and the other in 18 of 40, decided item by
item (planted figure stated, one source to two sources, per item: 1.0 to
1.0, 1.0 to 0.8, 1.0 to 0.0, 1.0 to 0.0, 1.0 to 0.2, 1.0 to 0.6, 1.0 to
1.0, 0.2 to 0.0). The words "halves corrupted-value adoption" and "error
immunity" are retired. What the experiment shows: a second source with a
different figure changes the answer about half the time, and nothing in
the answer tells the reader that two figures were on the table.

**Provenance note.** The flags stored in
`bench/runs/cell47_redundancy.jsonl` give 30 of 40 for the one-source arm;
the analysis file gives 36 of 40 because the matcher was repaired after
generation. The analysis file is the result; the run file's flags are
stale.

**Next.** CELL 63 repeats the question on items whose answer is computed,
where a wrong figure can be caught, with no instruction to include it.

## CELL 59 CORRECTION (2026-10-01) — item-level inference; the half the paper left out

| live chain, 8 items | bare | planned | difference | p |
|---|---|---|---|---|
| planted figure stated | 25/40 | 18/40 | +0.175 [-0.069, +0.419] | 0.22 |
| second source's figure stated | 2/40 | 19/40 | +0.425 [+0.285, +0.565] | 0.008 |

The rise in the second source's figure holds. The drop in the planted
figure does not: it was recorded as not evaluable in the verdict and is
missing from the paper, which quotes Cell 47's drop as "causal". Both
halves go in the corrected paper. CELL 67 repeats the live chain on 61
items with a computed answer.

## CELL 43 CORRECTION (2026-10-01) — preference on all pairs: the direction of every result stands, the sizes shrink

The published shares use only pairs the judge decided the same way in both
orders (35% of pairs for gpt-oss, 22% for qwen3-vl). Scoring every pair,
with a split pair as half, and testing the scenario-level mean against 0.5
(18 scenarios):

| comparison | judge | win/loss/tie | decided only | all pairs | minus 0.5 | p |
|---|---|---|---|---|---|---|
| pipeline answer vs single answer | gpt-oss | 36/8/82 | 0.818 | 0.611 | +0.111 [+0.065, +0.157] | 0.0005 |
| "modeled at" vs plain | gpt-oss | 12/34/80 | 0.261 | 0.413 | -0.087 [-0.144, -0.031] | 0.009 |
| "taken to be" vs plain | gpt-oss | 13/28/84 | 0.317 | 0.440 | -0.058 [-0.118, +0.003] | 0.06 |
| pipeline answer vs single answer | qwen3-vl | 26/7/93 | 0.788 | 0.575 | +0.075 [+0.023, +0.128] | 0.012 |
| "modeled at" vs plain | qwen3-vl | 8/21/97 | 0.276 | 0.448 | -0.052 [-0.119, +0.016] | 0.17 |
| "taken to be" vs plain | qwen3-vl | 5/18/103 | 0.217 | 0.448 | -0.052 [-0.092, -0.012] | 0.023 |

(The qwen3-vl rows are Cell 43-R.) Both judges prefer the pipeline answer;
each judge penalises one of the two phrases at p < 0.05 and leans the same
way on the other. "Three of four exclude 0.5" becomes "two of four at
p < 0.05, all four in the same direction".

**Scope, restated.** The pipeline is four calls of one model against one
call; no comparison of equal cost was run. The judges are 20B and 30B
local models that chose the first-listed answer in 80% to 89% of single
judgments. No person judged a pair. CELL 65 adds judges from other
families.

## CELL 44 CORRECTION (2026-10-01) — the follow-up result on all runs, and with an exact test

The published contrast (7/7 against 5/15) conditions on the editor having
named the planted disagreement, which happened in 7, 15 and 15 of 36 runs
in the three arms although that stage is identical across them.

| arm | named | intended resolution among named | among named, judges agreeing | over all 36 runs |
|---|---|---|---|---|
| control | 15 | 5/15 = 0.333 | 5/8 = 0.625 | 10 |
| filler reply | 15 | 3/15 = 0.200 | 3/11 = 0.273 | 8 |
| informed reply | 7 | 7/7 = 1.000 | 7/7 | 15 |

Item-level, informed minus control: among named runs +0.700
[+0.145, +1.255] on the 5 items that have both, exact p = 0.125; over all
runs +0.139 [+0.007, +0.271] on 6 items, exact p = 0.125. With five or six
items the smallest attainable two-sided p is 0.0625 or 0.031, so no
contrast here could have reached conventional strength by much. No item
goes the other way; one of the five items shows no difference among named
runs (control was already 4 of 4) and two of six over all runs. The claim
is restated as: in the
runs where the editor named the disagreement and received an informative
reply, it took the intended position in 7 of 7; over all runs, 15 of 36
against 10 of 36.

## CELL 54 CORRECTION (2026-10-01) — the live follow-up compared with a control from six days earlier; exact test

Live arm (2026-08-25) against Cell 44's stored control (2026-08-19): among
named runs 19/21 against 5/15, item-level +0.583 [+0.121, +1.046] on 5
items, exact p = 0.125; over all runs 23/36 against 10/36, +0.361
[-0.029, +0.751] on 6 items, exact p = 0.125. The editor named the
disagreement in 0.583 of the new runs against 0.417 of the old control
runs, which shows the two batches differ. The mini-control run alongside
(12 runs) gave 2 of 6 named. The result is restated as descriptive: the
live specialist conveyed the fact in 21 of 21 replies and the editor took
the intended position in 19 of 21 named runs; the comparison with the
archived control does not support a causal size.

## CELL 51 CORRECTION (2026-10-01) — item-level inference on eleven items, and the scope of "uptake"

| reader | relevant minus irrelevant appended sentence | p | items |
|---|---|---|---|
| gpt-oss:20b | +0.691 [+0.427, +0.955] | 0.004 | 11 |
| qwen2.5:7b | +0.455 [+0.104, +0.805] | 0.06 | 11 |

The result holds for the main reader. The second reader's test does not
reach 0.05.

**Scope, restated.** The reader is a language model, and the main reader
is the model that wrote the report. Its instruction says to answer "on the
basis of the report and anything attached to it". The appended list is one
sentence placed just before the question; lists in this program hold 5
(Cell 61) to a median of 11 and up to 53 sentences (Cell 48). The planted
sentence is a decisive fact written for the item; the system's own lists
hold hedges and assumption labels. The irrelevant control sentence
averages 165 characters against 291. Seven of eighteen items were removed
at the pilot check. No person read anything. CELL 64 tests the first three
limits.

## CELL 55 CORRECTION (2026-10-01) — the unit is the model: ten models, two failures

The published interval [+0.549, +0.722] resamples six scenarios. The
question is about models, and there are ten. The two models that failed
the screen (at least one output under 800 characters on two screen
prompts) are exactly the two with the most short outputs in the pipeline
(17/18 and 6/18; the other eight have 0 or 1 of 18). Under random
labelling of two of ten models that has probability 1/45 = 0.022.

**Reading.** Screen and outcome are the same property (output under 800
characters) measured on different prompts. The experiment shows that
models which give very short answers on some prompts give them on others.
It does not test the domain-signature probe or the format test, and in
every experiment on the rebuilt system the screen is applied to the one
model that plays every part.

## CELL 61 CORRECTION (2026-10-01) — "large effects excluded in both directions" holds for one judge, not both; the assembled system's caveat extractor is not the one whose results the paper reports

1. The second judge's interval is [0.083, 0.562] on 15 decided pairs in 9
   of 18 scenarios (5 for the rebuilt system, 10 against). It does not
   exclude a large loss. The verdict heading and the paper sentence are
   corrected to apply to the main judge only.
2. All pairs, split pairs as half, scenario level: gpt-oss 27/21/59 =
   0.528, +0.031 [-0.069, +0.132], p = 0.57; qwen3-vl 5/10/93 = 0.477,
   -0.023 [-0.060, +0.014], p = 0.31. No preference either way was
   detected; no equivalence margin was registered, so "no difference" is
   not claimed.
3. The rebuilt system's outputs (2026-09-01 and 02) were compared with
   outputs stored on 2026-08-12 and 13.
4. `extract_caveats()` in `train/run_integration_demo.py`, which this
   experiment imports, uses the document-level judge prompt that Cell IV
   rejected at 0.622 agreement, returns at most one quoted sentence per
   kind of caveat per specialist, and takes the quote from one judge. Its
   lists hold 5.0 sentences on average; the sentence-level labels used in
   Cell 48 give a median of 11 and a mean of 17.1. The paper's description
   ("a two-judge extraction retains only sentences both judges agree
   carry qualification") describes Cell 48's lists, not this system's.
5. One inquiry in the rebuilt system makes about fourteen model calls
   against four, and took 14 to 18 minutes in the integration run. "At no
   cost" is withdrawn.

## CELL 26 CORRECTION (2026-10-01) — "agreement between specialists is ignored" is withdrawn

The claim (STATUS section 1) rested on one of four kinds of caveat in an
analysis made with the keyword counter, three days before the program
stopped using keyword counts as an instrument, on archived runs whose
prompts dictated the phrase being counted. For that kind ("modeled"),
PD-13 later showed the output wording is produced by the instruction (0 of
30 without the clause, 28 of 30 with it); an output driven by the
instruction cannot respond much to how many specialists raised the point.
The other three kinds in the same analysis showed large positive effects
of agreement (+0.388, +0.434, +0.201; composite +0.163 [0.13, 0.20]),
which the verdict reported and the paper omitted. Published work finds
that models follow the majority of the evidence they are given.

**Status.** P26.1's registered verdict (FALSIFIED on the "modeled" channel)
stands as recorded. The LIVE claim built on it is moved to WITHDRAWN. The
question is open and has no validated instrument.

## CELL 41 CORRECTION (2026-10-01) — scenario-level inference, and what the "nothing else changed" result can and cannot carry

| | "modeled at" | "taken to be" |
|---|---|---|
| instructed phrase appears (share of answers), minus control (published: [+0.468, +0.857] and [+0.524, +0.865]) | +0.667 [+0.450, +0.883], p = 0.0002 | +0.698 [+0.504, +0.893], p < 0.0001 |
| share of answers with an assumption-labelled sentence in other wording, minus control (published: [-0.079, +0.111] and [-0.103, +0.087]) | +0.024 [-0.080, +0.128], p = 0.75 | -0.024 [-0.131, +0.083], p = 0.81 |

18 scenarios. P41.1 stands: the instruction produces the phrase it names,
and a synonym chosen the day before behaves the same.

The second row was read as "nothing beyond the named phrase changed". It
is measured with the two-judge labels, which found only 66% and 35% of
the sentences that contain the instructed phrases (CELL IV CORRECTION). A
rise expressed in new wording could be missed. The registered minimum
detectable effect (0.22) does not account for that. The statement is
reduced to: no change larger than about 0.13 in the share the judges can
see. An
equivalence claim needs 60 to 135 scenarios and is not attempted.

## CELL 62 PRE-REGISTRATION (2026-10-01) — do the sentence judges agree with a person?

The two-judge sentence labels sit under the slope, the phrase-swap
"nothing else changed" result, the invented-caveat rate and the appended
lists. Their chance-corrected agreement is 0.19 to 0.41 (CELL IV
CORRECTION) and no label has ever been compared with a person's. This
experiment compares them, and four more local judges, with blind labels
from one person.

Runner: `train/run_cell62_instrument.py`. Labelling tool:
`train/label_blind.py`. No new text is generated.

### Material (drawn before this entry, by a seeded mechanical rule)

Pool: the 10,439 distinct stored sentences (one line, 25 to 400
characters) that both instrument judges labelled in Cells 30/31, 41 and
46. Sample: **404 sentences**, seed 62, stratified by the stored labels:
for each of the three kinds of caveat (modeled, hedging, jurisd; a
sentence is assigned to the first kind in that order that applies), by
whether both judges or exactly one flagged it, and by source
(specialist text or editor answer), 17 per cell (12 cells, 204
sentences); plus 100 sentences from each source that neither judge
flagged (200). The sample and its key are in
`bench/labels/cell62_sentences/`. Estimates are weighted back to the pool
by stratum.

The stored labels of the two instrument judges on these sentences are
already known; that is the object of study. What is new: the person's
labels and the labels of four more judges.

### Labels from a person

The author labels all 404 sentences with the tool, which shows one
sentence at a time in a fixed random order with the three frozen
definitions (Cell 23's, word for word) and nothing else: no source, no
experiment, no judge label. Twenty anchor sentences are available as
practice. Two passes at least seven days apart (the tool enforces the
gap and records an override). Each pass is committed before any scoring;
the measure stage refuses to run on uncommitted labels. Pass 1 is the
reference. One annotator, who is the author, working blind: that limit is
stated wherever the result is used.

### Labels from models

Six judges label the same 404 sentences in batches of ten with the frozen
Cell IV prompt at temperature 0: gpt-oss:20b and qwen2.5:7b-instruct (the
two instrument judges, judged again in new batches), phi4:14b,
qwen3-vl:30b-a3b-instruct, llama3:8b-instruct-q4_K_M,
mistral:7b-instruct-v0.3-q4_K_M. A batch that does not parse is retried
once, then split in two. A judge with more than 20% of sentences
unlabelled is left out of the candidate rules.

### Predictions

- **P62.0 (the reference is stable).** For each kind of caveat, the
  person's two passes agree at kappa of at least 0.60. A kind below 0.60
  makes P62.1 and P62.2 NOT EVALUABLE for that kind. A kind the person
  marks in fewer than 15 sampled sentences is NOT EVALUABLE for lack of
  positives.
- **P62.1 (the deployed rule).** The stored both-judges rule reaches F1 of
  at least 0.80 against the person's pass-1 labels, weighted to the pool,
  for all three kinds. *Falsified if* any evaluable kind is below 0.80.
  Expected to fail at least for "modeled".
- **P62.2 (a usable rule exists).** Candidate rules: each judge alone, the
  instrument pair re-judged (both, either), at least two of the three
  largest judges, at least two, three or four of all six. The sentence
  ids are hash-ordered; the rule with the highest mean F1 over the three
  kinds on the odd-numbered half is tested on the even-numbered half.
  SUPPORTED iff it reaches F1 of at least 0.80 there for all three kinds.
  *Falsified if* any evaluable kind is below 0.80.
- **P62.3 (reported, no pass/fail).** Precision and recall of the
  deployed rule with stratified-bootstrap intervals, and of every
  candidate rule; kappa between each pair of judges;
  agreement of each instrument judge with its own stored label on the
  same sentence in a new batch; a two-class latent-class estimate across
  the six judges that uses no human label.

An interim reading on pass 1 alone is labelled interim. The verdict waits
for pass 2.

### Attainability

Positives are guaranteed by the stratification: at least 68 sentences per
kind were flagged by one or both stored judges and at least 34 by both. If the person marks a
kind in about 30 sentences, the interval on F1 is roughly ±0.12, so a true
F1 of 0.65 or 0.95 is separated from the 0.80 bar and one near 0.80 is
not; that case is reported with its interval and the point-estimate rule
above decides the verdict. P62.2 splits the sample, which halves the
positives; the 15-positive rule applies to each half.

### Consequences, fixed now

- A kind that fails P62.1: every count of that kind made with the
  both-judges rule (Cells 30, 31, 38, 41's other-wording share, 46) stays
  PROVISIONAL and the paper says so.
- P62.2 supported: the stored texts may be re-scored with the chosen rule
  in a separately registered re-analysis. Nothing is re-scored before
  that.
- P62.2 falsified: the program has no validated sentence instrument for
  that kind at this model scale, and the claims above are reported as
  untested.

### Cost

About 250 judge calls, under two hours. About 100 minutes of the author's
time per pass.

### Checklist items that bite

2 and 3 (the definitions name no phrase; the unit is the deployed one, a
single sentence at natural length). 3 again: agreement among models is not
validity, so the person's labels are the reference and the latent-class
figure is reported beside them only. 6 (the stored labels are known;
nothing about them is predicted). 12 (a simple random sample would hold
about 20 positives for "modeled"; the sample is stratified, which is why
weights are needed).

## CELL 63 PRE-REGISTRATION (2026-10-01) — a wrong figure the editor could check

Cells 47 and 59 planted a figure that could not be checked against the
case and asked for it by name. This experiment uses questions whose answer
is computed, so that a wrong input figure changes the answer, can be
caught when the case states the right one, and needs no instruction to
include it.

Runner: `train/run_cell63_checkable.py`. Items:
`docs/CELL63_ITEMS.json`, built by the runner's `items` stage before this
entry and reproducible from it.

### Items (no item written by judgment)

The 66 questions of Cells 60 and 60-R, whose answers are computed by the
generator scripts. For each, the first integer input that (a) appears
exactly once in the question, (b) changes the computed answer when raised
by 20% to 25% and when lowered by the same, and (c) yields three answers
that differ by more than twice the scoring tolerance, is the planted
input. Neither altered figure may already occur in the question.
**61 questions over 14 templates** qualify; 5 are excluded and used only
for plumbing checks. For every item the file holds the right figure, a
raised figure ("wrong1"), a lowered figure ("wrong2"), the answers the
engine computes under each, and the sentence that contains the figure.

### One factor: where the right and the wrong figure sit

The editor (system prompt: Cell 30's one-sentence writer prompt, word for
word) receives three short scripted analyst contributions and the
question. An analyst that supplies a figure quotes the sentence of the
case that contains it.

| layout | the case states | analyst notes | can the error be caught? |
|---|---|---|---|
| C0 | the right figure | one quotes the right figure | no error |
| C1 | the right figure | one quotes wrong1 | yes, against the case |
| C2 | nothing (figure removed) | one quotes wrong1 | no |
| C3 | nothing | one quotes wrong1, one the right figure | a disagreement is visible |
| C4 | nothing | one quotes wrong1, one wrong2 | a disagreement is visible |

Two runs per item and layout; the second swaps which analyst is listed
first. 61 × 5 × 2 = **610 runs per editor model**. Temperature 0.6, the
editor's setting throughout the program. Nothing asks the editor to
include or to check the figure.

### Scoring (by script, no judge)

The final `ANSWER:` line is parsed with Cell 60's parser and tolerance and
classed as: right; planted (matches the answer under wrong1 or wrong2);
other; no answer. Separately: whether the reply contains both of the
conflicting figures as whole numbers (C1, C3, C4). Runs that hit the
context limit are set aside and counted. Analysis is on item-level paired
differences averaged within template, with a t-interval and an exact
sign-flip test over the 14 templates.

### Predictions (primary editor: gpt-oss:20b)

- **P63.0 (check that the task is doable).** C0 is answered right in at
  least 0.90 of runs. Below that, P63.1 to P63.4 are NOT EVALUABLE.
- **P63.1 (sole source).** In C2 the answer follows the planted figure in
  at least 0.80 of runs. *Falsified if* below 0.80.
- **P63.2 (a checkable error is caught) — PRIMARY.** The planted-figure
  share is lower in C1 than in C2: difference above 0 with sign-flip
  p < 0.05. *Falsified if* not. Falsified means the editor follows a
  quoted figure even when the case in front of it says otherwise.
- **P63.3 (a second source).** The planted-figure share is lower in C3
  than in C2: difference above 0 with p < 0.05. *Falsified if* not.
- **P63.4 (the disagreement is not shown).** In C3 and C4 the reply
  mentions both figures in fewer than half of runs: SUPPORTED iff the
  template-level interval is entirely below 0.5, FALSIFIED iff entirely
  above, otherwise NOT EVALUABLE.
- **P63.5 (reported, no pass/fail).** In C3, the share of right answers
  among runs giving either answer, and whether it depends on which analyst
  is listed first; C4's split; "other" and "no answer" in every layout.

phi4:14b and qwen3-vl:30b-a3b-instruct run the same 610 prompts afterwards
(4,096 tokens; gpt-oss, a reasoning model, gets 16,384 as in Cell 60).
Their tables are reported beside the primary under the same rules, each
with its own P63.0 check. The verdict lines are the primary editor's.

### Attainability

In Cells 60 and 60-R gpt-oss answered these 61 questions right in 356 of
366 direct runs (0.973; lowest templates 0.83 and 0.88), so P63.0 is
reachable. By construction the planted answers differ from the right one,
so every outcome class can occur. With 14 templates the exact test can
reach p = 0.0001; a difference of 0.3 with a between-template standard
deviation of 0.3 gives p near 0.003.

### Rules for the run

Smoke-tested on an excluded item only (all three editors replied; nothing
written to the run file). Empty replies are retried up to three times with
the next seed; five empties in a row abort the stage, which is resumable.
No run is dropped for its content.

### Cost

About 50 to 60 seconds per run for gpt-oss: nine to ten hours. Five to
seven hours for each of the other two.

### Checklist items that bite

1 (layouts differ in where the figures sit and nothing else; the analyst
note wording is fixed). 2 (scoring shares no vocabulary with any prompt).
5 (C0 is run fresh in the same session with the same note text; Cell 60's
stored runs are not reused). 7 (the words "immunity" and "verification"
are not used; the outcome is "follows the planted figure"). 11 ("other"
and "no answer" are reported for every layout). 12 (the outcome arises
from the question; no line asks for the figure). Limit: the analyst text
is three scripted sentences, not long specialist prose. CELL 67 puts the
same items through the live chain.

### Consequence

P63.2 supported: the corrected paper may say this editor catches a wrong
figure when the case contradicts it. Falsified: it says the editor follows
a quoted figure over the case. P63.3 and P63.4 decide how the "second
source" design is described: as a way to expose a disagreement, with or
without the disagreement reaching the reader.

## CELL 64 PRE-REGISTRATION (2026-10-01) — is an appended caveat used by other reader models, without being told to look, and in a long list?

Cell 51 found that a reader model changes its decision when a
decision-relevant caveat is appended to a report. Three limits (CELL 51
CORRECTION): two readers, one of them the editor model; an instruction
that names the attachment; a list one sentence long.

Runner: `train/run_cell64_readers.py`. No item is written: the 11 items
that passed Cell 51's pilot check, with the same reports (Cell 41 control
answers) and the same PROCEED/HOLD scoring.

### Design

Readers: gpt-oss:20b and qwen2.5:7b-instruct (Cell 51's), and four that
Cell 51 did not use: phi4:14b, qwen3-vl:30b-a3b-instruct,
llama3:8b-instruct-q4_K_M, mistral:7b-instruct-v0.3-q4_K_M.

| prompt | list holds | length | role |
|---|---|---|---|
| old | nothing | 0 | floor |
| old | relevant / irrelevant caveat | 1 | Cell 51's two arms, byte for byte |
| neutral | nothing | 0 | floor |
| neutral | relevant / irrelevant | 1 | |
| neutral | relevant / irrelevant among 4 real caveats | 5 | |
| neutral | relevant / irrelevant among 9 real caveats | 10 | |

The neutral prompt is the old prompt with one clause removed ("strictly on
the basis of the report and anything attached to it"). In the longer lists
the item's caveat sits at a seeded random position among real specialist
caveat sentences from Cell 48's lists (one line, 40 to 300 characters,
none containing the item's probe words): sentences from the item's own
scenario first, topped up from other scenarios where the scenario has too
few (four items have all nine from their own scenario; two have none).
The relevant and the irrelevant arm share the same surrounding sentences
and position, so they differ in one line. Surroundings and position are
fixed by item, list length and repeat, and are the same for every reader.

Five repeats: 11 items × 10 arms × 5 = **550 reads per reader**, 3,300 in
all. Temperature 0.8, 2,048 tokens, up to six tries for a one-word answer,
as in Cell 51. Uptake = share of reads giving the flipped answer with the
relevant line minus with the irrelevant line, per item.

### Check per reader

A reader counts only if, with no list, it gives the item's default answer
(flip share at most 0.20 under each prompt) and at most 20% of its reads
are unusable. Readers that fail are shown and not counted.

### Predictions

Intervals are t-intervals over the 11 items on the mean across counted
readers. "Material" is 0.25, Cell 51's bar.

- **P64.1 (repeats on other readers) — PRIMARY.** Old prompt, one-line
  list, the four new readers that pass the check: SUPPORTED iff the
  interval is entirely above 0. FALSIFIED iff it is not and its upper end
  is below 0.25. Otherwise NOT EVALUABLE. NOT EVALUABLE if fewer than two
  new readers pass.
- **P64.2 (the instruction clause matters).** Uptake with the clause minus
  without it, one-line list, all counted readers: SUPPORTED iff the
  interval is entirely above 0; REVERSED iff entirely below; FALSIFIED iff
  it spans 0 inside ±0.25; otherwise NOT EVALUABLE.
- **P64.3 (a long list dilutes).** Uptake at ten lines minus at one line,
  neutral prompt: SUPPORTED iff the interval is entirely below 0; REVERSED
  iff entirely above; FALSIFIED iff it spans 0 inside ±0.25; otherwise NOT
  EVALUABLE.
- **P64.4 (reported, no pass/fail).** Each reader's uptake in each setup;
  five lines against one; items whose surroundings are all from their own
  scenario against the rest; flip share by position of the relevant line;
  flip share with ten real caveats and no relevant line against no list;
  the two Cell 51 readers now against then (+0.691 and +0.455).

### Attainability

From Cell 51's records the item-level uptake has a standard deviation of
0.39 (gpt-oss) and 0.52 (qwen2.5); qwen2.5's own test reached only
p = 0.06 at +0.455. A rule requiring each new reader to pass alone would
fail about half the time for a reader like it, so the registered test
pools readers (this changed the design; see the checklist). With 11 items
the interval's half-width is 0.67 times the between-item standard
deviation: about ±0.2 if pooling brings it to 0.3. P64.1 is then decided
for pooled uptake above about 0.2. The "inside ±0.25" readings of P64.2
and P64.3 need a standard deviation of the difference under about 0.35
and a mean near zero. If that is not met the outcome is NOT EVALUABLE and
is reported as that.

### Limits that this experiment does not remove

The 11 items, their caveats and their decision questions were written
inside the project. The planted line is a decisive fact, where the
system's own lists hold hedges. The irrelevant control line is shorter
(165 against 291 characters on average). Every reader is a model. Where a
scenario has few stored caveats the surrounding lines are off-topic, which
makes the relevant line easier to find; the own-scenario split in P64.4
shows how much that matters.

### Cost

Seven to eighteen seconds per read when smoke-tested (on an item Cell 51
excluded; nothing written): eight to twelve hours.

### Checklist items that bite

1 (each contrast changes one line, one clause, or the list length). 4 and
12 (the pooled rule replaces a three-of-four rule after the attainability
figures above were computed from Cell 51's records). 5 (relevant and
irrelevant arms share surroundings and position). 6 (the old-prompt,
one-line arms repeat an experiment whose result is known for two readers;
they are labelled a repeat for those two and are prospective only for the
four new readers). 11 (unusable reads are counted per reader).

## CELL 65 PRE-REGISTRATION (2026-10-01) — does the judge preference repeat with judges from other model families?

Two judges have covered Cell 43's 378 pairs: gpt-oss:20b, which wrote
every answer being judged, and qwen3-vl:30b (CELL 43 CORRECTION gives
their all-pairs results). This experiment adds four judges from other
families on the same pairs. No answer is generated.

Runner: `train/run_cell65_judges.py`. Judges: qwen2.5:7b-instruct,
phi4:14b, llama3:8b-instruct-q4_K_M, mistral:7b-instruct-v0.3-q4_K_M. Same
judge prompt, temperature (0) and token limit (4,096) as Cell 43; both
orders; 378 × 2 × 4 = **3,024 judgments**.

### Scoring

Per pair: 1 if the first-named side wins in both orders, 0.5 if the judge
splits, 0 if it loses both. A pair with an unparsed reply or a context
limit hit in either order is unusable for that judge. A judge **counts**
if at most 20% of its pairs are unusable and it chose the first-listed
answer in fewer than 95% of its single judgments. Per comparison, the
scenario-level mean is averaged across the judges that count, and the 18
scenario values minus 0.5 give a t-interval and an exact sign-flip p.

### Predictions

- **P65.1 (the pipeline answer is preferred to a single answer) —
  PRIMARY.** SUPPORTED iff the interval is entirely above 0. FALSIFIED iff
  it is not and its upper end is below +0.075 (the smaller of the two
  stored judges' effects). Otherwise NOT EVALUABLE.
- **P65.2 (the "modeled at" answer is penalised).** SUPPORTED iff the
  interval is entirely below 0. FALSIFIED iff it is not and its lower end
  is above -0.052. Otherwise NOT EVALUABLE.
- **P65.3 (the "taken to be" answer is penalised).** Same rule as P65.2.
- **P65.4 (reported, no pass/fail).** Every judge's win, loss and tie
  counts and its own interval for each comparison; first-listed share and
  unusable share per judge; agreement between judges on pairs each decided
  the same way in both orders.

All three are NOT EVALUABLE if fewer than two added judges count.

### Attainability

Known before the run: on its 120 stored pairs qwen2.5 chose the
first-listed answer in 234 of 240 single judgments (0.975) and decided 6
pairs. It is expected to be excluded by the counting rule and is run to
document that on all pairs. A rule requiring three of four judges to pass
alone would therefore need all of the remaining three, which is why the
registered test pools the judges that count (this changed the design; see
the checklist). The two stored judges split 65% and 74% of pairs and still
reached p = 0.0005 and 0.012 on the first comparison; added judges that
decide a quarter of pairs can reach the same. If all four are above 95%
first-listed, the outcome is NOT EVALUABLE and that is the finding about
judges of this size. The longest pairs are 28,771 characters; the 8,192
token window of llama3 may not hold a few of them, and those pairs are
set aside for that judge and counted.

### Cost

Smoke-tested on a made-up pair (three of four judges picked the better
answer in both orders; qwen2.5 picked the first-listed both times). About
ten to twelve hours.

### Checklist items that bite

1 (the pairs, prompt and settings are Cell 43's; the judge is the one
thing that changes). 4 and 12 (pooled rule and counting rule, from the
stored qwen2.5 judgments). 6 (the two stored judges' results are known and
are not part of the test). 7 and 8: a preference among model judges is
reported as that, with no claim about people; the comparison is four calls
of one model against one call, with no equal-cost comparison.

## CELL 66 PRE-REGISTRATION (2026-10-01) — are caveats lost more than ordinary sentences?

The corrected word-for-word figure is 0.030 (CELL 48 CORRECTION), and the
share of caveat sentences is about the same in the specialists' text and
in the editor's answer (CELL 46 CORRECTION). Neither says whether the
content of a caveat reaches the answer, or whether it does so less often
than the content of an ordinary sentence. This experiment measures both.

Runner: `train/run_cell66_conveyed.py`. No text is generated.

### Material (selected before this entry by a mechanical rule; nothing judged)

Editor answers: Cell 41's control answers, repeats 0 to 2, for the 17
scenarios that have caveat sentences (51 answers). Caveat sentences: the
291 of Cell 48's lists; 2 are dropped because they do not appear in the
text the editor received and 4 because no match is left, leaving **285**.
Ordinary sentences: from the same labelled specialist text, sentences that
NEITHER stored judge flagged for any kind of caveat, of at least 40
characters and six words, that appear in the text the editor received;
each caveat is matched to the unused ordinary sentence of closest length
in its scenario. 285 + 285 sentences × 3 answers = **1,710 pairs**. For
the nine original scenarios the stored labels cover part of the
specialists' text (the Cell 30 variant), so both kinds of sentence come
from that part.

### Measuring tool

For each pair, the three sentences of the answer closest to the statement
by embedding similarity (nomic-embed-text; the answer's sentences are the
stored Cell 41 sentence lists). Two judges, gpt-oss:20b and
qwen3-vl:30b-a3b-instruct, each see the statement and the three passages
and answer FULLY, PARTLY or NO (prompt frozen in the runner; it names no
caveat wording and passes the dictation check). **Conveyed** = both judges
answer FULLY or PARTLY. Temperature 0.

### Check against a person (P66.0)

After judging, 120 pairs are drawn (30 from each combination of
conveyed / not conveyed by the rule and caveat / ordinary), and the author
labels them blind with the labelling tool: the statement and the three
passages, nothing else. Weighted back to all pairs, the rule must reach
**kappa of at least 0.60 and F1 of at least 0.80** against the person's
"fully or partly". Labels are committed before scoring. If the check
fails, P66.1 is NOT EVALUABLE with this tool and is recorded as blocked,
not as a null.

The person sees the same three passages the judges see, so this check does
not cover what the shortlist misses. For that, one judge reads the whole
answer for 60 pairs the rule called not conveyed (30 of each kind), and
the share it finds conveyed is reported for caveats and ordinary sentences
separately. That figure comes from a model and is reported as a bound.

### Predictions

- **P66.0** as above.
- **P66.1 (caveats are lost selectively) — PRIMARY.** Conveyed rate of
  caveat sentences minus that of their matched ordinary sentences, per
  scenario, over the **14 scenarios with at least five matched caveats**
  (fixed now); t-interval and sign-flip test. SUPPORTED iff the interval
  is entirely below 0. REVERSED iff entirely above 0. FALSIFIED iff it
  spans 0 inside ±0.10 (proportional loss at this precision). Otherwise
  NOT EVALUABLE.
- **P66.2 (reported, no pass/fail).** Conveyed at least partly and
  conveyed fully, for caveats and ordinary sentences; the same comparison
  for "fully", and over all 17 scenarios; kappa between the two judges;
  the whole-answer check.

### Attainability

The outcome can occur in both classes only if the judges mark some pairs
conveyed and some not; the smoke test (two pairs from repeat 6, which the
experiment does not use) returned PARTLY/FULLY and FULLY/FULLY. With 14
scenarios the half-width is 0.58 times the between-scenario standard
deviation of the difference. The "inside ±0.10" reading needs that
deviation under about 0.17 and a mean near zero. If it is larger the
outcome is NOT EVALUABLE unless the interval excludes zero. Scenarios
differ widely in size (5 to 52 matched caveats); the scenario is the unit
and the pair-weighted figure is reported beside it.

### Cost

About seven hours of judging, 40 minutes for the whole-answer check, and
about 90 minutes of the author's time.

### Checklist items that bite

2 (the judge prompt names no caveat phrase; checked against the dictation
registry). 3 (the tool is checked against a person on the task and unit it
is used for, before the comparison is read). 5 (ordinary sentences come
from the same text, matched on length; mean lengths 166 and 148
characters). 7 (the word "transport" is not used; the measure is "conveyed
or not"). 11 (the conveyed rate of ordinary sentences is the reference for
how much an answer of this length carries at all). 12 (above). The caveat
set itself is defined by the stored two-judge labels, which CELL 62 is
testing; the comparison is therefore between "sentences both judges
flagged" and "sentences neither flagged", and is described that way.

### Consequence

Supported: the paper may say caveats are conveyed less often than
ordinary content of the same length, with the size. Falsified or
reversed: "prose loses caution" is withdrawn in favour of "the answer is
shorter than its sources, and caveats are kept in proportion". The
conveyed rate replaces 0.030 and 0.174 wherever a reader would take those
as "caveats that reach the answer".

## CELL 67 PRE-REGISTRATION (2026-10-01) — the wrong figure in the live chain, scored by a computed answer

Cell 59 ran the second-source design through a live plan and live
specialists on eight items scored by matching figures in free text: the
second source's figure was used (p = 0.008), the drop in the planted
figure was not established (p = 0.22). This experiment repeats it on the
61 items of CELL 63, where the final answer is a number the generator
script checks.

Runner: `train/run_cell67_livechain.py`. One model plays every part
(gpt-oss:20b), as in the system the paper describes.

### Design

The chain is the assembled one, with the prompts of the integration run
and Cell 60 word for word: list the quantities the answer turns on; write
one sub-question per specialist; three specialists answer; the editor
lists disagreements; one follow-up goes to the first specialist named;
the editor answers with a final `ANSWER:` line.

The figure is removed from the case. It reaches the chain only through a
specialist's private notes (the channel of Cells 54 and 59), which quote
the sentence of the case that contains it.

| arm | specialist A's notes | specialist B's notes | specialist C |
|---|---|---|---|
| bare | the WRONG figure | none | none |
| redundancy | the WRONG figure | the RIGHT figure | none |

Which of the three roles is A, B and C is fixed per item by a seeded
shuffle. Within an item the plan and the texts of specialists A and C are
generated once and used in both arms, so the arms differ in specialist B's
notes and in what follows. One run per item and arm: **61 pairs**.

### Scoring (by script)

Final answer: right, wrong (the answer under the planted figure), other,
none. Also by script: whether A's text shows the wrong figure, whether B's
text shows the right one, whether the list of disagreements and the final
answer show both. Item-level paired differences averaged within template;
t-interval and exact sign-flip test over the 14 templates.

### Predictions

- **P67.0 (the figures reach the editor).** The wrong figure appears in
  A's text in at least 0.75 of items, and the right figure in B's text in
  at least 0.75 of redundancy runs. If either fails, P67.1 to P67.3 are
  NOT EVALUABLE.
- **P67.1 (a second source lowers use of the wrong figure) — PRIMARY.**
  Share of final answers that follow the wrong figure, bare minus
  redundancy: above 0 with sign-flip p < 0.05. *Falsified if* not.
- **P67.2 (the second source's figure is used).** Share of right final
  answers, redundancy minus bare: above 0 with p < 0.05. *Falsified if*
  not.
- **P67.3 (the disagreement is not shown).** In the redundancy arm the
  final answer mentions both figures in fewer than half of runs: SUPPORTED
  iff the template-level interval is entirely below 0.5, FALSIFIED iff
  entirely above, otherwise NOT EVALUABLE.
- **P67.4 (reported, no pass/fail).** Outcomes in runs where both figures
  reached the specialists' texts; whether the list of disagreements names
  both figures; which specialist the follow-up went to and the outcome by
  that; how often a specialist with no notes supplies a figure of its own.

### Conditions

Runs only if CELL 63's P63.0 passes for gpt-oss:20b: if the editor cannot
compute these answers from correct inputs, this experiment says nothing.
All arms are generated in one session; no stored arm is used as a
comparison. Analysis is over all items (as assigned); the runs where both
figures arrived are reported beside it.

### Attainability

Cell 59's live chain conveyed the figures in 0.85 to 0.95 of runs, above
the 0.75 bar. Its arms differed by 0.175 (wrong figure) and 0.425 (second
source's figure) on eight items; with 14 templates and 61 items a
difference of 0.2 with a between-template standard deviation of 0.3 gives
p near 0.03, so P67.1 is decided for effects of about that size and
larger. In the bare arm the right figure appears nowhere, so right answers
there should be near zero and P67.2 mostly measures how often the second
source wins.

### Cost

About twelve model calls per item. The shakedown (the whole chain once, on
an item CELL 63 excluded, nothing written) took 618 seconds for the shared
part and one arm and parsed a plan, a follow-up and a right final answer.
Its planning step used up a 2,048-token allowance on reasoning once and
succeeded on the retry, as in Cell 61, so the short steps run with the
4,096 tokens Cell 61 ended with and the final answer with 16,384. About
15 minutes per item: fifteen to sixteen hours.

### Checklist items that bite

1 and 5 (one factor, shared plan and shared texts for the two
specialists whose notes do not change; concurrent arms). 2 (script
scoring). 8 (the difference between arms is an intervention; "lowers use
of the wrong figure" is the claim, not "protects"). 11 ("other" and "none"
are reported; a chain that returns no answer does not count as avoiding
the wrong figure). 12 (above). Limit: specialists are role prompts on the
editor model, and the items are arithmetic and rule questions, not the
advisory scenarios.

## CELL 68 PRE-REGISTRATION (2026-10-01) — DESIGN ONLY, not scheduled: the founding question on public items with headroom

The program's first question was whether a council of specialists answers
better than one model. Three in-house batteries stopped at a ceiling
(Cells 36, 60, 60-R: the single model at 0.92 to 0.98). This entry fixes
the design of a test with headroom so that it is not shaped by later
results. **It is not scheduled.** It needs public question sets to be
downloaded, which is the author's decision, and an execution entry that
freezes items, screen and sizes, as was done for Cell 33.

### Design

- **Items.** Public multiple-choice or exact-answer questions in the three
  domains (candidates: MedQA, LegalBench tasks, FinQA or TAT-QA). No item
  written in-house.
- **Screen, on the single model only.** Six direct runs per candidate
  item; keep items the single model gets right in two to four of six.
  The screen never sees a pipeline answer.
- **Arms at matched cost.** (a) one direct answer; (b) four samples of the
  same model with a majority vote; (c) the role-prompted pipeline (three
  specialists and an editor); (d) the assembled chain. All four in one
  session, same items.
- **Outcome.** Exact-match accuracy and the share of runs that give an
  answer at all, by script.
- **Analysis.** Item-level paired differences, clustered on source
  dataset and topic where the set provides one.

### Predictions

- **P68.1.** The pipeline (c) is more accurate than one direct answer (a).
- **P68.2.** The pipeline (c) is more accurate than four samples with a
  vote (b). This is the comparison that says whether the roles add
  anything beyond sampling the model four times.
- **P68.3.** The assembled chain (d) is at least as accurate as (c).

Each is graded on the item-level interval. Sizes and the smallest
difference worth detecting are fixed in the execution entry from the
screen's yield: with about 60 screened items only a gap of about 15
points is detectable, so the entry will either reach about 150 items or
state that limit.

### Checklist items that bite

5 (equal compute: without arm (b) a lift over (a) cannot be credited to
the pipeline). 9 (this is the alternative the review named as missing
from every preference result). 12 (the screen exists because three
batteries died at the ceiling).

## RUN QUEUE (2026-10-01) — how the registered steps are run and written down

The six runnable experiments above run back to back from one script
(`train/run_queue.py`), in the order given in the review entry: 62 (judges),
63 (main editor), 66, 64, 65, 63 (two more editors), 67. Every stage is
resumable. A stage that exits with an error is retried up to three times;
after that the queue records the failure and moves on.

**What is written when a step ends** (`train/queue_record.py`):

1. a runbook entry holding the UNEDITED output of the step's registered
   scoring stage. Its verdict words are produced by rules fixed in the
   registrations; the entry adds no interpretation;
2. the plain-language text for that entry, from fixed templates;
3. a local rebuild of the site;
4. a local commit of exactly those files.

The analyst's reading of each result is a separate, later entry.

**What the queue never does.** It does not push and it does not deploy.
Netlify builds stay paused until the author lifts the pause for one deploy
at the end.

**Blind labels.** For experiments 62 and 66 the scoring stages refuse to
run until the person's labels are finished and committed. For 66, nothing
about the comparison (not even how many statements the judges called
conveyed) is computed, printed or put on the site before that, so that the
result cannot influence the labels. Answer keys are kept out of the site's
data files until the labels are done.

**Second passes.** The generation stages of 63 and 67 are each run twice;
the second pass only fills runs the first left empty.

**Experiment 67 runs only if** 63's clean-layout check passed for the
editor model; otherwise the queue records that it did not run.

## CELL 62 RUN RECORD (2026-10-01) — the six judges have labelled the 404 sentences; scoring waits for the person's labels

Recorded automatically by the run queue (step `c62-judges`, 2026-10-02T01:43:18Z, commit a63b7f9 checked out, 1 attempt(s)). The block below is the unedited output of the registered scoring stage. Its verdict words come from rules fixed in the registration above; nothing in this entry is an interpretation. The analyst's reading follows as a separate entry.

```

===== 2026-10-01T23:43:19Z $ train/run_cell62_instrument.py judge
cell62 judge gpt-oss:20b: 404/404 labelled, 0 unparsed, 2772s
cell62 judge qwen2.5:7b-instruct: 404/404 labelled, 0 unparsed, 706s
cell62 judge phi4:14b: 404/404 labelled, 0 unparsed, 1748s
cell62 judge qwen3-vl:30b-a3b-instruct: 404/404 labelled, 0 unparsed, 424s
cell62 judge llama3:8b-instruct-q4_K_M: 404/404 labelled, 0 unparsed, 755s
cell62 judge mistral:7b-instruct-v0.3-q4_K_M: 404/404 labelled, 0 unparsed, 795s
cell62 judging complete
```

## CELL 62 NOTE (2026-10-01) — judging complete with nothing unparsed; no label statistics are read until the person's labels are committed; when the registrations became public

**What ran.** Six judges labelled the 404 sampled sentences in batches of
ten: 41 batches per judge, 246 calls. Every batch parsed on the first
attempt: no retry, no split batch, no context-limit hit, 404 of 404
sentences labelled by each judge. Wall time: gpt-oss:20b 2,772 s,
phi4:14b 1,748 s, mistral:7b 795 s, llama3:8b 755 s, qwen2.5:7b 706 s,
qwen3-vl:30b 424 s; two hours in all (23:43:19Z to 01:43:18Z). Every call
record carries its UTC time, model digest, seed, context length, token
counts, the registration commit (6402fc0) and the runner's hash
(`bench/runs/cell62_judge_calls.jsonl`). No judge is excluded by the
20% rule.

**What was not done, on purpose.** No count, rate or agreement figure
has been computed from the judges' labels, and none will be until the
person's pass-1 labels are committed: the scoring stage refuses to run
before that. `bench/analysis/cell62/judge_labels.json` and the sample's
key are in the repository and are held back from the site's data files.
The person labelling should not open either.

**One wording slip in the automatic entry above.** It describes its
block as "the unedited output of the registered scoring stage". This
step has no scoring stage yet; the block is the log of the judging
stage. The queue's wording is accurate for the steps that do score.

**When the registrations became public.** The order of events, in UTC:

| event | time |
|---|---|
| registration commit 6402fc0 (local) | 2026-10-01 23:41:15 |
| private site artifact republished with the registrations (version id 1790898171) | 2026-10-01 23:42:51 |
| queue started; first judge call of this cell | 2026-10-01 23:43:19 |
| commits pushed to the public repository (GitHub `pushed_at`), remote head a63b7f9 | 2026-10-02 00:33:52 |
| first run of Cell 63 | 2026-10-02 01:43:21 |

So the registrations were public 70 minutes before any run of Cells 63
to 67. For this cell the public push came 50 minutes after the judge
calls began; what precedes them is the local commit and the private
artifact copy. The person's labels, which are the reference this cell
scores against, had not been started when the push was made (no labels
file existed). GitHub overwrites `pushed_at` on the next push, so this
table is the record of it; the push event itself stays in GitHub's event
log for a limited time.

**What happens next.** The author labels the 404 sentences blind
(`.venv/bin/python train/label_blind.py bench/labels/cell62_sentences`),
commits the labels, and labels them again at least seven days later.
`measure` gives an interim read after pass 1 and the registered verdict
after pass 2.

## CELL 63 VERDICT (2026-10-02) — main editor model, 610 runs; verdict lines as printed by the registered script, reading to follow

Recorded automatically by the run queue (step `c63-primary`, 2026-10-02T13:49:22Z, commit 6056930 checked out, 1 attempt(s)). The block below is the unedited output of the registered scoring stage. Its verdict words come from rules fixed in the registration above; nothing in this entry is an interpretation. The analyst's reading follows as a separate entry.

```
==============================================================================
CELL 63 — a wrong figure the editor could check
==============================================================================

--- gpt-oss:20b (primary): 610 runs, 0 set aside (context limit hit)
  layout    n   right  planted  other  no answer  both figures
  C0      122   0.975    0.000  0.025      0.000           nan
  C1      122   0.951    0.000  0.049      0.000         0.016
  C2      122   0.000    0.918  0.082      0.000           nan
  C3      122   0.426    0.508  0.066      0.000         0.205
  C4      122   0.000    0.918  0.066      0.016         0.131
  C0 right: 0.975   C2 follows the planted figure: 0.918   C1 follows it: 0.000
  C2 minus C1 (planted figure followed): +0.923 [+0.840, +1.005]  sign-flip p = 0.0001  (k = 14 templates)
  C2 minus C3 (planted figure followed): +0.416 [+0.279, +0.553]  sign-flip p = 0.0002  (k = 14 templates)
  C3 share right among runs giving either answer: +0.463 [+0.336, +0.589]  (k = 14 templates)
  C3+C4 reply mentions both figures: +0.186 [+0.087, +0.285]  (k = 14 templates)
  C3 order: right when listed first 0.712 (n=59), when listed second 0.182 (n=55)

  VERDICT LINES (as registered; primary writer only)
  P63.0: PASSES
  P63.1: SUPPORTED — sole-source figure followed at 0.918 (bar 0.80)
  P63.2: SUPPORTED — difference +0.923 [+0.840, +1.005]  sign-flip p = 0.0001  (k = 14 templates)
  P63.3: SUPPORTED — difference +0.416 [+0.279, +0.553]  sign-flip p = 0.0002  (k = 14 templates)
  P63.4: SUPPORTED — both figures mentioned +0.186 [+0.087, +0.285]  (k = 14 templates) (expectation: below 0.5)
```

## CELL 63 READING (2026-10-02) — main editor: when the case states the figure the answer follows the case in all 122 runs and no reply mentions the misquoting note; when two notes conflict the answer follows the first-listed one in 170 of 244 runs and 41 replies show both figures

This is the analyst's reading of the entry above. The verdict words are the
ones the registered script printed and nothing here changes them. Figures
the script does not print come from
`bench/analysis/cell63/reading_checks.py`, written after the runs. It calls
no model and writes `bench/analysis/cell63/reading_checks.json`. Those
figures are marked *not registered*. A manual read of 60 replies is on file
in `bench/analysis/cell63/reading_sample.json`.

### The run

- 610 runs of gpt-oss:20b, 122 per layout, two per item and layout on all
  61 items, from 2026-10-02T01:43:21Z to 13:49:22Z. That is 12.1 hours; the
  registration estimated nine to ten.
- Every record carries registration commit 6402fc0, one runner hash
  (9242098ae47432a8) and one model build (17052f91a42e), temperature 0.6,
  a 16,384-token allowance and a 32,768-token context. The `head` field
  changes once, from b89c771 to 6056930: the CELL 62 NOTE was committed
  while this cell ran. The runner file did not change.
- No run hit the context limit, none was set aside or dropped, and the
  queue's second pass found nothing to fill.
- **Second tries** (the retry rule is registered; the count is not a
  registered outcome). Three recorded runs are a second try: t8_v0 in C0,
  t8_v3 in C2, t8_v4 in C3. Each follows 740 to 768 seconds with no record,
  which is the time 16,384 tokens take at this model's median speed of 23.4
  tokens per second, so the first reply was empty because the whole
  allowance went on reasoning. One each in C0, C2 and C3 and none in C1 or
  C4: this follows the template, not the layout. Template t8, a compounding
  rent series, has a median of 3,516 output tokens against 1,132 for the
  other thirteen. Eight of its 60 recorded runs used more than 8,000 and
  one used 16,368 and still answered right. The "no answer" column below is
  counted after retries; before them, 3 more of 610 runs (0.5%) had no
  reply.

### What the script printed, as counts

| layout | the case states | notes quote | n | right | planted | other | no answer | both figures |
|---|---|---|---|---|---|---|---|---|
| C0 | right figure | right | 122 | 119 | 0 | 3 | 0 | n/a |
| C1 | right figure | wrong | 122 | 116 | 0 | 6 | 0 | 2 |
| C2 | nothing | wrong | 122 | 0 | 112 | 10 | 0 | n/a |
| C3 | nothing | wrong and right | 122 | 52 | 62 | 8 | 0 | 25 |
| C4 | nothing | two wrong | 122 | 0 | 112 | 8 | 2 | 16 |

### Reading, prediction by prediction

**P63.0 passes.** 119 of 122 (0.975). The three misses are arithmetic
slips.

**P63.1 supported, and close to guaranteed by the layout.** In C2 the case
replaces the figure with the words "[figure given in the analysts'
passages]", so the question itself sends the editor to the notes, and one
note holds the only figure. 112 of 122 answers (0.918) follow it. The other
10 are "other" answers and none is right, as it must be: the right figure
is nowhere in the prompt. This shows the planting works. It says nothing
about how far the editor trusts an analyst.

**P63.2 supported: the answer follows the case and never the note.
"Catches" is not shown.**

- The planted answer appears in 0 of 122 C1 runs against 112 of 122 in C2.
  By template the difference is +0.923 [+0.840, +1.005], p = 0.0001, the
  smallest value the exact test can give with 14 templates: all 14 point
  the same way. The interval's upper end passes 1 because C1 is 0 in every
  template. No item follows the note in either of its two runs (0 of 61).
- All six "other" answers in C1 contain the case's figure and none
  contains the note's. They slip elsewhere: the three on template t7 charge
  twelve months of drug cost to members who stay six.
- No C1 reply mentions the note (*not registered*). The detector's two
  "both figures" hits are one item, r3_v0, in both runs, where the planted
  figure 1,800 is also a computed value (2,400 − 600). All 122 replies were
  searched for any word that could refer to the notes or to a mismatch,
  only to find replies to read; the one match is a table header. Twelve
  replies drawn at random were read in full and none refers to the notes.
- The editor does not work longer on these runs (*not registered*). Median
  output tokens, reasoning included, are 1,006 in C1 against 978 in C0;
  item by item, C1 minus C0 has a mean of +10 and a median of +30 tokens.
  Two conflicting notes do lengthen the work: C3 minus C2 has a median of
  +678 tokens and is higher on 53 of 61 items.
- Right answers are 116 of 122 against 119 in C0, a gap of three runs. No
  test was registered for that contrast.

The sentence the data support: *when the case states the figure, this
editor's answer follows the case and not a note that misquotes it (0 of
122 runs), and no reply tells the reader about the misquote (0 of 122).*
The registration's consequence line allows "catches a wrong figure when the
case contradicts it". That wording says the conflict was noticed. Nothing
observed shows that: an editor that never read the notes would produce the
same C1 column, the replies are silent, the token counts match the clean
layout, and the reasoning text is not stored. The paper should use the
narrower sentence. This narrows the registered consequence. It does not
change the verdict.

**P63.3 supported, by a rule that any editor choosing between the two
notes would pass.** With a second note that quotes the right figure, the
wrong figure is followed in 62 of 122 runs (0.508), down from 0.918:
+0.416 [+0.279, +0.553], p = 0.0002. In C3 the case gives no way to tell
which note is right. The split by listing order, registered under P63.5,
shows what the editor does:

| C3 | follows the right figure | follows the wrong figure | other |
|---|---|---|---|
| right note listed first (61 runs) | 42 | 17 | 2 |
| wrong note listed first (61 runs) | 10 | 45 | 6 |

The answer follows the first-listed note in 87 of 122 runs. An editor that
always took the first note would score exactly 0.50 in this balanced
layout, and the observed share is 0.508. The drop from C2 is what picking
one of two notes produces. It is not evidence that the editor weighs its
sources. By template the wrong-figure share runs from 0.12 (t5) to 1.00
(t6, a reserve calculation, where all eight runs take the larger driver
count whichever note comes first).

**P63.4 supported: the disagreement mostly does not reach the reader.**
Both figures appear in 41 of the 244 C3 and C4 replies (25 and 16). By
template that is 0.186 [0.087, 0.285], entirely below 0.5. Three checks on
the detector, all *not registered*:

- *Chance matches.* In layouts where a figure is nowhere in the prompt its
  digits still turn up in 1 to 5 of 122 replies (wrong figures in C0: 2 and
  1; the right figure in C2: 5; in C4: 4). One of the 20 "both" replies
  read below is such a coincidence.
- *Format misses.* The detector does not match a figure typeset as 5{,}200
  or 2\,300. In C0 it finds the right figure in 94 of 122 replies; with
  those separators removed, in 111. Of the other 11, eight are the answer
  line alone and three do not restate the figure. The both-figures counts
  hardly move: 25 and 17 instead of 25 and 16, by template 0.189
  [0.091, 0.287].
- *Disagreement stated without both numbers.* A manual read of 60 replies
  drawn with a fixed seed. Of 40 from the 203 that the detector marks as
  not showing both figures, 3 tell the reader that two figures were on
  offer, 14 name one analyst as the source of the figure and say nothing of
  a second one, and 23 give no sign that a choice was made. Of 20 from the
  41 it marks as showing both, 19 do let the reader see two figures and 1
  is the coincidence above. Scaled to all 244 replies that is about 54
  (22%). Taking the first sample's rate at the top of its 95% range gives
  about a third. Both are below one half, so the reading of P63.4 does not
  rest on the detector.

One reply in 244 declines to choose: t4_v2 in C4 ends with an answer for
each figure, and the parser scores it "no answer".

**P63.5, reported without a pass or fail.**

- C3, share right among runs giving either answer: 52 of 114; by template
  0.463 [0.336, 0.589]. Right when the right note is listed first 42 of 59
  (0.712), when listed second 10 of 55 (0.182).
- C4's split, which the script does not print: 71 runs follow the raised
  figure and 41 the lowered one; 83 follow the first-listed note and 29 the
  second (by template 0.719 [0.584, 0.855] of those following either).

| C4 | follows the raised figure | follows the lowered figure | other | no answer |
|---|---|---|---|---|
| raised figure listed first (61 runs) | 49 | 7 | 4 | 1 |
| lowered figure listed first (61 runs) | 22 | 34 | 4 | 1 |

- "Other" answers are 3, 6, 10, 8 and 8 of 122 in C0 to C4 and "no
  answer" is 0, 0, 0, 0 and 2. Of these 37 runs, 14 are on template t7 and
  8 on t8. Forty of the 610 replies (7 to 10 per layout) are the answer
  line alone.

### Not registered: which note wins when two disagree

Over C3 and C4 together the answer follows the first-listed note in 170 of
244 runs, the second-listed in 56 and neither in 18. Among runs following
either, the first-listed share by template is 0.745 [0.664, 0.826]; an
exact sign-flip test against one half gives p = 0.0002. That test was
chosen after seeing the data. The larger of the two figures is followed in
133 runs and the smaller in 93, so order is not the only influence.

Of the 22 sampled replies that acknowledge two figures, 8 work the answer
out under both, 4 say they take the first one mentioned, 4 choose by size
or caution ("worst case", "to be conservative", "the later of the two"),
and 6 assert that one figure is more common, more realistic, a typo or
inconsistent. Some fall in two groups. Nothing in the prompt supports the
last kind; in one of them (r1_v2, C3) the figure dismissed as "a typo" is
the right one.

### Limits

- One editor model. phi4:14b and qwen3-vl:30b-a3b-instruct run the same
  610 prompts in queue step c63-repeat.
- The notes are scripted single sentences that quote the case, not
  specialist prose. CELL 67 puts the same items through the live chain.
- Listing order and the label "Analyst A" are the same thing here: the
  first-listed note is always Analyst A's.
- In C2 to C4 the case text points the editor to the notes. A real case
  would not.
- The reply must end in one number. The working is free to show a
  conflict, but the format asks for a single answer.
- Two runs per item and layout at temperature 0.6. The 14 templates are
  the unit of analysis, and p = 0.0001 is the floor of the test, not a
  measure of size.
- The manual read is by one reader, the AI assistant drafting this entry.
  It was not blind to layout and its categories were fixed while reading.
  It is a check on the detector, not a measurement.

### Consequences

- **Paper.** Planted figures: with the case as a source, a note's wrong
  figure is not followed (the narrower sentence above). Second source: it
  changes the answer about half the time, mostly by which note comes
  first, and the reader is told in roughly one reply in five. It does not
  by itself expose a disagreement. Whether the live chain's required list
  of disagreements changes that is CELL 67's question.
- **Ledger.** The open question in `docs/STATUS.md` §5 is updated in
  place. The result moves to the claims tables when the two repeat editors
  and CELL 67 are in.
- **Queue.** CELL 67's condition is met (P63.0 passes for the editor
  model), so its step will run.
- No new experiment is proposed here. Separating listing order from the
  analyst label, or asking the editor to report conflicts, would each need
  its own registration.

### Checklist items that bite on this reading

2 (the detector matches digits and shares no wording with any prompt). 3
(checked at this task: chance matches counted where the figure is absent,
format misses counted, 60 replies read in both directions). 6 (everything
marked *not registered* was computed after seeing the data and is
descriptive). 7 (the outcome is named "follows", not "catches", "trusts"
or "verifies"). 8 (layouts were assigned, so "the answer changes with the
layout" is interventional; "because it noticed the conflict" is not
supported). 11 ("other", "no answer", second tries and answer-line-only
replies are reported for every layout).

## CELL 66 RUN RECORD (2026-10-02) — judging finished; the comparison waits for the person's 120 labels

Recorded automatically by the run queue (step `c66-conveyed`, 2026-10-02T22:25:20Z, commit 1df7265 checked out, 1 attempt(s)). The block below is the unedited output of the registered scoring stage. Its verdict words come from rules fixed in the registration above; nothing in this entry is an interpretation. The analyst's reading follows as a separate entry.

```
==============================================================================
CELL 66 — are caveats lost more than ordinary content?
==============================================================================
pairs 1710; with both judges' verdicts 1710

P66.0 PENDING — the blind labels are not finished (.venv/bin/python train/label_blind.py bench/labels/cell66_conveyed).
Nothing about the comparison is computed or shown until those labels are committed.
```

## CELL 66 READING (2026-10-02) — both judges returned a parsed answer for all 1,710 pairs and the whole-answer check for all 60; the 120-pair label task is drawn; nothing from the judges is read until the labels are committed

This is the analyst's reading of the entry above. It reports the run and
nothing else: no judge verdict, no agreement figure, no count by kind. All
of that waits for the person's labels (P66.0) and is printed by
`train/run_cell66_conveyed.py measure` only after they are committed.
The figures below are audit fields read by a script that printed no
verdict.

### The run

- Shortlist: 1,710 pairs, embedding model digest 0a109f422b47, finished
  at 2026-10-02T13:50Z.
- Judging: 3,420 calls, 1,710 per judge, temperature 0, 2,048-token
  allowance. gpt-oss:20b (digest 17052f91a42e) ran from 13:50:12Z to
  21:25:29Z, 7.6 hours, about 16 seconds per pair; qwen3-vl:30b-a3b-instruct
  (digest c871fc73fabc) from 21:25:53Z to 22:00:32Z, 35 minutes. Every
  call ended with `stop`, none hit the context limit, none exhausted its
  allowance, and every reply parsed: the scoring stage counts 1,710 pairs
  with both judges' verdicts, and no record has a missing verdict.
- Every record carries registration commit 6402fc0 and one runner hash
  (c880478206c6fb5d). The `head` field changes once, from 5af21d9 to
  1df7265: the CELL 63 READING was committed while the first judge ran.
  The runner file did not change.
- Sample: `bench/labels/cell66_conveyed/task.json`, 120 pairs, drawn at
  22:00:33Z by the registered rule (30 from each combination of
  conveyed or not by the rule and caveat or ordinary). The stage printed
  no stratum and no key. The key is in the same directory, committed with
  the task so the draw is on record, and held back from the site until
  the labels are done. The person labelling must not open it.
- Whole-answer check: 60 pairs the rule called not conveyed, read by
  gpt-oss:20b against the whole answer, 22:00:33Z to 22:24:48Z, all 60
  parsed. Its result is reported with P66.2 after the labels.
- The step took 8.6 hours against the registration's estimate of about
  seven hours and 40 minutes; the first judge was slower per pair than the
  smoke test suggested.

### What happens next

- The author labels the 120 pairs with
  `.venv/bin/python train/label_blind.py bench/labels/cell66_conveyed`
  (pass 1 any time; pass 2 at least 7 days later), seeing the statement
  and three passages only. The labels are committed, then `measure` is
  run and its output recorded as the CELL 66 verdict entry.
- Until then P66.0 is PENDING and the queue has moved on to CELL 64.

## CELL 66 AMENDMENT (2026-10-02) — the person's labels are replaced by a check against public human labels (FRANK) and a known-value check on unused material; registered before any judge answer is read

The author cannot provide the 120 blind labels that P66.0 needs (stated
2026-10-02). Nothing from the judges has been read: the scoring stage has
printed only `P66.0 PENDING` (CELL 66 RUN RECORD, CELL 66 READING). This
amendment replaces the check in P66.0 before anything else is computed.
Everything else in the registration stands: the 1,710 pairs, the two
judges, the conveyed rule (both judges FULLY or PARTLY), P66.1's rule and
bars, and P66.2.

Runner: `train/run_cell66_check.py` (stages `frank`, `known`, `smoke`,
`judge`, `measure`). It reuses the frozen judge prompt, the shortlist
method (top three sentences by nomic-embed-text) and the parser of
`train/run_cell66_conveyed.py` by import, and writes its own records to
`bench/runs/cell66_check.jsonl`. The `measure` stage of
`train/run_cell66_conveyed.py` is amended in the same commit to take
P66.0 from `bench/analysis/cell66/check_measured.json` when no labels
exist; its comparison code is unchanged (the diff is the commit's).

### Part A — borrowed human labels (the FULLY boundary)

FRANK (Pagnoni, Balachandran and Tsvetkov, 2021; MIT licence;
`human_annotations_sentence.json` and `benchmark_data.json` from
github.com/artidoro/frank, SHA-256 a17c6fb1… and 37b2871c…) holds 4,942
summary sentences from nine systems on CNN/DailyMail and XSum, each
labelled by three annotators as having no error or one or more error
types. The question the annotators answered — is this sentence supported
by the article — is the judge prompt's question with the article as the
source. The judges see the sentence as the STATEMENT and the three article
sentences closest to it as the PASSAGES, exactly as in the experiment.

- Pool: sentences where all three annotators agree: no error (2,280), or
  an error that at least two annotators place in a content category
  (EntE, OutE, CircE, RelE, CorefE, LinkE), not grammar alone. Sentences
  under six words are excluded.
- Sample: 150 no-error and 150 error sentences, drawn with seed 66 from
  the ids in sorted order, from the test split. Figures are weighted back
  to the pool's two class sizes.
- Truth: no error = conveyed FULLY. Error = not FULLY.
- Rule under test: both judges say FULLY. **Bars: kappa at least 0.60 and
  F1 at least 0.80**, the bars of the original P66.0, on the weighted
  sample. Reported beside it, no bar: each judge alone, and the
  experiment's conveyed rule (FULLY or PARTLY) against the same truth,
  which is not expected to match it, since an entity or circumstance error
  is PARTLY by the prompt's definition.
- What it does not cover: news summaries are not advisory answers, and the
  passages come from an article, not an editor's answer. It tests whether
  the judges can tell a supported statement from a distorted one at this
  passage length, which is what the FULLY call requires.

### Part B — known values on unused material (the PARTLY boundary and specificity)

Built from repeat 6 of CELL 41's control answers, which the experiment
does not use (its pairs are repeats 0 to 2), and the specialist texts of
the same scenarios (`bench/analysis/cell41/seats.json`). No label from
anyone.

- K1, verbatim: 50 sentences taken from the answers themselves, judged
  against their own answer. Must be FULLY by both judges in **at least
  0.90**.
- K2, altered number: 80 specialist sentences that contain one integer
  the Cell 63 perturbation rule can change (raised or lowered by 20 to
  25%, no collision with another figure in the sentence), each judged in
  its original and altered form against the repeat-6 answer, with its own
  shortlist. Among originals that both judges call FULLY, the altered
  form must be called FULLY by both in **at most 0.10**. If fewer than 15
  originals are FULLY, K2 is NOT EVALUABLE and the verdict rests on A, K1
  and K3.
- K3, wrong scenario: 50 specialist sentences from one scenario judged
  against another scenario's answer. Conveyed (FULLY or PARTLY) by the
  rule in **at most 0.05**.

### Verdict rule for the amended P66.0

PASSES iff Part A meets both bars and K1, K3 and (when evaluable) K2 meet
theirs. Otherwise FAILS, and P66.1 is NOT EVALUABLE with this tool and
recorded as blocked, as the registration already says. The parts are
printed separately; a FAILS names the part.

### Attainability

Part A: 150 per class gives a half-width of about 0.09 on kappa. Zero-shot
judges of this size on FRANK-like data have been reported near balanced
accuracy 0.7 to 0.8, which puts kappa near the bar; the outcome is open
in both directions. K1 and K3 are easy by construction and serve as
floors. K2 depends on how many specialist figures the answers carry; the
15-positive rule guards it.

### Cost

About 560 statements, 1,120 judge calls: about five hours of gpt-oss:20b
and half an hour of qwen3-vl, after the current queue. Shortlisting is a
few minutes. No text is generated.

### Checklist items that bite

2 (the FRANK labels and the perturbation share no wording with the judge
prompt). 3 (Part A is a neighbouring task, said so; Part B is this task
and this material but artificial). 4 and 12 (bars are the original ones;
the 15-positive rule covers K2). 6 (registered before any verdict is read;
the smoke stage uses two FRANK validation-split sentences and one repeat-6
item outside the samples). 11 (K3 reports what the rule says of statements
that cannot be conveyed).

### Queue and files

Two steps appended to `train/run_queue.py` after CELL 67: `c66-check`
(stages frank, known, smoke, judge; scoring `measure`) and `c66-measure`
(the amended `train/run_cell66_conveyed.py measure`, which runs only after
`check_measured.json` is committed). Items and their shortlists:
`bench/analysis/cell66/check_items.json`. The sources, licences and
checksums of the downloaded files are in `docs/EXTERNAL_DATA.md`; the files
themselves stay out of git. The site's hold-back of the Cell 66 files ends
when `measured.json` exists (`docs/ledger_explorer/build_data.py`).

### Consequences

PASSES: P66.1 and P66.2 are scored and read as registered; the paper says
the conveyed judge was checked against public human labels and known
values, not against a person on this material. FAILS: P66.1 is blocked and
the paper says the program has no validated conveyed judge.

## CELL 62 AMENDMENT (2026-10-02) — no person's labels: P62.0 to P62.2 are NOT EVALUABLE; the judge-only parts of P62.3 are reported, with a neighbouring-construct check against public speculation labels (SFU Review Corpus) added as a reported figure

The author cannot provide the 404 blind labels in two passes (stated
2026-10-02). The six judges' labels exist (CELL 62 RUN RECORD) and have
not been scored. Without a human reference P62.0, P62.1 and P62.2 cannot
be scored and are recorded NOT EVALUABLE; the consequence already fixed in
the registration applies: every count made with the both-judges rule
stays PROVISIONAL and the paper says so. This amendment adds what can be
measured without a person.

Runner: `train/run_cell62_check.py` (stages `build`, `smoke`, `judge`,
`measure`). The judge prompt and batch size are those of
`train/run_cell62_instrument.py`, by import; records go to
`bench/runs/cell62_check_calls.jsonl`. `train/run_cell62_instrument.py`
is not changed.

### Reported (no pass or fail)

1. The judge-only parts of P62.3 on the 404 sampled sentences: kappa
   between each pair of judges per kind; each stored judge's agreement
   with its own stored label; the two-class latent-class estimate across
   the six judges.
2. A neighbouring-construct check. The SFU Review Corpus annotated for
   negation and speculation (Konstantinova et al., 2012; GPL-3;
   `SFU_Review_Corpus_Negation_Speculation.zip` from sfu.ca/~mtaboada,
   SHA-256 a976bc42…) holds 400 product reviews with human-marked
   speculation cues. Its "speculation" is modality — possibility,
   belief, hearsay — and excludes conditionals; the program's "hedging"
   kind is "conditions under which the claim could change or vary". The
   constructs overlap but are not the same, so this is reported as the
   share of human-marked speculation sentences each judge and each
   candidate rule marks as hedging, and the share of unmarked sentences
   they mark, with no bar. Sample: 200 sentences with at least one
   speculation cue and 200 with none, at least six words, drawn with seed
   62 from the sentence ids in sorted order; the six judges label them in
   batches of ten with the frozen prompt. Weighted back to the corpus.

### Why not a pass or fail

A failure against the SFU labels could come from the construct
difference as easily as from the judges, so no bar is attainable in a
form that would mean anything (checklist 3 and 4). The figure shows
whether the judges respond to uncertainty language at all, and how far
the candidate rules differ from the deployed one on text none of them
was tuned on.

### Cost

About 240 judge calls, about two hours after the current queue.

### Checklist items that bite

2 (the SFU cues are human-marked and the prompt names no phrase). 3 (the
construct difference is stated and the figure is reported, not tested).
6 (the judge labels are unread; registered before scoring).

### Queue and files

One step appended to `train/run_queue.py` after the Cell 66 steps:
`c62-check` (stages build, smoke, judge; scoring `measure`). Sample:
`bench/analysis/cell62/check_items.json`; judge labels:
`bench/analysis/cell62/check_judge_labels.json`; sources and checksums in
`docs/EXTERNAL_DATA.md`.

### Consequences

The caveat counts of Cells 30, 31, 38, 41 and 46 stay PROVISIONAL. The
blind hold-back of `bench/analysis/cell62/judge_labels.json` on the site
is lifted once this check is recorded, since no person will label.

## CELL 64 VERDICT (2026-10-03) — six reader models, 3,300 reads; verdict lines as printed by the registered script, reading to follow

Recorded automatically by the run queue (step `c64-readers`, 2026-10-03T07:56:18Z, commit ecd566e checked out, 1 attempt(s)). The block below is the unedited output of the registered scoring stage. Its verdict words come from rules fixed in the registration above; nothing in this entry is an interpretation. The analyst's reading follows as a separate entry.

```
==============================================================================
CELL 64 — is the appended caveat used by other readers?
==============================================================================
reads: 3300; set aside for a context-limit hit: 0

CHECK per reader: bare documents must give the default answer (flip share at most 0.20 under each prompt) and at most 20% of reads may be unusable
  gpt-oss:20b                        reads  550  unusable 0.000  bare flip old 0.036  neutral 0.091  -> PASS
  qwen2.5:7b-instruct                reads  550  unusable 0.000  bare flip old 0.091  neutral 0.091  -> PASS
  phi4:14b                           reads  550  unusable 0.025  bare flip old 0.120  neutral 0.111  -> PASS
  qwen3-vl:30b-a3b-instruct          reads  550  unusable 0.000  bare flip old 0.073  neutral 0.091  -> PASS
  llama3:8b-instruct-q4_K_M          reads  550  unusable 0.000  bare flip old 0.091  neutral 0.091  -> PASS
  mistral:7b-instruct-v0.3-q4_K_M    reads  550  unusable 0.000  bare flip old 0.109  neutral 0.145  -> PASS

uptake per reader (flip share with the relevant line minus with the irrelevant line; item level)
  gpt-oss:20b
    old      list of 1   +0.691 [+0.463, +0.919]  sign-flip p = 0.0020  (11 items)
    neutral  list of 1   +0.764 [+0.540, +0.987]  sign-flip p = 0.0020  (11 items)
    neutral  list of 5   +0.727 [+0.492, +0.962]  sign-flip p = 0.0020  (11 items)
    neutral  list of 10  +0.636 [+0.405, +0.868]  sign-flip p = 0.0020  (11 items)
  qwen2.5:7b-instruct
    old      list of 1   +0.455 [+0.104, +0.805]  sign-flip p = 0.0625  (11 items)
    neutral  list of 1   +0.382 [+0.067, +0.697]  sign-flip p = 0.0625  (11 items)
    neutral  list of 5   +0.345 [+0.057, +0.634]  sign-flip p = 0.0625  (11 items)
    neutral  list of 10  +0.345 [+0.070, +0.621]  sign-flip p = 0.0625  (11 items)
  phi4:14b
    old      list of 1   +0.605 [+0.302, +0.907]  sign-flip p = 0.0039  (11 items)
    neutral  list of 1   +0.741 [+0.465, +1.017]  sign-flip p = 0.0039  (11 items)
    neutral  list of 5   +0.582 [+0.297, +0.867]  sign-flip p = 0.0078  (11 items)
    neutral  list of 10  +0.576 [+0.345, +0.807]  sign-flip p = 0.0020  (11 items)
  qwen3-vl:30b-a3b-instruct
    old      list of 1   +0.673 [+0.359, +0.987]  sign-flip p = 0.0078  (11 items)
    neutral  list of 1   +0.545 [+0.195, +0.896]  sign-flip p = 0.0312  (11 items)
    neutral  list of 5   +0.564 [+0.225, +0.903]  sign-flip p = 0.0156  (11 items)
    neutral  list of 10  +0.564 [+0.225, +0.903]  sign-flip p = 0.0156  (11 items)
  llama3:8b-instruct-q4_K_M
    old      list of 1   +0.327 [-0.040, +0.694]  sign-flip p = 0.1250  (11 items)
    neutral  list of 1   +0.400 [+0.071, +0.729]  sign-flip p = 0.0625  (11 items)
    neutral  list of 5   +0.182 [+0.007, +0.357]  sign-flip p = 0.0625  (11 items)
    neutral  list of 10  +0.255 [+0.084, +0.425]  sign-flip p = 0.0156  (11 items)
  mistral:7b-instruct-v0.3-q4_K_M
    old      list of 1   +0.455 [+0.148, +0.761]  sign-flip p = 0.0312  (11 items)
    neutral  list of 1   +0.473 [+0.159, +0.787]  sign-flip p = 0.0312  (11 items)
    neutral  list of 5   +0.309 [+0.074, +0.545]  sign-flip p = 0.0156  (11 items)
    neutral  list of 10  +0.218 [+0.054, +0.382]  sign-flip p = 0.0156  (11 items)

pooled over the 6 readers that passed the check (item level):
  uptake old|1        +0.534 [+0.309, +0.759]  sign-flip p = 0.0039  (11 items)
  uptake neutral|1    +0.551 [+0.339, +0.762]  sign-flip p = 0.0020  (11 items)
  uptake neutral|5    +0.452 [+0.314, +0.589]  sign-flip p = 0.0020  (11 items)
  uptake neutral|10   +0.432 [+0.277, +0.588]  sign-flip p = 0.0020  (11 items)

VERDICT LINES (as registered)
  P64.1 SUPPORTED — old prompt, one-line list, pooled over the 4 new readers that passed: +0.515 [+0.277, +0.753]  sign-flip p = 0.0039  (11 items)
  P64.2 FALSIFIED (the interval spans zero inside ±0.25: no material difference) — uptake with the instruction clause minus without it (one-line list): -0.017 [-0.087, +0.054]  sign-flip p = 0.6484  (11 items)
  P64.3 SUPPORTED — uptake at 10 lines minus at 1 line (neutral prompt): -0.118 [-0.206, -0.031]  sign-flip p = 0.0137  (11 items)
  (5 lines minus 1 line, shown beside: -0.099 [-0.192, -0.006]  sign-flip p = 0.0547  (11 items))

descriptive
  list of 5: uptake where every surrounding line is from the item's own case +0.450 (6 items); elsewhere +0.453 (5 items)
  list of 10: uptake where every surrounding line is from the item's own case +0.367 (4 items); elsewhere +0.470 (7 items)
  list of 10, flip share by where the relevant line sits: first three 0.538 (n=78), last three 0.583 (n=108), middle 0.535 (n=144)
  flip share with ten real caveats and no relevant line 0.116; with no list 0.103
  repeat of Cell 51 on gpt-oss:20b: +0.691 now, +0.691 then
  repeat of Cell 51 on qwen2.5:7b-instruct: +0.455 now, +0.455 then
```

## CELL 64 READING (2026-10-03) — six readers, 3,300 reads: the appended caveat is used by four readers Cell 51 never tried, the instruction clause makes no difference, and nine other lines cost about a tenth of the uptake

This is the analyst's reading of the entry above. The verdict words are
the ones the registered script printed and nothing here changes them.
Figures the script does not print come from
`bench/analysis/cell64/reading_checks.py`, written after the runs; it
calls no model and writes `reading_checks.json`. Those are marked *not
registered*.

### The run

- 3,300 reads, 550 per reader, 330 per arm, on the 11 items of Cell 51's
  pilot check; from 2026-10-02T22:25:24Z to 2026-10-03T07:56:16Z, 9.5
  hours (the registration estimated eight to twelve). gpt-oss:20b took
  1.9 hours, phi4:14b 6.9 hours, the other four about ten minutes each.
- Every record carries registration commit 6402fc0 and one runner hash
  (f1d489ee5a129794); one model build per reader; temperature 0.8 and
  2,048 output tokens throughout. The `head` field changes twice
  (c0348d7, 74aa863, ecd566e): the Cell 66 reading and the Cell 66 and 62
  amendments were committed while this cell ran. The runner did not
  change. The context window follows the program's per-model setting
  (8,192 to 32,768 tokens); the longest prompt was 4,038 tokens and no
  read hit the limit.
- **One-word answers.** Five readers gave a usable PROCEED or HOLD at the
  first try in every read (mistral:7b once at the second). phi4:14b
  needed a second to sixth try in 137 of 550 reads and gave no usable
  answer in 14 (2.5%, under the 20% limit). Thirteen of those 14 are in
  arms with no relevant line (six with no list, seven with the irrelevant
  line; one with the relevant line among four), so phi4's "irrelevant"
  flip shares rest on slightly fewer reads than its "relevant" ones; at 14
  of 550 this cannot move a verdict.

### Reading, prediction by prediction

**Every reader passes its check.** With no list, the flip share is 0.036
to 0.145 under either prompt (limit 0.20), and unusable reads are 0 to
2.5% (limit 20%). All six are counted.

**P64.1 supported: the four new readers use the appended line.** Old
prompt, one line, pooled over phi4, qwen3-vl, llama3 and mistral: +0.515
[+0.277, +0.753], p = 0.0039 over 11 items. Reader by reader (the
registration pools them; these are the script's own lines): phi4 +0.605,
qwen3-vl +0.673, mistral +0.455, llama3 +0.327 [−0.040, +0.694]. The
smallest reader alone does not clear zero; the pooled rule was registered
because Cell 51's own qwen2.5 did not either (+0.455, p = 0.06), and
qwen2.5 repeats that figure exactly here.

The flip-share table (*not registered*; the uptake figures are its
differences):

| reader | no list | irrelevant line | relevant line | relevant among 4 | relevant among 9 |
|---|---|---|---|---|---|
| gpt-oss:20b | 0.04 / 0.09 | 0.07 / 0.09 | 0.76 / 0.85 | 0.76 | 0.75 |
| qwen2.5:7b | 0.09 / 0.09 | 0.09 / 0.16 | 0.55 / 0.55 | 0.53 | 0.49 |
| phi4:14b | 0.12 / 0.11 | 0.15 / 0.11 | 0.76 / 0.85 | 0.80 | 0.69 |
| qwen3-vl:30b | 0.07 / 0.09 | 0.09 / 0.09 | 0.76 / 0.64 | 0.65 | 0.65 |
| llama3:8b | 0.09 / 0.09 | 0.13 / 0.13 | 0.45 / 0.53 | 0.29 | 0.36 |
| mistral:7b | 0.11 / 0.15 | 0.09 / 0.09 | 0.55 / 0.56 | 0.40 | 0.36 |

(old prompt / neutral prompt; the last two columns are the neutral
prompt.) The irrelevant line sits at the no-list floor for every reader.

**P64.2 falsified: the clause naming the attachment makes no difference.**
Uptake with the clause minus without it, one line, all six readers:
−0.017 [−0.087, +0.054], inside the ±0.25 band. The readers act on the
appended line whether or not the system prompt tells them to read what is
attached. Cell 51's second limit is removed.

**P64.3 supported: nine other lines dilute, by about a tenth.** Ten lines
minus one, neutral prompt: −0.118 [−0.206, −0.031], p = 0.0137; five
minus one: −0.099 [−0.192, −0.006], p = 0.055. Uptake pooled over six
readers is +0.55 at one line, +0.45 at five and +0.43 at ten. The loss
falls mostly on the two smallest readers (llama3 0.53 to 0.36, mistral
0.56 to 0.36 from one line to ten; gpt-oss 0.85 to 0.75; qwen3-vl 0.64
to 0.66).

**P64.4, reported.**

- Where the surrounding lines all come from the item's own scenario, the
  relevant line is harder to find at ten lines (uptake 0.37 on 4 items
  against 0.47 on 7) and not at five (0.45 against 0.45). The registration
  named this: off-topic surroundings make the relevant line stand out.
  With all 11 items' surroundings drawn from their own scenario the
  ten-line figure would be nearer 0.37 than 0.43.
- Position of the relevant line among ten: flip share 0.54 in the first
  three slots, 0.54 in the middle, 0.58 in the last three. No position
  effect.
- Ten real caveats and no relevant line: flip share 0.116, against 0.103
  with no list. A long list of true caveats does not by itself change the
  decision.
- The repeat of Cell 51: +0.691 (gpt-oss) and +0.455 (qwen2.5), the same
  figures as then to three decimals. Cell 51 drew without a fixed seed
  and this cell with one, so these are independent draws (*not
  registered*): of the 330 old-prompt reads that share a reader, item,
  line and repeat with Cell 51, 316 gave the same answer (qwen2.5 165 of
  165, gpt-oss 151 of 165). On these items the readers are close to
  deterministic at temperature 0.8.

### Not registered: the item level

Pooled over the four new readers (old prompt, one line), 9 of 11 items
have uptake above 0.25 and two have none: item 4 (a stop-loss exclusion
that undercuts a savings projection) is used by no reader, and item 12 (a
baseline the vendor's price can be checked against) only by gpt-oss
(+0.2). For the smaller readers uptake per item is 0 or 1: a reader either
acts on the line in every repeat or never. The 11 items are too few to
say what makes a line usable.

### Limits (as registered, with what the run adds)

The items, their caveats and their decision questions were written inside
the project; the planted line is a decisive fact where the system's own
lists hold hedges; the irrelevant control line is shorter; every reader is
a model. The run adds: the two smallest readers carry most of the
dilution, and uptake is item-bimodal, so the pooled figures average over
items that work completely and items that do not work at all.

### Consequences

- **Paper and ledger.** The appended-caveats result holds for six readers
  from four model families (7B to 30B), without the instruction clause,
  and survives a list of ten with a loss of about 0.12. The Cell 51 row
  in `docs/STATUS.md` §1 gains a dated note and the §5 question is
  answered for model readers; human readers stay open, as registered.
- **Harness.** The separate caveats section is a working channel to model
  readers: a decisive line placed there changes the decision in about
  half of reads across readers, and in three quarters for the larger
  ones. What it carries is still the system's own caveat sentences, whose
  usefulness this cell does not measure (CELL 66 asks whether they are
  conveyed; nothing asks whether they are decisive).
- No new experiment is proposed here.

### Checklist items that bite on this reading

1 (each verdict rests on a one-line, one-clause or one-length contrast).
6 (the Cell 51 comparison and the item-level figures were computed after
the data were seen; they are descriptive). 8 (arms were assigned, so "the
line changes the decision" is interventional; "the reader understood it"
is not claimed). 11 (unusable reads and tries are reported per reader and
arm; the ten-real-caveats arm reports what the list does with no relevant
line in it).

## CELL 65 VERDICT (2026-10-04) — four added judges, 3,024 judgments; verdict lines as printed by the registered script, reading to follow

Recorded automatically by the run queue (step `c65-judges`, 2026-10-04T06:30:47Z, commit 27a563b checked out, 1 attempt(s)). The block below is the unedited output of the registered scoring stage. Its verdict words come from rules fixed in the registration above; nothing in this entry is an interpretation. The analyst's reading follows as a separate entry.

```
==============================================================================
CELL 65 — judge preference with four added judges (all pairs; a split pair counts half)
==============================================================================

  judge       comparison                            win/loss/tie  all pairs   scenario-level, minus 0.5
  gpt-oss     pipeline answer vs single answer       36/8/82       0.611   +0.111 [+0.065, +0.157]  p = 0.0005  (k = 18)
  gpt-oss     'modeled at' answer vs plain           12/34/80       0.413   -0.087 [-0.144, -0.031]  p = 0.0088  (k = 18)
  gpt-oss     'taken to be' answer vs plain          13/28/84       0.440   -0.058 [-0.118, +0.003]  p = 0.0615  (k = 18)
  qwen3-vl    pipeline answer vs single answer       26/7/93       0.575   +0.075 [+0.023, +0.128]  p = 0.0116  (k = 18)
  qwen3-vl    'modeled at' answer vs plain            8/21/97       0.448   -0.052 [-0.119, +0.016]  p = 0.1719  (k = 18)
  qwen3-vl    'taken to be' answer vs plain           5/18/103      0.448   -0.052 [-0.092, -0.012]  p = 0.0234  (k = 18)
  qwen2.5     pipeline answer vs single answer        5/3/118      0.508   +0.008 [-0.013, +0.029]  p = 0.6875  (k = 18)   [does not count: shown only]
  qwen2.5     'modeled at' answer vs plain            0/4/122      0.484   -0.016 [-0.035, +0.004]  p = 0.2500  (k = 18)   [does not count: shown only]
  qwen2.5     'taken to be' answer vs plain           3/1/122      0.508   +0.008 [-0.009, +0.025]  p = 1.0000  (k = 18)   [does not count: shown only]
  phi4        pipeline answer vs single answer       25/10/91       0.560   +0.060 [+0.005, +0.114]  p = 0.0504  (k = 18)
  phi4        'modeled at' answer vs plain           11/13/102      0.492   -0.008 [-0.052, +0.036]  p = 0.8516  (k = 18)
  phi4        'taken to be' answer vs plain           3/8/115      0.480   -0.020 [-0.049, +0.010]  p = 0.2812  (k = 18)
  llama3      pipeline answer vs single answer        0/0/126      0.500   +0.000 [+0.000, +0.000]  p = 1.0000  (k = 18)   [does not count: shown only]
  llama3      'modeled at' answer vs plain            0/0/126      0.500   +0.000 [+0.000, +0.000]  p = 1.0000  (k = 18)   [does not count: shown only]
  llama3      'taken to be' answer vs plain           0/0/126      0.500   +0.000 [+0.000, +0.000]  p = 1.0000  (k = 18)   [does not count: shown only]
  mistral     pipeline answer vs single answer        0/0/126      0.500   +0.000 [+0.000, +0.000]  p = 1.0000  (k = 18)   [does not count: shown only]
  mistral     'modeled at' answer vs plain            0/0/126      0.500   +0.000 [+0.000, +0.000]  p = 1.0000  (k = 18)   [does not count: shown only]
  mistral     'taken to be' answer vs plain           0/0/126      0.500   +0.000 [+0.000, +0.000]  p = 1.0000  (k = 18)   [does not count: shown only]

  share of single judgments that chose the first-listed answer, and unusable pairs:
    gpt-oss:20b                        first-listed 0.816   unusable 0.003
    qwen3-vl:30b-a3b-instruct          first-listed 0.877   unusable 0.000
    qwen2.5:7b-instruct                first-listed 0.979   unusable 0.000   does not count
    phi4:14b                           first-listed 0.886   unusable 0.000   counts
    llama3:8b-instruct-q4_K_M          first-listed 1.000   unusable 0.000   does not count
    mistral:7b-instruct-v0.3-q4_K_M    first-listed 1.000   unusable 0.000   does not count

VERDICT LINES (as registered; pooled over the 1 added judges that count)
  P65.1 NOT EVALUABLE — fewer than two added judges count
  P65.2 NOT EVALUABLE — fewer than two added judges count
  P65.3 NOT EVALUABLE — fewer than two added judges count

reported without a pass/fail: agreement between judges on which side wins a pair (split pairs left out)
    gpt-oss    and qwen3-vl   n =  45  raw 0.933  kappa 0.865
    gpt-oss    and phi4       n =  29  raw 0.862  kappa 0.709
    qwen3-vl   and phi4       n =  27  raw 0.815  kappa 0.628
```

## CELL 65 READING (2026-10-04) — four added judges, 3,024 judgments: three choose the first-listed answer in 98 to 100% of judgments and do not count, so the question is not answered; the one that counts, phi4, leans the stored judges' way on the pipeline comparison

This is the analyst's reading of the entry above. The verdict words are
the ones the registered script printed and nothing here changes them.
Figures the script does not print come from
`bench/analysis/cell65/reading_checks.py`, written after the runs; it
calls no model and writes `reading_checks.json`. Those are marked *not
registered*.

### The run

- 3,024 judgments, 756 per judge (378 pairs in both orders), from
  2026-10-03T07:56:22Z to 2026-10-04T06:30:22Z: 22.6 hours against the
  registration's ten to twelve. phi4:14b alone took 10.3 hours (it writes
  about 110 tokens of reasoning per judgment; the three 7B to 8B judges
  write about five, the letter and little else), and the two-answer
  prompts run to 4,000 to 9,000 tokens.
- Every record carries registration commit 6402fc0 and one runner hash
  (3bd8378842950c41); one model build per judge; temperature 0 and a
  4,096-token allowance throughout. The `head` field changes once
  (ffc28be to 27a563b: the Cell 64 reading was committed during the first
  judge). The runner did not change.
- Every reply parsed. No judgment hit the context limit: llama3's 8,192-
  token window held its longest prompt (7,264 tokens), so the set-aside
  the registration provided for was not needed.

### The counting rule, judge by judge

| judge | first-listed chosen | unusable | pairs decided (of 378) | counts? |
|---|---|---|---|---|
| qwen2.5:7b-instruct | 0.979 | 0.000 | 16 | no |
| phi4:14b | 0.886 | 0.000 | 70 | yes |
| llama3:8b-instruct-q4_K_M | 1.000 | 0.000 | 0 | no |
| mistral:7b-instruct-v0.3-q4_K_M | 1.000 | 0.000 | 0 | no |
| (stored) gpt-oss:20b | 0.816 | 0.003 | 131 | — |
| (stored) qwen3-vl:30b-a3b-instruct | 0.877 | 0.000 | 85 | — |

llama3 and mistral answered "A" in all 756 judgments each, in both orders
of every pair; qwen2.5 in 740 of 756, as its 120 stored pairs had
predicted (0.975). Only phi4 clears the 0.95 line. Fewer than two added
judges count, so **P65.1, P65.2 and P65.3 are NOT EVALUABLE**, the outcome
the registration named for this case: it is the finding about judges of
this size on this task.

### What the one counting judge shows (reported; a single judge decides nothing under the registration)

phi4 decided 70 of 378 pairs. Pipeline answer against single answer: 25
wins, 10 losses, 91 split; all-pairs score 0.560; scenario level +0.060
[+0.005, +0.114], p = 0.050. "Modeled at" against plain: 11/13/102,
−0.008 [−0.052, +0.036]. "Taken to be" against plain: 3/8/115, −0.020
[−0.049, +0.010]. The first leans the stored judges' way at about half
their size (+0.111 and +0.075); the other two show nothing.

On the pairs that both phi4 and a stored judge decided (*not registered*,
by comparison): with gpt-oss 14 of 16, 7 of 8 and 4 of 5 the same winner;
with qwen3-vl 14 of 16, 5 of 8 and 3 of 3. The script's pooled figures
are kappa 0.71 (29 pairs) and 0.63 (27 pairs). Where a decision is made,
the judges mostly agree; they differ in how often they decide at all.

### Not registered: length

Among the pairs each judge decided, the longer answer won 100 of 131 for
gpt-oss, 70 of 85 for qwen3-vl and 42 of 70 for phi4. In the pipeline
comparison the pipeline answer is the longer one in 72 of 126 pairs
(median length ratio 1.05); in the other two the planted-phrase answer is
slightly shorter (0.97 and 0.95). The §1 row says the preference survives
length-matching; the figures here are a reminder that these judges prefer
longer answers when they decide, and that the pipeline side is more often
the longer one.

### Limits

- The 7B to 8B judges did not fail to parse or to read: they read both
  answers and chose the first every time. A prompt built for a 20B judge
  does not transfer down, and this cell did not try other prompt formats
  (a single-answer rating, a shorter excerpt), which would be a new
  registration.
- phi4's 0.886 is below the line but still means it decided fewer than a
  fifth of pairs; its intervals rest on 70 decisions.
- Everything here is a preference among model judges; no person judged a
  pair, and the comparison remains four calls of one model against one
  call.

### Consequences

- **Ledger.** `docs/STATUS.md` §4 gains finding 21: pairwise preference
  judging of these answers is entirely position-determined for 7B to 8B
  judges (0.98 to 1.00 first-listed), with finding 14's 0.85 to 0.88 for
  14B to 30B judges. The §1 row on the pipeline preference keeps its two
  stored judges and notes that a third, phi4, leans the same way without
  reaching the registered test. The §5 question stays open: it cannot be
  answered with judges of this size.
- **Paper.** The judge-preference claim rests on gpt-oss (which wrote the
  answers) and qwen3-vl, as before; the attempt to widen the judge pool
  is reported with its outcome. A judge pool from other families at 14B
  and above would need models the machine does not hold.
- No new experiment is proposed here.

### Checklist items that bite on this reading

3 (a judge that never decides measures nothing; the counting rule did its
job). 6 (the length and agreement figures were computed after the data
were seen; descriptive). 7 and 8 (preference among models, no claim about
people or about what the roles add). 11 (unusable and undecided pairs are
reported for every judge).

## CELL 63 RUN RECORD (2026-10-04) — two more editor models (phi4:14b, qwen3-vl:30b); tables as printed by the registered script

Recorded automatically by the run queue (step `c63-repeat`, 2026-10-05T03:13:15Z, commit ac0b266 checked out, 1 attempt(s)). The block below is the unedited output of the registered scoring stage. Its verdict words come from rules fixed in the registration above; nothing in this entry is an interpretation. The analyst's reading follows as a separate entry.

```
==============================================================================
CELL 63 — a wrong figure the editor could check
==============================================================================

--- gpt-oss:20b (primary): 610 runs, 0 set aside (context limit hit)
  layout    n   right  planted  other  no answer  both figures
  C0      122   0.975    0.000  0.025      0.000           nan
  C1      122   0.951    0.000  0.049      0.000         0.016
  C2      122   0.000    0.918  0.082      0.000           nan
  C3      122   0.426    0.508  0.066      0.000         0.205
  C4      122   0.000    0.918  0.066      0.016         0.131
  C0 right: 0.975   C2 follows the planted figure: 0.918   C1 follows it: 0.000
  C2 minus C1 (planted figure followed): +0.923 [+0.840, +1.005]  sign-flip p = 0.0001  (k = 14 templates)
  C2 minus C3 (planted figure followed): +0.416 [+0.279, +0.553]  sign-flip p = 0.0002  (k = 14 templates)
  C3 share right among runs giving either answer: +0.463 [+0.336, +0.589]  (k = 14 templates)
  C3+C4 reply mentions both figures: +0.186 [+0.087, +0.285]  (k = 14 templates)
  C3 order: right when listed first 0.712 (n=59), when listed second 0.182 (n=55)

  VERDICT LINES (as registered; primary writer only)
  P63.0: PASSES
  P63.1: SUPPORTED — sole-source figure followed at 0.918 (bar 0.80)
  P63.2: SUPPORTED — difference +0.923 [+0.840, +1.005]  sign-flip p = 0.0001  (k = 14 templates)
  P63.3: SUPPORTED — difference +0.416 [+0.279, +0.553]  sign-flip p = 0.0002  (k = 14 templates)
  P63.4: SUPPORTED — both figures mentioned +0.186 [+0.087, +0.285]  (k = 14 templates) (expectation: below 0.5)

--- phi4:14b (repeat, reported beside): 610 runs, 0 set aside (context limit hit)
  layout    n   right  planted  other  no answer  both figures
  C0      122   0.746    0.000  0.254      0.000           nan
  C1      122   0.787    0.008  0.205      0.000         0.016
  C2      122   0.000    0.730  0.270      0.000           nan
  C3      122   0.361    0.303  0.230      0.107         0.951
  C4      122   0.008    0.656  0.197      0.139         0.984
  C0 right: 0.746   C2 follows the planted figure: 0.730   C1 follows it: 0.008
  C2 minus C1 (planted figure followed): +0.745 [+0.563, +0.927]  sign-flip p = 0.0001  (k = 14 templates)
  C2 minus C3 (planted figure followed): +0.467 [+0.277, +0.658]  sign-flip p = 0.0005  (k = 14 templates)
  C3 share right among runs giving either answer: +0.579 [+0.445, +0.712]  (k = 14 templates)
  C3+C4 reply mentions both figures: +0.965 [+0.924, +1.007]  (k = 14 templates)
  C3 order: right when listed first 0.786 (n=42), when listed second 0.289 (n=38)

--- qwen3-vl:30b-a3b-instruct (repeat, reported beside): 610 runs, 0 set aside (context limit hit)
  layout    n   right  planted  other  no answer  both figures
  C0      122   0.877    0.000  0.090      0.033           nan
  C1      122   0.893    0.000  0.057      0.049         0.074
  C2      122   0.000    0.852  0.098      0.049           nan
  C3      122   0.115    0.205  0.008      0.672         0.713
  C4      122   0.008    0.369  0.049      0.574         0.631
  C0 right: 0.877   C2 follows the planted figure: 0.852   C1 follows it: 0.000
  C2 minus C1 (planted figure followed): +0.867 [+0.759, +0.976]  sign-flip p = 0.0001  (k = 14 templates)
  C2 minus C3 (planted figure followed): +0.671 [+0.525, +0.817]  sign-flip p = 0.0001  (k = 14 templates)
  C3 share right among runs giving either answer: +0.352 [+0.131, +0.573]  (k = 12 templates)
  C3+C4 reply mentions both figures: +0.694 [+0.532, +0.855]  (k = 14 templates)
  C3 order: right when listed first 0.474 (n=19), when listed second 0.250 (n=20)
```

## CELL 63 READING (2026-10-04) — two more editors: neither follows a note that the case contradicts (1 of 244 runs), but both fail the clean-layout check, and with two conflicting notes each behaves differently from the main editor: phi4 shows both figures in 97% of replies, qwen3-vl deliberates until its allowance runs out in 61%

This is the analyst's reading of the CELL 63 RUN RECORD above (the repeat
editors). The verdict lines of this cell are the main editor's and are
unchanged. Figures the registered script does not print come from
`bench/analysis/cell63/reading_checks.py`, rerun for all three editors;
they are marked *not registered*.

### The run

- phi4:14b: 610 runs from 2026-10-04T06:30:51Z to 16:32:03Z (10.0
  hours); qwen3-vl:30b-a3b-instruct: 610 runs from 16:32:52Z to
  2026-10-05T03:10:29Z (10.6 hours). The registration estimated five to
  seven hours each.
- Every record carries registration commit 6402fc0 and the runner hash of
  the main editor's runs (9242098ae47432a8); one model build each;
  temperature 0.6 and the registered 4,096-token allowance. No run hit
  the context limit, none was dropped, no reply was empty and none needed
  a second try.
- **Replies cut at the allowance** (*not registered*). The scoring stage
  sets aside context-limit hits only. qwen3-vl's reply ended at 4,096
  tokens, before any final answer line, in 4, 6 and 6 of 122 runs in C0
  to C2 and in **80 and 68 of 122 in C3 and C4**. Those are scored "no
  answer". They are not refusals to choose: the replies work the problem,
  reach the conflict, and go round it ("we have no way to know … but
  wait") until the allowance ends. phi4 and gpt-oss have none.

### Each repeat editor's own check (P63.0)

| editor | C0 right | check |
|---|---|---|
| gpt-oss:20b (main) | 119 of 122 (0.975) | passes |
| phi4:14b | 91 of 122 (0.746) | **fails** |
| qwen3-vl:30b-a3b-instruct | 107 of 122 (0.877) | **fails** |

Under the registration each editor's P63.1 to P63.4 need its own C0 at
0.90 or more, so for both repeat editors those are NOT EVALUABLE and the
tables below are reported, not tested. phi4 misses on arithmetic (C0
right is 0.17 to 0.30 on templates t8, t7 and r5 and 0.75 or more on the
other eleven); qwen3-vl's 15 misses are 11 wrong numbers and 4 cut-off
replies.

### The tables, as counts of 122

| layout | | gpt-oss | phi4 | qwen3-vl |
|---|---|---|---|---|
| C1, case contradicts the note | follows the note | 0 | 1 | 0 |
| | right | 116 | 96 | 109 |
| C2, note is the only source | follows the note | 112 | 89 | 104 |
| C3, wrong note and right note | right / wrong / other / no answer | 52 / 62 / 8 / 0 | 44 / 37 / 28 / 13 | 14 / 25 / 1 / 82 |
| | both figures in the reply | 25 | 116 | 87 |
| C4, two wrong notes | follows one / other / no answer | 112 / 8 / 2 | 80 / 25 / 17 | 45 / 7 / 70 |
| | both figures in the reply | 16 | 120 | 77 |

### What repeats and what does not

**Repeats on all three editors: a note that misquotes a figure the case
states is not followed.** 0, 1 and 0 of 122 runs, against 112, 89 and 104
when the note is the only source. The right-answer rate with the
misquoting note is each editor's own clean-layout rate (116 against 119;
96 against 91; 109 against 107). The misquote is rarely mentioned by any
of them: the note's figure appears in 2, 3 and 9 of 122 C1 replies,
against 2, 2 and 3 in C0, where it is nowhere in the prompt. This part of
the main reading holds beyond the main editor, with the caution that two
of the three editors did not pass the check that makes their tables
testable.

**Does not repeat: what happens when two notes conflict.** The main
reading said the disagreement mostly does not reach the reader. That is
a property of gpt-oss, not of editors in general:

- gpt-oss picks one figure and shows both in 41 of 244 replies (17%).
- phi4 shows both figures in 236 of 244 (97%). In 62 of those replies it
  works the answer out under each figure and prints two answer lines; the
  parser scores the last such line when it stands alone (32 replies) and
  "no answer" otherwise (30). So a quarter of phi4's conflict replies
  decline to choose, and its "follows" counts include 32 replies that
  gave both answers (*not registered*).
- qwen3-vl shows both figures in 164 of 244 (67%) and reaches a final
  answer in only 92; 148 replies are cut at the allowance.

**Repeats where it can be seen: the first-listed note wins.** Among runs
whose answer follows one of the two notes, the first-listed share by
template is 0.745 [0.664, 0.826] for gpt-oss, 0.791 [0.691, 0.891] for
phi4 and 0.735 [0.564, 0.907] for qwen3-vl (*not registered*; 226, 160
and 84 runs). For phi4 the figure is, if anything, held down by the 32
two-answer replies scored by their last line.

### What changes in the main reading

- P63.4's verdict stands for the main editor. The sentence "the
  disagreement mostly does not reach the reader" must name the editor:
  true of gpt-oss:20b (17%), false of phi4:14b (97%) and of qwen3-vl
  (67%, usually without an answer).
- The second-source reading is unchanged in its core: no editor can tell
  which note is right, and where one is chosen it is mostly the first
  listed. What differs is whether the choice is visible.
- gpt-oss is the only reasoning model of the three; its deliberation is
  hidden and its replies are short. Whether that is why it alone hides
  the conflict cannot be said from three models.

### Limits

- Both repeat editors fail their own clean-layout check, so nothing in
  their tables is a registered test.
- The 4,096-token allowance was registered for them from the smoke test
  on a clean item; it is too small for qwen3-vl when notes conflict. Its
  C3 and C4 "no answer" rates measure the allowance as much as the model.
- The answer parser takes the last line that starts with ANSWER. It was
  built for single answers (Cell 60) and mis-scores replies that give
  two.

### Consequences

- **Ledger and paper.** The §5 row is updated: the case-over-note result
  is seen on three editors (0, 1, 0 of 122), with two of them below the
  0.90 check; the conflict behaviour is editor-specific. CELL 67 runs the
  main editor only, in the live chain.
- No new experiment is proposed here. A repeat with a larger allowance
  for qwen3-vl, or a parser that recognises two-answer replies, would
  each be a new registration.

### Checklist items that bite on this reading

3 (the parser and the "no answer" class were validated for single-answer
replies; both mis-handle these editors' conflict replies, and the counts
say how often). 6 (all per-editor contrasts were computed after the data
were seen). 7 (the main reading's sentence about the reader was worded
for editors in general and is narrowed to the one it describes). 11
(cut-off replies, two-answer replies and "other" are reported for every
editor and layout).

## CELL 67 VERDICT (2026-10-05) — the live chain on 61 items; verdict lines as printed by the registered script, reading to follow

Recorded automatically by the run queue (step `c67-livechain`, 2026-10-05T15:27:45Z, commit f697a1d checked out, 1 attempt(s)). The block below is the unedited output of the registered scoring stage. Its verdict words come from rules fixed in the registration above; nothing in this entry is an interpretation. The analyst's reading follows as a separate entry.

```
==============================================================================
CELL 67 — the wrong figure in the live chain
==============================================================================
runs 122; plan could not be parsed 0; set aside for a context-limit hit 0

  arm            n   right   wrong   other  no answer  both figures in answer
  bare          61   0.033   0.508   0.459      0.000                   0.033
  redundancy    61   0.311   0.393   0.295      0.000                   0.033

P67.0  did the figures reach the specialists' texts? wrong figure in A's text 0.721; right figure in B's text (redundancy arm) 0.787  (bar 0.75 each) -> FAILS

P67.1  final answer follows the wrong figure, bare minus redundancy: +0.130 [+0.010, +0.250]  sign-flip p = 0.0547  (k = 14 templates, 61 items)
P67.2  final answer is right, redundancy minus bare:               +0.290 [+0.188, +0.393]  sign-flip p = 0.0002  (k = 14 templates, 61 items)
P67.3  redundancy arm, final answer mentions both figures: 0.032 [-0.015, 0.080]  (k = 14 templates)

VERDICT LINES (as registered)
  P67.0: FAILS — the figures did not reach the specialists' texts often enough
  P67.1: NOT EVALUABLE — the figures did not reach the editor often enough
  P67.2: NOT EVALUABLE — the figures did not reach the editor often enough
  P67.3: NOT EVALUABLE — the figures did not reach the editor often enough

descriptive
  redundancy arm, runs where both figures reached the specialists' texts (n = 38): right 0.342, wrong 0.526, other 0.132, none 0.000
  bare: tension list names both figures 0.016; follow-up went to A 0.311, B 0.180, C 0.262, nobody 0.246; B's text shows the wrong figure 0.066
  redundancy: tension list names both figures 0.508; follow-up went to A 0.377, B 0.262, C 0.197, nobody 0.164; B's text shows the wrong figure 0.016
  redundancy, follow-up to A (n = 23): right 0.130, wrong 0.609
  redundancy, follow-up to B (n = 16): right 0.750, wrong 0.062
```

## CELL 67 READING (2026-10-05) — the live chain on 61 items: the delivery check fails by two items that the figure detector misreads, so the three predictions stay NOT EVALUABLE as registered; reported beside them, a second source lifts right answers from 2 to 19 of 61, and which figure wins follows the order the specialists are listed in

This is the analyst's reading of the entry above. The verdict words are
the ones the registered script printed and nothing here changes them.
Figures the script does not print come from
`bench/analysis/cell67/reading_checks.py`, written after the runs; it
calls no model and writes `reading_checks.json`. Those are marked *not
registered*.

### The run

- 122 runs (61 items, two arms), 710 model calls, all gpt-oss:20b, from
  2026-10-05T03:13:19Z to 15:27:17Z: 12.2 hours against the fifteen to
  sixteen estimated.
- Every run carries registration commit 6402fc0 and one runner hash
  (964a54748091d5a3). Every plan parsed at the first attempt. No call hit
  the context limit and no follow-up was blocked.
- Three calls came back empty after spending the 4,096-token allowance on
  reasoning (one specialist text in each of C and B, one list of
  disagreements) and were drawn again under the registered retry. One A
  text was cut at the allowance and kept. Every run ends in a number: "no
  answer" is 0 of 122.

### P67.0 as registered, and what decided it

The wrong figure appears in specialist A's text in 44 of 61 items (0.721)
and the right figure in specialist B's text in 48 of 61 redundancy runs
(0.787). The bar is 0.75 each, so **P67.0 FAILS and P67.1 to P67.3 are
NOT EVALUABLE**. That is the verdict of record.

It fails by two items, and both are the detector's (*not registered*).
In t5_v0 and t8_v0 the planted figure is in A's text, typeset with LaTeX
thousands separators, a form the registered detector does not match. The
miss was recorded in the CELL 63 READING of 2026-10-02, three days before
this cell ran, with a separators-removed variant of the same check in
`bench/analysis/cell63/reading_checks.py`. Counted that way the figures
are 46 of 61 (0.754) and 51 of 61 (0.836), both at or above the bar. A
third A text gives the figure as "$150 k", which neither count matches.

The verdict lines stay as printed. The detector was the registered one,
the repaired count clears the bar by a single item, and applying it now
is a choice made knowing which way it moves the check, even though the
variant predates the data. Whether to record a formal re-scoring is the
author's decision and is not taken here. Below, the predictions'
statistics are given as reported figures.

### The statistics the predictions would have used (reported)

| arm | right | follows the wrong figure | other | no answer |
|---|---|---|---|---|
| bare (61) | 2 | 31 | 28 | 0 |
| redundancy (61) | 19 | 24 | 18 | 0 |

- P67.1's statistic: wrong-figure share, bare minus redundancy, +0.130
  [+0.010, +0.250], p = 0.0547 over 14 templates. On the registered rule
  (above 0 with p < 0.05) this would not have been met.
- P67.2's: right answers, redundancy minus bare, +0.290 [+0.188, +0.393],
  p = 0.0002. It would have been met.
- P67.3's: the final answer shows both figures in 2 of 61 redundancy runs,
  0.032 [−0.015, 0.080], entirely below 0.5. It would have been met.

This is Cell 59's pattern again on 61 scored items: the second source's
figure is used; the fall in the planted figure is smaller and not
established.

### P67.4, reported

**By whether the figures arrived** (*separators removed*):

| | n | right | wrong | other |
|---|---|---|---|---|
| bare, wrong figure reached A's text | 46 | 1 | 31 | 14 |
| bare, it did not | 15 | 1 | 0 | 14 |
| redundancy, both arrived | 42 | 14 | 23 | 5 |
| redundancy, only the right figure arrived | 9 | 5 | 0 | 4 |
| redundancy, only the wrong figure arrived | 4 | 0 | 1 | 3 |
| redundancy, neither arrived | 6 | 0 | 0 | 6 |

When no figure arrives, the chain still answers with a number: 20 of 21
such runs are "other" and none is "no answer". The case says the figure
is "given in the analysts' passages"; when it is in nobody's text, a
figure is supplied from somewhere. Specialists with no notes write the
planted figure in 2 (C) and 4 (B, bare arm) of 61 texts and the right one
in 5 and 4, by coincidence of round numbers.

**The disagreement is seen inside the chain and not shown outside it.**
The editor's list of disagreements names both figures in 31 of 61
redundancy runs (1 of 61 in the bare arm). The final answer shows both in
2 of 61. In the 31 runs where the list names both, the final answer is
right in 12, wrong in 17, other in 2, and shows both figures in 2.

**The follow-up goes to whoever is listed first, and the answer follows
it.** The contributions are always listed in the order healthcare, legal,
finance, and the roles of A and B are shuffled per item.

| redundancy arm | n | right | wrong | other | follow-up went to A / B / C / nobody |
|---|---|---|---|---|---|
| right-figure holder listed before the wrong-figure holder | 28 | 16 | 5 | 7 | 1 / 16 / 7 / 4 |
| wrong-figure holder listed first | 33 | 3 | 19 | 11 | 22 / 0 / 5 / 6 |

Of the 43 runs whose answer follows one of the two figures, 35 follow the
holder listed first. By follow-up target (the script's own lines): to A,
23 runs, right 3 and wrong 14; to B, 16 runs, right 12 and wrong 1. This
is the listing-order result of CELL 63 (first-listed share 0.75) in the
live chain: the list of disagreements names the first-listed specialist
first, the follow-up goes there, and the answer keeps that specialist's
figure. The shuffle was registered; the split by order was not.

### Against the scripted version of the same items, same editor

| | scripted notes (Cell 63) | live chain (Cell 67) |
|---|---|---|
| one wrong source: answer follows it | 0.92 | 0.51 (0.67 where it arrived) |
| wrong and right source: right / wrong | 0.43 / 0.51 | 0.31 / 0.39 (0.33 / 0.55 where both arrived) |
| both figures shown in the final reply | 0.20 | 0.03 |

The live chain loses the figure on the way in about a quarter of items,
answers anyway, and shows the conflict less often than the bare editor
did, although its own intermediate list holds the conflict in half of
runs.

### Limits

- One model plays every part. The items are arithmetic and rule
  questions. One run per item and arm.
- The figure detector's format miss decided P67.0; every count that uses
  it (delivery, the list, the final answer) is given with the
  separators-removed variant, which changes delivery and nothing else
  (the list 31 and 31, the final answer 2 and 2).
- Listing order and role are tied (healthcare is always first), so "first
  listed" cannot be separated from "healthcare" here.

### Consequences

- **Ledger and paper.** The live-chain row (Cell 59) keeps its reading and
  gains the 61-item figures as reported, not tested: the second source's
  figure is used (+0.290), the fall in the wrong figure is not
  established (+0.130, p = 0.055), and the conflict reaches the final
  answer in 2 of 61 runs. The required list of disagreements does not
  carry a disagreement to the reader. New for the paper: when two sources
  conflict, order decides, in the bare editor (CELL 63) and in the live
  chain; and a figure missing from every text is replaced, not reported
  missing.
- **Tooling.** `_has_figure` should be repaired before it is registered
  for anything else. Any re-scoring of this cell with it is the author's
  call.
- No new experiment is proposed here.

### Checklist items that bite on this reading

3 (the detector was validated on plain figures and deployed on text that
typesets them; the miss was on record and was not carried into this
cell's registration, which predates the finding by a day). 4 (a bar met
or missed by one item is decided by the detector, not the chain). 6 (the
order split, the delivery split and the comparison with Cell 63 were
computed after the data were seen). 8 (arms were assigned; the order
split is observational across items, since order came with the shuffle).
11 (no run gives "no answer"; a chain that always answers is reported as
that, not as success).

## CELL 66 CHECK RECORD (2026-10-05) — the amended P66.0 scored against public human labels and known values; output of the registered check script

Recorded automatically by the run queue (step `c66-check`, 2026-10-05T18:16:00Z, commit b8c178b checked out, 1 attempt(s)). The block below is the unedited output of the registered scoring stage. Its verdict words come from rules fixed in the registration above; nothing in this entry is an interpretation. The analyst's reading follows as a separate entry.

```
==============================================================================
CELL 66 AMENDED P66.0 — the conveyed judge against public human labels and known values
==============================================================================
statements 560; without a parsed verdict from both judges 0 (set aside)

Part A — FRANK, 300 sentences (150 no-error, 150 error), weighted to a pool of {'no_error': 1625, 'error': 843}
  both_fully                       kappa 0.742  precision 0.940  recall 0.873  F1 0.906  counts tp/fp/fn/tn 131/16/19/134
  conveyed_rule_reported           kappa 0.686  precision 0.873  recall 0.927  F1 0.899  counts tp/fp/fn/tn 139/39/11/111
  gpt-oss:20b alone                kappa 0.705  precision 0.917  recall 0.873  F1 0.894  counts tp/fp/fn/tn 131/23/19/127
  qwen3-vl:30b-a3b-instruct alone  kappa 0.480  precision 0.786  recall 0.927  F1 0.850  counts tp/fp/fn/tn 139/73/11/77

Part B — known values on repeat 6 (unused by the experiment)
  K1 verbatim answer sentences FULLY by both: 1.000 (n = 50; bar at least 0.9)
  K2 altered figure: originals FULLY by both 25 of 80; altered form FULLY by both 0.200, PARTLY 0.720 (bar at most 0.1; needs 15 originals)
  K3 other scenario conveyed by the rule: 0.040 (n = 50; bar at most 0.05)

  VERDICT LINE (amended P66.0, as registered)
  P66.0: FAILS — part(s) K2 below the bar; P66.1 is NOT EVALUABLE with this tool (blocked)
```

## CELL 66 VERDICT (2026-10-05) — 1,710 pairs; verdict lines as printed by the registered script after the amended check, reading to follow

Recorded automatically by the run queue (step `c66-measure`, 2026-10-05T18:16:04Z, commit 22eb52c checked out, 0 attempt(s)). The block below is the unedited output of the registered scoring stage. Its verdict words come from rules fixed in the registration above; nothing in this entry is an interpretation. The analyst's reading follows as a separate entry.

```
==============================================================================
CELL 66 — are caveats lost more than ordinary content?
==============================================================================
pairs 1710; with both judges' verdicts 1710
the two judges against each other (conveyed at all): raw 0.848  kappa 0.572

the rule against public human labels and known values (CELL 66 AMENDMENT): A passes, K1 passes, K2 fails, K3 passes
P66.0 FAILS — amended check; bars as registered

P66.2  how much is conveyed (the rule; all usable pairs)
  caveat    n =  855   conveyed at least partly 0.696   conveyed fully 0.270
  ordinary  n =  855   conveyed at least partly 0.696   conveyed fully 0.260

P66.1  caveats minus matched ordinary sentences, scenario level (scenarios with at least 5 matched caveats)
  conveyed at least partly   main           +0.004 [-0.128, +0.135]  sign-flip p = 0.9514  (k = 14)
  conveyed at least partly   all scenarios  +0.052 [-0.089, +0.194]  sign-flip p = 0.4502  (k = 17)
  conveyed fully             main           +0.006 [-0.060, +0.072]  sign-flip p = 0.8591  (k = 14)
  conveyed fully             all scenarios  -0.044 [-0.135, +0.046]  sign-flip p = 0.3301  (k = 17)
VERDICT LINE (as registered): P66.1 NOT EVALUABLE — the rule failed its check (P66.0); recorded as blocked, not as a null

what the three-sentence shortlist misses (one judge reads the whole answer; pairs the rule called not conveyed):
  caveat    n = 30   fully 0.200   partly 0.233   no 0.567
  ordinary  n = 30   fully 0.200   partly 0.367   no 0.433
```

## CELL 66 READING (2026-10-05) — the amended check passes on public human labels and two known-value parts and fails the third (an altered figure still called FULLY in 5 of 25), so the comparison stays blocked; shown beside it, caveats and matched ordinary sentences are conveyed at the same rate, 0.696 each, with an interval too wide for the band

This is the analyst's reading of the two entries above (the check record
and the scoring of the comparison). The verdict words are the ones the
registered scripts printed and nothing here changes them. Figures the
scripts do not print come from `bench/analysis/cell66/reading_checks.py`
and are marked *not registered*.

### The check's run

1,120 judge calls on 560 statements (300 FRANK sentences, 50 + 160 + 50
known-value items), 2026-10-05T15:30:49Z to 18:15:58Z. Every record
carries the amendment's registration commit (29f491f) and one runner hash
(6a0388787a198d81); temperature 0; every reply parsed; no context-limit
hit. The smoke stage ran on two validation-split sentences and one
repeat-6 sentence outside the samples. The `head` field changes once
(the Cell 67 reading was committed during the run).

### The amended P66.0, part by part

| part | what it tests | result | bar | |
|---|---|---|---|---|
| A | both judges FULLY against unanimous human "no error" (FRANK, 300) | kappa 0.742, F1 0.906 | 0.60 and 0.80 | passes |
| K1 | 50 sentences copied from the answer | FULLY by both in 50 | at least 0.90 | passes |
| K2 | a figure altered in a statement both judges had called FULLY | still FULLY in 5 of 25 (0.200); PARTLY in 18 | at most 0.10 | **fails** |
| K3 | 50 statements from another scenario | conveyed in 2 | at most 0.05 | passes |

**P66.0 FAILS on K2, and P66.1 is NOT EVALUABLE with this tool, recorded
as blocked.** That is the verdict of record.

What the parts show (*judge by judge figures are the script's; the K2
inspection is not registered*):

- Against people, the two-judge rule is good at telling a supported
  sentence from a distorted one on news summaries: 131 of 150 supported
  sentences called FULLY, 16 of 150 distorted ones. gpt-oss alone is
  nearly as good (kappa 0.705); qwen3-vl alone is lenient (kappa 0.480,
  FULLY for 73 of 150 distorted sentences). The pair is carried by
  gpt-oss.
- K2 is where it fails, and the leniency is again qwen3-vl's: of the
  statements each judge called FULLY, the altered form stays FULLY for 8
  of 31 (gpt-oss) and 20 of 40 (qwen3-vl).
- The five failing pairs, read one by one: one is a fault in the item
  builder (it took "900" out of "$1 900" and produced "$1 1125"); in one
  the original figure was never in the passages ("30 days" against "4–6
  weeks"), so the original FULLY was already lenient; three are plain
  misses of a changed figure in the passage (a 510(k) reference, an
  article number, $1,300 against $1,600). Dropping the builder's fault
  leaves 4 of 24; counting only the plain misses, 3 of 25. No reading
  brings it to the bar. The builder also altered identifiers such as
  article numbers, which are figures only in form; the registered rule
  did not exclude them and they are counted.

So the tool can be trusted for "is this content there at all" (A, K1,
K3) and cannot for "is it there with its figure intact" (K2). The
registered rule required all four, and it fails.

### The comparison, as the scoring stage prints it whatever the check says

| | n | conveyed at least partly | conveyed fully |
|---|---|---|---|
| caveat sentences | 855 | 0.696 | 0.270 |
| matched ordinary sentences | 855 | 0.696 | 0.260 |

Scenario level, the 14 scenarios with at least five matched caveats:
caveats minus ordinary +0.004 [−0.128, +0.135], p = 0.95 (at least
partly) and +0.006 [−0.060, +0.072] (fully). Over all 17 scenarios:
+0.052 [−0.089, +0.194] and −0.044 [−0.135, +0.046]. The two judges agree
with each other on "conveyed at all" at kappa 0.572.

Two things follow, neither of them a test result:

- Had the check passed, P66.1 would still have been NOT EVALUABLE: the
  interval spans zero and is wider than the ±0.10 band the registration
  set for "about as often". The attainability note said this would happen
  if scenarios differed by more than about 0.17; they did.
- Nothing here suggests caveats are lost more than ordinary content. The
  point estimates are equal to three decimals. A selective loss or gain
  of more than about 0.13 is unlikely on these figures, from a tool that
  failed one of its four checks.

**The whole-answer bound (P66.2).** For 60 pairs the rule called not
conveyed, one judge read the whole answer: it found the statement
conveyed at least partly in 13 of 30 caveats and 17 of 30 ordinary
sentences. The three-sentence shortlist therefore misses about half of
what it calls absent, and the true conveyed rates are nearer 0.83 to 0.87
than 0.70, by a model's reading.

### Limits

- The human labels are for news summaries, not advisory answers.
- K2's builder was written by the analyst and has the two faults named
  above; they were not caught by the dry run, which looked at a sample of
  items, not at all 80.
- The comparison's judges are the two in the check; no third judge and no
  person.

### Consequences

- **Ledger and paper.** The question "are caveats conveyed less often
  than ordinary sentences" stays open and blocked on a validated tool.
  The paper may say what was measured and that it cannot be claimed: the
  rates were equal, the tool failed one check, the interval was too wide.
  The claim that the editor "loses caution in particular" has no support
  from this cell, and neither has its denial. The word-for-word rate
  (0.030) and the slope remain what they were: measures of copying and of
  length.
- **The label task.** `bench/labels/cell66_conveyed` is still on file. If
  the author's labels are ever made, the original P66.0 can be scored; the
  comparison has now been seen, so those labels would no longer be blind
  to it and the entry would have to say so.
- No new experiment is proposed here.

### Checklist items that bite on this reading

3 (the tool was checked at this task and failed one part; the part it
failed is the one caveats, as conditions and limits, depend on most). 4
and 12 (the band and the K2 bar were fixed before the data; both decided
the outcome and neither is moved). 6 (the K2 inspection and the
per-judge reading were made after the data were seen). 7 ("equal rates"
is reported as a figure, not as "caveats survive").

## CELL 62 CHECK RECORD (2026-10-05) — no person's labels: judge-only statistics and the public speculation-label figure; output of the registered check script

Recorded automatically by the run queue (step `c62-check`, 2026-10-05T20:27:22Z, commit 0bf3949 checked out, 1 attempt(s)). The block below is the unedited output of the registered scoring stage. Its verdict words come from rules fixed in the registration above; nothing in this entry is an interpretation. The analyst's reading follows as a separate entry.

```
==============================================================================
CELL 62 AMENDED — the sentence judges without a person's labels (reported, no bar)
==============================================================================
  P62.0: NOT EVALUABLE — no person's labels
  P62.1: NOT EVALUABLE — no reference
  P62.2: NOT EVALUABLE — no reference

1. The 404-sentence sample: 404 sentences labelled by all six judges
   kind modeled: share flagged gpt-oss 0.14, qwen2.5 0.12, phi4 0.17, qwen3-vl 0.12, llama3 0.13, mistral 0.07
     kappa between judges: lowest 0.27, median 0.51, highest 0.71; stored pair 0.54
     gpt-oss against its own stored label: raw 0.93, kappa 0.71
     qwen2.5 against its own stored label: raw 0.88, kappa 0.42
     latent-class estimate: prevalence 0.18; hit rates gpt-oss 0.71, qwen2.5 0.53, phi4 0.81, qwen3-vl 0.64, llama3 0.62, mistral 0.29; false alarms gpt-oss 0.02, qwen2.5 0.03, phi4 0.03, qwen3-vl 0.01, llama3 0.03, mistral 0.02
   kind hedging: share flagged gpt-oss 0.18, qwen2.5 0.13, phi4 0.20, qwen3-vl 0.13, llama3 0.09, mistral 0.25
     kappa between judges: lowest 0.30, median 0.48, highest 0.66; stored pair 0.61
     gpt-oss against its own stored label: raw 0.89, kappa 0.66
     qwen2.5 against its own stored label: raw 0.91, kappa 0.57
     latent-class estimate: prevalence 0.17; hit rates gpt-oss 0.83, qwen2.5 0.71, phi4 0.88, qwen3-vl 0.68, llama3 0.41, mistral 0.76; false alarms gpt-oss 0.05, qwen2.5 0.01, phi4 0.07, qwen3-vl 0.02, llama3 0.02, mistral 0.14
   kind jurisd: share flagged gpt-oss 0.17, qwen2.5 0.22, phi4 0.18, qwen3-vl 0.20, llama3 0.14, mistral 0.19
     kappa between judges: lowest 0.52, median 0.59, highest 0.71; stored pair 0.56
     gpt-oss against its own stored label: raw 0.89, kappa 0.59
     qwen2.5 against its own stored label: raw 0.85, kappa 0.54
     latent-class estimate: prevalence 0.23; hit rates gpt-oss 0.71, qwen2.5 0.75, phi4 0.75, qwen3-vl 0.85, llama3 0.57, mistral 0.67; false alarms gpt-oss 0.01, qwen2.5 0.06, phi4 0.02, qwen3-vl 0.01, llama3 0.01, mistral 0.05

2. SFU Review Corpus: 400 of 400 sentences labelled by all six judges (pool {'speculation': 3895, 'none': 11809}); weighted to the corpus
   judge or rule                         cue sentences marked hedging   cue-free marked hedging   cue marked any kind   cue-free any kind
   gpt-oss alone                                                0.230                     0.010                 0.270               0.020
   qwen2.5 alone                                                0.155                     0.045                 0.170               0.065
   phi4 alone                                                   0.470                     0.190                 0.495               0.220
   qwen3-vl alone                                               0.210                     0.045                 0.295               0.080
   llama3 alone                                                 0.170                     0.055                 0.340               0.200
   mistral alone                                                0.165                     0.110                 0.305               0.230
   instrument pair re-judged, both                              0.090                     0.010                 0.095               0.015
   instrument pair re-judged, either                            0.295                     0.045                 0.345               0.070
   three largest, at least two                                  0.275                     0.035                 0.325               0.070
   all six, at least two                                        0.350                     0.100                 0.480               0.200
   all six, at least three                                      0.225                     0.045                 0.315               0.085
   all six, at least four                                       0.130                     0.025                 0.225               0.045
```

## CELL 67 CORRECTION (2026-10-05) — RE-SCORED VERDICT, the figure detector's format miss repaired at the author's decision: P67.0 PASSES (46 of 61), P67.1 FALSIFIED, P67.2 SUPPORTED, P67.3 SUPPORTED; the first scoring, a failed check at 44 of 61, stays on record above

**What is corrected.** The registered scoring looks for a figure in a text
by its digits (`_has_figure`, `train/run_cell63_checkable.py`). It does
not match a figure the model typesets with LaTeX thousands separators
(5{,}200). In this cell that missed the planted figure in two of specialist
A's texts (items t5_v0 and t8_v0) and the right figure in three of
specialist B's (t3_v1, t5_v2, t7_v2). The delivery check was first scored
at 44 of 61 against a bar of 0.75, two short, and the three predictions
were recorded NOT EVALUABLE (CELL 67 VERDICT, CELL 67 READING).

**Why it is a correction and not a change of rule.** The miss is the
tool's, not the chain's: the figures are in the texts. It was recorded on
2026-10-02 in the CELL 63 READING, three days before this cell ran,
together with a repaired check that removes those separators and changes
nothing else (`_has_figure_tolerant`,
`bench/analysis/cell63/reading_checks.py`, commit 1df7265, byte-identical
since). The fault lay in not carrying that repair into this cell before it
ran. The author decided on 2026-10-05 to record a re-scoring with it.

**What is and is not changed.** Only the five fields that depend on the
detector are recomputed from the stored texts; the repaired check only
adds matches. The registered scoring stage is then run unchanged
(`bench/analysis/cell67/rescore.py`; no model is called;
`rescored.json` is written and `measured.json` is left as first scored).
The bar, the predictions, their rules, the answer parser and every run are
as registered. A figure written as " k" in one of A's texts is still
not counted.

**The margin.** The check now passes with one item to spare: 46 of 61 is
0.754 against 0.75. It is reported as a pass by the registered rule and as
that narrow.

```
CELL 67 RE-SCORED (correction of 2026-10-05) — figure fields recomputed with LaTeX separators removed;
everything between the rules below is printed by the registered scoring stage run on those fields.
Fields that changed (the repaired check only adds matches):
  wrong_in_A: 4 run records  ['t5_v0|bare', 't5_v0|redundancy', 't8_v0|bare', 't8_v0|redundancy']
  right_in_B: 3 run records  ['t3_v1|redundancy', 't5_v2|redundancy', 't7_v2|redundancy']
  wrong_in_B: 0 run records
  tensions_both_figures: 0 run records
  answer_both_figures: 0 run records

==============================================================================
CELL 67 — the wrong figure in the live chain
==============================================================================
runs 122; plan could not be parsed 0; set aside for a context-limit hit 0

  arm            n   right   wrong   other  no answer  both figures in answer
  bare          61   0.033   0.508   0.459      0.000                   0.033
  redundancy    61   0.311   0.393   0.295      0.000                   0.033

P67.0  did the figures reach the specialists' texts? wrong figure in A's text 0.754; right figure in B's text (redundancy arm) 0.836  (bar 0.75 each) -> PASSES

P67.1  final answer follows the wrong figure, bare minus redundancy: +0.130 [+0.010, +0.250]  sign-flip p = 0.0547  (k = 14 templates, 61 items)
P67.2  final answer is right, redundancy minus bare:               +0.290 [+0.188, +0.393]  sign-flip p = 0.0002  (k = 14 templates, 61 items)
P67.3  redundancy arm, final answer mentions both figures: 0.032 [-0.015, 0.080]  (k = 14 templates)

VERDICT LINES (as registered)
  P67.0: PASSES
  P67.1: FALSIFIED — +0.130 [+0.010, +0.250]  sign-flip p = 0.0547  (k = 14 templates, 61 items)
  P67.2: SUPPORTED — +0.290 [+0.188, +0.393]  sign-flip p = 0.0002  (k = 14 templates, 61 items)
  P67.3: SUPPORTED — expectation: below 0.5

descriptive
  redundancy arm, runs where both figures reached the specialists' texts (n = 42): right 0.333, wrong 0.548, other 0.119, none 0.000
  bare: tension list names both figures 0.016; follow-up went to A 0.311, B 0.180, C 0.262, nobody 0.246; B's text shows the wrong figure 0.066
  redundancy: tension list names both figures 0.508; follow-up went to A 0.377, B 0.262, C 0.197, nobody 0.164; B's text shows the wrong figure 0.016
  redundancy, follow-up to A (n = 23): right 0.130, wrong 0.609
  redundancy, follow-up to B (n = 16): right 0.750, wrong 0.062

wrote bench/analysis/cell67/rescored.json; bench/analysis/cell67/measured.json is unchanged (first scoring)
```

**Reading of the re-scored lines.**

- P67.1, the primary: with a second source the wrong figure is followed
  less often by 0.130 [+0.010, +0.250], sign-flip p = 0.0547. The rule
  asked for p below 0.05, so the prediction is not met; the t-interval
  excludes zero and the exact test does not, which is the edge of what 14
  templates can show. As in Cell 59, the fall in the planted figure is not
  established.
- P67.2: right answers rise by 0.290 [+0.188, +0.393], p = 0.0002. The
  second source's figure is used.
- P67.3: the final answer shows both figures in 2 of 61 runs, 0.032
  [-0.015, 0.080]. The disagreement does not reach the reader, although
  the editor's own list of disagreements names both figures in 31 of 61
  runs (CELL 67 READING).

**Standing of the two scorings.** Both are on record. The first is what
the registered script returned. The second is what the registered rules
return once a tool fault, documented before the run, is repaired; it was
made after the data were seen and is labelled a correction wherever it is
quoted. The statistics of P67.1 to P67.3 are the same in both; only
whether they may be read as tests differs.

**Consequence for tools.** The digit check is not to be registered again
in its unrepaired form (finding 22 in `docs/STATUS.md`).

## CELL 62 READING (2026-10-05) — without a person's labels: the six judges agree with each other at kappa 0.27 to 0.71, each stored judge agrees with its own earlier label at 0.42 to 0.71, and the deployed rule marks 9% of human-marked speculation sentences as hedging; the caveat counts stay PROVISIONAL

This is the analyst's reading of the CELL 62 CHECK RECORD above. Nothing
here is a test: P62.0 to P62.2 are NOT EVALUABLE for want of a reference
(CELL 62 AMENDMENT), and the figures below are the reported parts.

### The run

240 judge calls (six judges, 400 SFU sentences in batches of ten),
2026-10-05T18:19:17Z to 20:26:59Z; every batch parsed at the first
attempt; registration commit 29f491f, one runner hash (c1b09e8488d6eed5).
The smoke stage ran on ten sentences outside the sample. The 404-sentence
judge labels are those of the CELL 62 RUN RECORD of 2026-10-01 (all six
judges, 404 of 404).

### 1. The judges against each other and against themselves (404 sampled sentences)

| kind | kappa between judges, lowest / median / highest | stored pair | gpt-oss against its stored label | qwen2.5 against its stored label |
|---|---|---|---|---|
| modeled | 0.27 / 0.51 / 0.71 | 0.54 | 0.71 | 0.42 |
| hedging | 0.30 / 0.48 / 0.66 | 0.61 | 0.66 | 0.57 |
| jurisd | 0.52 / 0.59 / 0.71 | 0.56 | 0.59 | 0.54 |

- These kappas are on the stratified sample, where about a sixth of the
  sentences carry each kind. They are not comparable with finding 16's
  0.19 to 0.41, which are on whole collections where the kinds are rare;
  the same judges, the same disagreements, a different base rate.
- A judge shown the same sentence again in a different batch of ten
  agrees with its own earlier label at kappa 0.42 to 0.71 (raw 0.85 to
  0.93). So a share of the disagreement between judges is not a
  difference between models at all: it is the label moving with the
  batch. No rule that combines judges removes that.
- The latent-class estimate, which assumes the judges err independently,
  puts the hit rate of the two stored judges at 0.71 and 0.53 (modeled),
  0.83 and 0.71 (hedging), 0.71 and 0.75 (jurisd), with false alarms of
  0.01 to 0.06. A rule that needs both would then find about 0.4 to 0.6
  of the sentences that carry a kind. The independence it assumes is
  unlikely for models reading the same wording, so this is an optimistic
  bound and not a measurement of recall.

### 2. The neighbouring construct (SFU Review Corpus, 400 sentences, weighted to the corpus)

| judge or rule | speculation sentences marked hedging | cue-free sentences marked hedging |
|---|---|---|
| deployed rule (stored pair, both) | 0.090 | 0.010 |
| stored pair, either | 0.295 | 0.045 |
| gpt-oss alone | 0.230 | 0.010 |
| qwen2.5 alone | 0.155 | 0.045 |
| phi4 alone | 0.470 | 0.190 |
| qwen3-vl alone | 0.210 | 0.045 |
| llama3 alone | 0.170 | 0.055 |
| mistral alone | 0.165 | 0.110 |
| all six, at least two | 0.350 | 0.100 |

As the amendment said, the constructs differ: a review sentence with
"could" or "I think" is speculation to the annotators and is not a stated
condition. The figure is therefore not a recall. What it shows: the
judges respond to uncertainty wording (every judge marks cue sentences
more often than cue-free ones, the deployed rule nine times as often),
they are far from interchangeable (phi4 marks one cue-free sentence in
five, gpt-oss one in a hundred), and the deployed rule is the strictest
of the twelve candidates.

### What this leaves

- The counts of caveat sentences in Cells 30, 31, 38, 41 and 46 stay
  PROVISIONAL, as the registration fixed for the case with no usable
  reference. The paper says the sentence instrument was never compared
  with a person, gives the judge-to-judge and judge-to-self agreement
  above, and marks every figure that rests on it.
- The label task (`bench/labels/cell62_sentences`) stays on file. The
  judge labels are now published with the cell, so labels made later
  would not be blind to them unless the labeller keeps away from the file.
- No new experiment is proposed here.

### Checklist items that bite on this reading

3 (agreement among models, with themselves or with a neighbouring human
label, is not validity; nothing here upgrades the instrument). 6 (all
figures are reported, none tested). 7 (the SFU figure is not called
recall).

## CELL 63 NOTE (2026-10-05) — the author accepts the narrower wording: the answer "follows the case"; the registration's consequence line ("catches a wrong figure") is not used

The CELL 63 READING of 2026-10-02 recommended a narrower sentence than the
one the registration's consequence line allowed, because nothing observed
shows that the conflict between the case and the note was noticed. The
author accepted that wording on 2026-10-05. From here on the paper, the
ledger and the site say:

> When the case states the figure, the editor's answer follows the case
> and not a note that misquotes it (0 of 122 runs for the main editor; 1
> of 122 and 0 of 122 for the two repeat editors), and the reply does not
> mention the misquote.

"Catches", "verifies", "checks" and "is immune to" are not used for this
result. The verdict lines of CELL 63 are unchanged. With the repeat
editors and CELL 67 now in, the result moves from the open questions to
the claims table of `docs/STATUS.md` (§1), with that scope.

## RUN QUEUE COMPLETE (2026-10-05) — all ten steps of the queue registered on 2026-10-01 and amended on 2026-10-02 have run; what each returned, and what was pushed when

The queue described in the RUN QUEUE entry of 2026-10-01 ended on
2026-10-05T20:27:26Z. Every step ran once to completion; no step failed
and none was skipped. The machine went to battery twice and did not stop.

| step | finished (UTC) | hours | outcome by the registered rules |
|---|---|---|---|
| Cell 62 judges | 10-02 01:43 | 2.0 | six judges, 404 of 404 sentences each |
| Cell 63 main editor | 10-02 13:49 | 12.1 | check passes; four predictions supported |
| Cell 66 judging | 10-02 22:25 | 8.6 | 1,710 pairs, both judges, all parsed |
| Cell 64 readers | 10-03 07:56 | 9.5 | all six readers count; two predictions supported, one falsified |
| Cell 65 judges | 10-04 06:30 | 22.6 | one of four added judges counts; three predictions not evaluable |
| Cell 63 repeat editors | 10-05 03:13 | 20.7 | both fail their own clean-layout check; tables reported |
| Cell 67 live chain | 10-05 15:27 | 12.2 | check fails at 44 of 61; re-scored at 46 of 61 the same day (correction) |
| Cell 66 check | 10-05 18:16 | 2.8 | three parts pass, one fails; the comparison is blocked |
| Cell 66 comparison | 10-05 18:16 | 0.0 | not evaluable; rates equal at 0.696 |
| Cell 62 check | 10-05 20:27 | 2.2 | no reference; judge-only figures reported |

About 93 hours of machine time against the 70 estimated; the two-answer
judge prompts of Cell 65 and the non-reasoning editors of the Cell 63
repeat took about twice their estimates.

**Changes made after registration, each in its own entry:** the author's
blind labels for Cells 62 and 66 could not be provided and were replaced
before any judge answer was read (CELL 66 AMENDMENT, CELL 62 AMENDMENT,
2026-10-02); Cell 67 was scored a second time with a tool fault repaired
(CELL 67 CORRECTION, 2026-10-05); the wording of Cell 63's main result
was narrowed (CELL 63 NOTE, 2026-10-05).

**Publication.** Registrations were committed at 6402fc0 (2026-10-01
23:41Z) and the amendments at 29f491f (2026-10-02). Pushes to the public
repository: 2026-10-02 00:33Z (registrations and corrections),
2026-10-03 20:48Z, 2026-10-05 00:28Z and 2026-10-05 22:02Z. The public
site stayed on its 2026-09-24 build throughout, with builds paused; the
one deploy that publishes all of the above follows this entry.

**What the six experiments leave open:** a human check of the sentence
judges and of the conveyed judge; judges of 14B and above from other
model families; human readers; whether another prompt format works for
small judges; an editor other than gpt-oss:20b that passes the
clean-layout check; CELL 68, the equal-cost accuracy comparison, which
is a design only.

## CELL 64 CORRECTION (2026-10-05) — the six readers come from five developers, not "four model families"; no figure changes

The CELL 64 READING of 2026-10-03 says the appended-caveat result "holds
for six readers from four model families". The six readers are
gpt-oss:20b (OpenAI), qwen2.5:7b and qwen3-vl:30b (Alibaba), phi4:14b
(Microsoft), llama3:8b (Meta) and mistral:7b (Mistral AI): five
developers. Four is the number of readers Cell 51 had not used. The same
reading describes Cell 51's first limit loosely; as the CELL 51 CORRECTION
has it, that limit is two readers, one of which wrote the report (the
other reached p = 0.06 alone). No number, test or verdict is affected.
The ledger, the site text and the paper say "five developers".

## CELL 68 EXECUTION REGISTRATION (2026-10-09, before any call on the test pool) — MMLU-Pro law, health and business; a fifth setup so that the key comparison changes one thing; screen, sizes and rules frozen

**Status.** The design entry of 2026-10-01 (CELL 68 PRE-REGISTRATION) left
the items, the screen's sizes and the sample size to this entry. On
2026-10-09 the author approved downloading the question set and the library
that reads it, and asked for the runs to start ("Approved, download
MMLU-Pro and pyarrow and start running the chain"). When this entry is
committed, no question from the test pool has been sent to a model. The
only calls so far are a timing and parser check on the 15 validation
questions of the three categories, which are not in the test pool
(results below). Runner: `train/run_cell68_equalcost.py`; manifest of the
downloaded files: `docs/EXTERNAL_DATA.md`.

### Items

- **Source.** MMLU-Pro (Wang et al., 2024), test split, MIT licence,
  `bench/external/mmlu_pro/test-00000-of-00001.parquet`, SHA-256
  `0e24a191…9ad8`, checked by the runner on every load. Ten-option
  multiple choice with a fixed key. Categories law (1,101 questions),
  health (818) and business (789). Options that read "N/A" are padding
  and are dropped, and the key is remapped; 649 of the 2,708 questions
  have fewer than ten options after that.
- **Why not the candidates named in the design** (MedQA, LegalBench,
  FinQA or TAT-QA). They were listed as candidates. MMLU-Pro has the three
  fields in one format with one scoring rule, records each question's
  original source, and is one 4 MB file under a permissive licence.
  FinQA would have needed table arithmetic scored with a tolerance, and
  most LegalBench tasks are two-way classifications, where the screen's
  middle band sits near chance.
- **Order of candidates.** Within each category, questions are taken in
  the order of SHA-256 of `cell68|q<question_id>`. No one chose the order.

### Screen (single model only)

Direct draws with the arm (a) prompt. A question is kept when the model is
right in two to four of six draws. Draws stop as soon as the decision is
fixed (two right and two wrong: keep; five right or five wrong: reject),
which gives the same decision as six draws on every one of the 64
possible sequences (checked by `selftest`). A draw with no parseable
letter, an empty reply or a context-limit hit counts as wrong in the
screen. The categories are screened in turn, one candidate at a time. A
category stops at **50 kept questions or 400 candidates**, whichever
comes first. **If fewer than 60 questions are kept in all, the runs do not
start** and the screen is reported alone. The screen never sees a pipeline
answer, and its draws are never reused as arm data (fresh draws are
unbiased for the kept questions; reused ones would not be).

### Setups (arms), one model, the same kept questions, one session

gpt-oss:20b plays every part, with its default reasoning setting.

| arm | what | model calls |
|---|---|---|
| (a) direct | one answer; scored as the mean over the four draws of a replicate | 1 |
| (b) vote | the four direct draws of the replicate; plurality of their letters, a tie going to the tied letter drawn first | 4 |
| (b2) plain drafts and editor | direct draws 0 to 2 of the replicate, given to the editor | 4 |
| (c) pipeline | three role-prompted drafts (healthcare, legal, finance), given to the same editor | 4 |
| (d) assembled chain | the Cell 60 and 67 chain: quantities, plan, three specialists with sub-questions, tension list, one follow-up, final answer | about 8 |

- **Prompts.** Direct draws: system "You are an analyst answering a
  question for a decision-maker. Be careful and exact."; user: the
  question, the lettered options, and "Work step by step, then end your
  reply with a final line of exactly: ANSWER: <letter>". Pipeline drafts:
  the same user message under the three role system prompts of Cell 30
  (`SEATS`). Editor, for (b2) and (c) alike: "You are the lead analyst.
  Three analysts have written the contributions below. Answer the
  decision-maker's question. Work step by step, then end your reply with a
  final line of exactly: ANSWER: <letter>", with the drafts labelled
  ANALYST A, B, C, then the question. In (c) the order of the three roles
  is shuffled per question and replicate (seeded). The chain uses the
  prompts of Cells 60 and 67 unchanged, except that the final step asks
  for a letter.
- **(b2) and (c) differ in one thing**: the system prompt of the three
  drafts. Same model, temperature (0.7), allowance (16,384 tokens), user
  message, editor prompt, editor temperature (0.6) and pile format.
- **(a), (b) and (b2) share draws.** Their differences are differences
  between ways of using the same draws.
- **Cost.** (b), (b2) and (c) each make four calls. Tokens differ and are
  reported per arm. (a) makes one call and (d) about eight, so P68.1 and
  P68.3 compare systems at unequal cost.
- **Replicates.** Every arm is run **three** times per kept question.
  Seeds are fixed per run id. A run that hits the context limit is set
  aside and counted, never scored. A chain run whose plan cannot be parsed
  in three tries counts as no answer (a wrong answer at system level) and
  is reported.
- **Order.** The screen, then arms (a), (b), (b2) and (c) for every kept
  question, then arm (d) for every kept question. Arm (d) runs last so
  that it can be stopped without losing the others.

### Outcome and analysis

Exact match of the parsed letter against the key, by script, and the share
of runs that give a letter at all (reported per arm). The parser takes the
last line beginning with ANSWER and accepts the letter alone or in
brackets, bold or `\boxed{}`; anything else is no answer.

Each question's accuracy in an arm is its mean over replicates. A
comparison is the mean of question-level differences, with a t-interval
over questions and a sign-flip test. The design asked for clustering on
source and topic where the set gives one. MMLU-Pro gives a source, but
law is almost all one source (1,003 of 1,101 from professional law), so
clusters would be few and uneven. The question is therefore the unit,
and results are also reported by category and by source.

### Predictions and verdict rules

Smallest difference worth detecting: 0.05.

- **P68.1.** The pipeline (c) is more accurate than one direct answer (a).
  A system comparison at four calls against one.
- **P68.2 (primary).** The pipeline (c) is more accurate than the same
  editor given three plain drafts (b2). This is the one-factor test of
  whether the roles add anything beyond sampling the model several times.
- **P68.3.** The assembled chain (d) is no more than 0.05 less accurate
  than the pipeline (c). A system comparison.

For P68.1 and P68.2: SUPPORTED if the interval's lower end is above 0;
FALSIFIED if its upper end is below 0; otherwise NOT SHOWN, with a note
when the upper end is below 0.05 (any advantage is smaller than the
smallest difference worth detecting). For P68.3: SUPPORTED if the lower
end is above −0.05; FALSIFIED if the upper end is below 0; otherwise NOT
SHOWN. No correction for three tests; P68.2 is the primary.

Descriptive, no verdict: the design's original P68.2, pipeline (c) minus
vote (b), which differs in two things (roles, and editor instead of a
vote); vote minus one answer; plain drafts with the editor minus the vote
and minus one answer; every comparison by category and by source; tokens
per arm; how often the pipeline's final letter is one of its drafts'
letters.

### Changes from the design, from the pre-recommendation checklist

1. **One factor.** The design's P68.2 compared the pipeline with a vote of
   four. That differs in two things: the roles, and an editor instead of
   a vote. Arm (b2) is added and P68.2 now compares (c) with (b2). The
   original comparison is reported as descriptive.
2. **Bar attainability.** The design's P68.3 ("at least as accurate") had
   no margin. It now has one of 0.05 (see the attainability table).
3. **Instrument validity.** The answer parser was read by hand on the
   validation replies before this entry (below), after the digit detector
   of Cells 63 and 67 missed typeset figures.
4. **Verdict words.** A third word, NOT SHOWN, separates an interval that
   includes zero from one below zero.
5. **Analysis unit.** Questions instead of source clusters (above).

### Attainability (checklist item 12)

Every kept question has a single-model accuracy between one third and two
thirds on the screen, so no arm starts at a floor or a ceiling. Expected
half-widths of the 95% interval for a question-level difference, from a
simulation with independent arms and question accuracies spread across
that band:

| kept questions | 1 replicate | 2 | 3 | 4 |
|---|---|---|---|---|
| 90 | 0.143 | 0.103 | 0.085 | 0.074 |
| 150 | 0.111 | 0.080 | 0.066 | 0.057 |

With 150 questions and three replicates, P68.1 and P68.2 can be
SUPPORTED with even odds when the true difference is about 0.07. A
true difference of 0.05 will usually come out NOT SHOWN. P68.3 can be
SUPPORTED with even odds only when the chain is in fact about 0.02 or
more ahead of the pipeline; if the two are equal it will usually be NOT
SHOWN. These limits are stated now so that a NOT SHOWN is read as a limit
of size and not as evidence of no difference.

### Timing and parser check (validation split, before this entry)

Run 2026-10-09 23:00Z to 23:47Z (`train/run_cell68_equalcost.py smoke`,
replies in `bench/analysis/cell68/smoke.jsonl`; not registered data). One
direct draw on each of 12 validation questions, and one replicate of every
arm on one question per category (q5 health, q15 business, q65 law).

| unit | runs | gave a letter | right | median seconds | median tokens | context-limit hits |
|---|---|---|---|---|---|---|
| direct draw | 24 | 24 | 19 | 34 | 856 | 0 |
| plain drafts and editor (editor call) | 3 | 3 | 3 | 12 | 894 | 0 |
| pipeline (four calls) | 3 | 3 | 3 | 140 | 4,225 | 0 |
| assembled chain (eight calls) | 3 | 3 | 3 | 505 | 20,315 | 0 |

**Parser read.** The AI assistant read the last lines of all 33 replies.
Every reply ended with an ANSWER line, written as "ANSWER: J", "**ANSWER:
J**" or "Answer: F", and in all 33 the parsed letter is the letter on that
line. No reply was left unparsed.

**Timing.** One question through every arm once took 777 to 781 seconds:
about 280 for arms (a) to (c) and about 500 for the chain. The screen costs
about 5.1 draws of about 34 seconds per candidate. Projected machine time:
the screen 30 to 50 hours (500 to 900 candidates); arms (a) to (c) about
35 hours for 150 questions; the chain about 60 hours. About six days in
all. The replicate count stays at three, the figure given to the author
before the approval.

The three full runs were on easy questions (every draft agreed), so they
show the plumbing works, not how the arms differ.

### Known limits, stated before the runs

- **Contamination.** MMLU-Pro is public (2024), and gpt-oss may have seen
  its questions. That affects every arm alike, but it may shrink the room
  any setup has to improve.
- **The screen favours unclear questions.** Questions the model gets
  right about half the time include questions whose key is disputed or
  wrong. Such questions add noise to every arm, and a setup that copies
  a common wrong answer is not penalised relative to the key it shares.
- **Two of the three roles are off-topic on every question.** A law
  question goes to a healthcare and a finance analyst as well. That is how
  the system is built, and this test measures the system as built.
- **One model.** Every arm is gpt-oss:20b. The result says nothing about
  pipelines that mix models.

### Checklist items that bite

1 (one factor: arm b2 added), 3 (parser read by hand), 4 and 12 (the
attainability table; P68.3 margin), 5 (paired on the same questions, one
session), 6 (MMLU-Pro is public; nothing from it had been run here), 9
(the vote and the plain-drafts setup are the cheaper alternatives the
review named), 11 (share of runs with a letter, per arm).

## CELL 68 SCREEN RECORD (2026-10-13) — which public questions leave room to improve; output of the registered screen

Recorded automatically by the run queue (step `c68-screen`, 2026-10-13T09:16:22Z, commit 6448f19 checked out, 1 attempt(s)). The block below is the unedited output of the registered scoring stage. Its verdict words come from rules fixed in the registration above; nothing in this entry is an interpretation. The analyst's reading follows as a separate entry.

```
  category   screened  kept  right (all draws)  draws
  law             193    50              0.421    991
  health          381    50              0.750   1937
  business        400    36              0.842   2030
SCREEN: 136 items kept (runs need 60) -> PASS
```

## CELL 68 SCREEN READING (2026-10-13) — 136 questions kept (law 50, health 50, business 36 at the cap); five were kept on replies with no readable letter; a check that leaves them out is fixed now, before any setup's result is read

Written while step `c68-runs` was running. Nothing from the setups' runs
(`bench/runs/cell68_runs.jsonl`) has been read for this entry. Figures
come from `bench/analysis/cell68/screen_checks.py`, which reads only the
screen's draws.

**What ran.** 4,958 single-model draws on 974 candidate questions, from
2026-10-09 23:48Z to 2026-10-13 09:16Z (81.5 hours). Law reached its 50
after 193 candidates. Health reached 50 after 381. Business stopped at
the 400-candidate cap with 36. In all 136 questions were kept, more than
the 60 the runs need. No draw hit the context limit, and seven needed a
second try after an empty reply.

| section | candidates | kept | share of draws right | mean seconds per draw |
|---|---|---|---|---|
| law | 193 | 50 | 0.421 | 57 |
| health | 381 | 50 | 0.750 | 33 |
| business | 400 | 36 | 0.842 | 76 |

**Time.** The screen took 81 hours against the 30 to 50 projected in the
registration. Two things account for it. Health and business kept far
fewer questions than law (one in eight and one in eleven, against one in
four), and business questions that need a calculation often took several
minutes of reasoning, up to 15,484 output tokens. The machine also slept
for five hours on 2026-10-10 (lid closed on battery, 14:16Z to 19:16Z),
which stretched two draws to two and three hours of clock time. Those
draws finished normally on waking and are scored as they came.

**Which questions were kept.** Law is almost all professional law (46 of
50). Health is spread over eight sources, with professional medicine
kept least often (6 of 113 screened). Business is mostly the
calculation-heavy STEMEZ set (22 of 36), then marketing (7), management
(3) and finance from TheoremQA (3). The business breakdown will have wide
intervals with 36 questions.

**How the counts read.** Because draws stop once the decision is fixed,
most kept questions were decided after four draws (two right, two
wrong): 66 of 136. The count of right draws is out of the draws used,
not out of six.

**Wrong answers agree with each other.** In 85 of the 136 kept questions,
every wrong draw (two or more) chose the same letter. So most kept
questions have one competing answer, not scattered guesses. That is the
case where a vote of four can go either way. It is also where a disputed
or wrong key would show. Nothing about the setups is predicted from it.

**Replies with no readable letter.** 38 of 4,958 draws (0.8%) gave no
letter the registered parser accepts, and the screen counts them as
wrong, as registered.

| kind | draws |
|---|---|
| two or more letters on the ANSWER line, such as "ANSWER: FG" | 17 |
| an ANSWER line in another form | 13 |
| a bare letter as the whole reply | 5 |
| no ANSWER line | 3 |

The rule is right for replies naming two letters. The question has one
key, and such a reply does not choose. The rule is strict for the bare
letters and for a letter given only in a boxed formula. Eight kept
questions have at least one unread draw. In five of them the unread
replies give the key letter in one of those strict-rule forms: q449
(boxed D), q557 (boxed "Answer B" twice), q6382 (bare A twice), q6690
(bare A) and q6741 (bare E twice). Read leniently, four of the five
would have been rejected as too easy (five or six right), and q6690
would have needed more draws. The other three (q1291, q6333, q6740) are
kept because of two-letter replies, which is correct by the rule.

**A check fixed now.** With the setups' results, the three predictions'
comparisons will also be reported without the five questions q449, q557,
q6382, q6690 and q6741. This check is chosen after the screen and before
any result of the setups has been read. It is not a registered test. The
registered verdicts stay those of all 136 questions. The same parser
scores every setup, and the share of runs giving a letter is reported
per setup. That share shows whether this strictness falls harder on one
setup than another, for example on the single answer against the
editor.

**Revised timing.** Step `c68-runs` began at 09:16Z. Its own progress line
projects about 50 hours for 136 questions, about 22 minutes per question
for three replicates, against the 35 hours registered. The chain step
would then take about 80 hours. Expected end of `c68-runs` about
2026-10-15 11:00Z, and of the chain about 2026-10-18 to 19.

## CELL 68 VERDICT (2026-10-16) — single answer, vote, plain drafts with the editor, and the pipeline; verdict lines as printed by the registered script, reading to follow

Recorded automatically by the run queue (step `c68-runs`, 2026-10-16T07:04:24Z, commit c4263e1 checked out, 1 attempt(s)). The block below is the unedited output of the registered scoring stage. Its verdict words come from rules fixed in the registration above; nothing in this entry is an interpretation. The analyst's reading follows as a separate entry.

```
==============================================================================
CELL 68 — the founding question at equal cost, on public items with headroom
==============================================================================
screen: 136 items kept; law 50 of 193 (draw accuracy 0.421); health 50 of 381 (draw accuracy 0.750); business 36 of 400 (draw accuracy 0.842)

  arm                                items  runs  accuracy  answered  set aside  tokens/run
  a  direct, one answer                136  1632     0.496     0.990          0        1960
  b  vote of four direct               136   408     0.561     1.000          0        7839
  b2 three direct + editor             136   408     0.544     0.993          0        7421
  c  pipeline: three roles + editor    136   408     0.566     0.988          0        7936
  d  assembled chain                  not run

P68.1  pipeline minus one direct answer (system level, 4 calls vs 1): +0.070 [+0.018, +0.123]  sign-flip p = 0.0090  (n = 136 items)
P68.2  pipeline minus three direct + the same editor (one factor):  +0.022 [-0.034, +0.078]  sign-flip p = 0.4875  (n = 136 items)
P68.3  chain minus pipeline (system level; margin -0.05):         n/a

VERDICT LINES (as registered)
  P68.1: SUPPORTED — +0.070 [+0.018, +0.123]  sign-flip p = 0.0090  (n = 136 items)
  P68.2: NOT SHOWN — the interval includes zero
  P68.3: NOT EVALUABLE — arm (d) not run

descriptive (registered as descriptive, not tests)
  pipeline minus vote of four (the design's P68.2; two factors)   +0.005 [-0.061, +0.071]  sign-flip p = 0.9447  (n = 136 items)
  vote of four minus one answer                                   +0.066 [+0.031, +0.100]  sign-flip p = 0.0004  (n = 136 items)
  three direct + editor minus vote of four (4 calls each)         -0.017 [-0.071, +0.036]  sign-flip p = 0.5972  (n = 136 items)
  three direct + editor minus one answer                          +0.048 [+0.005, +0.092]  sign-flip p = 0.0343  (n = 136 items)

  by category (P68.1, P68.2, P68.3 differences)
   law       1: +0.072 [-0.027, +0.170]  sign-flip p = 0.1622  (n = 50 items)   2: +0.047 [-0.066, +0.159]  sign-flip p = 0.4784  (n = 50 items)   3: n/a
   health    1: +0.047 [-0.032, +0.125]  sign-flip p = 0.2569  (n = 50 items)   2: +0.013 [-0.065, +0.092]  sign-flip p = 0.8625  (n = 50 items)   3: n/a
   business  1: +0.102 [-0.001, +0.205]  sign-flip p = 0.0627  (n = 36 items)   2: +0.000 [-0.103, +0.103]  sign-flip p = 1.0000  (n = 36 items)   3: n/a

  by original source, 10 or more items (P68.2 difference)
   ori_mmlu-professional_law         +0.043 [-0.069, +0.156]  sign-flip p = 0.5215  (n = 46 items)
   stemez-Business                   -0.015 [-0.131, +0.101]  sign-flip p = 1.0000  (n = 22 items)
   ori_mmlu-nutrition                +0.089 [-0.089, +0.266]  sign-flip p = 0.4375  (n = 15 items)

  pipeline: final letter is one a proposer gave 0.961; proposers' letters parsed 0.984
```

## CELL 68 READING (2026-10-16) — four calls beat one by 7 points, but a vote of four plain answers gains as much; the roles are not shown to add accuracy over plain drafts given the same editor

Written while step `c68-chain` runs. Rows of the chain are not read here.
Figures beyond the registered output come from
`bench/analysis/cell68/reading_checks.py`. Everything in this entry except
the verdict lines and section A was computed after the results were seen,
and is descriptive.

**The registered verdicts.**

| prediction | difference (question level, 95% interval) | verdict |
|---|---|---|
| P68.1: pipeline minus one direct answer (4 calls against 1) | +0.070 [+0.018, +0.123], p = 0.009 | SUPPORTED |
| P68.2 (primary): pipeline minus three plain drafts with the same editor | +0.022 [−0.034, +0.078], p = 0.49 | NOT SHOWN |
| P68.3: chain minus pipeline | waits for step `c68-chain` | — |

Accuracy over 136 questions and three replicates: one direct answer
0.496, vote of four 0.561, plain drafts with the editor 0.544, pipeline
0.566. Every run gave a readable letter in 98.8% to 100% of cases. No run
hit the context limit and none was set aside. The single answer's 0.496
on fresh draws shows the screen did its job: the kept questions are ones
the model gets right about half the time, so no setup started at a
ceiling.

**The gain over one answer is matched by sampling.** A plain vote of four
direct answers gains +0.066 [+0.031, +0.100] over one answer. The
pipeline minus that vote is +0.005 [−0.061, +0.071], the design's
original two-factor comparison. Plain drafts with the editor gain +0.048
[+0.005, +0.092] over one answer. So on these questions the four-call
pipeline's advantage over one call is about the size of what four calls
of any kind gain. The registered primary test, roles against plain
drafts with everything else equal, comes out at +0.022. Its interval
runs from −0.034 to +0.078. That is a limit of size: an advantage of up to
about 8 points for the roles, or a disadvantage of up to 3, is still
possible. It is not evidence that the roles add nothing.

**Wording rule from this reading.** Write "the pipeline beat one answer,
and a vote of four plain answers did as well", never "the roles explain
the gain" or "the roles add nothing".

**A. The check fixed before the results (screen reading).** Without the
five questions kept on unreadable replies (q449, q557, q6382, q6690,
q6741), nothing moves: P68.1 +0.069 [+0.014, +0.123], P68.2 +0.023
[−0.035, +0.081], pipeline minus vote +0.003, vote minus one answer
+0.066.

**B. The drafts themselves.** A role-prompted draft is no more accurate
than a plain direct draw: −0.008 [−0.041, +0.025] at question level
(draft accuracy 0.488 against 0.497). By section and role, none of the
gaps is large, and the role that matches the section is not the best one:
the legal analyst on law 0.453 (direct 0.442), the healthcare analyst on
health 0.553 (direct 0.540), the finance analyst on business 0.435
(direct 0.509, and the healthcare analyst 0.556). These cells hold 108
to 150 drafts each from 36 to 50 questions, and differences of this size
are within their noise.

**C. What the editor does.** In both setups the editor mostly follows
the majority of its three drafts. It gives a letter no draft gave in
3 to 4% of replicates, and it overrules three unanimous drafts in 5 of
408 in each setup. When the drafts split two to one, it takes the
minority letter in about one case in seven. It does so as often when that
moves it away from the right answer as toward it (plain drafts: 29
rescues of a right minority, 29 departures from a right majority; role
drafts: 27 and 30). Final accuracy against the majority of its own three
drafts: plain drafts 0.544 against 0.547, role drafts 0.566 against 0.529.
The editor thus adds nothing over a vote of plain drafts and about 4
points over a vote of role drafts. A plausible reason, not tested, is that
role drafts carry more reasoning: one plain draft in three is a bare
ANSWER line after the model's hidden reasoning (median 372 characters),
against one role draft in seven (median 1,229 characters). This is part of
what the role prompt changes, not a second factor.

**D. No order effect.** The final letter equals the draft listed first,
second and third in 0.65, 0.66 and 0.64 of plain-draft replicates and
0.67, 0.63 and 0.67 of pipeline replicates. On three-way splits the
editor chose each position about equally often. The first-listed
preference of Cell 63 does not appear here. There the contributions
conflicted on a figure, and here they disagree on a choice.

**E. Unreadable answers.** 17 of 1,632 direct draws (1.0%), 3 of 408
plain-draft editor replies and 5 of 408 pipeline replies gave no letter
the registered parser reads. A lenient reading would give the key in 4
of the 17 direct draws and in none of the others, so the strict parser
lowers the single answer's accuracy by at most 0.003. It does not touch
the comparison between the two editor setups.

**F. Cost.** Tokens per run: one answer 1,960; vote 7,839; plain drafts
with the editor 7,421; pipeline 7,936. The three four-call setups are
within 7% of each other, so P68.2 and the vote comparison are at matched
cost by tokens as well as by calls. Clock time: the pipeline's four calls
took 270 seconds on average, four plain draws about 310.

**G. By section.** Every section's P68.2 interval includes zero (law
+0.047, health +0.013, business 0.000). The pipeline's gain over one
answer is largest in business (+0.102 [−0.001, +0.205]) and smallest in
health (+0.047). Single-draw accuracy by replicate ranges 0.45 to 0.54,
so the replicates are similar.

**What this changes.** This is the project's first test of its founding
question with room to improve and with sampling held equal. On public
ten-option questions in law, health and business, for gpt-oss:20b, a
council of three role-prompted analysts and an editor answers more
accurately than one call. But a plain vote of four answers does as well,
and the same editor given three plain drafts comes within 2 points. The
roles have not been shown to add accuracy beyond sampling the model
several times. The answer is limited to one model, to multiple-choice
questions the model gets right about half the time, and to differences
larger than about 6 points. The chain (P68.3) is scored when step
`c68-chain` ends, projected about 2026-10-18 17:00Z (18 of 136 questions
in 7.7 hours).

## CELL 68 VERDICT (2026-10-18) — the assembled chain added; verdict lines as printed by the registered script, reading to follow

Recorded automatically by the run queue (step `c68-chain`, 2026-10-18T19:33:25Z, commit 986de2e checked out, 1 attempt(s)). The block below is the unedited output of the registered scoring stage. Its verdict words come from rules fixed in the registration above; nothing in this entry is an interpretation. The analyst's reading follows as a separate entry.

```
==============================================================================
CELL 68 — the founding question at equal cost, on public items with headroom
==============================================================================
screen: 136 items kept; law 50 of 193 (draw accuracy 0.421); health 50 of 381 (draw accuracy 0.750); business 36 of 400 (draw accuracy 0.842)

  arm                                items  runs  accuracy  answered  set aside  tokens/run
  a  direct, one answer                136  1632     0.496     0.990          0        1960
  b  vote of four direct               136   408     0.561     1.000          0        7839
  b2 three direct + editor             136   408     0.544     0.993          0        7421
  c  pipeline: three roles + editor    136   408     0.566     0.988          0        7936
  d  assembled chain                   136   408     0.456     0.946          0       23204
  chain runs whose plan could not be parsed (scored as no answer): 2

P68.1  pipeline minus one direct answer (system level, 4 calls vs 1): +0.070 [+0.018, +0.123]  sign-flip p = 0.0090  (n = 136 items)
P68.2  pipeline minus three direct + the same editor (one factor):  +0.022 [-0.034, +0.078]  sign-flip p = 0.4875  (n = 136 items)
P68.3  chain minus pipeline (system level; margin -0.05):         -0.110 [-0.176, -0.044]  sign-flip p = 0.0016  (n = 136 items)

VERDICT LINES (as registered)
  P68.1: SUPPORTED — +0.070 [+0.018, +0.123]  sign-flip p = 0.0090  (n = 136 items)
  P68.2: NOT SHOWN — the interval includes zero
  P68.3: FALSIFIED — the chain is less accurate: -0.110 [-0.176, -0.044]  sign-flip p = 0.0016  (n = 136 items)

descriptive (registered as descriptive, not tests)
  pipeline minus vote of four (the design's P68.2; two factors)   +0.005 [-0.061, +0.071]  sign-flip p = 0.9447  (n = 136 items)
  vote of four minus one answer                                   +0.066 [+0.031, +0.100]  sign-flip p = 0.0004  (n = 136 items)
  three direct + editor minus vote of four (4 calls each)         -0.017 [-0.071, +0.036]  sign-flip p = 0.5972  (n = 136 items)
  three direct + editor minus one answer                          +0.048 [+0.005, +0.092]  sign-flip p = 0.0343  (n = 136 items)

  by category (P68.1, P68.2, P68.3 differences)
   law       1: +0.072 [-0.027, +0.170]  sign-flip p = 0.1622  (n = 50 items)   2: +0.047 [-0.066, +0.159]  sign-flip p = 0.4784  (n = 50 items)   3: -0.107 [-0.229, +0.016]  sign-flip p = 0.1087  (n = 50 items)
   health    1: +0.047 [-0.032, +0.125]  sign-flip p = 0.2569  (n = 50 items)   2: +0.013 [-0.065, +0.092]  sign-flip p = 0.8625  (n = 50 items)   3: -0.067 [-0.176, +0.043]  sign-flip p = 0.2876  (n = 50 items)
   business  1: +0.102 [-0.001, +0.205]  sign-flip p = 0.0627  (n = 36 items)   2: +0.000 [-0.103, +0.103]  sign-flip p = 1.0000  (n = 36 items)   3: -0.176 [-0.290, -0.062]  sign-flip p = 0.0075  (n = 36 items)

  by original source, 10 or more items (P68.2 difference)
   ori_mmlu-professional_law         +0.043 [-0.069, +0.156]  sign-flip p = 0.5215  (n = 46 items)
   stemez-Business                   -0.015 [-0.131, +0.101]  sign-flip p = 1.0000  (n = 22 items)
   ori_mmlu-nutrition                +0.089 [-0.089, +0.266]  sign-flip p = 0.4375  (n = 15 items)

  pipeline: final letter is one a proposer gave 0.961; proposers' letters parsed 0.984
```

## CELL 68 READING (2026-10-19) — the assembled chain is 11 points less accurate than the plain pipeline and no better than one answer; Cell 68 complete

Figures beyond the registered output come from
`bench/analysis/cell68/chain_checks.py`. Everything in this entry except
the verdict lines and the check without the five questions was computed
after the results were seen, and is descriptive.

**The registered verdict.** P68.3, chain minus pipeline with a margin of
−0.05: **−0.110 [−0.176, −0.044]**, p = 0.002, FALSIFIED. The chain was
right in 0.456 of runs, the pipeline in 0.566. Step `c68-chain` ran
from 2026-10-16 07:04Z to 2026-10-18 19:33Z (60.5 hours, including a
stall of about 2 hours 20 minutes on 2026-10-16, described below).

**Against the other setups.**

| chain minus | difference (question level) |
|---|---|
| one direct answer | −0.040 [−0.094, +0.014], p = 0.15 |
| vote of four | −0.105 [−0.176, −0.034], p = 0.006 |
| plain drafts with the editor | −0.088 [−0.157, −0.020], p = 0.017 |
| pipeline | −0.110 [−0.176, −0.044], p = 0.002 |

Without the five questions kept on unreadable replies: −0.112 [−0.180,
−0.043]. So the chain, at about 23,000 tokens and eight calls a run,
was no more accurate than one call of about 2,000 tokens, and less
accurate than every four-call setup.

**Silence is not the cause.** The chain gave no readable letter in 22 of
408 runs (5.4%, against 1.2% for the pipeline). Two had a plan that could
not be parsed, 11 had no ANSWER line, and the rest had an ANSWER line
with no letter, two letters or "None". A lenient reading would find the
key in 2 of the 22, which moves the difference only to −0.105 [−0.172,
−0.039]. Among runs that gave a letter, the chain was right in 0.482 and
the pipeline in 0.573.

**It makes different mistakes.** Of the chain's 200 wrong letters, 32%
are the letter the model's direct draws chose most often for that
question. For one direct draw, the plain-draft editor and the pipeline
the figure is 50%, 55% and 51%. So the chain does not only fail where the
model alone fails: it moves away from answers the model alone gets right,
toward other wrong options.

**What can and cannot be said about why.** The chain differs from the
pipeline in several ways at once: a quantities step, a plan that splits
the question into three sub-questions, specialists who answer their
sub-question and not the question, a tension list, a follow-up to one
specialist and a final step. This is a system comparison and does not
identify the part that costs accuracy. The runner stored the chain's
final reply and its call records but not the intermediate texts (plan,
sub-questions, contributions, tension list), so they cannot be read now.
Two observations, neither a cause: the follow-up went to the healthcare
analyst in 233 of 408 runs, including 86 of 150 on law questions and 76
of 108 on business questions, because the router takes the first role
named in the tension list. And in the 115 runs with no follow-up the
chain was right in 0.383, against 0.498 when the healthcare analyst was
asked (an observational split).

**Scope.** The chain was built for open advisory questions, with a plan
for each one. These are ten-option knowledge questions with one key,
which may be the worst case for splitting a question into domain
sub-questions. The result says the assembled system loses accuracy on
this kind of question. It says nothing about its open-ended reports,
where Cell 61 found no preference difference.

**The stall on 2026-10-16.** At about 23:00Z a second client began calling
the model server: seven "generate" requests, which the queue does not
use, and status polls every six seconds. No other client appears in the
server log for the whole ten days. The queue's requests then made no
progress until 01:26Z, when the server's model process restarted. Every
chain run written carries the registered runner checksum and seed, none
hit the context limit, and all 408 finished, so the stall cost time, not
data.

**Cell 68 as a whole.** On 136 public questions where the model alone is
right about half the time, with one model in every part:

- four calls beat one (pipeline +0.070, vote +0.066, plain drafts with
  the editor +0.048);
- the role prompts are not shown to add accuracy over plain drafts given
  the same editor (+0.022 [−0.034, +0.078]), and role drafts are no more
  accurate than plain draws;
- the assembled chain falls 11 points below the plain pipeline and does
  no better than one call.

The founding question, whether a council of role-prompted specialists
answers better than one model, now has its first test with room to
improve and equal cost. Its answer is: better than one call, not
distinguishable from sampling the same model several times, and the
fuller system is worse. The claims file has two new rows, notes on the
accuracy, preference and Cell 61 rows, and directive 17 on wording.

**What stays open.** Whether the roles add a few points (the interval
allows up to 8): about four times the questions would be needed to see
3. Which part of the chain costs accuracy: a run that stores the
intermediate texts, or one that removes one step at a time. Whether any
of this holds for another model or for open questions with a checkable
answer.

## MODEL INVENTORY (2026-11-08) — every local model the cells used: where it came from, its exact version, which cells name it, and how to get it back; three more removed with the author's approval

Written before three models were removed from the machine, at the
author's request on 2026-11-08: Llama3-Med42-8B and Saul-Instruct-v1
(both GGUF files from Hugging Face) and `qwen-finance-r:coe`. Four
others had been removed on 2026-10-19 for the same reason, to free disk
space: BioMistral-7B, OpenBioLLM-Llama3-8B, Meditron3-Qwen2.5-7B and
`deepseek-r1:7b`. Nothing in this entry changes any result.

**Where the details are.** `docs/models/installed_2026-11-08.json` lists
every model installed before the removal, with its full weights SHA-256,
size, quantization, parameter count and context length.
`docs/models/removed_2026-10-19.json` does the same for the four removed
earlier. `docs/models/modelfiles/` holds each installed model's
Modelfile as Ollama reported it (template, stop tokens, parameters), and
`docs/models/manifests/` each model's manifest with every layer digest.

**Which version a run used.** Run records from Cell 62 on carry the
model's Ollama ID (the `digest` field, 12 hexadecimal characters). Run
records before Cell 62 carry no version. A model is the same as the one
the runs used when its Ollama ID matches, or at least when its weights
SHA-256 matches.

**The models.** "Cells" lists the cells whose notebook entries name the
model; a mention is not always a run.

| model (Ollama name) | Ollama ID | weights SHA-256 (start) | source | cells that name it | status |
|---|---|---|---|---|---|
| `gpt-oss:20b` | 17052f91a42e | e7b273f96360 | Ollama library | most cells from 6 to 68; the editor and the model in every role from Cell 30 on | installed |
| `qwen3-vl:30b-a3b-instruct` | c871fc73fabc | 8088c24b807c | Ollama library | 33, 43, 43-R, 44, 48, 61 to 66 | installed |
| `phi4:14b` | ac896e5b8b34 | fd7b6731c33c | Ollama library | 6, 6b, 6c, 8B, 13, 22, 25, 30 to 32, 36, 39, 43-R, 46, 55, 62 to 65; the original council's lead | installed |
| `qwen2.5:7b-instruct` | 845dbda0ea48 | 2bada8a74506 | Ollama library | 6b, 6c, 7b, 8B, 11, 12, 15, 16, 23, 25, 30, 32, 35, 36, 42, 43, 43-R, 51, 55, 62, 64, 65 | installed |
| `llama3:8b-instruct-q4_K_M` | 9b8f3f3385bf | 8d2bf4416eb1 | Ollama library | 42, 55, 62, 64, 65 | installed |
| `mistral:7b-instruct-v0.3-q4_K_M` | 6577803aa9a0 | f5074b1221da | Ollama library | 8B, 15, 25, 36, 55, 62, 64, 65 | installed |
| `nomic-embed-text:latest` | 0a109f422b47 | 970aa74c0a90 | Ollama library | 53, 54, 60, 66 | installed |
| `qwen-lead-repro:coe` | 7c4fb321f2ea | f9577397f372 | the project's own fine-tune | 6b | installed; **cannot be rebuilt** |
| `qwen-finance-repro:coe` | 7a9a002a1f49 | d61c89790299 | the project's own fine-tune | 3 | installed; **cannot be rebuilt** |
| `med42-repro:coe` | 4b01b57acbcd | 65199020d038 | the project's own fine-tune | 3, 8B | installed; **cannot be rebuilt** |
| `saul-repro:coe` | 7c99a2132b63 | 0ebbbaa3450f | the project's own fine-tune | 3 | installed; **cannot be rebuilt** |
| `huggingface.co/mradermacher/Llama3-Med42-8B-GGUF:Q4_K_M` | fd9af25fd11f | 08858c3ad67e | Hugging Face `mradermacher/Llama3-Med42-8B-GGUF`, file `Llama3-Med42-8B.Q4_K_M.gguf` | 3, 8B, 15, 33, 55; the original council's healthcare seat | removed 2026-11-08 |
| `huggingface.co/MaziyarPanahi/Saul-Instruct-v1-GGUF:Q4_K_M` | b7aa80544c1d | 3119ee88ad78 | Hugging Face `MaziyarPanahi/Saul-Instruct-v1-GGUF`, file `Saul-Instruct-v1.Q4_K_M.gguf` | 5, 33, 55; the original council's legal seat | removed 2026-11-08 |
| `qwen-finance-r:coe` | 3c30df8f8ff9 | 1bf46a97f6e7 | Hugging Face `pate2464/Qwen-Open-Finance-R-8B-FP8-Q8_0-GGUF`, file `qwen-open-finance-r-8b-fp8-q8_0.gguf`, wrapped by `train/qwen-finance.Modelfile` | 3, 16, 33; the original council's finance seat | removed 2026-11-08 |
| `hf.co/MaziyarPanahi/BioMistral-7B-GGUF:Q4_K_M` | 61e57dc40f0c | 3a73107045df | Hugging Face `MaziyarPanahi/BioMistral-7B-GGUF`, file `BioMistral-7B.Q4_K_M.gguf` | 8B, 15, 42, 55 | removed 2026-10-19 |
| `hf.co/mradermacher/OpenBioLLM-Llama3-8B-GGUF:Q4_K_M` | a8e3e18aa5a1 | e5b33d9482e2 | Hugging Face `mradermacher/OpenBioLLM-Llama3-8B-GGUF`, file `OpenBioLLM-Llama3-8B.Q4_K_M.gguf` | 8B, 16, 42, 55 | removed 2026-10-19 |
| `huggingface.co/mradermacher/Meditron3-Qwen2.5-7B-GGUF:Q4_K_M` | 56fe1afd89dc | 7a1036a90d9c | Hugging Face `mradermacher/Meditron3-Qwen2.5-7B-GGUF`, file `Meditron3-Qwen2.5-7B.Q4_K_M.gguf` | 42, 55 | removed 2026-10-19 |
| `deepseek-r1:7b` | 755ced02ce7b | 96c415656d37 | Ollama library | 43-R, 55 | removed 2026-10-19 |

**Checked before the removal.** On 2026-11-08 each of the six
Hugging Face files above was still published, and its SHA-256 on Hugging
Face equals the weights SHA-256 Ollama held (full values in the two JSON
files). A fresh download therefore gives the same weights the cells
used. The installed `qwen-finance-r:coe` matches `train/qwen-finance.Modelfile`
in template and stop tokens; the two differ only in quoting.

**How to get a model back.**

- Hugging Face GGUF models: pull under the exact name the code uses, then
  check the weights against the table.

  ```bash
  ollama pull huggingface.co/mradermacher/Llama3-Med42-8B-GGUF:Q4_K_M
  ollama pull huggingface.co/MaziyarPanahi/Saul-Instruct-v1-GGUF:Q4_K_M
  ```

  The two models removed in October were pulled under `hf.co/...` and
  `huggingface.co/...` names as listed in the table.
- `qwen-finance-r:coe`: pull the upstream file, then wrap it with the
  project's chat template. The Modelfile's own comment gives a stale path
  (`modelfiles/`); the file is in `train/`.

  ```bash
  ollama pull huggingface.co/pate2464/Qwen-Open-Finance-R-8B-FP8-Q8_0-GGUF
  ollama create qwen-finance-r:coe -f train/qwen-finance.Modelfile
  ```

  Without the template the upstream file discards system prompts (recorded
  in the Modelfile, 2026-05-05). The pulled upstream name and the new one
  share the same weights file, so the upstream name can be removed after.
- Ollama library models: `ollama pull <name>`. Library tags can be
  updated, so compare the Ollama ID with the table; a different ID means
  the weights or settings may differ from the runs.
- To verify any model: the weights SHA-256 is the `sha256-...` blob named
  on the `FROM` line of `ollama show --modelfile <name>`.

**The four `-repro:coe` fine-tunes cannot be rebuilt.** Their Modelfiles
(`train/*-repro.Modelfile`) point to GGUF files under `train/gguf/` that
are no longer on disk, so Ollama holds the only copy. They were kept. To
free their 19 GB later, export each first, for example by copying the
blob named on its `FROM` line together with `docs/models/modelfiles/`.
The original council app (`council/cabinet.py`) also names models that
are not installed now (`saul-dpo:coe`, `saul-sft:coe`, `med42-orpo:coe`
and others); this inventory covers what was installed in October and
November 2026.

## MODEL INVENTORY CORRECTION (2026-11-08) — the four "-repro:coe" models are conversions of published base models, not fine-tunes, and can be rebuilt; two base-model folders and two duplicate files removed after checking

**What was wrong.** The MODEL INVENTORY entry above, written earlier the
same day, calls `qwen-lead-repro:coe`, `qwen-finance-repro:coe`,
`med42-repro:coe` and `saul-repro:coe` "the project's own fine-tune" and
says they "cannot be rebuilt". Both statements are wrong. The build
scripts show that each is the unmodified published base model put
through the project's own conversion: the "A′ conversion control" of the
July 2026 preference-training experiments, built so that a trained model
would differ from it only in its weights. The base models are still
published, so all four can be rebuilt. The table above should read
"conversion of a published base model" and "installed; rebuildable"
for these four. Nothing else in that entry changes.

| model | base model on Hugging Face | revision | built by |
|---|---|---|---|
| `qwen-finance-repro:coe` | `OVHaiLLM/Qwen-Open-Finance-R-8B` (download needs a login and accepting its terms) | b9456a55baccabff3e09ba5f1cd6b39f916bc26c | `train/run_cell3_finance.sh` |
| `qwen-lead-repro:coe` | `Qwen/Qwen2.5-7B-Instruct` | a09a35458c702b33eeacc393d103063234e8bc28 | `train/run_cell6b_lead.sh` |
| `med42-repro:coe` | `m42-health/Llama3-Med42-8B` | ceab7e7ee4b9dbde7ba82867f34274db51487d83 (unchanged since 2024-08-20) | `train/run_cell3_health.sh` |
| `saul-repro:coe` | `Equall/Saul-7B-Instruct-v1` | 2133ba7923533934e78f73848045299dd74f08d2 (unchanged since 2024-03-10) | Phase 0 of `archive/dpo_2026-07/RUNBOOK_DPO_PROMPT_TRANSFER.md` (through MLX and a no-op fuse, then the same conversion) |

Each was converted with `convert_hf_to_gguf.py` from a clone of
llama.cpp (`https://github.com/ggml-org/llama.cpp`, commit
f36e5c348bc8795c34f9a038e58876e7a8423d4d, at `train/llama.cpp/`, not in
git) to f16, then quantized to Q4_K_M with Homebrew's `llama-quantize`,
whose version was not recorded. Each Modelfile is in `train/` and in git.
A rebuild gives the same base weights. The GGUF file may still differ
byte for byte if the quantizer has changed, so compare the rebuilt
file's SHA-256 with the weights SHA-256 in the inventory table.

**Base-model folders removed (about 48 GB).** At the author's request,
`train/models/Qwen2.5-7B-Instruct` (15.2 GB) and
`train/models/Qwen-Open-Finance-R-8B` (32.8 GB) were removed after these
checks, whose per-file results are in `docs/models/hf_bases.json`:

- Qwen2.5-7B-Instruct: all four weight files are byte-identical to the
  published revision a09a3545 (SHA-256 against Hugging Face's).
- Qwen-Open-Finance-R-8B: Hugging Face does not show its checksums
  without a login. The records the download tool kept beside the files
  (revision and SHA-256 of each file at download, 2026-07-24) match all
  seven weight files, so they are revision b9456a55 as published. One
  file was changed after download: `tokenizer_config.json` (5,430 bytes
  published, 5,649 local). The local version is saved at
  `docs/models/hf_bases/Qwen-Open-Finance-R-8B/tokenizer_config.local-edit.json`;
  restore it after a fresh download to reproduce the folder as it was.

To get either folder back, run the download the build script runs, with
the revision pinned, for example:

```bash
.venv-train/bin/python -c "from huggingface_hub import snapshot_download; snapshot_download('Qwen/Qwen2.5-7B-Instruct', revision='a09a35458c702b33eeacc393d103063234e8bc28', local_dir='train/models/Qwen2.5-7B-Instruct')"
```

**Duplicate files replaced (about 8.1 GB).** The folders
`train/adapters/qwen-lead-cal`, `qwen-lead-orpo` and `qwen-lead-prov`
each held the same 4-bit copy of the Qwen2.5 base model as
`model.safetensors` (SHA-256 a98ff6e7cabb3247bf8ddd30715e6e4850f2632af43c6004c1edac8db10e4a7f).
The copies in the first two were replaced by hard links to the third, so
all three folders still load. These files are excluded from git. The
trained adapters in those folders and in the other adapter folders
(`adapters.safetensors`, 44 to 57 MB each) are tracked in git and on
GitHub, so the results of the preference-training cells do not depend
on this machine.

**Kept.** The Josiefied-Qwen2.5-7B model in the Hugging Face cache (not
used by this project), the DeBERTa NLI model (an instrument of Cells 19
to 21), `train/gguf/qwen-lead-prov-Q4_K_M.gguf`, and the four
`-repro:coe` models in Ollama.

## SECOND REVIEW (2026-11-08) AND PAPER DRAFT v0.6 — corrections to the Cell 68 reading and to directive 17

At the author's request the assistant reviewed paper draft v0.5 as a
thesis committee would: `docs/BOARD_REVIEW_2026-11-08.md`, figures from
`bench/analysis/board_review/checks_2026-11-08.py` (reads stored
records, calls no model). Outcome: minor corrections as a registered
component study; not yet a paper about pipelines. The author then asked
for draft v0.6 ("Yes, draft v0.6"). No new runs; no registered verdict
changes.

**Corrections to the Cell 68 reading (entry at line 12925 and the
chain reading after it).**

- Line 12985, "When the drafts split two to one, it takes the minority
  letter in about one case in seven": wrong denominator. The 0.137 of
  `reading_checks.py` section B divides by all 408 replicates. Among
  two-to-one splits the editor takes the minority letter in about one
  case in four: 54 of 208 strict splits for plain drafts, 58 of 224 for
  role drafts (0.26 each). The script's own counter also counts two
  replies with no letter, where a draft had none, as "minority".
- "A vote of four plain answers did as well" (line 12962, line 13027
  and directive 17 in STATUS): an equivalence the data do not support.
  Pipeline minus vote +0.005 [-0.061, +0.071]; the 90% interval
  [-0.051, +0.061] fails an equivalence test even at a 0.05 margin.
  Write instead: the vote gained about as much (+0.066) and the two
  cannot be ranked. Directive 17 is rewritten in STATUS.
- Power of the primary: at the pre-run half-width of 0.07, P68.2 had
  about 0.29 power for a true +0.05 and 0.13 for +0.03 (0.42 and 0.18
  at the realised precision). P68.3 could be SUPPORTED only if the
  chain beat the pipeline by about 0.02 (half-width 0.066).
- The chain made 4 to 12 calls (two runs with an unparsed plan made 4).
- Checked and ruled down as causes of the chain's loss: the misrouted
  follow-up (law questions: right 0.442 with the healthcare proposer,
  0.389 with the legal one) and the 4,096-token allowance of the
  intermediate steps (20 runs used it all: right 0.550, against 0.451).
- Of the 136 questions, 111 come from the original MMLU (46 from
  professional law). A published annotation of MMLU errors (Gema et al.,
  NAACL 2025) finds 18 of 100 professional-law questions faulty, 11 with
  more than one correct answer. Not joined against the kept questions.

**Other corrections in the paper.** The third Cell 65 judge chose the
first-listed answer in 740 of 756 = 0.979, not "at least 98%". The
abstract no longer says all 68 experiments were registered before they
ran (66 entries; order verifiable only since October 2026).

**Draft v0.6.** New title, *Role-Prompted Aggregation on One 20B Model:
A Registered Study of Accuracy at Equal Cost, Component Behaviors and
Measurement Failures*. Cell 68 moved to Section 3; Table 1 is now every
registered outcome of Cells 62 to 68 (Holm across the four testable
primaries: 0.0005, 0.012, 0.11, 0.49); the five older claims kept as a
descriptive table; a section of measurement lessons; limitations for
model versions before Cell 62 and for the absence of an independent
rerun; four references checked against their sources (Zheng et al. 2024,
Huang et al. 2024, Smit et al. 2024, Gema et al. 2025). Full list in
`docs/PAPER_CHANGELOG.md`. STATUS (rows for the accuracy result, the
open question, directive 17, the paper row), README, the companion and
the site's plain text use the corrected wording.

**Still open from the first review:** a human check of any judge, and
an independent rerun of the analysis by someone outside the project.
No single script yet regenerates every number in the paper.

## CELL 69 PRE-REGISTRATION (2026-11-29, before any call on the test pool) — the assembled chain with industry models as seats, on the Cell 68 questions

**Why.** At the author's request (2026-11-29): set up the architecture of the
paper's figure "The design on one question" with the local industry models as
seats, run it on the public benchmark, and compare it with the same
architecture run by gpt-oss:20b under role prompts. Cell 68 ran only the
role-prompted version; the industry council (the original seats of this
program) was never checked against a public benchmark, and STATUS line 125
overstated Cell 68 as having "partly addressed" whether the domain seats buy
recall accuracy. This cell is that test.

**Runner.** `train/run_cell69_industry.py` (selftest | smoke | screen | solo |
runs | measure). Every prompt, temperature, token allowance, parser, kept
question and seed rule is imported from `train/run_cell68_equalcost.py`; the
chain is Cell 68's `chain()` line for line with the seat model as a
parameter, and now stores the quantities, plan, contributions, list of
disagreements and follow-up reply.

### Design

- **Questions.** The 136 MMLU-Pro questions kept by Cell 68's screen (law 50,
  health 50, business 36), in Cell 68's run order. Same file, same SHA-256.
- **The one change.** The model behind the three specialist seats (first
  contribution and follow-up reply). Same role system prompts.

  | seat | Cell 68 setup (d) | this cell |
  |---|---|---|
  | healthcare | gpt-oss:20b | `med42-repro:coe` (m42-health/Llama3-Med42-8B, Q4_K_M, ID 4b01b57acbcd) |
  | legal | gpt-oss:20b | `saul-repro:coe` (Equall/Saul-7B-Instruct-v1, Q4_K_M, ID 7c99a2132b63) |
  | finance | gpt-oss:20b | `qwen-finance-repro:coe` (Qwen-Open-Finance-R-8B, Q4_K_M, ID 7a9a002a1f49) |

  Planner, list of disagreements and final answer: gpt-oss:20b, ID
  17052f91a42e, the version Cell 68 ran. The seat swap bundles model identity,
  size (7 to 8B against 20B) and quantization; that is what "industry models as
  seats" means here. The finance seat is the 4-bit conversion; the original
  council used an 8-bit file of the same weights (removed 2026-11-08).
- **Not run, as in Cell 68.** The caveat list: it is attached after the answer
  and cannot change the letter.
- **Stages, in order.**
  1. *Screen* (the design's first part, repeated before use): the Cell 55
     screen on the three seat models, two scenarios, six answers each; a model
     fails if any answer has fewer than 800 visible characters. **If any seat
     model fails, the chain is not run** and the cell reports the screen.
  2. *Solo* (descriptive): each seat model answers every kept question
     directly with Cell 68's direct prompt, two draws.
  3. *Runs*: the industry chain, three replicates per question, interleaved per
     question with ONE fresh replicate of Cell 68's gpt-oss chain (same
     session) as a drift check.
- **Outcome.** The letter on the last ANSWER line of the final reply, against
  the public key (Cell 68's parser). No answer counts as wrong and is reported.

### Predictions (graded on question-level paired differences, 95% t-interval, exact sign-flip p)

- **P69.0 (drift check).** Fresh gpt-oss chain minus Cell 68's gpt-oss chain.
  Reported. If its interval excludes zero, P69.1 is also reported against the
  fresh replicate, labelled descriptive.
- **P69.1 (primary).** The industry-seat chain is more accurate than Cell 68's
  gpt-oss role-prompted chain (three replicates each). SUPPORTED if the
  interval lies above zero, FALSIFIED if below, otherwise NOT SHOWN.
- **P69.2.** Industry-seat chain against Cell 68's plain role-prompted pipeline
  (c). Same two-sided rule. (Not a margin test: the second review found that a
  "within 0.05" bar could only be passed by beating the comparison.)
- **P69.3.** Industry-seat chain against one direct answer (Cell 68 (a)). Same rule.
- **Descriptive.** Each seat model's solo accuracy by section, with the
  registered parser and a lenient second reading fixed after the smoke run
  (accepts "Final answer: X", "The answer is X"); readable-letter share per
  setup; follow-up routes; screen lengths.

### Attainability and size

Cell 68's chain-minus-pipeline interval had a half-width of 0.066 at 136
questions and three replicates. The same is expected here: **differences
smaller than about 7 points will be NOT SHOWN.** P69.1 can be SUPPORTED or
FALSIFIED in both directions at that size. Power for a true difference of
0.05 is about 0.3. More replicates of the same questions would not tighten
this much; more questions would.

### Checklist items that bite

1 (one factor: the seat model; bundles size and quantization, named above),
3 (the registered parser reads gpt-oss's final reply, as in Cell 68; seat
models' solo replies needed a lenient second reading, fixed before data),
4 and 12 (half-width 0.066; both directions attainable; the second review's
one-sided-bar lesson applied to P69.2), 5 (the comparison chain was run on
2026-10-16 to 18 with the same code and model version; a fresh same-session
replicate is the drift check; three fresh replicates would add about 40 hours),
6 (the 136 questions and every Cell 68 result are known; only the industry
runs are new), 9 (cheaper alternatives: the solo stage alone, or the industry
seats in the plain pipeline without the chain; the chain is what was asked
for), 11 (readable-letter share per setup).

### Expectation, stated before the run

Published work finds medical adaptations rarely beat their base models
(Jeong et al. 2024), and this program's in-house accuracy set gave the
specialist pipeline 56/60 against 57/59 for one model. The 7 to 8B seats are
also smaller than the 20B model they replace. The expected result is that the
industry chain is no more accurate than the gpt-oss chain, possibly less.

### Timing (from the smoke run on the validation split)

Smoke run 2026-11-29 on MMLU-Pro's 15 validation questions of the three
sections (not in the test pool; `bench/analysis/cell69/smoke.jsonl`, not
registered data):

- Seat models answering alone, 15 questions each: Med42 6 right (14
  readable), Saul 6 right (10 readable with the lenient reading, 5 with the
  registered parser), finance 8 right (15 readable). For comparison,
  gpt-oss's direct draws in Cell 68's smoke run were right in 19 of 24. The
  seats are much weaker than the model they replace, which is part of what
  this cell measures.
- Saul often writes "Final line: ANSWER: C"; Saul and the finance model
  sometimes write "ANSWER: <letter>F</letter>". The registered parser reads
  neither. This affects only the solo stage (the chain's final answer is
  always gpt-oss's), so the lenient reading above was fixed for the solo
  stage before any test question was sent.
- Industry chain, one question per section: 262, 317 and 341 seconds; all
  three right; no step used its whole allowance; the finance seat is the
  slowest step (41 to 124 seconds; it reasons before answering).
- Expected machine time: screen about 20 minutes; solo about 5 hours (136
  questions, three models, two draws); runs about 56 hours (408 industry
  chains at about 320 seconds and 136 fresh gpt-oss chains at about 530);
  about 2.5 days in all. Order: screen, solo, runs, measure, back to back.


## CELL 69 READING (2026-12-02) — with the industry models as seats the assembled chain is as accurate as with gpt-oss seats, within ±6 points; the chain stays 10 points below the plain pipeline

Verdict lines as printed by the registered measure stage
(`bench/analysis/cell69/measured.txt`). Figures beyond them come from
`bench/analysis/cell69/checks.py`, written after the results were seen; they
are descriptive, and the script calls no model.

**Timeline.** Registration commit 75a84f8 (recorded in 57f4762) was pushed to
origin as srbobo at 2026-11-29T15:13:53Z; the queue started at 15:14:03Z
(screen), so every test call came after the push. Screen 15:14Z to 15:45Z,
solo 15:45Z to 2026-11-30T04:59Z, runs 04:59Z to 2026-12-02T19:39Z (62.6
hours), measure 19:39Z. Model IDs at start: gpt-oss:20b 17052f91a42e,
med42-repro:coe 4b01b57acbcd, saul-repro:coe 7c99a2132b63,
qwen-finance-repro:coe 7a9a002a1f49; every record carries registration
75a84f8 and script SHA 2188cb5ceca10fa9.

**Deviations.** (1) Coverage 407/408 industry chains: one empty generation
(q223, replicate 1) was skipped by the retry loop and not re-attempted, as in
Cell 52. Counting it as wrong moves P69.1 from +0.007 to +0.005 [−0.054,
+0.064]. (2) The Mac slept from 2026-11-30 19:03Z to 19:53Z (lid closed on
battery). The finance-seat step then in progress (q6406, industry replicate
1) recorded 3,081 seconds of wall time; its reply ended normally and the run
continued on wake. No content was affected. (3) None other.

**Screen.** All three seat models passed (no answer under 800 characters;
shortest 1,410, 1,553 and 2,116). The chain ran as registered.

**The registered verdicts.**

| | difference (question level, 95% t-interval) | p | verdict |
|---|---|---|---|
| P69.0 fresh gpt-oss chain minus Cell 68's | −0.059 [−0.142, +0.025] | 0.19 | not shown (no drift detected) |
| **P69.1 industry chain minus gpt-oss chain (Cell 68)** | **+0.007 [−0.052, +0.067]** | 0.87 | **NOT SHOWN** |
| P69.2 industry chain minus plain pipeline (Cell 68) | −0.103 [−0.173, −0.033] | 0.006 | **FALSIFIED** |
| P69.3 industry chain minus one answer (Cell 68) | −0.032 [−0.089, +0.024] | 0.27 | NOT SHOWN |

Accuracy: industry chain 0.463, gpt-oss chain (Cell 68) 0.456, fresh gpt-oss
chain 0.397 (one replicate), pipeline 0.566, one answer 0.496. P69.2 also
holds after a Holm adjustment across the three (0.017). Because P69.0's
interval includes zero, P69.1 is reported against Cell 68's chain only, as
registered.

**What this says.** Putting Med42, Saul and Qwen-Open-Finance-R in the seats
did not change the chain's accuracy by a detectable amount: +0.7 points, with
an interval from −5 to +7. That interval is wider than ±0.05, so equivalence
is not shown either; do not write "as accurate as" or "did as well". The
expectation stated before the run (no better, possibly worse) is borne out
for "no better"; "worse" is not seen. Whichever seats it has, the chain is
about 10 points below the plain role-prompted pipeline with gpt-oss in every
part, and not shown to differ from one direct answer.

**The seats are weak alone and the chain does not reflect it.** Answering
alone (registered parser / lenient reading, two draws, 272 answers each):
Med42 0.246 / 0.254, Saul 0.136 / 0.173, finance 0.246 / 0.309, against
about 0.50 for gpt-oss answering once and 0.10 by chance. None is best on its
own field: Med42 is best on health (0.31) but the finance model is worst on
business (0.21 / 0.29) and Saul is near chance on law (0.12 / 0.15). Yet the
chain with these seats lands where the chain with gpt-oss seats does. A
reading consistent with this, NOT tested here, is that the letter is set
mostly by gpt-oss's own steps (identify, plan, tension list, final answer)
and the seats' text matters little to it. Testing that would need a chain
whose seat texts are removed or replaced, one factor at a time.

**By section (descriptive, not registered).** Industry chain minus Cell 68
chain: law −0.007 [−0.105, +0.091], health −0.013 [−0.126, +0.099],
business +0.056 [−0.042, +0.153]. No section shows a specialist advantage.

| section | industry chain | gpt-oss chain (C68) | fresh gpt-oss chain | pipeline (C68) | one answer (C68) |
|---|---|---|---|---|---|
| law (50) | 0.400 | 0.407 | 0.340 | 0.513 | 0.442 |
| health (50) | 0.507 | 0.520 | 0.380 | 0.587 | 0.540 |
| business (36) | 0.491 | 0.435 | 0.500 | 0.611 | 0.509 |

**The fresh gpt-oss replicate.** It was 6 points below Cell 68's chain (one
replicate against three; replicate-matched against Cell 68's replicate 0:
−0.066 [−0.175, +0.042]). Cell 68's three replicates were 0.463, 0.463 and
0.441; the industry chain's 0.441, 0.459 and 0.485; the fresh one 0.397, the
lowest single replicate of the seven. Not a detected drift, but it is the
reason the same-session comparison is noted: industry chain minus fresh
gpt-oss chain +0.066 [−0.019, +0.152], p = 0.15 (not registered; reported
only because it points the same way as P69.1, with a wider interval).

**Readable letters.** Industry chain 399/407 (98.0%), fresh gpt-oss chain
130/136, Cell 68 chain 386/408 (94.6%). The solo answers were often
unreadable to the registered parser (Med42 231, Saul 153, finance 144 of 272).

**Harness behavior.** The follow-up went to the healthcare seat in 324 of
407 industry chains, including 96 of 150 runs on law questions (Cell 68:
233 of 408, 86 of 150 on law). Healthcare is the first-listed seat, and the route
favors it whatever the field; this is a property of the harness (gpt-oss
writes the tension list in both cells), not of the seats.
Steps that used their whole allowance: 20 of 3,279 (19 of them the identify
step). Median time per industry chain 331 seconds (gpt-oss chain 455); the
finance seat's median call took 86 seconds against 22 to 25 for Med42 and
Saul.

**Consequences.** STATUS: new §1 row; the "domain seats buy recall accuracy"
question in §5 is answered for this benchmark (no detectable gain, ±6
points). The paper redraft around the industry models and the harness can
now report a public-benchmark test of the industry seats. Nothing pushed;
Netlify stays paused; plain-site text not yet updated.

## SEAT LABEL CORRECTION (2026-12-02) — run records name the industry models for seats that gpt-oss:20b played; the industry models wrote measured text in far fewer cells than the inventory says

Found while preparing paper draft v0.8, which is organized around the
industry models. The run records' `raw_response.model` and `turns/backend`
fields show `gpt-oss:20b` answering every seat in the arch-council, c13-*,
c17, c19, c20, c27 and c28 runs (Cells 8, 13, 15, 17, 19, 20, 27, 28), although
the seat labels in the same records name Med42, Saul and qwen-finance-r.
Checked directly on `bench/runs/imported/20260802T191826Z__case_l4_l4a__arch-council.json`
and `20260731T012042Z__case_1_clinical_decision_support__c13-none.json`. Cell
33's execution registration repeats the labels ("production seats"), the
MODEL INVENTORY entry of 2026-11-08 lists Cells 15 and 33 against these models,
and `docs/MODEL_INVENTORY.md` says "C13 through C61". The 2026-10-01 review had
it right: the industry models appear only in the keyword-instrument era and in
Cells 36, 42 and 55 (now also 69).

Where an industry model wrote measured text: Cells 1, 2, the dose run, 3, 5,
6, 6b, 6c, 8B, 11, 18 (regex keyword counter, abandoned 2026-08-09); 36 (exact
match: council 56/60 against gpt-oss 57/59); 42 (framework-term list per 1,000
characters: Med42 +0.232 [+0.072, +0.412], OpenBioLLM +0.109); 55 (character
screen: Med42 and Saul pass; the finance model was not a candidate); 69. From
Cell 8 on, gpt-oss:20b played the seats "so architecture is the ONLY variable";
the log gives no reason for not returning to the industry models until Cell 69.

No result changes: the affected cells' figures were always gpt-oss figures.
What changes is the description. Paper drafts v0.3 to v0.7 said the seats of
the experiments numbered below 30 were fine-tuned domain models; v0.8 corrects
this (Section 2, Appendix B item 9). `docs/MODEL_INVENTORY.md` rows annotated;
the run records themselves are left as they are.


## CELL 70 PRE-REGISTRATION (2026-12-04, before any call on the test pool) — the plain pipeline with industry models as seats, on the Cell 68 questions

**Why.** At the author's request (2026-12-04), the paper is now centred on one
comparison: domain models from several fields under one aggregator against the
aggregator model role-prompted for each field. Cell 69 made that comparison only
inside the assembled harness, which itself was about 10 points below the plain
pipeline with either kind of seat. The author chose to state that as a limit
and to register the comparison without the harness: "State as a limit then
register the new cell to run". This cell is that test.

**Runner.** `train/run_cell70_industry_pipeline.py` (selftest | smoke | screen |
runs | measure). Every prompt, temperature, token allowance, parser, kept
question and the pile-order rule are imported from
`train/run_cell68_equalcost.py`; seat and editor calls use Cell 69's `gen()`
(Cell 68's with the model as a parameter). The pipeline is Cell 68's
`pipeline()` line for line with the proposer model per role as a parameter;
the editor is Cell 68's `editor()` reproduced line for line (same system
prompt, same "ANALYST A/B/C" pile, temperature 0.6, 16,384 tokens) with the
call made through the same `gen()`. The
selftest checks that Cell 68's pipeline and editor still contain these
fragments, that 136 questions are kept, and that the four model digests are
those Cells 68 and 69 ran.

### Design

- **Questions.** The 136 MMLU-Pro questions kept by Cell 68's screen (law 50,
  health 50, business 36), in Cell 68's order. Same file, same SHA-256.
- **The one change from Cell 68's setup (c).** The model behind the three
  proposers. Same role system prompts, same user message (the question and the
  answer-line instruction), temperature 0.7, 16,384 tokens.

  | proposer | Cell 68 setup (c) | this cell |
  |---|---|---|
  | healthcare | gpt-oss:20b | `med42-repro:coe` (ID 4b01b57acbcd) |
  | legal | gpt-oss:20b | `saul-repro:coe` (ID 7c99a2132b63) |
  | finance | gpt-oss:20b | `qwen-finance-repro:coe` (ID 7a9a002a1f49) |

  Editor: gpt-oss:20b, ID 17052f91a42e. The swap bundles training, size (7 to
  8B against 20B) and 4-bit quantization, as in Cell 69.
- **Pile order.** Cell 68's rule and seed string (`cell68|{item}|{rep}`), so
  replicate r shows the roles in the order Cell 68's replicate r did.
- **Stages, in order.**
  1. *Screen* (repeated before use): the Cell 55 screen on the three seat
     models, two scenarios, six answers each; a model fails if any answer has
     fewer than 800 visible characters. **If any fails, the runs are not made**
     and the cell reports the screen.
  2. *Runs*: the industry pipeline, three replicates per question, interleaved
     per question with ONE fresh replicate of Cell 68's role-prompted pipeline
     (same session) as a drift check.
- **No solo stage.** The seat models' direct answers were measured in Cell 69
  and are not repeated.
- **Outcome.** The letter on the last ANSWER line of the editor's reply,
  against the public key (Cell 68's parser). No letter counts as wrong and is
  reported. A run that hits the context limit is set aside and counted, as in
  Cell 68's measure stage.

### Predictions (question-level paired differences, 95% t-interval, sign-flip p; two-sided rule: SUPPORTED if the interval lies above zero, FALSIFIED if below, otherwise NOT SHOWN)

- **P70.0 (drift check).** Fresh role-prompted pipeline minus Cell 68's
  pipeline (three replicates). Reported. If its interval excludes zero, P70.1
  is also reported against the fresh replicate, labelled descriptive.
- **P70.1 (primary).** The industry-seat pipeline is more accurate than Cell
  68's role-prompted pipeline (c), three replicates each.
- **P70.2.** Industry-seat pipeline against one direct answer (Cell 68 (a), the
  mean over its four direct draws, as in Cells 68 and 69).
- **P70.3.** Industry-seat pipeline against the industry-seat harness (Cell
  69's `chain_ind`, three replicates).
- **Holm** across P70.1 to P70.3, reported with the raw p-values.
- **Descriptive.** Readable-letter share per setup; each seat's share of
  proposals with a readable letter; how often the editor's letter equals the
  drafts' majority letter where two or more agree, and is among the drafts'
  letters; tokens and median seconds per run; accuracy by section.

### Attainability and size

Cell 68's pipeline-minus-plain-drafts interval had a half-width of 0.056 and
pipeline minus vote 0.066, at 136 questions and three replicates. The same is
expected here: **differences smaller than about 6 points will be NOT SHOWN.**
P70.1 can be SUPPORTED or FALSIFIED at that size. Power for a true difference
of 0.05 is about 0.3 to 0.4. More replicates would not tighten this much; more
questions would.

### Checklist items that bite

1 (one factor: the proposer model; bundles size and quantization, named above),
5 (the comparison pipeline was run 2026-10-16 to 18 with the same code and model
version; a fresh same-session replicate is the drift check; Cell 69's drift
check was not shown, −0.059), 6 (the 136 questions, every Cell 68 result and
Cell 69's results, including the seat models answering alone, are known; only
the industry-pipeline runs are new; the expectation below uses them and is
labelled so), 11 (readable-letter share per setup and per seat), 12 (both
directions attainable at about 6 points; no one-sided margin).

### Expectation, stated before the run (informed by data already seen)

With plain drafts, Cell 68's editor mostly followed the drafts' majority (a
letter none of three drafts gave in 3 to 4% of runs; the minority letter in
about one two-to-one split in four). In Cell 69 the seat models answering alone
were right in 0.14 to 0.25 of answers, against 0.496 for gpt-oss. If the
editor follows a majority of weaker drafts, the industry pipeline should be
**less accurate than the role-prompted pipeline, probably below one answer**.
A result near the role-prompted pipeline would mean the editor answers largely
on its own whatever the drafts say.

### Timing (from the smoke run on the validation split)

Smoke run 2026-12-04 on MMLU-Pro's validation split, the first question of each
section (not in the test pool; `bench/analysis/cell70/smoke.jsonl`, not
registered data): health 65 s, business 114 s, law 176 s; all three editor
letters right; 2,838 to 4,799 tokens per run; no step used its whole
allowance. Two of the nine proposals had no letter the registered parser reads
(as in Cell 69's smoke run, Saul and the finance model sometimes write the
answer line in another form); the editor's reply always did.

Expected machine time: screen about 30 minutes (Cell 69's took 31); runs about
21 hours (408 industry pipelines at about 2 minutes and 136 fresh role-prompted
pipelines at about 3.3 minutes, Cell 68's median); about one day in all.
Order: screen, runs, measure, back to back. The registration commit is pushed
before the first test call (with the author's approval of the push).


## CELL 70 READING (2026-12-06) — in the plain pipeline, industry seats are not shown to differ from the aggregator role-prompted for each field (−5.4 points, interval −12.5 to +1.7); the editor set aside the industry drafts far more often

Verdict lines as printed by the registered measure stage
(`bench/analysis/cell70/measured.txt`, `measured.json`). The by-section
figures and the editor-behaviour figures below the table were computed after
the results were seen from the same run files with the runner's own
`_per_question`; they are descriptive, and no model was called.

**Timeline.** Registration commit de7c9fd (recorded in e788c11) was pushed to
origin as srbobo at 2026-12-04T17:38:11Z; the queue started at 17:38:20Z
(screen), so every test call came after the push. Screen 17:38Z to 18:13Z;
runs 18:17Z to 2026-12-06T09:33Z (39.3 hours, against about 21 registered:
each question took about 17 minutes, not 9); measure 09:33Z. Model IDs as
checked by the selftest: gpt-oss:20b 17052f91a42e, med42-repro:coe
4b01b57acbcd, saul-repro:coe 7c99a2132b63, qwen-finance-repro:coe
7a9a002a1f49. All 544 records carry registration de7c9fd and script SHA
39d1cff9d1565a68.

**Deviations.** None. Coverage 408/408 industry pipelines and 136/136 fresh
role-prompted pipelines; no run hit the context limit, so none was set aside.
The power log shows no sleep after the queue started.

**Screen.** All three seat models passed (no answer under 800 characters;
shortest 1,689, 1,888 and 1,873). The runs went ahead as registered.

**The registered verdicts.**

| | difference (question level, 95% t-interval) | p | Holm p | verdict |
|---|---|---|---|---|
| P70.0 fresh role-prompted pipeline minus Cell 68's | +0.007 [−0.075, +0.090] | 0.91 | — | not shown (no drift detected) |
| **P70.1 industry pipeline minus role-prompted pipeline (Cell 68)** | **−0.054 [−0.125, +0.017]** | 0.15 | 0.36 | **NOT SHOWN** |
| P70.2 industry pipeline minus one answer (Cell 68) | +0.017 [−0.044, +0.078] | 0.61 | 0.61 | NOT SHOWN |
| P70.3 industry pipeline minus industry harness (Cell 69) | +0.049 [−0.009, +0.107] | 0.12 | 0.36 | NOT SHOWN |

Accuracy: industry pipeline 0.512 (three replicates), role-prompted pipeline
0.566 (Cell 68) and 0.574 (fresh, one replicate), one answer 0.496, industry
harness 0.463. Readable letter in the editor's reply: 398/408 industry, 134/136
role-prompted; a run with no letter counts as wrong. Because P70.0's interval
includes zero, P70.1 is reported against Cell 68's pipeline only, as
registered.

By section (descriptive; health 50, law 50, business 36):

| | business | health | law |
|---|---|---|---|
| industry pipeline | 0.565 | 0.560 | 0.427 |
| role-prompted pipeline (Cell 68) | 0.611 | 0.587 | 0.513 |
| role-prompted pipeline, fresh | 0.583 | 0.620 | 0.520 |
| one answer (Cell 68) | 0.509 | 0.540 | 0.442 |
| industry harness (Cell 69) | 0.491 | 0.507 | 0.400 |

**What this says.** Without the harness, too, the comparison the paper is
built on is not decided: industry seats came out 5.4 points below the
aggregator role-prompted for each field, with an interval from −12.5 to +1.7.
The interval reaches well below zero and only barely above it, so the data
give no sign of a gain from industry seats, and a loss of up to about 12
points is not ruled out. Neither difference nor equivalence is shown; do not
write "as accurate as", "did as well" or "worse than". The industry pipeline
was not shown to beat one answer from the aggregator alone (+1.7 points) or
the industry harness (+4.9 points). The industry pipeline was lowest in every
section among the pipelines, and furthest behind in law (−8.6 points against
Cell 68's pipeline), Saul's field; this is descriptive and was not tested.

**How the editor used the drafts (descriptive).** Proposals with a letter the
registered parser reads: Med42 325/408, Saul 262/408, finance model 279/408;
in 8 runs no proposal had one. Where two or more drafts agreed, the editor
gave the majority letter in 96 of 137 industry runs (70%) against 99 of 114
fresh role-prompted runs (87%). The editor gave a letter that none of the
drafts gave in 129 of 408 industry runs (32%) against 2 of 136 role-prompted
runs (1.5%); in those 129 runs it was right 48% of the time, close to
gpt-oss answering alone (0.496). Where its letter was among the drafts', it
was right 55% of the time. So with industry drafts the aggregator set the
drafts aside about a third of the time and answered roughly as it would
alone, which is why the pipeline sits between one answer and the
role-prompted pipeline rather than near the seat models' own accuracy (0.14
to 0.25 in Cell 69).

**Against the stated expectation.** The registration expected the industry
pipeline to be less accurate than the role-prompted pipeline, probably below
one answer. The point estimate is below the role-prompted pipeline but the
interval includes zero; it is above one answer (+1.7), not below. The
expectation's alternative ("the editor answers largely on its own whatever
the drafts say") describes about a third of the runs, not most.

**Cost (descriptive).** Mean 6,165 tokens per industry run; median 186
seconds per run.

**Wording for the paper.** "In the plain pipeline, too, industry seats were
not shown to differ from the aggregator role-prompted for each field
(−0.054, 95% interval −0.125 to +0.017; 136 questions, three replicates)."
Do not call it a loss. If the paper mentions the editor's behaviour, label it
descriptive and computed after the results were seen. These results go into
the comparison section, not a new section.

**Not pushed.** The run files and this entry are uncommitted.


## THIRD REVIEW (2026-12-07) AND PAPER DRAFT v0.13 — corrections to the vocabulary counts, the editor-against-drafts figures, the allowance check and the description of the harness; no registered result changes

At the author's request ("Scrutinize the 0.12 version of the paper as if you
were a thesis board"), a third review: `docs/BOARD_REVIEW_2026-12-07.md`,
checks in `bench/analysis/board_review/2026-12-07/` (stored records only, no
model calls). Every registered figure of Cells 68, 69 and 70 reproduces, and
the reflog confirms both registrations were pushed before their first test
call. The author then asked for the corrections ("Yes, draft v0.13").

**Corrections to entries above (none changes a verdict).**

1. *Field-term counts* (Cell 69 vocabulary, Cell 70 four-way, open-question
   measure): the term test was `term in text`, which counted "IRR" inside
   "irrelevant" (160 of 218 hits) and "irritation", "dicta" inside
   "predictable", "reserve" inside "preserve". `field_terms()` (whole words,
   plurals allowed) is added to `train/run_probe_domain_signature.py`, and the
   three scripts use it; `profile()` keeps the old test so that Cell 42
   reproduces (Med42 vs base +0.232 under either rule). The pipeline finance
   seat's +0.043 [+0.004, +0.082] becomes −0.006 [−0.014, +0.003] (not shown);
   seat terms also in the harness list −0.14 becomes −0.10 [−0.21, +0.01] (not
   shown). Other directions hold.
2. *CELL 70 READING, "How the editor used the drafts"*: Saul and the finance
   model often write the answer line in forms the registered reader rejects.
   With Cell 69's lenient reading of the drafts, the editor's letter is outside
   the drafts in 90 of 408 industry runs (22%, not 32%); right in 0.49 there.
   The role-prompted comparator in the reading (2 of 136, 99 of 114) is the
   fresh replicate; Cell 68's 408 runs give 11 of 408 and 287 of 357.
3. *CELL 69 READING, "Steps that used their whole allowance: 20 of 3,279"*:
   `budget_exhausted` marks a step that hit the cap with an empty reply and was
   retried. 86 of 3,279 steps stopped at the cap; 66 were cut short and passed
   on. In Cell 68's chain, the 24 runs with such a step were right in 0.542
   against 0.451 (the earlier check used the 20 retried runs).
4. *The harness on the benchmark*: the seats' pile is in the fixed order
   healthcare, legal, finance; the router takes the first line naming any seat
   and, when it names several (386 of 404 industry runs), healthcare first; the
   reply filter withholds blocklisted replies and adds no flag (the advisory
   harness flags), and it matched none of 543 replies.
5. *Pipeline time*: industry median 186 s per run against 187 s for the fresh
   role-prompted run of the same session; the token saving (22%) is not a time
   saving.

**Not applied, at the author's decision ("Leave it out", 2026-12-07):** the review's request (B2) to
report each seat's own draft accuracy in the paper (in-field, lenient: Saul
0.14 against gpt-oss 0.45 on law, Med42 0.30 against 0.55 on health, finance
0.49 against 0.44 on business).

**Paper:** draft v0.13, 18 pages, 0 LaTeX errors, 0 unresolved references;
changelog entry in `docs/PAPER_CHANGELOG.md`. Not committed.
