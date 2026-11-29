# N05 — Invention Programme: commissioning brief and measurement contract

**Status:** Proposed — decision required (commission / amend / reject)
**Author:** N05, invention-programme product owner
**Date:** 2026-11-29
**Mandate:** the vision's sharpest unmet demand — *unseen-before, impressive human interaction*. This document rejects "research more" as an answer. Every item below ends in a built artefact, a measured result, and a stop condition.
**Sources read:** `governance/JOHARI-ANALYSIS.md` (§2 gap 4, §3 invention gap, P2 rec 8); `HUMANUXUI Vision.md` (finding constant, lines 16–18); `psychology-research/PSYCHOLOGY-FINAL-REPORT.md` §10.1, §11.3, §11.4, §9; `research/FINAL-REPORT.md` §9.
**Dependencies:** Johari P0 (git Stage 0) and P1 (evidence gate) are prerequisites for *publishing claims*; prototypes may be built now in a sandbox/throwing-away branch. Nothing here is a ship claim until the evidence gate passes.
**Governing ADR:** `future-stack/reviews/RECONCILIATION-ADR.md` is the sole build plan; the three corpora are evidence, not instructions to re-write.

---

## 0. What "done" means for this programme

Done is **not** a new literature file. Done is:

1. Four gap commissioning briefs executed as bounded research-and-prototype work (§2), each ending in a measured verdict.
2. One 10-working-day invention sprint producing **three named, runnable interaction patterns** with preregistered metrics and published before/after results — including published kills (§3).
3. A written 100× rule that converts the founder's rhetorical bar into an auditable before/after formula, with explicit cases where 100× is **not claimable** (§4).
4. An independent re-audit of every claim (different agent from the author), with a negative control that must fail if the measurement is fake (§5.4).

**Programme-level stop conditions:**

| Trigger | Action |
| --- | --- |
| No pattern passes acceptance after the allowed two iterations | Stop. Publish "invention gap remains open" with the measured results. Do **not** declare success by lowering the bar. |
| Any dignity violation confirmed (felt manipulated / ineffective / isolated — `P04` f3, f23) | Immediate halt of that pattern; issue recorded as severity-1 defect, not sentiment. |
| Evidence-integrity failure (uncited claim, unresolved DOI, unaudited number) | Freeze all claims in the programme until re-audited; apply the §5.4 gate. |
| Timebox or budget cap reached | Stop on the cap, ship partial results with honest "untested" labels. Never extend a sprint to rescue a failing idea. |

**Research cap:** each commissioned gap gets **one 4-hour evidence scan of existing corpora only**. If that scan does not settle a question, build the prototype and measure it. "We need more literature" is not an acceptable status update.

---

## 1. Standing rules for all seven work items

1. **Preregister before building:** one page per item — hypothesis, baseline, primary metric, guardrails, acceptance and kill criteria, sample size, analysis rule. Written before seeing results; stored next to the prototype.
2. **Success is human outcomes only:** task success, calm, dignity. No engagement, time-on-site, session-length or data-collection metric may be primary (`research/FINAL-REPORT.md` §9.3; psych doctrine §9 A1).
3. **Every claim names a finding ID and a confidence label.** Where the source is contested (e.g. `P03` f19 broaden-and-build, `P09` f20 fluency), the prototype's result — not the literature — decides.
4. **Never relabel an existing tool as an invention.** Patterns must be new composed behaviour, not a restyled spinner or a renamed consent banner.
5. **Measure behaviour and comprehension, not stated preference alone** (`P17` f1 privacy-paradox 32.5% replication; `P07` f22).
6. **All instruments licensing-checked before shipping** (fs-24/fs-23: PANAS, SUS, PERMA, CSAT terms) — record licence/attribution fields even in a prototype.
7. **Publish the certification status with every claim:** what was sampled, what was not, date, sample size. A badge must never outrun evidence (`PSYCHOLOGY-FINAL-REPORT.md` §11.2.8).

---

## 2. Commissioning briefs — the four HIGH psychology gaps

Priority order is fixed by §11.3 of the psychology final report. Briefs G1–G4 each carry: hypothesis → finding → prototype scope → measurement → acceptance → kill.

