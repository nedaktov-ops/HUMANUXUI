# N06 — Human-validity gate: usability test plan for the docs / knowledge base

**Status: PLAN ONLY — NOT VALIDATED.**
No claim that this knowledge base is *useful*, *findable*, *inclusive* or *accessible* may
be made until the first round below has actually been run with real designers and
assistive-technology (AT) users and the findings have been triaged into tracked issues.
This document is the **human-validity gate** that the fleet's three certified corpora
have never passed: the corpora are verified for *evidence integrity*, not for *use by a
human*. Those are different claims and only this plan can close the second one.

**Owner:** N06 (human-validity researcher). **Date:** 2026-11-29.
**Grounding:** `governance/JOHARI-ANALYSIS.md` §2 ("No user testing of the knowledge
base itself … Test the repo/docs with 5–10 real designers and AT users before publishing
as a resource"), §3 ("Research asset unusable without a product shell … user-test
findability of a specific finding"), §2 ("No 'calm' metric");
`psychology-research/PP12-neurodiversity.md` §5–6; `psychology-research/P21-…md` §2/§5–6;
`future-stack/reviews/RECONCILIATION-ADR.md` §D1 Stage 2 "Site basics" and "Measurement"
rows.

---

## 0. What is under test, and what is not

**Under test:** the published docs shell (MkDocs NG 1.11.3 + NG Material 9.8.2, static
first, JS as progressive enhancement, offline search, `.md` and `llms.txt` twins per ADR
§D1) carrying the corpus **unchanged**: ~1,566 research repo entries, 627 psychology
findings, 457 stack recommendations. Participants use the real site, not a mock.

**Not under test and explicitly out of scope:**
- The truth of the findings (that is the Stage 1 evidence gate's job).
- Product analytics. ADR §D1 "Measurement" row is **None at launch**; the telemetry in
  this plan is *research instrumentation for a bounded study*, not shipped measurement.
  No analytics, cookies, or tracking are added to the site to run this study.
- Any "accessible" or "WCAG conformant" claim. ADR §D1 makes real AT testing a
  **mandatory trigger before any accessibility claim**; this study supplies that test,
  and until it passes the correct public wording is "AT review planned", not "accessible".

---

## 1. Research questions

Each question maps to a decision it can change (ADR measurement rule: a metric must inform
a *named decision*).

| # | Question | Decision it informs | Method |
| --- | --- | --- | --- |
| RQ1 | Can a newcomer find a specific repo entry / finding without knowing the file layout? | Is the IA/search/navigation fit for first publication? | Task 1 + logged search behaviour |
| RQ2 | Can a reader verify a claim's evidence from the record alone? | Does the evidence-gate output actually read as verifiable to a human? | Task 2 |
| RQ3 | Can a contributor submit a correctable error with low friction? | Is the CONTRIBUTING/DCO correction path usable, or a barrier? | Task 3 |
| RQ4 | Does the knowledge base leave people calm, oriented and in control — or confused and depleted? | Publish as-is vs. fix before release; P2 "calm instrument" requirement | Pre/post labelled scales + observation |
| RQ5 | Do real AT users, keyboard-only and low-bandwidth users complete the same tasks at parity? | Whether the Stage 2 "Site basics" trigger is satisfied | Accessibility protocol §6 |

Hypotheses are deliberately not stated as predictions of success — the Johari baseline is
that no human has ever tried this, so a neutral, discovery stance is required.

---

## 2. Participant mix

**First round: n = 5 (minimum viable, intentionally small and mixed).** This is a
qualitative diagnostic round to find *barriers*, not to estimate population rates — five
diverse users surface most gross usability blockers; it cannot support a statistical
claim, and none will be made. Subsequent rounds scale toward the **5–10** in the Johari
recommendation before any "publishable as a resource" claim.

| Seat | Profile | Why this seat is non-negotiable |
| --- | --- | --- |
| P1 | Working **product/UX designer**, occasional docs consumer | Can judge findability and whether "human-first" is legible in the artefact itself |
| P2 | **Developer** new to the repo (not an author) | Tests the repo-entry and contribution path as an outsider; authors cannot self-certify |
| P3 | **Screen-reader user** (daily NVDA or VoiceOver), AT-fluent | Only a real user validates the Stage 2 real-AT trigger; axe-core finds ~57% of issues automatically, so the rest need a human |
| P4 | **Low-bandwidth / constrained-device user** (tethering, older Android, or deliberately throttled) | Tests static-first, offline-search and progressive-enhancement claims under the conditions they exist for |
| P5 | **Neurodivergent participant with lived experience** (e.g. ADHD/autistic) recruited **as a paid co-researcher**, not a token interviewee | Implements §5 principle 9 "build with, not for" / "nothing about us without us" as a release gate, not a quote on a slide |

**Rules for the mix:**
- Pay all five at the same rate; P3 and P5 are engaged as **co-researchers** who help
  shape the protocol, not just as subjects (P12-neurodiversity §5.9).
- No participant may be an author of any of the three corpora or of this plan — mirrors
  the evidence gate's "independent re-auditor who is not the author" rule.
- Recruit for variation in AT, device and connection, not convenience; note in the
  report that the evidence base skews to speaking, diagnosed, higher-support-needs-excluded
  people (P12-neurodiversity §6) and that this round does **not** fix that — it only stops
  pretending the site was tested on everyone.
- Capacity is fluctuating (P12-neurodiversity §5.10): build in breaks, no time pressure,
  and a low-demand path through the study. Anyone may stop at any point without giving a
  reason; partial data is kept and labelled, never discarded silently.

---

## 3. Tasks (fixed stimuli, same for all participants)

Each task is run on the **published docs site** with the corpus unchanged. Give the
stimulus in writing *and* read it aloud; let the participant use any route (search,
nav tree, keyboard, AT). Three items only — the round is deliberately short.

### Task 1 — Find a specific repo entry (RQ1)
**Stimulus:** "Find the catalogued entry for **Plausible Analytics** and tell me its
category and licence status as recorded here. Then find **finding #17 in P21** — the one
about evening eReaders and sleep — and tell me the author and year."
**Success:** both items located and the requested fields read back correctly, unaided.
**Observe:** first action (search box vs. browse); search terms used; use of `.md`/llms
twin; whether zero-frontmatter tables are findable; backtracking; point of abandonment.
**Time cap:** 6 min per item, then record as *failed/unaided* and move on (no rescue that
contaminates the metric — assistance is given only after the timer, and logged).

### Task 2 — Verify a finding (RQ2)
**Stimulus:** "Using only what this knowledge base gives you, decide whether finding #17
in P21 is adequately evidenced. What would you check next, and can you do it from here?"
**Success:** participant identifies the DOI/source, states the title+author+year matching
rule, and can reach or name the resolver path; distinguishes "link present" from
"claim verified".
**Observe:** whether confidence/caveat columns are understood; whether the "HTTP 200 ≠
true" discipline is visible to a reader; whether P21's own correction note
(§6, auditor correction to #17) is discoverable — this is the sharpest test of honesty
plumbing.

### Task 3 — Contribute a correction (RQ3)
**Stimulus:** "Pretend you spotted a wrong DOI in an entry. Show me how you would submit
that correction. Do not actually change any file."
**Success:** participant reaches the contribution path (CONTRIBUTING / DCO 1.1 / issue
or PR route) and can state what information a correction needs; completes a dry-run
submission form or issue draft.
**Observe:** friction points, jargon ("DCO", "frontmatter", "re-audit"), fear of
"breaking something", whether the correction path is discoverable from the page where
the error was seen. Never make the participant feel their correction is unwelcome — an
error report is a gift, and the interface should say so.

**Anti-pattern checks (from P12-neurodiversity §4):** no task may rely on colour or shape
alone, hidden etiquette, unlabelled icons, reading speed, or an invisible clock. If a
task accidentally does, that is a finding about the site, not a participant failure.

---

## 4. Measures

Four measures, each with a concrete recording rule. Log raw values; do not average away
the domains (P21 PERMA principle).

| Measure | Operational definition | Instrument / recording |
| --- | --- | --- |
| **Task success** | Per task: `unaided / aided / failed / abandoned`, plus field-level correctness. Primary = unaided success rate per task and by seat. | Observer sheet + screen/audio capture (consented). Report per-person, never as a single blended %. |
| **Time on task** | Seconds from stimulus delivered to answer, capped at 6 min/item. Report median and range with n=5 stated; **never** treat time as a proxy for well-being (P21 #14). | Stopwatch or timestamped log. |
| **Confidence** | Post-task single item: "How sure are you that your answer is correct?" 1–5 with **labelled anchors** (1 = guessing … 5 = certain, could show the evidence). | Labelled scale — not an unanchored emoji, per interoception finding (P12-neurodiversity #15). |
| **Calm** | Pre/post **labelled** 3-item scale: *calm / oriented / in control*, each 1–5 with worded anchors. Delta recorded. Optional validated adjunct: **PANAS** short form, tracking PA and NA **separately** (calmer = lower NA without flattened PA). | Custom anchored scale is the minimal instrument and closes the Johari "no calm metric" gap. PANAS is free for research use but verify terms before use; PERMA-Profiler commercial use requires permission (JOHARI §2 licensing gap) — do not ship either without a licence/attribution field. |

**Observation qualifiers (qualitative, error-logged):** every confusion, misclick,
backtrack, "I feel stupid" moment and request for rescue is logged with timestamp. P21
#7/#5 say complexity and missing resources are *system properties*, so these are logged
against the interface, never against the participant.

**No engagement/time-on-site metrics.** P21 principle 7: measure people, not minutes.

---

## 5. Recruitment script outline

**Goal:** 5 paid participants in the seat mix of §2, recruited with bias mitigation and
informed consent from the first contact.

1. **Sourcing (2 weeks before):** designer/developer via professional networks and a
   public call; AT users via NV Access / local blind and disability organisations;
   neurodivergent co-researcher via an advocacy group using "nothing about us without
   us" framing. Do not recruit AT users only through the designer's contacts — that is
   convenience sampling.
2. **Outreach text (short, plain language):**
   > "We are testing a public reference library of design research to see whether real
   > people can find, verify and correct information in it. We need designers, developers,
   > screen-reader users and people using slower connections. It is a 30–45 minute remote
   > session, paid at [rate], in your choice of video or audio only. You can stop anytime.
   > You will not be asked to install anything or give us personal data. We are testing
   > the *library*, not you — there are no wrong answers and no performance judgement."
3. **Screener (3 questions, used only to allocate seats — not to exclude on diagnosis):**
   (a) Which of these best describes your work — design / development / research /
   other? (b) Do you use a screen reader, keyboard-only navigation, or a constrained
   connection daily, sometimes, or never? (c) Do you have 30–45 minutes in the next two
   weeks? Record answers as coarse categories; no diagnosis, no identifiable health
   data.
4. **Confirm & accommodate:** ask each person what they need to participate comfortably
   (extra break, no video, no timers, alternate format of stimulus, support person).
   Provide this before the session, not during it. Pay promptly regardless of whether
   they complete all tasks.
5. **Bias control:** no author recruits or runs their own familiar participant; two
   independent people review the session notes before findings are accepted (mirrors
   the "independent re-auditor, no self-certification" rule).

---

## 6. Consent and privacy handling

- **Consent form (plain language, read aloud and in the participant's format):** purpose,
  what will be recorded (screen/audio/keystroke-level task logs only), voluntary
  participation, right to stop or withdraw data before publication, who sees the raw
  data, retention period, contact for withdrawal. Separate, explicit opt-in for
  recording — no recording without it.
- **Minimisation:** collect no names in the findings register; assign `P1…P5` codes.
  No health/diagnosis fields. Screeners store only coarse seat categories. Do not ask
  "why are you like this?" — fine-grained control over disclosure (P12-neurodiversity
  #13).
- **Storage:** recordings and raw logs encrypted at rest, access-limited to the two
  researchers, retained only until findings are published or 90 days, whichever first;
  then deleted. Quotes in the report de-identified and paraphrase-checked with the
  participant where identifiable.
- **No site tracking:** no analytics, cookies, or third-party scripts are added to run
  the study (ADR "Measurement = None at launch" stays intact). Any session replay is on
  a local recording, never injected into the product.
- **AT users' configs:** do not record passwords or personal file paths; screen capture
  can be replaced with observer notes if the participant prefers.
- **Distress protocol:** if a task causes visible frustration, stop, offer a break, and
  remind them it is the interface under test. Nothing here is clinical support — signs
  of clinical concern are out of scope (P21 §6).

---

## 7. Accessibility test protocol (real AT — the ADR Stage 2 trigger)

ADR §D1 Site basics: **WCAG 2.2 AA floor; axe-core 4.14.1 = smoke test only; real AT
(NVDA / Orca / VoiceOver via Guidepup) mandatory before any "accessible" claim; APCA
advisory only.** This section is that mandatory test. Run it on the same build as Tasks
1–3, with P3 as co-researcher.

1. **Automated smoke (necessary, insufficient):** run axe-core 4.14.1 on the docs
   index, a representative 1,566-entry table page, the P21 finding page, and the
   contribution page. Record every violation; remember axe-core catches ~57% of WCAG
   issues, so a clean axe run is **not** a pass. Keep the script as a regression gate.
2. **Real screen reader (P3, daily user, own device + settings):** complete all three
   tasks in NVDA (and VoiceOver if available) using the participant's normal settings.
   Check: every table pipe-row announced with its headers; headings and landmarks
   navigable; search results and `.md` twins reachable; focus never lost after search
   or page change; no unlabelled icon/button; errors and the correction path announced.
3. **Keyboard-only (all seats, P3/P5 primary):** tab through each task with no mouse.
   WCAG checks: 2.1.1 Keyboard, 2.1.2 No trap, 2.4.3 Focus order, 2.4.7 Focus visible,
   3.2.6 Consistent Help, 3.3.7 Redundant Entry, 3.3.8 Accessible Authentication. Any
   dead end is a blocker.
4. **Zoom / reflow:** run Task 1 and Task 2 at 200% text resize (WCAG 1.4.4) and 400% /
   320 CSS-px reflow (1.4.10). Wide pipe tables are the highest-risk artefact — verify
   they reflow or scroll accessibly rather than clipping content.
5. **Reduced motion:** enable the OS `prefers-reduced-motion` setting and re-run. Check
   WCAG 2.3.3 / 2.2.2 Pause–Stop–Hide: motion is reduced or stopped **and meaning is
   preserved** (P12-neurodiversity §5.3 — "reduced motion replaces meaning, never
   deletes it"). No autoplay, parallax or forced smooth scroll may gate a task.
6. **Low bandwidth / progressive enhancement (P4):** throttle to a slow connection and
   a low-powered Android. Confirm static-first rendering and offline search still let a
   task complete, and that JS failure does not remove content (ADR "static first, JS
   progressive enhancement").
7. **Cognitive / monotropic pass (P5):** observe one-thing-at-a-time flow, clear entry
   and exit, visible state, no surprise modal or silent reset; check that nothing
   requires masking or speed. Use the low-demand path; respect a stop request.
8. **Gate statement:** the phrase "accessible" is permitted only if all three tasks
   are completed by P3 with no unassisted blocker, the keyboard/zoom/reduced-motion
   checks pass, and axe smoke has no untriaged violations. Otherwise publish the honest
   wording "AT review in progress — known issues tracked at [issue link]".

---

## 8. From findings to tracked issues

Findings are only real once they are **tracked, evidenced and independently confirmed** —
the same discipline as the evidence gate, applied to the human outcome.

1. **Capture:** each observation becomes a raw entry in a private findings register:
   participant code, task, timestamp, exact behaviour, verbatim quote (consented),
   severity proposal, and the interface element involved. Never attribute a failure to
   the person.
2. **Debrief + confirm:** within 24h, two researchers independently review the notes;
   a finding is accepted only when both agree the evidence supports it. Disagreements are
   logged as "needs replication" and re-tested in round 2 — no self-certification.
3. **File an issue** in the repo (GitHub primary per ADR §D1) using a template:
   - Title: `[UX] <task>: <one-line barrier>`
   - Fields: task & step, participant seat(s) affected, evidence (timestamp/quote/
     AT output), WCAG criterion if any, severity, expected vs. observed, proposed fix,
     linked raw artefact (access-controlled).
   - Label prefixes: `ux-findability`, `ux-verification`, `ux-contribution`,
     `a11y-at`, `a11y-keyboard`, `a11y-reflow`, `a11y-motion`, `calm`.
4. **Severity rubric:** **Blocker** = task cannot be completed by an AT/constrained user
   (fix before any "accessible" claim or publication as a resource); **Major** = task
   completed but with rescue or wrong answer; **Moderate** = measurable confidence/calm
   drop or avoidable friction; **Minor** = polish. Every axe-core violation is at least
   Moderate until triaged.
5. **Acceptance criteria per issue** include a regression check: add the case to the
   axe-core smoke script or to the AT task script so a fix cannot silently regress.
6. **Feedback loop:** publish a short, de-identified "what we changed after testing"
   note linked from the findings register. Participants are credited (consented) and paid
   co-researchers are named — closing the loop is part of "build with, not for".
7. **Release gate:** the Johari P1 item "publish MkDocs skeleton; user-test finding a
   specific repo/finding" is **closed only when** RQ1/RQ2 tasks pass at the agreed
   threshold in a second round of 5–10 and no Blocker issues are open. Until then this
   file remains the evidence that the human-validity gate is *planned*, not passed.

---

## 9. Minimal first round — logistics

| Item | Value |
| --- | --- |
| Participants | 5 paid, seat mix P1–P5 per §2 |
| Format | Remote, participant's own device/AT; 30–45 min; video optional |
| Structure | 5 min consent & comfort · 5 min baseline · 25 min three tasks (think-aloud, optional) · 10 min post scales + debrief |
| Instrumentation | Consented screen/audio, observer sheet, pre/post labelled scales |
| Analysis | Thematic tag of observations; per-task success/time/confidence/calm logged per person; two-reviewer confirmation |
| Output | Findings register → tracked issues (§8) + one de-identified summary |
| Definition of done for *round 1* | All five sessions run, raw data logged, issues filed and triaged — **not** a validity claim |

**Honest boundary:** this round is a diagnostic, not a certification. Five participants
cannot establish statistical generality; the report must say so. The usefulness claim
the Johari analysis flags as absent stays absent until round 2 and the release gate in
§8.8 are complete. Until then, the only defensible statement is: *"we have tested this
with real designers and AT users and are fixing what they found."*
