<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->
<!-- SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors -->

# Human-validity round 1 — runnable protocol (volunteer, zero budget)

**Status: PLANNED — not executed.** The outcome of this round lives in
[round-1-record.md](round-1-record.md) and reads **RESULT: NOT PROVEN** until five real
**volunteer** sessions (no payment) have actually been run and their raw logs pasted into
that record.

This protocol operationalises `governance/next-steps/06-user-testing.md` (N06),
`governance/ACTION-ROADMAP.md` row 13 and bible §6 action 1.8, and implements substitution
SUB-01 in `40-OPERATIONS/ZERO-BUDGET-PM-PLAN.md`. The seats, fixed tasks, apparatus,
measures and evidence rules below are **identical to bible §6 action 1.8**; only the
recruitment and funding mechanism changes — self-selected volunteers replace the earlier
funded plan, and no money changes hands. See [volunteer-call.md](volunteer-call.md),
[consent.md](consent.md) and [reciprocity.md](reciprocity.md).

**Cost: 0. Trade-off: slower recruiting, self-selection bias and no duty-of-care framework;
sessions must be scheduled around volunteers and findings labelled volunteer-sourced.
No payment, no remuneration, no gift card and no voucher are offered — acknowledgement or
skill exchange only (see [reciprocity.md](reciprocity.md)).**

---

## 0. Under test / not under test

**Under test:** the published docs shell (MkDocs NG + NG Material, static first, JS as
progressive enhancement, offline search, `.md` and `llms.txt` twins per ADR §D1) carrying
the three corpora **unchanged** (~1,566 research repo entries, 627 psychology findings,
457 stack recommendations). Volunteers use the real site, never a mock.

**Not under test, explicitly:**
- The truth of the findings — that is the Stage 1 evidence gate's job. Here we test whether
  a human can *find, verify and correct* a record.
- Product measurement. **No analytics, no cookies, no tracking, no session replay** are
  added to the site to run this study. Any screen/audio capture is a local, consented
  research artefact, never injected into the product.
- Any human-validity or conformance endorsement. Real AT testing is a mandatory trigger,
  not a pass; until the gate in §7 is met, the only honest public wording is
  "AT review in progress — known issues tracked". No "accessible" claim is made.

---

## 1. Volunteer seats (n = 5) — no payment

Five **volunteer** seats. No seat is paid; volunteer recruitment uses existing community
channels, never a paid recruitment platform. Reciprocity is acknowledgement or skill
exchange only, never money or anything priced. Informed consent and a right to withdraw
are in [consent.md](consent.md). S3 and S5 serve as volunteer **co-researchers** who help
shape the protocol, not as subjects. No seat may be filled by an author of a corpus or of
this protocol.

| Seat / Session ID | Profile | Non-negotiable reason |
| --- | --- | --- |
| S1 | Working **product/UX designer**, occasional docs consumer | Judges findability and whether "human-first" is legible in the artefact |
| S2 | **Outsider developer** — developer new to the repo, not an author | Tests repo-entry and contribution path as an outsider; authors cannot self-certify |
| S3 | **Daily assistive-technology user** (NVDA/VoiceOver/Orca), AT-fluent, volunteer co-researcher | Only a real user validates the Stage 2 real-AT trigger; automation finds roughly half of issues |
| S4 | **Constrained-device / low-bandwidth user** (older Android, tethering, or throttled) | Tests static-first rendering and offline search under the conditions they exist for |
| S5 | **Neurodivergent participant with lived experience, recruited as a volunteer co-researcher** | "Nothing about us without us" as a release gate, not a quote on a slide |

Participation is voluntary and unpaid: there is **no payment** and no penalty for stopping.
Capacity is fluctuating: build in breaks, no time pressure, a low-demand path, and honour
a stop request at any point. Partial data is kept and labelled, never silently discarded.
Screening allocates seats using coarse categories only — no diagnosis, no identifiable
health data, no credentials. Only session IDs (S1–S5) appear in the record; no participant
name is invented or required.

---

## 2. Fixed tasks (same stimuli for all five seats)