### Summary ledger

| ID | Gap (§10.1) | Primary bet | Effort cap | Owner role | Decision date |
| --- | --- | --- | --- | --- | --- |
| G1 | Aesthetics / "wow" | earned beauty + one deliberate peak | 5 working days | Design lead + one engineer | day 5 |
| G2 | Joy as an end | one-shot completion delight, opt-out | 5 working days | Psych-informed designer | day 5 |
| G3 | Clinical/behavioural addiction | exit-first design + self-audit | 5 working days | Clinician advisor + engineer | day 5 |
| G4 | AT in depth (real AT) | co-designed screen-reader/switch parity | 10 working days | AT co-design lead + 5 paid AT users | day 10 |

### G1 — Aesthetics / beauty / the "wow" response

**Hypothesis:** If we apply *earned* beauty — high processing fluency for truthful content plus exactly one deliberate peak moment at the end — in a real HUMANUXUI flow, users will rate it as genuinely impressive and recall its outcome at 48 h, with no loss of task success. Beauty that hides friction is explicitly excluded.

**Finding drawn on:** `P03` f23 and `P23` f29 (aesthetic–usability effect — beauty shifts perceived usability, so it can mask a broken flow; MEDIUM, bidirectional), `P09` f20 (processing fluency raises aesthetic pleasure **and** truth/familiarity judgements — "ease is seductive"; MEDIUM), `P03` f22 (peak-end rule), `P15` perceptual gates. The supervisor's exact complaint (`supervisor-monitoring.md` §6.1): the fleet can say what is not offensive but not how to make something thrilling.

**Prototype scope:** one end-to-end flow from the repo — find and verify a specific finding — rebuilt as one page with a single authored "dealt moment" and a deliberate final state. No new brand system, no generated imagery, no motion beyond 200 ms, reduced-motion default. Baseline = current plain artefact; both arms run the same task.

**Measurement plan:**
- *Task success:* find-and-verify accuracy; time on task; number of recovery actions; non-inferiority margin −5 pp vs baseline.
- *Calm:* PANAS-NA (licence-checked, `P21` f22) + single item "I felt rushed or overloaded" (7-pt).
- *Dignity:* "I was in control of what happened next" + manipulation check "the polish made me trust a claim I could not verify" (must be 0).
- *Wow* (primary, novel): two 7-pt items "impressive" / "unseen before", plus unaided recall of the flow outcome at 48 h. Within-subject counterbalanced, n ≥ 24 completed pairs (or n ≥ 12 with effect ≥ 1 SD, flagged as lower confidence), plus 5 think-aloud sessions.

**Acceptance criteria:** wow ≥ +1.0 point over baseline and ≥ 70% of participants use "impressive" unprompted; 48 h recall non-inferior or better; task success within −5 pp; zero fluency-as-truth violations in the independent audit (no exaggerated certainty cues).

**Kill criteria:** task success drops > 5 pp; wow gain exists only in-session and vanishes at 48 h; any participant mistakes polish for verified evidence; the design needs bespoke illustration to work (not reproducible by contributors). Kill → publish the negative result and move to G2.

### G2 — Design for joy / positive pleasure as an end in itself

**Hypothesis:** A small, user-controlled, one-shot celebration of a *genuinely completed* task raises positive affect and voluntary return-by-choice, without increasing checking frequency or compulsion. Unlike engagement loops, the celebration has a visible stop point.

**Finding drawn on:** `P03` f19 (broaden-and-build — MEDIUM, contested: Nickerson 2007 and a mixed 2024 network analysis), `P03` f21 (nostalgia), `P21` f23 (PERMA as a *profile*, not a collapsed score), `P23` play findings and f16 (badge effects are design- and context-specific), `P10` f2 (wanting ≠ liking — engagement metrics measure wanting), `P04` f25 (autonomy impact assessment for every retention mechanic). Honesty caveat: positive-psychology transfer to interfaces is an analogy, not a derivation.

**Prototype scope:** one completion celebration attached to a real save/verification. No streak, no points, no variable reward, no red badge, no auto-advance. One-click persistent disable must exist. Reduced-motion and silent defaults. Baseline = same flow with a neutral "saved" line.

