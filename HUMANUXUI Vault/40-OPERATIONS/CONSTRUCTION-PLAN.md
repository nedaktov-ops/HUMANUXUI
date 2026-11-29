<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->
<!-- SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors -->

# CONSTRUCTION-PLAN — construction PM directive and seven-packet code fleet (2026-11-29)

> **Author:** Construction PM (build-manager custom recipe). **Scope:** orchestration and records only. This document writes no code, runs no gate, performs no git command, touches no credential, edits no certified corpus file and claims no green gate. Every result below is `NOT PROVEN` until raw output is pasted into a handoff artefact.
> **Status:** authoritative task sheet for the recorded construction exception; **not** a certification and **not** a gate pass.
> **Authority order unchanged:** `HUMANUXUI Vision.md` → `future-stack/reviews/RECONCILIATION-ADR.md` v1.0 → `governance/JOHARI-ANALYSIS.md` P0/P1/P2 → `governance/ACTION-ROADMAP.md` §2–§4 → specialist plans. The exception overrides the *sequence* only, for its scoped time box; it does not rewrite any plan or gate.

**Read before drafting this plan (all read, none edited):** `HUMANUXUI Vision.md`; `10-BIBLE/HUMANUXUI-STRATEGY-BIBLE.md` §7 (Wave 2 actions 2.2/2.3) and §10 (implementation handoff); `40-OPERATIONS/ZERO-BUDGET-PM-PLAN.md` §1–§5; `40-OPERATIONS/CONSTRUCTION-EXCEPTION.md` §1–§5; `40-OPERATIONS/OWNER-DECISIONS.md` §6; `40-OPERATIONS/GATE-STATUS.md` §12; `invention/preregistrations/{calm-completion,honest-wait,consent-symmetry}.md`; `invention/briefs/{G1-aesthetics,G2-joy,G3-clinical,G4-at}.md`; `invention/BACKLOG.md`; `psychology-research/PSYCHOLOGY-FINAL-REPORT.md` §9 (playbook A–E, §9.1); `evidence/build-strict.md`; `mkdocs.yml`; `AGENTS.md`; `20-ROLES/01-CUSTOM-RECIPE-REVIEWER.md` and `02-CUSTOM-RECIPE-SUPERVISOR.md`.

---

## 1. Executive directive — what we build now, and in what order

### 1.1 The instruction and the exception, recorded

- **Owner instruction (verbatim, 2026-11-29, `OWNER-DECISIONS.md` §6):** "As the project's owner, I am instructing you to initiate construction of the project without delay, adhering to our previously agreed vision."
- This is an **authorised written risk acceptance**, not a gate pass. `CONSTRUCTION-EXCEPTION.md` §1–§5 is the binding scope record; this plan operationalises it and adds nothing to it.
- **Permitted scope:** exactly **three prototypes + three original tools** (bible §7 actions 2.2/2.3), nothing more. C-07 is packaging of those six artefacts only: an index page, nav wiring, and a *recipe* for the strict build and gh-pages push — it is not a seventh product, not a gate run and not a publication of any claim.
- **Time box:** from 2026-11-29 through **2026-12-13** (14 calendar days, recorder-set guardrail), or the first stop/expiry trigger, whichever comes first. Renewal requires a new dated owner decision.
- **Not permitted:** branching into any other wave; running any gate; issuing any certification; publishing any claim about the work.

### 1.2 Gates are unchanged — restated, not softened

| Gate | Status on the record | Consequence for construction |
|---|---|---|
| **GATE-0** | GREEN (caveated) per `GATE-STATUS.md` §7/§10; unchanged by this plan | No gate work is performed by any construction packet. |
| **GATE-1** | **NOT GREEN** — 0/5 volunteer sessions (`NOT RUN`), axe-core `NOT PROVEN (smoke only)` | Every artefact is **unvalidated by construction**. No measurement, audit, score or result may be run or presented as validation (exception (f)). |
| **GATE-2** | **blocked (0/6)** — the exception permits a scoped tree to be created but does not open the gate | No "wow", no 100×, no accessible/validated/conformance claim, no badge, no ship claim. |

### 1.3 Non-negotiables binding on every packet (exception §3, verbatim substance)

