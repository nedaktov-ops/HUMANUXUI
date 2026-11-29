<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->
<!-- SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors -->

> **PLANNING ONLY — NOT PROVEN — Wave 2 may not start until GATE-1 is green**

# Commissioning brief G1 — Aesthetics / the "impressive response" gap

**Cost: 0** · **Status:** brief only. No scan run, no prototype built, no result, no ship claim.
**Authority:** bible §7 action 2.1; `governance/next-steps/05-invention-programme.md` (N05) §2 G1, §1, §5; PSYCHOLOGY-FINAL-REPORT §10.1 gap 1, §9 E.
**Date:** 2026-11-29 · **Author:** Planning Agent L-2.

> The certified report names this the aesthetics/"wow" gap — that is a **gap label**, not a measured outcome. No impressiveness claim may be made before GATE-2 with measurement attached (bible §7 action 2.4; ADR §D4 open condition (iii)). Findings cited are pre-existing certified rows; this brief adds no research.

---

## 1. Hypothesis

Applying **earned** beauty — high processing fluency for truthful content plus exactly one deliberate peak moment at the end — to one real HUMANUXUI flow will raise the "impressive"/"unseen before" ratings and 48 h recall of the outcome, with no loss of task success. Beauty that hides friction is excluded. This is a hypothesis to measure or kill, never a conclusion.

## 2. Certified findings — IDs + confidence tags

| Finding ID | File | Confidence tag (as certified) | Caution carried forward |
| --- | --- | --- | --- |
| `P03` f23 — Aesthetic–usability effect | `psychology-research/P03-emotional-psychology.md` | **MEDIUM** (direction can reverse by product/task context) | Beauty can mask a broken flow; task success stays primary. |
| `P23` f29 — Aesthetic-usability effect | `psychology-research/P23-play-gamification.md` | **MEDIUM** (bidirectional and context-dependent) | Do not overclaim "pretty means usable". |
| `P09` f20 — Processing fluency / cognitive ease | `psychology-research/P09-cognitive-load.md` | **MEDIUM** (hedonic marking and moderators debated) | "Ease is seductive" — never confuse fluent with true. |
| `P03` f22 — Peak-end rule | `psychology-research/P03-emotional-psychology.md` | **HIGH** (retrospective memory, not moment-to-moment welfare) | Place the one peak deliberately at the end. |
| `P15` — perceptual gates | `psychology-research/P15-visual-perception.md` | as labelled per cited row in source | Hard perceptual gates are constraints, not decoration licence. |

No tag is upgraded here. Contested sources are decided by the prototype result, not the literature (N05 §1 rule 3).

## 3. One-pass 4-hour corpus scan cap

**One pass, 4 hours maximum, existing corpora only** (`canon/`, `research/`, `psychology-research/`, `future-stack/`). No new literature search, no new experiment, no "we need more literature" status update (N05 §0, §6). The scan may only confirm the finding IDs and confidence tags above. If it does not settle a question, build the smallest prototype and measure it. Time spent is logged; the cap is not extended to rescue a hypothesis.

## 4. Prototype scope

One end-to-end flow from the repo — find and verify a specific finding — rebuilt as one page with a single authored peak moment and a deliberate final state. No new brand system, no generated imagery, no motion beyond 200 ms, reduced-motion default. Both arms run the **same task**; baseline is the current plain artefact.

## 5. Measurement

- Task success: find-and-verify accuracy, time on task, recovery actions; non-inferiority margin −5 pp.
- Calm: PANAS-NA (licence-checked) + "I felt rushed or overloaded" 7-pt; labelled a project-defined proxy, not a validated calm scale.
- Dignity: "I was in control of what happened next" + manipulation check "the polish made me trust a claim I could not verify" (must be 0).
- Primary: two 7-pt items "impressive" / "unseen before" plus unaided 48 h recall of the outcome. Within-subject counterbalanced, **n ≥ 24 completed pairs**, **5 think-alouds**.
- Negative control: heavy decoration over a broken verification flow — the task-success guardrail and the fluency-as-truth audit must flag it (N05 §5.3).
- Numbers compiled from raw logs and a deterministic summary script, never hand-typed.

## 6. Acceptance

"Impressive"/"unseen before" ≥ +1.0 point over baseline and ≥70% use "impressive" unprompted; 48 h recall non-inferior or better; task success within −5 pp; zero fluency-as-truth violations in the independent audit (no exaggerated certainty cues). Every claimed number carries its certification status, sample size and date; no badge may outrun the evidence.

## 7. Kill

Task success drops >5 pp; the gain exists only in-session and vanishes at 48 h; any participant mistakes polish for verified evidence; the design needs bespoke illustration to work (not reproducible by contributors); negative control not detected. Kill → publish the negative result and move to G2. Dignity violation ("felt manipulated / ineffective / isolated", `P04` f3/f23) halts the pattern immediately as a severity-1 defect.

## 8. Independent-audit requirement (per domain)

Before any claim from G1 is published, an **independent auditor distinct from the author** checks: (a) each finding ID resolves with its original confidence label, (b) before/after numbers recompute from raw logs, (c) any 100× formula follows N05 §4 with all required fields, (d) the negative control was detected, (e) instrument licences/attributions are recorded, (f) certification status and date are published. Verdict CONFIRMED / NEEDS WORK. Self-certification is the failure the first audit caught (N05 §5.4).

## 9. Bans / non-goals

No causal overclaim from correlational or contested findings; no impressiveness claim before measurement; no "100x task success" claim (bounded metric — N05 §4 family 5); no new research deliverable consuming a sprint day; no shipped artefact before GATE-2.