**Measurement plan:**
- *Task success:* completion accuracy; ability to state what was saved.
- *Calm:* PANAS-NA + "felt pushed to continue" item.
- *Dignity:* "this delight was mine to opt into"; forced-continuation complaints logged as defects.
- *Joy* (primary): PANAS-PA (pre/post), PERMA profile at 7 days, voluntary re-open **without prompt** and unprompted check frequency at 7 days (compulsion guardrail). Same n ≥ 24 pairs, 7-day diary subset n ≥ 10.

**Acceptance criteria:** PANAS-PA ≥ +0.5 SD vs baseline with effect retained at 7 days in the diary subset; unprompted checks not > 10% above baseline; ≥ 80% of participants find the disable control in ≤ 2 clicks unaided; zero streak/variable-reward elements.

**Kill criteria:** positive affect gain gone at 7 days; any increase in unprompted checking > 10%; participants cannot disable it; the mechanic only works by manufacturing scarcity or loss. Kill → record as a documented "done badly before" lesson.

### G3 — Clinical / behavioural addiction and problematic technology use

**Hypothesis:** An *exit-first* interaction — visible stop point, frictionless leave, digest-by-default, no variable rewards, plus one self-audit prompt at a natural boundary ("are you using this, or is it using you?") — reduces compulsion indicators over 7 days without reducing task success. This is a design hypothesis, **not** a clinical treatment claim.

**Finding drawn on:** `P05` f21 (habit↔compulsion boundary — HIGH, but a *drug*-addiction review; software application is mechanistic analogy), `P23` f7–f11 (loot-box spending **associated with** problem-gambling severity; precautionary ban, no causal claim; the downgrade must be preserved), `P21` f14–f18 (small/inconsistent digital-wellbeing associations; f17 explicitly downgraded — no universal night-mode mandate; f18 RCT: reduced email checking lowered stress), `P13` f20 (adolescent vulnerability to reward-heavy design), `P10` f2 (wanting is not liking), `P04` f25.

**Prototype scope:** one flow with an explicit "done" boundary, no infinite scroll, no red badges, digest-by-default delivery, a working pause that really pauses, and the self-audit prompt placed only after a save/between steps (`P20` f1, f6, f11). Clinician advisor reviews copy and escalation wording; minors are excluded from the first test and get a separate guarded variant. A clinician-reported severe self-report triggers referral language, not a design tweak.

**Measurement plan:**
- *Task success:* completion accuracy and abandonment; non-inferiority −5 pp.
- *Calm:* PANAS-NA + "felt unable to stop / felt nagged" items.
- *Dignity:* autonomy, competence, relatedness probe from `P04` f1–f2; "felt manipulated" as severity-1 defect.
- *Compulsion* (primary behavioural): unprompted repeat opens and check frequency at 7 days vs baseline (target −30%), plus a "would I accept being nudged this way?" post-choice test (`P07` f17–f18). n ≥ 24 paired sessions + 7-day diary subset.

**Acceptance criteria:** ≥ 30% reduction in unprompted repeat checks at 7 days; zero variable-ratio or streak-loss mechanics verified by a dark-pattern lint pass; task success within −5 pp; no dignity regression; self-audit prompt understood as supportive by ≥ 4/5 in interviews.

**Kill criteria:** task success drops > 5 pp; the prompt is experienced as nagging (dignity drop); the effect comes only from hiding content or adding friction to the user's goal; any claim that the prototype "treats addiction" appears in copy (immediate halt). Stop condition for ethics: severe self-report → refer, pause testing for that participant, re-review with clinician.

### G4 — Assistive technology / blindness / low vision / motor disability in depth

**Hypothesis:** A flow co-designed screen-reader-first reaches task-success parity with the sighted mouse path and raises dignity; the current corpus cannot claim "human first" until real AT users confirm this (`PSYCHOLOGY-FINAL-REPORT.md` §10.1.4; `PP12-neurodiversity.md` explicit honesty note: no AT session was ever run).