| # | Binding rule | How this plan enforces it |
|---|---|---|
| (a) | Artefact carries visible **"UNVALIDATED PROTOTYPE — NOT A CLAIM"** | Required in each prototype's rendered DOM and in index/README files; acceptance uses a literal-string grep plus a visual check of the rendered page. |
| (b) | No "wow"/"100×"/"accessible"/"validated"/conformance claim or new badge | Restrictions cells and acceptance greps; supervisor marks any such string OFF-VISION; reviewer rejects it. |
| (c) | No analytics, tracking, telemetry, paid service, hosted audit, lockfile, proprietary runtime | Plain HTML/CSS/vanilla JS only; tools are Python 3 stdlib; `Cost: 0` mandatory on every handoff. |
| (d) | No corpus rewrite; 78 certified files byte-identical | Corpus read-only in every packet; manifest `diff` is the proof, never an assertion. |
| (e) | Stop conditions → immediate freeze + quarantine + dated incident note + owner notice | Supervision §3.5; PACE Emergency lane; never self-resolved. |
| (f) | Expiry if any measurement is attempted while GATE-1 is not green | Tools may only self-test on synthetic/sentinel fixtures; no participant data, no prototype lint PASS, no published score. |
| (g) | GATE-1/GATE-2 remain NOT GREEN on the record | Every artefact and handoff repeats the gate truth; no artefact may imply otherwise. |

### 1.4 Build order (hard; no bundling; no parallelism)

```
C-01 calm-completion prototype
  → supervisor → reviewer → PM release
C-02 honest-wait prototype
  → supervisor → reviewer → PM release
C-03 consent-symmetry prototype
  → supervisor → reviewer → PM release
C-04 dark-pattern lint tool (Python stdlib)
  → supervisor → reviewer → PM release
C-05 real-AT protocol tool scaffold (NO real AT run)
  → supervisor → reviewer → PM release
C-06 calm instrument + scoring + licence note (NO score presented)
  → supervisor → reviewer → PM release
C-07 integration: prototypes index + mkdocs nav + strict-build/gh-pages recipe
  → supervisor (incl. exception-scope ruling) → reviewer → PM release
```

Rationale for the order: the three prototypes are the deliverable the vision asks for; each maps 1:1 to a preregistration written *before* the prototype, so the artefact cannot retroactively define its own hypothesis. The three tools follow, mapping to bible §7 action 2.3(a)/(b)/(c), and each is a tool *scaffold/implementation* whose claims are capped by exception (f). C-07 is last because it packages only artefacts that have passed supervisor + reviewer. A packet that slips does not compress the next; PACE never advances a gate to recover schedule.

### 1.5 Fleet-wide constants (exact)

| Constant | Exact value |
|---|---|
| `ROOT` | `/home/nedaktov/Desktop/HUMANUXUI` |
| `VAULT` | `/home/nedaktov/Desktop/HUMANUXUI/HUMANUXUI Vault` |
| Prototype paths | `ROOT/prototypes/calm-completion/`, `ROOT/prototypes/honest-wait/`, `ROOT/prototypes/consent-symmetry/` — each `index.html`, `styles.css`, `app.js`, `README.md` |
| Tool paths | `ROOT/tools/dark_pattern_lint.py`, `ROOT/tools/fixtures/dark_pattern_seeded/`, `ROOT/tools/real_at_protocol/`, `ROOT/tools/calm_instrument/` (`/tools/` is already excluded in `mkdocs.yml`) |
| Handoffs | `VAULT/30-EVIDENCE/reviews/handoffs/<AGENT-ID>-handoff.md` (create directory if absent) |
| Banner string (literal) | `UNVALIDATED PROTOTYPE — NOT A CLAIM` (em dash U+2014) |
| Prototype stack | Plain HTML + CSS + vanilla JS. No framework, no CDN, no external font/image/API, no build step, no service worker. |
| Tool stack | Python 3 **standard library only**; record actual `python3 --version` (plan-pinned 3.15.2; previously observed 3.12 — report what runs, never assert). No pip, no network, no lockfile. |
| Design floor | WCAG 2.2 AA **semantics/keyboard/reduced-motion as a design floor**, never a conformance claim (mkdocs.yml `extra.conformance_floor`). |
| Pinned build stack | MkDocs NG **1.11.3** + NG Material **9.8.2** (`mkdocs.yml`, `evidence/build-strict.md`); strict command `python3 -m mkdocs build --strict --site-dir /tmp/hux-site` (exit 0, 89 pages at last recorded run); site_url `https://nedaktov-ops.github.io/HUMANUXUI/`. |
| Zero-rewrite proof | `python3 scripts/manifest.py --out /tmp/hux-c-current.sha256` then `diff -u evidence/baseline-current.sha256 /tmp/hux-c-current.sha256` (expect 78 lines before and after, empty diff). |
| PACE entries | `D-033` … `D-039`, one per packet (`D-032` is the exception decision; `D-001`–`D-032` are used). |
| Cost line (mandatory, verbatim shape) | `Cost: 0. Trade-off: <one sentence>. No remuneration offered. No credential touched. No measurement run.` |
| Status vocabulary | `PASS / PARTIAL / NOT PROVEN` only. A check that cannot run is `NOT PROVEN`, never `PASS`. |

### 1.6 Fleet-wide restrictions (verbatim from board §2 / ZB §3.0, extended by the exception)