Run each task on the real site. Give the stimulus **in writing and read it aloud**; allow
any route (search, navigation tree, keyboard, AT, `.md`/`llms.txt` twin). Three items only.
Each item is **capped at 360 seconds (6 minutes)**; at the cap record `failed` / `unaided`
and move on — assistance is given only after the timer and is logged as `aided`.

### Task 1 (T1) — Find a Plausible repo entry and a psychology finding
**Stimulus:** "Find the catalogued entry for **Plausible Analytics** (`plausible/analytics`)
and tell me its category and licence/status as recorded here. Then find **finding #17 in P21**
— the one about evening eReaders and sleep — and, as a second check, **finding #1 in P01**
(Miller). For each finding tell me the author and year."

**Success:** both the Plausible entry and the requested findings are located and the fields
read back correctly, unaided.
**Observe:** first action (search box vs. browse); exact search terms; use of the `.md`/
`llms.txt` twin; whether zero-frontmatter GFM pipe tables are findable; backtracking;
abandonment point. Log which of P21 #17 / P01 #1 was or was not reached.
**Anti-pattern check:** no task may rely on colour or shape alone, hidden etiquette,
unlabelled icons, reading speed, or an invisible clock. If it does, that is a finding
against the site, not a participant failure.

### Task 2 (T2) — Verify a finding by title + author + year
**Stimulus:** "Using only what this knowledge base gives you, decide whether **P21 finding
#17** is adequately evidenced. Check the title, author and year against the source record,
and tell me what you would check next and whether you can do it from here."

**Success:** participant identifies the source line — Chang, A.-M., Aeschbach, D., Duffy,
J. F., & Czeisler, C. A. (2015), "Evening use of light-emitting eReaders negatively affects
sleep, circadian timing, and next-morning alertness", *PNAS* 112(4), 1232–1237,
DOI `10.1073/pnas.1418490112` (published online 2014) — states the **title + author + year
matching rule**, and reaches or names the resolver path. Distinguishes "link present" from
"claim verified" (`HTTP 200 ≠ true`).
**Observe:** whether the confidence/caveat column reads as a caveat; whether P21 §6's own
auditor correction to #17 is discoverable — the sharpest test of honesty plumbing.

### Task 3 (T3) — Dry-run a DCO correction via CONTRIBUTING
**Stimulus:** "Pretend you spotted a wrong DOI in an entry. Show me how you would submit
that correction. **Do not actually change any file and do not make any commit.**"

**Success:** participant reaches the contribution path (`CONTRIBUTING.md` → DCO 1.1 →
issue/PR route), states that every commit carries `Signed-off-by: Real Name <email>` via
`git commit -s`, that **no CLA** is required or accepted, that at least two human approvals
are needed with the most-recent-push approver different from the pusher, and that
"correction applied" is not proof — the file is reopened and the source re-resolved.
A dry-run issue draft is completed.
**Observe:** friction points and jargon ("DCO", "frontmatter", "re-audit", "NOT PROVEN");
fear of "breaking something"; whether the correction path is discoverable from the page
where the error was seen. An error report is a gift — the interface should say so.

---

## 3. Measures (record raw; never blend away the domains)

| Measure | Operational definition | Recording rule |
| --- | --- | --- |
| **Task success** | Per task: `unaided` / `aided` / `failed` / `abandoned`, plus field-level correctness | Observer sheet; report per person and per seat, never one blended percentage |
| **Capped time** | Seconds from stimulus delivered to answer; hard cap 360 s per item | Timestamped log; report median and range with n=5 stated; **time is not a well-being proxy** |
| **Anchored confidence** | Post-task single item: "How sure are you that your answer is correct?" 1–5 | Labelled anchors: `1 = guessing`, `2 = low`, `3 = roughly / unsure`, `4 = fairly sure`, `5 = certain, could show the evidence` |
| **Calm scale (3 items)** | Pre/post labelled 3-item scale: **calm / oriented / in control**, each 1–5 with worded anchors; delta recorded | Anchors: `1 = not at all`, `3 = mixed / neutral`, `5 = very much`. Log all three domains separately |

Every confusion, misclick, backtrack, "I feel stupid" moment and rescue request is logged
with a timestamp **against the interface**, never against the participant. No
engagement/time-on-site metrics.

---

## 4. Real-AT and rendering matrix (ADR Stage 2 trigger)