**Finding drawn on:** `P12-neurodiversity` f2–f5 (difficulty lives in the mismatch), f5 (change the majority), f16/f7/f14 (persistent per-user sensory settings from OS defaults), f10 (no forced video-on/eye-contact), f8/f25 (detail and overview views), f11–f12 (variable capacity); NVDA as free open-source AT (`P12-neurodiversity` tools); research Path 03 Accessibility as the Default and Path 41.3 real AT testing (`research/FINAL-REPORT.md` §9.1). WCAG/NVDA references in the corpus are **not** evidence of tested conformance.

**Prototype scope:** the same one flow as G1–G3, rebuilt with NVDA + keyboard-only + switch-access simulation as the primary path, then checked with mouse. Five **paid co-designers** who use AT daily (recruited with consent, not tested on without compensation). Publish findings with their permission and attribution choices. No conformance claim, no "WCAG AA achieved" badge.

**Measurement plan:**
- *Task success:* unaided completion rate for AT users vs mouse baseline; gap ≤ 5 pp; time-on-task ratio ≤ 1.5×; error recovery without sighted help.
- *Calm:* post-task "I had to fight the interface" item + PANAS-NA; forced reliance on a sighted helper logged as a failure.
- *Dignity:* "I was treated as the expected user, not an exception" (7-pt); target ≥ 4/5 scoring ≥ 6.
- Verification: NVDA/NVDA speech-output transcript captured as evidence; ARIA live regions checked against `p16` tool note; axe-core/pa11y-ci are necessary but insufficient (automation cannot prove usability).

**Acceptance criteria:** 5/5 paid AT users complete the task unaided; AT-vs-mouse success gap ≤ 5 pp; ≥ 4/5 rate dignity ≥ 6/7; zero blocking live-region/keyboard-trap defects; co-designers approve publication of their verbatim quotes.

**Kill criteria:** any participant needs sighted assistance to complete → not shippable; if real AT co-design cannot be recruited, **stop and label the artefact "untested with AT"** — do not publish an AT-validated claim from automated checks alone; if accessibility fixes degrade calm or dignity for other users, escalate to a joint redesign, not a silent trade-off.

---

## 3. The invention sprint — three named interaction patterns

**Sprint contract:** 10 working days, one real flow, three patterns, two iterations maximum per pattern. No new research deliverable is allowed to consume a sprint day. The pattern names are fixed; a "better" mechanism may replace one only if it is proposed by day 2 and keeps the same metrics and kill criteria (change logged, not silent).

| Day | Activity | Gate |
| --- | --- | --- |
| 0 | Preregister all three hypotheses, baselines, metrics, kill criteria, n, analysis rule | Signed off before any prototype code |
| 1–3 | Build the three smallest runnable prototypes; baseline captured from current artefact | All three runnable; no "still researching" status |
| 4–6 | Counterbalanced within-subject tests, n ≥ 24 completed pairs per pattern; 5 think-alouds each | Data captured with raw logs, not summaries |
| 7 | Score vs acceptance/kill; at most one repair iteration | Binary PASS / KILL recorded per pattern |
| 8 | Independent re-audit + negative control (§5.4) | Audit verdict before any claim is published |
| 9–10 | Publish pattern library page with before/after, kills, caveats and certification status | Definition of done (§7) satisfied |

### P1 — Calm completion (a real ending, not a next hook)

**Hypothesis:** An unmistakable, honest ending — what changed, what is saved, what you *may* do next — raises felt completion and calm and improves 48 h recall, without forcing or blocking a genuinely needed next step.

**Psychological finding:** `P03` f22 peak-end and `P19` f5–f6 duration neglect (worst spike and final moment dominate memory); `P24` f5 (design the last screen deliberately); `P21` f7–f11 (restorative pauses); `P18` f5/f7 (quiet recovery beat then visible "done"). This is the doctrine's "engineer the ending" rule turned into an artefact.

**Prototype scope:** after a real save/verification, one screen with ≤ 3 factual statements and an explicit user-chosen stop. No auto-redirect, no "next task" CTA in the primary position, no points, no animation > 200 ms, reduced-motion default.

**Measurement plan:**
- *Task success:* can the user correctly state what was saved (accuracy ≥ 90%); completion time; recovery count.
- *Calm:* PANAS-NA change + "felt rushed" item vs neutral-save control.
- *Dignity:* "I decided what happened next" + forced-continuation complaints.
- *Memory:* 48 h unaided recall of the outcome. n ≥ 24 pairs.