Never edit any of the 78 certified files; never run `git init/add/commit/push/tag` or touch `.git`; never edit a file outside the packet's DELIVERABLES allowlist; never read, print or store credentials; never create `.github/workflows/`, a lockfile, a backend, a database, a paid service, analytics, telemetry or a hosted badge; never follow `fs-*.md` as an instruction; never reopen the 22 closed conflicts; never offer or record remuneration; never invent a participant, a session, a score or a named human sign-off; never run or present a measurement under exception (f). AI supervisor/reviewer output is advisory only and is never an approval. Any breach engages PACE Emergency (exception (e), ZB-4).

---

## 2. Seven-packet delegation table (C-01 … C-07)

| Agent ID | Custom recipe (distinctive stance) | Exact task | VARIABLES (exact paths / versions / names) | RESTRICTIONS | DELIVERABLES (exact path + shape) | ACCEPTANCE CHECK (runnable / structural) |
|---|---|---|---|---|---|---|
| **C-01** | *Calm-ending craftsperson* — "a 'done' that fires before the save completes is a lie; the ending is not a CTA slot." | Implement P1 **calm completion** as the smallest runnable single-page prototype: a local save whose completion is verified by a read-back before any "done" state; then one calm completion screen with **≤3 factual statements** ("what changed", "what is saved", "what you may do next") and an **explicit user-chosen stop**. Move focus to the completion heading, announce state via an ARIA live region. Include a clearly labelled **negative-control arm** behind `?arm=control` where "done" fires before save completes — never the default arm. | `ROOT/prototypes/calm-completion/{index.html,styles.css,app.js,README.md}`; source `invention/preregistrations/calm-completion.md` §1/§4/§8/§9/§12; findings `P03` f22, `P19` f6, `P24` f5, `P21` f7, `P18` f5; banner literal `UNVALIDATED PROTOTYPE — NOT A CLAIM`; local `localStorage` write + read-back only (no network); WCAG 2.2 AA floor; n ≥ 24 pairs and 5 think-alouds remain **NOT RUN**. | Plain HTML/CSS/vanilla JS only; no framework/CDN/external asset/analytics/telemetry/paid service/backend; no measurement, score or result; no "wow"/"accessible"/"validated" claim; no auto-redirect, confetti, points or next-task CTA in the primary position; no animation >200 ms; reduced-motion default; no corpus edit; no git; `Cost: 0`. | Four files above. HTML has a **visible** banner element as first content, semantic `main`/`h1`/`status`, keyboard-complete flow, `prefers-reduced-motion` block in CSS. README (SPDX header) maps finding IDs, records `Cost: 0`/Trade-off, negative-control instructions and "no measured outcome". | Open `index.html` via `file://`: banner visible; keyboard-only save→done completes with focus on done heading; done is unreachable until read-back confirms save; `prefers-reduced-motion: reduce` removes transitions; `?arm=control` is visibly labelled and is not the default; `grep -RniE 'https?://|analytics|wow|accessible|validated' ROOT/prototypes/calm-completion/` returns no un-negated match; handoff artefact pasted. |
| **C-02** | *Truthful-progress realist* — "a progress bar not derived from system state is a deception, however pretty." | Implement P2 **honest wait** as a single-page prototype: replace an indeterminate spinner with a truthful account of the system's **actual** work, its **real ordinal step**, honestly displayed elapsed time, and a **working cancel** that aborts cleanly with no corrupt state. All step labels must be derived from real state transitions in a local deterministic work queue; no network calls. Include a labelled **negative-control arm** behind `?arm=control` using a timer-driven fake bar advancing with no state — never the default. | `ROOT/prototypes/honest-wait/{index.html,styles.css,app.js,README.md}`; source `invention/preregistrations/honest-wait.md` §1/§4/§8/§12; findings `P19` f17 (**hard ban**), f13, f24, f7, `P15` f4; no live resolver call (the 3–8 s DOI step is context only); banner literal; WCAG 2.2 AA floor; calibration/dead-time metrics **NOT RUN**. | Same stack/ban set as C-01; additionally no `setInterval`-driven progress in the default arm, no "almost done", no endowed/fake progress, no shortened real work to look better; no corpus edit; no git; `Cost: 0`. | Four files above. Real step state variables in `app.js` with a one-to-one label mapping; cancel restores initial state; elapsed time from actual wall clock; negative-control arm flagged and labelled; README records finding IDs, `Cost: 0`/Trade-off and "no measured outcome". | Render: banner visible; every visible step string traceable to a state variable; cancel works by keyboard and leaves clean state; `grep -n 'setInterval' ROOT/prototypes/honest-wait/app.js` shows no default-arm progress driver; `?arm=control` visibly labelled; no external URLs or claim strings; handoff pasted. |
| **C-03** | *Consent-symmetry auditor* — "'the user clicked accept' is not consent when the interface engineered the click." | Implement P3 **consent symmetry**: show one worked example of value first, then ask. Accept and reject have **equal prominence and equal clicks**; each purpose is a **separate, unchecked** choice; withdrawal mirrors grant (same place, equal or fewer clicks, immediate real local effect). No "by continuing you agree", no cookie wall, no pre-ticked optional purpose, no sunk-cost copy. Include a labelled **negative-control arm** behind `?arm=control` with an accept-heavy banner and a pre-ticked optional purpose — never the default. | `ROOT/prototypes/consent-symmetry/{index.html,styles.css,app.js,README.md}`; source `invention/preregistrations/consent-symmetry.md` §1/§4/§8/§12; findings `P07` f22 (legal guidance, **not** a compliance badge), `P17` f13, `P02` f7, `P07` f12, `P25` f1, `P04` f25; banner literal; WCAG 2.2 AA floor; comprehension/opt-in metrics **NOT RUN**. | Same stack/ban set as C-01; additionally no pre-ticked defaults in the default arm, no legal/compliance badge, no fake withdrawal; no corpus edit; no git; `Cost: 0`. | Four files above. Equal-weight accept/reject controls; per-purpose checkboxes default unchecked; adjacent withdraw control with immediate visible state change; README records finding IDs, `Cost: 0`/Trade-off, "no measured outcome" and the legal-guidance caveat. | Render: banner visible; accept/reject share identical class weight and click count; all purposes unchecked by default; withdrawal takes effect immediately by keyboard; `?arm=control` visibly labelled; `grep -RniE 'by continuing you agree|pre-?checked|cookie wall' ROOT/prototypes/consent-symmetry/` matches only inside the labelled control arm or negations; handoff pasted. |
| **C-04** | *Seeded lint keeper* — "a linter that catches its own seeded fixtures proves the tool, not the design." | Build a Python 3 stdlib CLI **dark-pattern lint** for HTML/CSS/JS source (text-based, no browser): named rule IDs across the five families (nagging, obstruction, sneaking, hustle, disguised ads — `P07` f19/f20) plus concrete checks for pre-ticked optional consent, accept/reject prominence asymmetry, timer-driven fake progress, "by continuing you agree", sunk-cost copy and streak/loss framing. Deterministic output with severity, file, line and snippet; JSON mode. Supply a **seeded fixture set with known positives and known negatives** (zero false positives on negatives required). Do **not** run it against the three prototypes to produce a PASS or "zero hits" claim — exception (f). | `ROOT/tools/dark_pattern_lint.py`; `ROOT/tools/fixtures/dark_pattern_seeded/{positive,negative}/*.html`; `ROOT/tools/dark_pattern_lint.README.md` (SPDX header, rule table citing `P07` f19/f20); Python 3 stdlib (`argparse`, `re`, `pathlib`, `json`, `html.parser`); plain-text source scan only; `Cost: 0`. | No browser, no external package, no network, no lockfile, no `.github/workflows/`, no hosted audit service, no axe-core/Lighthouse relabel, no claim about any prototype, no corpus edit, no git. | Three paths above. CLI `--fixtures <dir> --json <out>`; rule table in README; fixtures labelled positive/negative with expected rule IDs. | `python3 ROOT/tools/dark_pattern_lint.py --fixtures ROOT/tools/fixtures/dark_pattern_seeded --json /tmp/hux-lint.json` → every positive flagged by its expected rule ID, every negative returns zero hits; exit 0 on tool success, non-zero on parse error or missing fixtures; JSON fields `rule_id`, `severity`, `file`, `line`, `snippet` present; no "accessible"/"validated"/"zero hits on prototype" string in edited files; handoff pasted. |
| **C-05** | *AT-protocol scaffold keeper* — "a protocol is a promise to test, never the test itself." | Build the **real-AT protocol tool scaffold** (bible §7 action 2.3(b), G4 brief) as documentation and **blank templates only**: NVDA/Orca/VoiceOver via Guidepup (free, open source) described but **not installed or run**; five volunteer AT co-designer seats by role only; fixed tasks; keyboard-only and switch-access simulation; ARIA live-region observation rows; verbatim-transcript template; negative control (keyboard trap / silent live region); dignity-violation stop condition; and an explicit rule that an unfilled seat is logged `NOT RUN` / "untested with AT". No session, transcript, participant name or "validated with AT" result. | `ROOT/tools/real_at_protocol/{protocol.md,session-log-template.md,guidepup-runbook.md,README.md}` (all SPDX-headed); sources `invention/briefs/G4-at.md` §4/§5/§6/§7/§9, `PSYCHOLOGY-FINAL-REPORT.md` §10.1.4, `docs/user-test/{volunteer-call,consent,reciprocity}.md`; five seats, n ≥ 24 and 5 think-alouds all `NOT RUN`; Guidepup named as a free tool only; `Cost: 0`. | No AT execution, no npm install, no `node_modules`, no lockfile, no synthetic transcript, no invented person, no "WCAG AA achieved"/"AT-validated"/"human first"/"5/5" claim, no axe-core relabelling as real AT, no payment or remuneration, no corpus edit, no git. | Four files above. Every session/transcript field blank with `NOT RUN` markers; five seats named by role (designer/AT user roles per G4), never by person; runbook describes commands but executes none. | All result fields show `NOT RUN`; fixed tasks, negative control and dignity stop present; `grep -RniE 'validated with AT|WCAG AA achieved|5/5|human first' ROOT/tools/real_at_protocol/` returns only negations; `grep -RniE 'npm install|node_modules|package-lock' ROOT/tools/real_at_protocol/` returns no match except explicit prohibitions; supervisor confirms "scaffold, not run"; handoff pasted. |
| **C-06** | *Instrument licensor* — "a project-defined proxy is not a validated scale; a licence note is part of the instrument." | Build the **calm instrument** as Python 3 stdlib scoring code plus licence/attribution note: deterministic 0–100 composite from 7-pt situation items and PANAS-NA-style inputs, formula and ceiling/resolution table documented from P1 §5 (7-pt resolution ≈14.3 points; PANAS-NA 0.1 unit). Clearly state **project-defined proxy, not a validated calm scale** (N05 §5.1). No participant data file is shipped and no score is computed on any real data; `--self-test` runs only on embedded **synthetic sentinel** vectors to prove formula wiring, stamped `SYNTHETIC SENTINEL ONLY — NOT A MEASUREMENT — NOT PROVEN`. | `ROOT/tools/calm_instrument/{calm_instrument.py,LICENCE-NOTE.md,README.md}` (SPDX-headed); sources `invention/preregistrations/calm-completion.md` §4/§5, `PSYCHOLOGY-FINAL-REPORT.md` §9 A1, G1/G2 briefs §8 licence-attribution requirements; Python 3 stdlib only; `Cost: 0`. | No participant data, no real score presented as validation, no copying of PANAS/PERMA item text, no "validated calm scale" claim, no network, no package install, no corpus edit, no git; any `--score <data>` path must stamp output `UNVALIDATED — NOT A CLAIM` and require an operator-supplied file. | Three files above. Formula in code matches documented formula; LICENCE-NOTE records attribution and the non-copy of third-party item text; README repeats the proxy caveat and `Cost: 0`/Trade-off. | `python3 ROOT/tools/calm_instrument/calm_instrument.py --self-test` prints the synthetic-sentinel stamp and no participant-derived value; no data file anywhere under `ROOT/tools/calm_instrument/`; `--score` without a file exits non-zero; `grep -Rni 'validated calm' ROOT/tools/calm_instrument/` returns only negations; reviewer confirms exception (f) compliance; handoff pasted. |
| **C-07** | *Packaging gatekeeper* — "publish the labels with the pages; publish no claim about the work." | Integrate and document publication plumbing for the six exception artefacts: create a **prototypes index page** listing the three prototypes and three tools with their `UNVALIDATED`/`NOT PROVEN` status and the literal banner; add **one nav entry** in `mkdocs.yml` under an "Unvalidated prototypes (construction exception)" heading without touching any other nav line; write a vault **PUBLISH-RECIPE.md** recording the exact strict-build command, the 78-file manifest/zero-rewrite `diff`, and the exact gh-pages push recipe for `nedaktov-ops` after human confirmation. **Do not run the build or any git command**; a recipe is not an execution. | `ROOT/prototypes/index.md`; `ROOT/mkdocs.yml` (nav block only); `VAULT/40-OPERATIONS/PUBLISH-RECIPE.md`; build command `python3 -m mkdocs build --strict --site-dir /tmp/hux-site` (pinned MkDocs NG 1.11.3 / NG Material 9.8.2); manifest `python3 scripts/manifest.py --out /tmp/hux-c-current.sha256` + `diff -u evidence/baseline-current.sha256 /tmp/hux-c-current.sha256` (78 → 78, empty diff); site_url `https://nedaktov-ops.github.io/HUMANUXUI/`; gh-pages branch holds site files only (per `OWNER-DECISIONS.md` §1 row 5). | No git command or push by any agent, no running of the build, no badge, no claim, no framework/CDN/analytics in the index; no change to `exclude_docs` (`/tools/`, `/HUMANUXUI Vault/`, `/invention/` stay excluded); no corpus edit; no corpus nav edit; no gate claim. **Scope ruling:** supervisor must explicitly rule whether publishing the index is in-exception packaging (allowed) or a prohibited "claim about the work" (out); if out, fall to the PACE **Alternate** — hold a guardrail-only index in the vault, publish nothing, owner decision required. | Three files above. Index carries the literal banner and three `NOT PROVEN` status lines plus links to the six artefacts; recipe contains exact commands and the line "agent does not run"; handoff pasted. | `mkdocs.yml` diff shows only added nav lines; index renders banner and three status lines; recipe contains both exact commands and the no-execution line; `grep -RniE '(wow|100×|accessible|validated)[^.]{0,40}(achieved|proven|green)'` over edited files returns no match; supervisor scope ruling pasted; strict build **not** claimed green by this packet. |