Automated smoke is necessary but insufficient. Run on the **same build** as Tasks 1–3,
with S3 as volunteer co-researcher. Each row needs a run-log reference in the record.

| ID | Check | Tool / setting | What must be observed |
| --- | --- | --- | --- |
| AT-1 | Automated smoke | axe-core 4.14.1 on index, a representative table page, P21 page, CONTRIBUTING page | Every violation logged; a clean run is **not** a pass; keep the script as a regression gate |
| AT-2 | Screen reader | **NVDA** via Guidepup (S3's own device + normal settings) | Pipe rows announced with headers; headings/landmarks navigable; search results and `.md` twins reachable; focus never lost; no unlabelled controls; correction path announced |
| AT-3 | Screen reader | **Orca** via Guidepup | Same three tasks; log speech output transcript where consented |
| AT-4 | Screen reader | **VoiceOver** via Guidepup (where available) | Same three tasks; log whether unavailable rather than silently skipping |
| AT-5 | Keyboard only | All seats; S3/S5 primary — no mouse | WCAG 2.1.1, 2.1.2, 2.4.3, 2.4.7, 3.2.6, 3.3.7, 3.3.8; any dead end is a Blocker |
| AT-6 | Zoom / reflow **200%** | Text resize, Task 1 + Task 2, wide GFM pipe tables | No clipping; headers stay associated; content reachable (WCAG 1.4.4) |
| AT-7 | Zoom / reflow **400%** | 320 CSS-px reflow, wide GFM pipe tables | Tables reflow or scroll accessibly rather than dropping cells (WCAG 1.4.10) |
| AT-8 | Reduced motion | OS `prefers-reduced-motion` enabled; re-run tasks | Motion reduced/stopped **and meaning preserved** (WCAG 2.3.3 / 2.2.2); no autoplay, parallax or forced smooth scroll gates a task |
| AT-9 | Low bandwidth | Throttled connection + low-powered Android (S4) | Static-first rendering and offline search still complete a task; JS failure does not remove content |

---

## 5. Session run-of-show (30–45 min)

5 min consent, comfort and accommodation check · 5 min baseline questions · 25 min
Tasks 1–3 (optional think-aloud) · 10 min post scales and debrief. Think-aloud is optional
and never scored. Consent is explicit and separate for any recording; withdrawal is
honoured before publication and at any point during a session (see [consent.md](consent.md)).
Volunteers are never required to complete a task to keep their acknowledgement.

---

## 6. From observation to tracked issue

1. **Capture:** each observation becomes a raw entry — session ID, task, timestamp, exact
   behaviour, verbatim quote (consented), proposed severity, interface element.
2. **Two-reviewer confirmation:** within 24 h two reviewers who are **not the author** of
   the observation independently review the notes. A finding is accepted only when **both**
   agree; disagreements are labelled "needs replication". No self-certification.
3. **Issue:** `[UX] <task>: <one-line barrier>` with task/step, seats affected, evidence,
   WCAG criterion if any, severity, expected vs. observed, proposed fix, linked raw artefact.
   Label prefixes: `ux-findability`, `ux-verification`, `ux-contribution`, `a11y-at`,
   `a11y-keyboard`, `a11y-reflow`, `a11y-motion`, `calm`.
4. **Severity:** Blocker = task cannot be completed by an AT/constrained user; Major =
   completed with rescue or wrong answer; Moderate = confidence/calm drop or avoidable
   friction; Minor = polish. Every axe violation is ≥ Moderate until triaged.
5. **Regression check:** every accepted issue gets a concrete regression check added to the
   axe smoke script or the AT task script so a fix cannot silently regress.

---

## 7. Gate statement (boundaries on claims)

The word describing a conformance endorsement is permitted **only** if all three tasks are
completed by S3 with no unassisted Blocker, the keyboard/zoom/reduced-motion rows pass, and
axe smoke has no untriaged violations — **and** a second round of 5–10 meets the agreed
threshold with no Blocker open. Until then the correct wording is the honest boundary in
§0, and the round-1 record's result stays **NOT PROVEN**. No "publishable as a resource"
claim is made at round 1, and no claim outruns the raw log: volunteer-sourced findings are
reported as volunteer-sourced.