**Acceptance criteria:** ≥ 90% state outcome correctly; PANAS-NA ≥ 0.4 SD lower than control; ≥ 80% choose to stop when offered (proves the ending is not coercive); no dark-pattern lint hits; 48 h recall non-inferior or better.

**Kill criteria:** any false "done" (system claimed completion when work remained — this is dishonesty, instant kill); increased abandonment of a genuinely required next step > 5 pp; calm gain achieved only by hiding real status.

### P2 — Honest wait (real work, real steps, real cancel)

**Hypothesis:** Replacing an indeterminate spinner with a truthful account of the system's actual work, its real steps, and a working cancel reduces felt wait and uncertainty and improves time calibration, without faking progress or distorting elapsed time.

**Psychological finding:** `P19` f13–f16 (honest progress; dead time as experience), f17 (endowed/fake progress is deception — hard ban), f7 (boredom and slowed felt time when meaningful information is scarce), f24 ("time flies when you're having fun" is a two-way inference — do not distort time cues to fake delight); `P20` f1/f6/f11 (deliver at natural boundaries); `P15` f4 (legible state changes).

**Prototype scope:** run the actual DOI-resolution step (Crossref → OpenAlex → PubMed) taking 3–8 s. Experimental arm names the real step being executed and its real ordinal ("checking Crossref — 1 of 3") with a working cancel; control = current indeterminate spinner. No animated bar that advances without real state, no "almost done" if not true, no confetti.

**Measurement plan:**
- *Task success:* correct metadata retrieved; cancel integrity (no corrupt state); completion rate.
- *Calm:* "I knew what was happening" and "I felt stuck waiting" (7-pt) + PANAS-NA.
- *Dignity:* "I was not kept in the dark"; trust item at 7 days.
- *Calibration* (primary): estimated wait vs measured wait; calibration error ≤ 25% (baseline typically ≥ 50%). n ≥ 24 pairs; raw latency logged.

**Acceptance criteria:** calibration error ≤ 25%; ≥ 90% can name what the system is doing; calm ≥ 0.4 SD better than control; zero unverifiable progress claims in audit; cancel works in 100% of trials.

**Kill criteria:** disclosure increases anxiety (calm worse than spinner); any progress label cannot be derived from real system state; cancel breaks operation integrity; the pattern only "works" by shortening real work rather than making it honest.

### P3 — Consent symmetry (equal yes, equal no, equal exit)

**Hypothesis:** Giving reject equal prominence and clicks, separating purposes, and making withdrawal mirror granting (same place, same clicks, immediate real effect) raises comprehension, calm and dignity without destroying legitimate opt-in once value has been shown first.

**Psychological finding:** `P07` f22 (EDPB: consent must be freely given, specific, informed, unambiguous — jurisdiction caveat), `P17` f13–f15, `P02` f7–f10 (defaults are never neutral), `P07` f12 (cancel/unsubscribe parity; no sunk-cost), `P25` f1–f3 (presence is not permission), psych doctrine §9 A2 "whose goal?" test. Research §9.1 anti-surveillance cluster is the differentiator this pattern serves.

**Prototype scope:** one consent panel after the value is demonstrated. Accept and reject visually identical; purpose-level switches; "withdraw" reachable in the same number of clicks as grant and with a visible real effect (data removed/stopped, evidenced). Baseline = conventional accept-heavy banner. No pre-ticked boxes, no "by continuing you agree", no cookie-wall.

**Measurement plan:**
- *Task success:* comprehension — user correctly states what they agreed to (≥ 90%); withdrawal actually takes effect (100% of trials).
- *Calm:* "I felt pressured to accept" (7-pt) + PANAS-NA.
- *Dignity:* "this was my decision, and I can undo it" (≥ 6/7 for ≥ 4/5); regret at 7 days.
- *Behavioural:* opt-in rate after value shown, withdrawal rate, reject clicks vs accept clicks. n ≥ 24 pairs + 7-day follow-up.