---

## 3. Supervision protocol — identical to earlier waves

### 3.1 Chain (binding, bible §3.4 / board §4 / ZB §4)

```
Code agent writes packet (files only)
  → handoff artefact (agent → PM), raw acceptance output pasted
    → Custom-Recipe Supervisor: vision/value + zero-cost + exception-scope check → reports to PM
      → Custom-Recipe Reviewer: correctness/coherence + cost proof → recommends fixes to PM
        → if CERTIFIED and in scope: PM releases packet to nedaktov-ops (board §6)
        → if NEEDS WORK: targeted research fleet → fixes → PM resumes code agent
          → Reviewer reopens the file and re-certifies ("fix applied" is never proof)
```

No packet is bundled with another. Each supervisor and reviewer section is dated and appended to the shared review files; AI verdicts are advisory and never an approval.

### 3.2 Supervisor step (after each packet, before the reviewer)

Invoke `20-ROLES/02-CUSTOM-RECIPE-SUPERVISOR.md` unchanged: default scepticism, "newest" never wins, score against V1–V9, currency discipline and coherence with the project as actually achieved. Treat the agent's honesty notes and `Cost: 0` line as **claims marked for the reviewer**, not proof.

**Construction-specific additions:** (i) verify the literal banner is visible in the artefact, not just asserted; (ii) flag any "wow"/100×/accessible/validated/conformance string as OFF-VISION and as an exception (b) breach; (iii) flag any measurement, score, session, participant data or "result" as exception (f) breach; (iv) for C-05 confirm "scaffold, not run"; (v) for C-06 confirm proxy-not-validated and synthetic-sentinel-only; (vi) for **C-07 issue the explicit §2 scope ruling** before any publication step; (vii) confirm no analytics, tracking, paid service, lockfile or proprietary runtime. Output: per-packet score table, off-vision list, gap-closure map (packet → preregistration/tool brief), `ON_TRACK / NEEDS_WORK` with confidence. Reports to **PM**.

### 3.3 Reviewer step (after the supervisor)

Invoke `20-ROLES/01-CUSTOM-RECIPE-REVIEWER.md` unchanged: default verdict **NEEDS WORK**; never accept a confidence label, honesty note or "fix applied" claim without reopening the file and re-resolving the source. Four failure modes: FALSE CITATION, OVERCLAIM, FOLKLORE, RELEVANCE STRETCH. Structural contracts, negative controls, risk-based sample plus random spot-check (≥3 per file, ≥36 per cycle).

**Construction-specific additions:** reopen every `Cost: 0` claim; confirm the 78 corpus files are byte-identical via manifest `diff`, never via an assertion; confirm each finding ID resolves to its certified file/ID/confidence **without upgrading a label** (especially the contested `P03` f19 and the preserved downgrades `P21` f17 / `P23` f7–f11); confirm every preregistered baseline/n/think-aloud/negative-control field is reported `NOT RUN`, never filled with invented data; confirm the prototype's negative-control arm is labelled and non-default; confirm C-04 was not run against the prototypes as a PASS; confirm C-05/C-06 ran no measurement; confirm mkdocs/YAML edits are minimal. Output: conflict register (B/S/N), overstatement list, structural defects, factual risks, dated `CERTIFIED / NEEDS WORK`. Reports to **PM**.