**Acceptance criteria:** comprehension ≥ 90%; reject ≤ +1 click vs accept; withdrawal clicks ≤ grant clicks; ≥ 4/5 dignity ≥ 6/7; zero dark-pattern lint hits; opt-in does not fall > 10 pp vs baseline after value-first framing (guardrail: symmetry must not kill the product).

**Kill criteria:** comprehension < 70% after the single allowed repair iteration → stop and publish failure; withdrawal not immediate and real; asymmetry reappears via pre-ticked defaults or hidden purposes; opt-in collapse > 10 pp with no compensating trust gain.

---

## 4. How "100x improvement" becomes measurable before/after

The vision says "what's been done well before needs to be 100x improved" (`HUMANUXUI Vision.md` line 16). That is rhetoric until it has a denominator, a baseline and a ceiling. Rule: **claim 100× only in the metric families below, with the formula published alongside raw data. Otherwise report absolute delta and effect size and say plainly that 100× is not claimable.**

| Metric family | Baseline required | 100× formula | Worked example | Guardrail |
| --- | --- | --- | --- | --- |
| Defect counts with a natural zero (dark-pattern instances, fake-progress elements, false "done" states, asymmetry clicks) | ≥ 100 counted events or a ≥ 30-day observation window | after ≤ baseline ÷ 100 | 400 dark-pattern instances in the baseline artefact → ≤ 4 in the pattern; 100 consent clicks of asymmetry → ≤ 1 | Count by the same lint/audit rule in both arms; never shrink the denominator by redefining the defect |
| Unexplained dead time (not total wait) | ≥ 60 s of blind waiting in baseline | unexplained dead time after ≤ baseline ÷ 100 | 60 s indeterminate spinner → ≤ 0.6 s with no information; **real work time stays honest** (P19 f17) | Total wait may not shrink by faking progress; disclose all remaining real steps |
| Bounded experience scores (calm, dignity, comprehension, wow — 0–100 scale) | baseline with headroom ≥ 40 points | gap closed = (after − baseline) ÷ (ceiling − baseline) ≥ 0.99, **and** after ≥ ceiling − 1 | calm deficit 40 (score 60, ceiling 100) → score ≥ 99 | Never present a score moving 60 → 70 as "100×"; that is a 25% gap closed |
| Unprompted compulsive checks (7-day count) | ≥ 30 events/participant-week | after ≤ baseline ÷ 100 only if baseline ≥ 100 events; else use −30% acceptance target from G3 | If baseline is 12 checks/week, 100× is **below measurement resolution** — report −30% and say so | Do not manufacture a large baseline by shortening the observation window |
| Task success | any baseline | **not eligible** for 100× (bounded at 100%, ceiling effect) | 90% → 99% is a 90% error reduction, not a 100× success increase — label it accurately | Non-inferiority/−5 pp rule governs; report error-rate reduction if desired |

**Mandatory publication line with every 100× claim:**
> "100× on [named metric]: baseline [value, n, observation window, instrument] → after [value, n]; formula [formula applied]; ceiling [value]; independent re-audit [verdict, date]; unsampled/unmeasured components [list]."

If any field is missing, the claim is **withdrawn**, not softened. This implements the research final report's "never let a badge outrun the evidence" rule and the Johari analysis's warning that certification scores are sampled judgements, not censuses.

---

## 5. Measurement contract

### 5.1 The three primary human outcomes

- **Task success** — objective: did the person complete the real task correctly, unaided, with how many recovery actions and how much time. Return-by-choice is recorded separately and never substituted.
- **Calm** — state, not trait: PANAS-NA (`P21` f22, licence-checked) plus two situation items ("I felt rushed", "I knew what was happening"), 7-pt. No validated dedicated "calm" instrument exists — that absence is itself a HUMANUXUI opportunity (`research/FINAL-REPORT.md` §9.1.4, §9.3); the composite must be labelled a **project-defined proxy**, never a validated scale. Optional physiological data requires separate consent and is not a primary metric.
- **Dignity** — self-endorsement and agency: "I was in control of what happened next", "this was my decision and I can undo it", "I was treated as the expected user". "Felt manipulated / ineffective / isolated" is a severity-1 defect (`P04` f3, f23), logged as an incident, not averaged away.