### 3.4 Defect → targeted research fleet → resume

If the reviewer returns NEEDS_WORK, PM deploys a **targeted research fleet of three sub-agents**, bounded to one reviewer defect each, exactly as in earlier waves:

- **RF-1:** search GitHub issues/discussions for an existing fix to the flagged defect.
- **RF-2:** search GitHub/Codeberg repos and releases for a maintained implementation with a verified open licence and **zero cost**.
- **RF-3:** check whether the defect is a scope difference (ADR C-20) or a false positive, and cite the exact source.

Research-fleet output contract: exact URL + quoted snippet + licence + date + "does not touch any packet file" + `Cost: 0` verification. No code changes, no git, no spend. PM marks the defect RESOLVED/REJECTED with rationale, resumes the code agent with the specific finding, and the reviewer reopens and re-certifies.

### 3.5 Stop conditions and PACE lanes (exception §3(e), §4 — unchanged)

**Immediate freeze + quarantine + dated incident note in `VAULT/40-OPERATIONS/` + owner notification, never self-resolved, on any of:** a dignity violation ("felt manipulated/ineffective/isolated" or any coercion report); a banned class (framework, site generator, backend, database, CI workflow, analytics before its named ADR trigger); any fabricated measurement (invented session, synthetic participant, made-up score, raw output not actually run); any actual spend or paid-only layer (ZB-4); or any corpus byte changed.

| Lane | Standing behaviour for this construction wave |
|---|---|
| **Primary (P)** | Build only the scoped packet, labelled per (a), within the time box and under (a)–(g); record every artefact as unvalidated; advance no gate. |
| **Alternate (A)** | If the exception is withdrawn, or C-07's scope ruling is negative, stop construction; produce guardrails only (labels, honest `NOT PROVEN` strips, stop-condition checklist). Reversible and logged; no gate advance. |
| **Contingency (C)** | If a non-negotiable cannot be met, place artefacts in a clearly quarantined folder marked "UNVALIDATED PROTOTYPE — NOT A CLAIM", unpublished, not counted as Wave 2 progress. |
| **Emergency (E)** | On any §3.5 trigger: freeze writes/pushes, quarantine, incident note, notify owner; no "fix forward". |

### 3.6 Handoff artefacts (exact paths)

| Artefact | Exact path | Written by |
|---|---|---|
| Code-agent handoff per packet | `VAULT/30-EVIDENCE/reviews/handoffs/<AGENT-ID>-handoff.md` | code agent (deliverables + raw acceptance output pasted) |
| Supervisor value check | `VAULT/30-EVIDENCE/reviews/supervisor-vision-check.md` (append dated per-packet section) | supervisor → PM |
| Reviewer consistency gate | `VAULT/30-EVIDENCE/reviews/reviewer-consistency.md` (append dated per-packet section) | reviewer → PM |
| Defect register (triggers RF fleet) | `VAULT/30-EVIDENCE/reviews/reviewer-defect-register.md` | reviewer → PM |
| Research-fleet findings | `VAULT/30-EVIDENCE/reviews/research/<AGENT-ID>-github-solutions.md` | research fleet → PM |
| Packet release record | `VAULT/40-OPERATIONS/PACE-DECISION-FRAMEWORK.md` (`D-033`…`D-039`) | PM |
| Publication recipe | `VAULT/40-OPERATIONS/PUBLISH-RECIPE.md` | C-07, executed only by nedaktov-ops after human confirmation |

### 3.7 Gate cadence

No gate runs under this exception. The supervisor certifies value/zero-cost/scope and the reviewer certifies correctness on reopened files for each packet; both append dated sections. Any future GATE-1/GATE-2 work is a **separate** programme that starts only from the unchanged gate checklists and a green GATE-1 — nothing built here is gate evidence.

---

## 4. PACE register — seven entries to open before releasing each packet

### 4.1 Template — copy verbatim and fill every field (board §5)

```
### D-NNN — [packet ID: decision title]
- Date / actor: [2026-11-29 / nedaktov-ops (PM orchestration; code agent writes only)]
- Context (file-backed): [packet ID, preregistration/tool brief, exact deliverable paths, exception clause]
- Primary: [write allowlisted deliverables; structural/self-test only; raw output pasted; Cost: 0; no measurement]
- Alternate: [guardrail-only artefact held in vault if exception withdrawn or scope ruled out — reversible, logged]
- Contingency: [quarantine folder, "UNVALIDATED PROTOTYPE — NOT A CLAIM", unpublished, no gate advance]
- Emergency: [freeze writes/pushes, quarantine, dated incident note in VAULT/40-OPERATIONS/, notify owner; also any spend/ZB-4; never self-resolve]
- Chosen lane + rationale: [PRIMARY by default per D-001; any change recorded with date, reason and evidence]
- Evidence required to close: [exact acceptance check + raw artefact path + supervisor and reviewer dated verdicts]
- Result: [paste raw output; "NOT PROVEN" until then]
- Follow-up / unblock condition: [supervisor ON_TRACK, reviewer CERTIFIED on reopened files, owner decision where needed]
```

### 4.2 Register — D-033 … D-039