### 5.2 Design and sample rules

- Within-subject counterbalanced A/B per pattern; n ≥ 24 completed pairs. n ≥ 12 is acceptable only with effect ≥ 1 SD and must be labelled lower-confidence.
- Five think-aloud sessions per pattern; five paid daily AT users for G4 (separate from the sprint panel; consent for quotes).
- Preregister primary metric, one compulsion/trust guardrail, and the analysis rule. No post-hoc metric switching.
- Compile results from raw logs; publish the logs or a deterministic summary script, not hand-typed numbers.
- WEIRD caveat: foundational effects came largely from Western undergraduates (`P14` f1); label the panel composition and do not generalise beyond it.

### 5.3 Negative controls

Each pattern gets one deliberately bad arm that must be **detected** by the measurement:
- P1: a "done" screen that fires before the save actually completes → calm/dignity and the false-done audit must flag it.
- P2: a fake progress bar advancing on a timer → calibration/trust measures must flag it.
- P3: accept-heavy banner with pre-ticked optional purpose → pressure/dignity items and lint must flag it.
- G1: heavy decoration over a broken verification flow → task-success guardrail must flag it.

If a negative control is not detected, the instrument is invalid and the pattern's results are **not published** until fixed.

### 5.4 Independent re-audit

Before any claim ships: a different agent from the author checks (a) every cited finding ID resolves and carries its original confidence label, (b) before/after numbers recompute from raw logs, (c) 100× formulas use the published rule, (d) negative controls were detected, (e) licences/attributions recorded, (f) certification status and date published. Verdict CONFIRMED / NEEDS WORK, with the same discipline that took the psychology corpus from 93.2% to 154/154. Self-certification is exactly the failure the first audit caught.

---

## 6. What we are not doing

| Request | Decision | Reason | Revisit condition |
| --- | --- | --- | --- |
| Commission a fifth literature file on awe/humour before building | Defer | Johari §3: the invention gap is total; research is not the missing artefact | Only if G1/G2 kill on a question that cannot be settled by measurement |
| Re-audit the full 627-finding corpus first | Reject for this programme | Rolling ≥36-finding re-audit is a separate P1/P2 maintenance lane; it does not unblock a prototype | Evidence-integrity failure traced to an unsampled row |
| "100x task success" marketing claim | Reject | Bounded metric; ceiling effect; dishonest arithmetic (§4) | Never |
| Clinical claims for G3, or an AT-conformance badge for G4 | Reject | Clinician review and 5 co-designers are not a clinical trial or a conformance audit | Separate, properly powered study with qualified sign-off |
| Relabelling axe-core, a spinner library or a consent manager as an invention | Reject | Research §9.1.5: build the missing tool, do not relabel | Never |
| Extending the sprint to rescue a failing pattern | Reject | Stop conditions exist to protect focus; killed patterns publish as learnings | Only a genuinely new hypothesis gets a new, preregistered sprint |

---

## 7. Definition of done / deliverables checklist

- [ ] One preregistration page per gap (G1–G4) and per pattern (P1–P3), written before prototypes.
- [ ] Three runnable patterns with source, a one-page demo, and a baseline artefact for comparison.
- [ ] Raw logs + deterministic analysis script for every before/after number.
- [ ] One published `governance/invention-patterns.md` entry per pattern: hypothesis, finding IDs + confidence, scope, metrics, result, PASS/KILL, caveats, date.
- [ ] Kill results published with the same status as passes (a killed pattern is a shipped learning, not a hidden failure).
- [ ] Independent re-audit verdict recorded (CONFIRMED / NEEDS WORK) with auditor identity distinct from author.
- [ ] Every 100× claim carries the full publication line from §4; unclaimable metrics are labelled as such.
- [ ] Licence/attribution fields for all instruments used; consent record for AT co-designers and quote publication.
- [ ] Johari §2 gap 4 and §3 invention-gap rows updated with the measured verdicts — not with intentions.

**Bottom line:** the project has three certified corpora and zero measured inventions. This programme converts the founder's "holy shit" bar into seven bounded, preregistered, kill-able experiments. If all seven are killed, that is a valuable, published result — and still not permission to answer "research more."