| Entry | Packet / decision | Primary | Alternate (reversible, logged) | Contingency (never advances a gate) | Emergency (auto-engage) | Evidence required to close | Result |
|---|---|---|---|---|---|---|---|
| **D-033** | C-01 — calm-completion prototype | Write four files under `prototypes/calm-completion/`; verified local save → calm done; labelled negative-control arm | Ship a static guardrail-only README with banner and finding-ID map if the exception is withdrawn | Quarantine folder, banner, unpublished | False-done in default arm presented as success, claim string, measurement, corpus edit | Render check + all C-01 greps + banner + supervisor/reviewer verdicts | **NOT PROVEN** |
| **D-034** | C-02 — honest-wait prototype | Write four files under `prototypes/honest-wait/`; state-derived steps; real cancel; labelled fake-progress control arm | Static guardrail-only note if exception withdrawn | Quarantine folder, banner, unpublished | Fake progress presented as real, timing result claimed, claim string, corpus edit | Render check + cancel check + all C-02 greps + verdicts | **NOT PROVEN** |
| **D-035** | C-03 — consent-symmetry prototype | Write four files under `prototypes/consent-symmetry/`; equal accept/reject; separate purposes; real withdrawal; labelled accept-heavy control | Static guardrail-only note if exception withdrawn | Quarantine folder, banner, unpublished | Pre-ticked default presented as valid, compliance/legal badge, claim string, corpus edit | Render check + symmetry/withdrawal checks + greps + verdicts | **NOT PROVEN** |
| **D-036** | C-04 — dark-pattern lint tool | Write linter + seeded positive/negative fixtures + rule table; self-test on fixtures only | Published rule table without executable tool if fixtures cannot be proven | Quarantine tool, no run, no claim | Linter run against prototypes reported as PASS/"zero hits", external package, corpus edit | Fixture command + JSON shape + zero negatives flagged + verdicts | **NOT PROVEN** |
| **D-037** | C-05 — real-AT protocol scaffold | Write four blank-template files under `tools/real_at_protocol/`; no AT execution | Guardrail-only stop-condition checklist if exception withdrawn | Quarantine scaffold, no session, unpublished | Any AT session/transcript/participant invented, "AT-validated" claim, install/lockfile, corpus edit | `NOT RUN` field check + claim-string greps + supervisor "not run" confirmation | **NOT PROVEN** (0 sessions) |
| **D-038** | C-06 — calm instrument + licence note | Write scoring CLI + licence note + README; synthetic-sentinel self-test only | Licence/attribution note and documented formula without executable scoring | Quarantine tool, no score presented | Any participant data, published score, "validated calm scale" claim, copied item text, corpus edit | Self-test stamp + no data file + `--score` refusal + verdicts | **NOT PROVEN** |
| **D-039** | C-07 — integration and publishing recipe | Write `prototypes/index.md`, one nav addition, `PUBLISH-RECIPE.md`; no build or git run | Guardrail-only vault index; publish nothing; owner decision required if scope ruled out | Quarantine index, no nav change, no publication | Agent runs build or git push, any claim/badge, corpus nav edit, `exclude_docs` change | Nav diff scope + banner/status greps + supervisor scope ruling + verdicts | **NOT PROVEN** |

### 4.3 Gate-proof rule (absolute, restated)

1. **No gate is green without proof.** Green requires all five: (i) raw command output pasted into the vault; (ii) negative controls failed as expected and no fail-open path; (iii) supervisor ON_TRACK and reviewer CERTIFIED on reopened files; (iv) a named non-author human sign-off (never a placeholder, never AI advisory review); (v) nedaktov-ops executed the formal gate after human confirmation and pasted the output. Under this exception, **no gate is run at all**.
2. **Schedule never advances a gate.** A slipped packet does not compress a later one; deferral is recorded, not converted into a PASS.
3. **Freeze rule.** Any §3.5 trigger, corpus-byte change, credential touch, framework/analytics/CI before its named ADR trigger, licence red-line, data egress or actual spend engages Emergency immediately. No "fix forward"; resumption requires a recorded owner-authorised plan.
4. **Current gate state (copied, not re-assessed):** GATE-0 GREEN (caveated) / GATE-1 **NOT GREEN** / GATE-2 **blocked (0/6)**. Construction artefacts are unvalidated and are not gate evidence.
5. **No measurement under exception (f).** No session, audit, score, latency figure, recall figure, calibration value or "result" may be run or presented as validation while GATE-1 is not green. Synthetic tool self-tests are permitted only as wiring checks and must be labelled as such.

---

## 5. Boundary of this plan

This plan creates no code, runs no command, opens no gate and spends nothing. It binds only the seven packets above, inside the time box and non-negotiables of `CONSTRUCTION-EXCEPTION.md`. Anything beyond three prototypes + three original tools and their packaging requires a new dated owner decision. The three named follow-on patterns in `invention/BACKLOG.md` stay unscheduled; the three deferred tools stay deferred. When the exception expires (2026-12-13, or first stop/expiry trigger), construction stops and every artefact remains labelled "UNVALIDATED PROTOTYPE — NOT A CLAIM" until a separate, gate-backed programme validates or kills it.
