# HUMANUXUI — Human Psychology Research Programme: Final Report

**Date:** 2026-11-28
**Author:** Final Report Author (HUMANUXUI psychology programme)
**Status:** Written against the **FINAL CERTIFICATION** gate (closed 2026-11-28). This report claims no more than the audits certify.

---

## 1. Executive summary

### What was asked

`00-spec.md` commissioned research into **human psychology relevant to how humans think, feel, act, react, interact and behave** when using the internet, websites, apps, devices, tools and software, and asked for findings that complement the founding vision in `HUMANUXUI Vision.md`. The vision is not a generic UX brief: it demands design for humans first in an internet being optimised for AI data collection; completely out-of-the-box thinking; "holy shit this is impressive" outcomes; 100x improvement of what was done well; never repeating mistakes done badly; a real understanding of what humans **dislike** experiencing; elegant, intelligent, creative, unseen-before solutions; and a challenge to dogma and standards.

### What was delivered

| Deliverable | Result |
| --- | --- |
| Domain-specialist researcher files | **25**, each with a custom recipe and all six required sections |
| Findings, counted from the findings tables | **627** |
| Verified tools/technologies, counted from the tools tables | **332** |
| Vision-alignment supervision | `supervisor-monitoring.md` — **24 HIGH VALUE / 1 MEDIUM VALUE / 0 wasted** |
| Independent evidence audit | `auditor-verification.md` — **93.2%** accuracy on 118 sampled findings; verdict **NEEDS WORK** |
| Correction fleet | **12 agents**, one per mandated-correction file; all 12 corrections applied |
| Independent re-certification | `auditor-recertification.md` — 12/12 new citations verified, 35/36 spot-check clean, then **FINAL CERTIFICATION: CERTIFIED, 154/154 (100%)**, gate closed |
| This report | Traceable playbook, folklore register, gaps and roadmap |

### Headline numbers

- **25 files · 627 findings · 332 tools · 6 verbs.**
- **Supervisor:** 24 HIGH VALUE, 1 MEDIUM (P24), 0 wasted; means VA ≈ 8.9, A ≈ 8.7, H ≈ 9.1, V ≈ 8.7 (all /10). The H score is *self-reported honesty*, which is exactly why the audit gate existed.
- **First audit:** 118 findings sampled across all 25 files; 96 CONFIRMED, 14 PARTIALLY CONFIRMED, 0 OVERCLAIMED, **2 FALSE CITATIONS**, **6 RELEVANCE STRETCHES**, 0 UNVERIFIABLE → **110/118 = 93.2%**. Broad sweep: 625 unique DOIs, 558 (89%) machine-resolved with matching metadata. Verdict: **NEEDS WORK**.
- **Re-certification:** 12/12 mandated corrections actually applied; 11 new/changed citations plus 1 unchanged bonus = **12/12 verified**; 10/10 downgrade groups applied; independent 36-finding spot-check **35/36**, with one previously unreported author-attribution error in P19 (f10/f11).
- **Final:** after that one two-row fix, **VERDICT: CERTIFIED** — **154/154 (100%)** of re-verified sampled findings conform (118 + 36). Conservatively **~98% estimated fleet-wide accuracy**; unsampled findings were not re-audited and some verifications were registry/abstract-level only. **Zero known false citations, zero uncaveated overclaims, zero uncorrected relevance stretches, zero known citation errors in the verified set. Re-assessment required: no.**

### Final certification, stated exactly

> "**Certification:** the mandatory recertification gate (two false citations, six relevance stretches, completeness refs) is **CLEARED with evidence** … **VERDICT: CERTIFIED** … Final estimated accuracy: 154/154 (100%) of re-verified sampled findings now conform … Conservatively ~98% estimated fleet-wide accuracy … Open coverage gaps … remain scope limitations, not errors."
> — `auditor-recertification.md`, §7 and FINAL CERTIFICATION

**The corpus is cleared as HUMANUXUI doctrine with its honesty caveats intact.** It is not complete doctrine — see §10.

**Traceability convention used throughout:** `fN` means finding number *N* in the named file. Every principle, myth correction and design recommendation below names a file and finding. Counts were recomputed from the files themselves, not from agent self-reports.

---

## 2. The founding vision and why psychology is central to it

The vision file is short and unusually demanding. Its operative clauses:

- Bring together best-case UX/UI practices in an **open-source GitHub repo** for designers.
- The internet is switching toward being optimised for **AI to collect and use data**; HUMANUXUI restores the human side.
- **Completely out-of-the-box**: no recycled recipes; "holy shit this is impressive" results; make the impossible feel magical.
- **100x improve** what was done well; **never repeat** what was done badly.
- **Really understand what humans dislike** experiencing with their tools, then design elegant, intelligent, creative, unseen-before solutions that make interaction pleasurable and new.
- **Challenge dogma and standards**; move UX/UI into a new dimension.

Psychology is not a supporting literature here — it is the *definition of the thing being optimised*. Four consequences follow directly:

1. **"Human first" needs a model of the human.** The human is a limited processor (attention, working memory, crowding, vigilance), an appraiser (emotion, stress, trust), a creature of habit and a social/practical being. Without that model, "human-first" is a slogan. `P01-cognitive-architecture.md`, `P09-cognitive-load.md`, `P18-error-feedback-learning.md` and `P25-anthropology-practice.md` supply the machinery.
2. **"Pleasurable, not manipulative" needs a mechanism-level distinction.** `P10-neuroscience-of-interaction.md` f2 (wanting ≠ liking), `P04-motivation.md` f1–f3/f25 (SDT and need frustration), and `P17-trust-and-risk-psychology.md` f7 (affect heuristic) explain how a beautiful interface can harvest attention or suppress perceived risk while *feeling* good. The vision's central trap is a psychological one.
3. **"Understand what humans dislike" is an empirical requirement.** The corpus supplies a named catalogue: silent state changes (change blindness), interruptions, fake progress, consent walls, streak-shaming, blame-the-user errors, manufactured social proof, sensory overload, forced social performance. Each has a cause and a countermeasure.
4. **"Challenge dogma" is a method, not a mood.** The fleet's most repeated act was killing load-bearing UX folklore with primary evidence — 7±2, "dopamine = pleasure", "10% of brain", colour psychology, growth mindset, ego depletion, "21 days", digital natives, collective intelligence, Doherty threshold (§7). The supervisor judged this the fleet's dominant strength and closest fit to the vision.

The master plan (`research/00-master-plan.md`) turns this into 50 practice paths; the psychology corpus is the evidence layer under those paths. The supervisor's warning stands: the fleet is strong on **guardrails**, weak on the vision's **generative** demand. §9 is written to close that gap without inventing evidence.

---

## 3. Fleet architecture and method

### 3.1 The 25 domain-specialist researchers and their custom recipes

Each researcher read the vision and `00-spec.md`, then worked under a domain-specific standing instruction ("custom recipe"). Counts below are the agent IDs and domains actually declared in the files.

| # | Agent | Speciality (custom recipe / default stance) | Domain | File |
|---:|---|---|---|---|
| 1 | P01 | Cognitive-architecture specialist; "fit the machinery that actually attends, holds, groups and recalls" | Attention, perception, memory, chunking, mental models | `P01-cognitive-architecture.md` |
| 2 | P02 | Decision-science specialist; **treat every choice-architecture effect as a dual-use hazard** | Prospect theory, defaults, framing, choice overload, nudge vs boost, dark patterns | `P02-decision-science.md` |
| 3 | P03 | Affective-science researcher; **pleasure without covert mood engineering** | Emotion, appraisal, regulation, forecasting, peak-end, aesthetic–usability | `P03-emotional-psychology.md` |
| 4 | P04 | Motivation specialist; **autonomy is a hard constraint; engagement KPIs rejected** | SDT, overjustification, flow, goals, self-efficacy, curiosity | `P04-motivation.md` |
| 5 | P05 | Habit-and-behaviour-change specialist; **draw the habit↔compulsion line** | Habit loops, if–then plans, COM-B, Fogg, streak folklore | `P05-habit-and-behaviour-change.md` |
| 6 | P06 | Social-psychology researcher; **real connection vs engagement theatre** | Conformity, social proof, belonging, ostracism, social identity | `P06-social-psychology.md` |
| 7 | P07 | Persuasion & ethical influence specialist; **per-technique ethical line + named ban list** | Cialdini principles, Fogg/LIFT, dark-pattern taxonomy, consent, DSA | `P07-persuasion-and-ethics.md` |
| 8 | P08 | HCI-psychology researcher; **law vs heuristic vs folklore** | Fitts, Hick–Hyman, Doherty, affordances, icons, modality transfer | `P08-hci-psychology.md` |
| 9 | P09 | Cognitive-load specialist; **name the mechanism before proposing a fix** | CLT, split attention, redundancy, expertise reversal, information scent | `P09-cognitive-load.md` |
| 10 | P10 | Cognitive-neuroscience specialist; **myth firewall, no reverse inference** | Reward prediction error, wanting/liking, attention networks, neuromyths | `P10-neuroscience-of-interaction.md` |
| 11 | P11 | Individual-differences specialist; **no average user, but no covert profiling** | Big Five/HEXACO, trait–state, NFC, digital-trace inference ceiling | `P11-personality-individual-differences.md` |
| 12 | P12 | Neurodiversity specialist; **"find the exclusion"; design the mismatch, not the minority** | Double empathy, monotropism, masking, burnout, interoception, dyslexia | `PP12-neurodiversity.md` |
| 13 | P13 | Lifespan-development specialist; **refuse ageism and age-based personas** | Child comprehension, digital-native myth, fluid/crystallised, sensory ageing | `P13-developmental-lifespan-psychology.md` |
| 14 | P14 | Cross-cultural specialist; **"universal" as hypothesis; no nationality stereotyping** | WEIRD critique, self-construal, colour semantics, i18n architecture | `P14-cross-cultural-psychology.md` |
| 15 | P15 | Visual-perception specialist; **hard perceptual constraints become testable gates** | Gestalt, saliency, crowding, CSF, CVD, colour, icon comprehension | `P15-visual-perception.md` |
| 16 | P16 | Auditory & haptic perception specialist; **sound/touch are powerful because they are involuntary** | Auditory attention, spatial audio, earcons, alarm fatigue, affective touch | `P16-auditory-haptic-perception.md` |
| 17 | P17 | Trust-and-risk specialist; **treat surveillance as a psychological harm** | Privacy paradox, psychometric risk, affect heuristic, consent, algorithm trust | `P17-trust-and-risk-psychology.md` |
| 18 | P18 | Error-and-feedback specialist; **blame the system, never the person** | Error taxonomy, ERN, FIT, wise feedback, attribution, growth-mindset debate | `P18-error-feedback-learning.md` |
| 19 | P19 | Waiting/time-perception specialist; **dead time is an experience, not a stopwatch problem** | Attentional gate, peak-end, progress feedback, fake progress, control | `P19-waiting-time-perception.md` |
| 20 | P20 | Attention-and-interruption specialist; **protect attention as a finite human resource** | Attention residue, switching cost, notification cost, multitasking honesty | `P20-attention-and-interruption.md` |
| 21 | P21 | Well-being specialist; **validated human outcomes instead of engagement metrics** | Stress, burnout, technostress, restoration, SWLS/PANAS/PERMA | `P21-wellbeing-stress-digital-overload.md` |
| 22 | P22 | Group/team/collaboration psychologist; **collaboration surfaces are designed as if one user were clicking** | Psychological safety, hidden profile, transactive memory, groupthink debunk | `P22-group-collaboration-psychology.md` |
| 23 | P23 | Play-and-gamification specialist; **"works for whom, toward whose goal, at what cost?"** | SDT in games, reward schedules, PBL evidence, loot boxes, ethics gate | `P23-play-gamification.md` |
| 24 | P24 | Narrative-and-meaning specialist; **the user authors their own path** | Transportation, story schema, metaphor, possible selves, endowed progress | `P24-narrative-and-meaning.md` |
| 25 | P25 | Anthropological/practice researcher; **the person-in-practice, not the isolated user** | Habitus, domestication, communities of practice, ethnography as method | `P25-anthropology-practice.md` |

**Shared output contract** (from `00-spec.md`, enforced by later gates): a scope paragraph; a findings table with exactly seven columns (including a real, verifiable canonical source, a vision-relevance cell mapped to the six verbs, a practical design implication and a HIGH/MEDIUM/LOW confidence caveat); ≥18 findings; ≥8 verified tools; a "What humans dislike here" list with named psychological causes; 5–10 derived design principles; and honesty notes. Pop-science blogs are not primary evidence; contested effects must be named as contested; folklore must be called out.

### 3.2 The five gates after the researchers

1. **Vision-alignment supervisor** (`supervisor-monitoring.md`). Judged every file against the founding constant, not word/citation count. Scored VA / Actionability / Honesty / six-verb coverage, produced a per-file verdict, a six-verb matrix, a top-10 vision-critical list, a wasted-effort section, nine coverage gaps and a **15-cluster audit list (A1–A15)** of claims that had to be independently verified. Standing caveat: "H" scores *self-reported* flags, which are claims, not proof.
2. **Independent evidence auditor** (`auditor-verification.md`). Default verdict NEEDS WORK; no confidence label, honesty note or citation accepted as proof. Risk-based sample of 118 findings (≥2 per file, all 15 flagged clusters, all top-10, all vision-central strong causal claims), verified against Crossref, OpenAlex, PubMed, publisher/regulator pages and web search. Result: 93.2%, two hard citation errors, six relevance stretches, verdict NEEDS WORK.
3. **12-agent correction fleet.** One agent per corrected file (P03, P18, P16, P22, P24, P19, P25, P10, P21, P23, P05, P07). Mandate: substitute the two wrong DOIs, demote the six relevance stretches with explicit "ETHICAL WARNING ONLY" / "BACKGROUND LENS — not UI design evidence" labels and canon-exclusion statements, apply four wording downgrades verbatim, complete the flagged references, add the missing DOI, replace the non-resolving book DOI, relabel the 10%-brain item as an established myth correction, remove the universal night-mode mandate, and convert loot-box/default claims to associational/precautionary language.
4. **Independent re-certification auditor** (`auditor-recertification.md`). A different gate: no "correction applied" note accepted without opening the file text and re-resolving every new citation. Verified 12/12 corrections in text, 12/12 new citations, 10/10 downgrade groups — then ran a fresh **36-finding random spot-check (3 per corrected file)** specifically to find what the mandated fix list missed. It found one: P19 f10/f11 mis-attributed a paper to "Fan & Chen". Verdict NEEDS WORK pending a one-line, two-row fix.
5. **Final certification** (same file, FINAL CERTIFICATION section). The two P19 rows were re-opened, corrected to "Fan, Guthrie & Levinson (2016)" with DOI `10.1016/j.tra.2016.04.012`, no "Fan & Chen" remaining. **VERDICT: CERTIFIED; 154/154; gate closed; re-assessment not required.**
6. **This report author.** Does not re-audit citations; re-counts the corpus from the files (627 findings, 332 tools, contiguous numbering 1..N in every file) and converts certified findings into a doctrine document that stays inside the certified claims and their caveats.

**Quality-gate principle:** evidence over assertion. A check that cannot run is "not proven yet", never a pass. A corrected claim is not corrected until someone re-opens the file and re-resolves the source.

---

## 4. The research corpus

Counts below were **recomputed from each file's findings table and tools table** (finding rows are contiguous 1..N in all 25 files). These are not agent-reported counts.

| # | File | Domain | Findings | Tools | One-line focus |
|---:|---|---|---:|---:|---|
| 1 | `P01-cognitive-architecture.md` | Cognitive architecture | 27 | 12 | Attention/memory/mental models; kills 7±2, brain-training and Google-effect folklore |
| 2 | `P02-decision-science.md` | Decision-making & behavioural economics | 30 | 11 | Every choice-architecture effect treated as a dual-use hazard; nudge vs boost |
| 3 | `P03-emotional-psychology.md` | Affective science | 27 | 11 | Pleasure without covert mood engineering; peak-end, affect heuristic, emotion-AI critique |
| 4 | `P04-motivation.md` | Motivation | 25 | 14 | SDT/autonomy as hard constraint; engagement KPIs rejected |
| 5 | `P05-habit-and-behaviour-change.md` | Habit & behaviour change | 23 | 10 | If–then plans and the habit↔compulsion boundary; streak/21-day folklore killed |
| 6 | `P06-social-psychology.md` | Social psychology | 20 | 13 | Real connection vs engagement theatre; fake social proof and herding |
| 7 | `P07-persuasion-and-ethics.md` | Persuasion & ethical influence | 23 | 12 | Per-technique "legitimate use → dark-pattern inversion" register and ban list |
| 8 | `P08-hci-psychology.md` | HCI psychology | 30 | 12 | Law vs heuristic vs folklore; Fitts/Hick, icons, XR transfer caution |
| 9 | `P09-cognitive-load.md` | Cognitive load & information processing | 22 | 14 | Name the mechanism; expertise reversal as the master caution |
| 10 | `P10-neuroscience-of-interaction.md` | Cognitive neuroscience | 23 | 10 | Myth firewall (wanting≠liking, reverse inference, 10%); animal models flagged |
| 11 | `P11-personality-individual-differences.md` | Personality & individual differences | 25 | 15 | "No average user"; on-device adaptation vs covert trace inference |
| 12 | `PP12-neurodiversity.md` | Neurodiversity (P12) | 25 | 11 | "Design the mismatch, not the minority"; co-produced sources, sensory/time controls |
| 13 | `P13-developmental-lifespan-psychology.md` | Developmental/lifespan | 23 | 12 | Digital-native and ageism debunked; divergent ability trajectories |
| 14 | `P14-cross-cultural-psychology.md` | Cross-cultural psychology | 25 | 11 | WEIRD critique; i18n as architecture, not a string table |
| 15 | `P15-visual-perception.md` | Visual perception | 24 | 21 | Gestalt as heuristic, colour folklore dismantled, hard perceptual gates |
| 16 | `P16-auditory-haptic-perception.md` | Auditory & haptic perception (P16) | 25 | 17 | Sound/touch as underused channels; sound budget and cross-modal correctness |
| 17 | `P17-trust-and-risk-psychology.md` | Trust, privacy & risk | 24 | 18 | Surveillance as psychological harm; delight-as-camouflage, consent symmetry |
| 18 | `P18-error-feedback-learning.md` | Error, feedback & learning | 23 | 15 | Attribute failure to the system; FIT and wise feedback |
| 19 | `P19-waiting-time-perception.md` | Waiting & time perception | 26 | 12 | Dead time as human-first experience; no fake progress or placebo buttons |
| 20 | `P20-attention-and-interruption.md` | Attention & interruption | 28 | 12 | Scientific basis for protecting attention; "presence is not permission" |
| 21 | `P21-wellbeing-stress-digital-overload.md` | Well-being, stress & digital overload | 23 | 15 | SWLS/PANAS/PERMA replace engagement KPIs; causal-vs-correlational discipline |
| 22 | `P22-group-collaboration-psychology.md` | Group, team & collaboration | 34 | 15 | Hidden profile, transactive memory; collective-intelligence/groupthink debunks |
| 23 | `P23-play-gamification.md` | Play & gamification | 29 | 16 | Ethical vs exploitative mechanics; PBL evidence verdict; paid-random-reward ban |
| 24 | `P24-narrative-and-meaning.md` | Narrative & meaning | 20 | 10 | Story schema, metaphor, user as protagonist — held MEDIUM VALUE by supervisor |
| 25 | `P25-anthropology-practice.md` | Anthropology & practice theory | 23 | 13 | Person-in-practice; ethnography as the method for understanding disliked experience |

**Exact totals: 627 findings · 332 tools · 25 files.** Mean ≈ 25.1 findings and ≈ 13.3 tools per file. The spec's floors were ≥18 findings and ≥8 tools; every file cleared both. Duplicate findings are counted per file here (see §10 on consolidation).

**Supervisor's verdict distribution:** HIGH VALUE 24 · MEDIUM VALUE 1 (P24) · LOW VALUE 0 · WASTED EFFORT 0. The auditor later confirmed P24's references are incomplete-not-fabricated and safe once completed.

---

## 5. The six verbs — how humans think, feel, act, react, interact and behave

The supervisor's fleet-wide coverage (judged on *substantive treatment that drives a design decision*, not on whether a relevance column merely tagged the verb):

| Verb | Coverage | Strongest files | Concrete example from the corpus |
| --- | --- | --- | --- |
| **think** | WELL COVERED — 25/25 | `P01-cognitive-architecture`, `P02`, `P08`, `P09`, `P11`, `P14` | `P01-cognitive-architecture` f1–f2: Miller's 7±2 is a misquote; the defensible focus-of-attention budget is ~4 chunks → cap one decision surface at ~4 novel items. `P02` f25: "consider the opposite" reduces overconfidence → add a "what would change your mind?" field to review screens. |
| **feel** | WELL COVERED — ~22/25 | `P03`, `P04`, `P12`, `P17`, `P21` | `P03` f22 peak-end: remembered quality is set by the worst spike and the final moment → engineer a calm, complete finish. `P12` f11–f12 autistic burnout → low-demand modes, no imposed pace. `P21` f21–f23: SWLS/PANAS/PERMA as real outcome measures. |
| **act** | WELL COVERED — ~22/25 | `P04`, `P05`, `P18`, `P19` | `P05` f10–f11: implementation intentions, d = 0.65 across 94 tests → let users write one "when X, then Y" rule instead of a long goal flow. `P18` f6: ~1/3 of feedback interventions reduced performance → aim feedback at the task, not the self. |
| **react** | ADEQUATELY COVERED — ~18/25 | `P15`, `P16`, `P20`, `P10`, `P18` | `P15` f3–f4 and `P01-cognitive-architecture` f11–f12: inattentional/change blindness → never rely on "it was on screen". `P16` f11 looming bias and f20 alarm fatigue → rising tones only for genuine urgency, enforce a sound budget. `P20` f13: merely receiving a notification impairs attention. No file builds a unified "reaction budget". |
| **interact** | THINNEST — ~13/25, mostly one-way | `P06`, `P22`, `P25`, `P16`, `P11` | `P22` f18 hidden profile → collect each member's private facts before discussion. `P06` f8–f9 need-to-belong/cyberostracism → guarantee an acknowledgment path for contributions. `P25` f16 communities of practice → onboarding as apprenticeship. Real multi-actor interaction is fragmented; no synthesis. |
| **behave** | WELL COVERED — ~20/25 | `P05`, `P06`, `P17`, `P21`, `P23` | `P05` f21 habit↔compulsion boundary → ban variable-ratio rewards and streak-loss anxiety. `P21` f18: reduced email checking lowered stress in an RCT → batch by default. `P17` f1: the privacy paradox reproduced only 32.5% of effects → measure behaviour, not stated preference. |

**Cross-verb integration is a genuine gap.** No single file offers one framework linking all six verbs to a single design decision; coverage is per-file tagging. The matrix in §9 is this report's provisional synthesis, not a fleet-certified framework.

---

## 6. Top vision-critical findings (the supervisor's top 10)

Each entry states finding, file, explanation and why it matters to the vision.

| # | Finding | File / finding | Why it matters |
|---:|---|---|---|
| 1 | **Nudging vs boosting** (Hertwig & Grüne-Yanoff, 2017): build the user's competence instead of silently steering | `P02-decision-science.md` f28 | Turns "pleasure without manipulation" from a ban into a **build instruction**: technology serves the person's decision, not the platform's conversion target. Default to boosts; disclose any nudge. |
| 2 | **Dark patterns at scale + per-technique ethical-line register** (Mathur 2019; Gray 2018) | `P07-persuasion-and-ethics.md` f19–f21, §3 | Manipulation is industrialised (11K sites; 1,818 instances; 22 turnkey vendors), and mild dark patterns roughly doubled / aggressive ones nearly quadrupled sign-ups while provoking backlash. Gives a **named banned vocabulary and CI lint rules** — "never repeat mistakes done badly", made enforceable. |
| 3 | **Affect heuristic: a delightful interface can make surveillance feel safe** (Finucane/Slovic) | `P17-trust-and-risk-psychology.md` f7 | The sharpest trap for a "holy shit" product: warmth suppresses perceived risk. Forces risky data practices to be stated **early**, before affection for the design does the hiding. |
| 4 | **Engagement optimisation undermines autonomy** (SDT synthesis; Ryan & Deci; Vansteenkiste & Ryan; Orben & Przybylski) | `P04-motivation.md` f25 | Names the mechanism by which an AI/data-optimised internet replaces self-endorsed motives with an outward locus of causality. Justifies banning engagement KPIs and requiring an autonomy impact assessment. Auditor: a reasoned synthesis, not a direct causal test — keep labelled as such. |
| 5 | **Double empathy problem / "design the mismatch, not the minority"** (Milton 2012) | `PP12-neurodiversity.md` f2–f5 | The purest "challenge dogma" finding: the old mistake was blaming the minority. Mixed-neurotype groups communicate worse than same-neurotype groups; majority-side training works. Mutual intelligibility becomes a **system property**. |
| 6 | **Wanting is not liking — dopamine is not the pleasure chemical** (Berridge & Robinson 1998) | `P10-neuroscience-of-interaction.md` f2 | Refuses the "dopamine hit" engagement narrative at the mechanism level and redirects measurement to calm, satisfaction and task success. Caveat preserved: decisive lesions were in rats. |
| 7 | **Loot boxes / near-miss → problem gambling; ban paid random rewards** (Clark 2009; Zendle & Cairns 2018/2019) | `P23-play-gamification.md` f6–f11 | The hardest red line: where play becomes extraction from vulnerable users and minors. The ban is unconditional; the *copy* must say "associated with", not "causes" (auditor downgrade, applied in text). |
| 8 | **Expertise reversal effect — what helps a beginner can hurt an expert** (Kalyuga et al. 2003) | `P09-cognitive-load.md` f11–f12 | The master caution for "100x improvement": one interface cannot be maximally simple for everyone. Forces competence-adaptive progressive disclosure instead of one recycled onboarding recipe. |
| 9 | **Attention residue + the cost of merely receiving a notification** (Leroy 2009; Stothart 2015) | `P20-attention-and-interruption.md` f1, f13 | A scientific basis for treating attention as a finite human resource the product protects — the direct inverse of the notification/data-extraction economy. |
| 10 | **Feedback Intervention Theory — ~1/3 of feedback interventions reduced performance** (Kluger & DeNisi 1996) | `P18-error-feedback-learning.md` f6, f14 | "Aim feedback at the task, never at the self" is the agency test at the moment of error; more feedback is not better feedback. Pair with wise feedback (high standards + belief the user can meet them, f14). |

**Runners-up worth citing:** `P01-cognitive-architecture` f1–f2 (7±2 correction); `P03` f22 (peak-end — engineer the ending); `P05` f21 (habit↔compulsion boundary); `P14` f1 (WEIRD samples); `P11` f20–f22 (honest ceiling on digital-trace profiling: r ≈ .18–.35); `P25` f12/f22 (situated action + ethnography); `P13` f6–f8 (digital-native myth).

---

## 7. Folklore dismantled

These are corrections actually present in the files and, where audited, confirmed. "Verified correction" means the primary record exists and the correction is supported; it does **not** mean every nuance of the original effect is false.

| Popular claim / design folklore | Verified correction | File / finding |
| --- | --- | --- |
| "Interfaces must show no more than 7±2 items" | Miller distinguished absolute judgement from memory span and called the conflation "a fundamental mistake"; the key contribution was **recoding/chunking**; focus of attention is closer to **~4 chunks** under blocking conditions. The menu rule is a misquote. | `P01-cognitive-architecture.md` f1–f2; `P08-hci-psychology.md` f29; `P09-cognitive-load.md` f4–f5; `P15-visual-perception.md` f14–f15 |
| "Dopamine = pleasure; design for a dopamine hit" | Berridge & Robinson: rats with up to 99% dopamine depletion still showed normal hedonic *liking* but lost *wanting*. Dopamine is incentive salience, not pleasure; RPE is a teaching signal. Measure calm/satisfaction/task success, not taps. | `P10-neuroscience-of-interaction.md` f1–f2 |
| "We use only 10% of our brain / unlock the other 90%" | Universally rejected neuromyth; imaging shows no permanently silent region, lesions to almost any area produce deficits. Auditor required relabel as an **established myth correction**, with MIT explainer explicitly *not* primary evidence (OECD + neuromyth-prevalence sources added). | `P10-neuroscience-of-interaction.md` f4 |
| "Colour psychology: blue = trust, red = danger, green = go" | Colour–emotion mappings are **many-to-many**, shaped by lightness/saturation/hue, language and geography; the leading review calls strong application recommendations unwarranted. A celebrated "red shirt wins" effect failed replication. Use semantic tokens with accessible contrast; validate per market; never colour-only meaning. | `P15-visual-perception.md` f16–f21; `P14-cross-cultural-psychology.md` f9–f10; `P03-emotional-psychology.md` f26 |
| "Growth mindset is a proven behaviour-change lever" | A 2023 review of 63 studies (N=97,672) found d̄ = 0.05, **non-significant after publication-bias correction**; highest-quality studies d̄ = 0.02 (ns). A large preregistered US experiment found small, heterogeneous effects concentrated in lower-achieving students. Do not ship mindset messaging as proven mechanism. | `P18-error-feedback-learning.md` f10–f13 |
| "Ego depletion / decision fatigue is a limited willpower budget" | 23-lab preregistered replication: **d = 0.04**, CI including zero. The parole-judge "decision fatigue" study is contested. Reduce per-decision cost directly rather than invoking depleted willpower. | `P02-decision-science.md` f20–f21; `P09-cognitive-load.md` f22 |
| "It takes 21 days to form a habit" | Lally et al.: time to 95% of automaticity plateau had a **median of 66 days, range 18–254**; missing one day produced a tiny, non-significant dip. Frame as weeks-to-months; design recovery, not streak zeroing. | `P05-habit-and-behaviour-change.md` f1, f3; `P23-play-gamification.md` f25 |
| "Digital natives learn differently; segment UX by generation" | Bennett et al. call the debate an academic "moral panic"; Margaryan et al. found **quantitative, not qualitative** differences; Kirschner & De Bruyckere: no information-savvy digital natives, and people task-switch rather than multitask. Ask about task/skill/context instead. | `P13-developmental-lifespan-psychology.md` f6–f8 |
| "Social proof / 'X people are viewing' proves a product is good" | Real social proof helps; **manufactured** proof is an industrialised dark pattern (18 third-party vendors selling widgets; ratings herding from an arbitrary first vote; ~16% of Yelp reviews filtered). Make every signal traceable to a real action; randomise/hide early votes. | `P06-social-psychology.md` f3, f12–f14; `P07-persuasion-and-ethics.md` f5; `P02-decision-science.md` f26; `P17-trust-and-risk-psychology.md` f12 |
| "Groups have a general collective intelligence ('c factor')" | Reanalyses found little variance explained; a three-study replication found individual IQ accounted for ~80% of group differences; a meta-analytic review says *g* vs *c* is not validated. No "team IQ score". | `P22-group-collaboration-psychology.md` f3–f6 |
| "Doherty threshold: 400 ms is a scientific productivity constant" | **LOW** confidence: a single, old, non-peer-reviewed IBM internal report. Treat 400 ms as an aspiration for acknowledgement and measure with field data. | `P08-hci-psychology.md` f6 |
| "Mirror neurons explain empathy / action understanding" | Hickok's "Eight Problems": no direct monkey evidence that mirror neurons support action understanding; human lesion evidence argues against it. Use worked examples; reject mirror-neuron marketing. | `P10-neuroscience-of-interaction.md` f10–f11 |
| "Smile to be happier; faces reveal inner emotion" | 17-lab registered replication: near-zero facial-feedback effect (0.03 vs 0.82 units); a major review rejects one-to-one face→emotion readouts; cross-cultural data break universality. Do not build emotion recognition from webcam faces. | `P03-emotional-psychology.md` f3–f6 |
| "Choice overload: fewer options are always better" | Meta-analysis found a near-zero **average** effect, appearing only under moderators (task difficulty, preference uncertainty, effort goal). A later meta-analysis found reliable effects when moderators are modelled. Reduce comparison cost, not option count by slogan. | `P02-decision-science.md` f11–f12; `P08-hci-psychology.md` f30; `P09-cognitive-load.md` f18 |
| "Heavy media multitasking rewires/damages the brain" | Highly cited original, but two replications and meta-analyses found little or no effect; "ten years on" review mixed with publication bias; no WM/fluid-intelligence deficit found. Argue for focus using residue, resumption and notification cost instead. | `P01-cognitive-architecture.md` f15; `P20-attention-and-interruption.md` f17–f20 |
| "Mere smartphone presence ('brain drain') reliably reduces cognition" | Meta-analyses disagree; substantial publication bias. Keep phones out of view where practical, but never justify a design rule with this claim. | `P20-attention-and-interruption.md` f28 |
| "Google is erasing our memory" / "brain training boosts intelligence" | Google-effect original failed a large preregistered replication; working-memory training shows near transfer but **no convincing far transfer** (87 publications/145 comparisons). Do not design around either claim. | `P01-cognitive-architecture.md` f26–f27 |
| "Groupthink explains bad decisions" / "silence means disengagement" | ~40 years on no credible study supports the full symptom set; political/incentive structures explain the classic cases better. Group-level national-culture scores are ecological fallacies; silence carries culture-specific meaning (and Hall's high/low context has weak validation — a lens, not a law). | `P22-group-collaboration-psychology.md` f7–f9; `P14-cross-cultural-psychology.md` f3, f25 |
| "Endowed progress / pre-filled stamps are a harmless engagement trick" | The effect works by **inflating perceived progress**, not value — a real effect that becomes deception when the head start is fake. Ban invented progress, phantom stamps and unearned badges; disclose any genuine head start. | `P19-waiting-time-perception.md` f17; `P23-play-gamification.md` f20; `P24-narrative-and-meaning.md` f17 |
| "Defaults save lives, dramatically" | Large differences in the specific countries studied, but a 2024 longitudinal analysis found opt-out defaults **did not** raise donation rates. Confidence downgraded HIGH→MEDIUM in `P05` f18 and `P07` f11. | `P02-decision-science.md` f8, f10; `P05-habit-and-behaviour-change.md` f18; `P07-persuasion-and-ethics.md` f11 |
| "The privacy paradox is settled: people don't care about privacy" | A 2025 replication reproduced only **32.5%** of effects exactly and the key concern→disclosure link flipped positive; most studies measure stated, not actual, behaviour. Measure behaviour. | `P17-trust-and-risk-psychology.md` f1 |
| "Gestalt 'laws', the 44 px rule, 45–75-character measure, 23m15s to refocus are laws" | Gestalt "laws" are descriptive heuristics that can conflict; 44 pt/48 dp is a safe convention, not a law (empirical thumb study ≈ 9.2 mm); line length is task-dependent; the precise refocus figure is one observation. Test in context. | `P15-visual-perception.md` f1–f2, f23; `P08-hci-psychology.md` f26–f27; `P20-attention-and-interruption.md` f10 |
| "Fitts's law transfers to XR / gaze heatmaps reveal user intent / Yarbus proves scan paths reveal the task" | Fitts in 3D XR varies substantially across studies (systematic review); eye movements change with task but classifiers and judges could not infer the task from new scan paths. Measure in the actual modality; triangulate with behaviour. | `P08-hci-psychology.md` f28; `P15-visual-perception.md` f7–f8 |
| "Music makes you smarter / commercial mood music is a design technique" | Mozart effect tiny, task-specific or absent → reject "brain-boosting audio". In-store music/tempo/ad-music effects are **ETHICAL WARNING ONLY** after audit — commercial sonic manipulation, no positive UI rule. | `P16-auditory-haptic-perception.md` f15–f18 |

---

## 8. Quality assurance story (precise and honest)

### 8.1 Supervisor: vision alignment passed, with a lopsidedness finding

- **24 HIGH VALUE / 1 MEDIUM VALUE / 0 LOW / 0 WASTED.** P24 was held for trimming/re-verification; the auditor later found its references incomplete rather than fabricated and completed them.
- Mean scores: **VA ≈ 8.9, A ≈ 8.7, H ≈ 9.1, V ≈ 8.7**. The uniformly high *self-assessed* honesty score is precisely why the independent audit was mandatory.
- **Three systemic weaknesses** named by the supervisor:
  1. **Defensive over generative.** Excellent at "what not to do" (dark patterns, folklore, surveillance, streaks); thin on "holy shit this is impressive", "unseen-before", "100x improve", "make the impossible feel magical". Almost no genuinely novel interaction concept. P16, P24, P25 and P19 are the cautious exceptions.
  2. **Heavy duplication.** ~15 load-bearing findings re-researched by 3–5 agents each (Fitts, Hick–Hyman, 7±2/Cowan, choice overload, inattentional/change blindness, peak-end, endowed progress, dark patterns, defaults, ego depletion, media multitasking, SDT, overjustification, self-efficacy, affect heuristic, "measure human outcomes"). Estimated ~20% wasted fleet capacity.
  3. **Self-certified evidence.** Every file asserted "every DOI verified / no citation fabricated"; 15 claim clusters (A1–A15) required independent audit.
- Verdict: **ON_TRACK with mandatory audit gate**; HIGH confidence in vision alignment, MEDIUM in evidence provenance at that point.

### 8.2 First audit: 93.2%, NEEDS WORK

- **Sample: 118 findings** (target ≥90), risk-based across all 25 files; all A1–A15, all top-10, all vision-central strong causal claims, ≥2 per file.
- Verdicts: **96 CONFIRMED, 14 PARTIALLY CONFIRMED, 0 OVERCLAIMED, 2 FALSE CITATIONS, 6 RELEVANCE STRETCHES, 0 UNVERIFIABLE → 110/118 = 93.2%.**
- DOI sweep: **625 unique DOIs; 558 (89%) machine-resolved with matching metadata** in OpenAlex/Crossref; 8 non-resolving (mostly truncated legacy SICI strings, a catalog DOI, one false DOI).
- **False citation 1:** `P03` f9 — Lerner & Keltner (2001) cited as `10.1037/0022-3514.79.1.146` (404); correct is `10.1037/0022-3514.81.1.146`. The 2026 replication DOI in the same row was real.
- **False citation 2:** `P18` f4 — Ullsperger et al. (2014) cited as `10.1152/physrev.00037.2012`, which resolves to an unrelated **sepsis** review; correct is `10.1152/physrev.00041.2012`.
- **Six relevance stretches:** `P16` f16–f18 (French wine/music, supermarket tempo, ad music) and `P22` f28/f33/f34 (Tuckman, employee voice/silence, Benkler peer production) — real findings, weak path to a UI decision.
- Notable confirmations: the 32.5% privacy-paradox replication with sign flip (`P17` f1), DSA Article 25 ban (`P07` f23), WHO/Pew figures (`P13` f14/f16), the Risko & Gilbert DOI correction (`P25` f19 — the supervisor's "A14 = f31" was itself an indexing error; auditor found it is f19 and the correction is TRUE).
- **Certification: NEEDS WORK** — not fabrication, but not publishable as authoritative doctrine until fixed.

### 8.3 The 12-agent correction fleet

Twelve agents, one per affected file: **P03, P18, P16, P22, P24, P19, P25, P10, P21, P23, P05, P07**. Their mandate and result:

- Both false DOIs substituted; old wrong DOIs gone from finding rows.
- Six stretches relabelled "ETHICAL WARNING ONLY" / "BACKGROUND LENS — not UI design evidence" with rewritten relevance cells and explicit canon-exclusion statements.
- Four downgrade groups applied **verbatim**: P21 f17 (no universal night-mode mandate), P23 f7–f11 ("associated with", precautionary ban), P05 f18 and P07 f11 (bounded default wording, HIGH→MEDIUM).
- Completeness: four P24 references completed, P19 f16 DOI added, P18 f22 canonical title, P25 f12 CUP book DOI, P10 f4 relabelled "Established myth correction" with OECD/Frontiers sources.

### 8.4 Re-certification: mandated fixes clear, spot-check finds one author error

- **12/12 mandated corrections actually applied in file text** — no "claimed but not done" case.
- **Every new citation resolved: 11 new/changed + 1 unchanged bonus = 12/12 verified, 0 failures** — the specific failure mode of the first audit (DOI pointing at an unrelated paper) was gone.
- **10/10 downgrade groups** genuinely applied in the rows, not just in notes.
- **Independent 36-finding spot-check (3 per corrected file): 35/36 clean.** The one failure: `P19` f10/f11 attributed a transit-waiting paper to "Fan, Y., & Chen, X. (2016)"; the actual authors of DOI `10.1016/j.tra.2016.04.012` are **Fan, Guthrie & Levinson** (*Transportation Research Part A* 88, 251–264). Substance survived; the author string was wrong.
- Interim verdict: **NEEDS WORK** solely because of that one error plus two minor nits. The re-certifier's explicit warning: *"Do not mistake 'all mandated fixes passed' for 'the corpus is error-free.'"*

### 8.5 Final certification: CERTIFIED, 154/154

The two P19 rows were re-opened and corrected; no "Fan & Chen" remains anywhere in the file. **FINAL VERDICT: CERTIFIED.** Final estimated accuracy **154/154 (100%)** of re-verified sampled findings — **118** from the first audit (both false citations and six stretches remediated in text) plus **36** spot-check findings (the sole error fixed). Conservative fleet-wide estimate **~98%**: unsampled findings were not re-audited, and a few verifications were metadata/abstract-level rather than full-text re-derivation. **Zero known false citations, zero uncaveated overclaims, zero uncorrected relevance stretches, zero known citation errors in the verified set. Re-assessment required: no.**

Two minor nits remain recorded but do not block: P24 f17 could carry DOI `10.1086/500480` (Nunes & Drèze) for consistency; P25 f12's "reprints the original 1987 text" would be more precisely "includes the original text plus six new chapters". Open gaps are scope limitations, not errors.

---

## 9. HOW TO PUT THIS INTO PRACTICE — the HUMANUXUI psychology playbook

Every rule below is tied to a named, certified finding. This is the doctrine layer: **guardrails plus generative moves**. It is deliberately organised around the vision's six demands.

### A. Human-first: define success in human terms

1. **Ban engagement KPIs as primary success metrics.** Define success as task success, calm and self-endorsement. Use SWLS (`P21` f21), PANAS (`P21` f22) and the PERMA-Profiler reported as a *profile*, not a collapsed score (`P21` f23); require an autonomy impact assessment for every retention mechanic (`P04` f25). The association between digital use and well-being is small and inconsistent (`P04` f24, `P21` f14) — do not substitute screen time for well-being.
2. **Run an "whose goal?" test on every default, frame and ranking.** A default is never ethically neutral (`P02` f7–f10); framing alone reverses preference (`P02` f3–f4); choice is constructed at comparison (`P02` f15). Give accept and reject equal prominence and equal clicks (`P17` f13–f15; `P07` f22). Truthfulness, disclosure and the "would I accept being persuaded this way?" test are the pre-merge checklist (`P07` f17–f18).
3. **Treat need frustration as a severity-1 defect.** "User felt manipulated / ineffective / isolated" is a bug class, not a sentiment (`P04` f3, f23). Audit features against autonomy, competence and relatedness (`P04` f1–f2); if a feature decreases all three, remove it.

### B. Anti-manipulation: build competence, refuse extraction

4. **Default to boosts, not nudges.** Explain the rule, show the evidence, let the user export and reuse it; use a nudge only when a boost is impossible and disclose it (`P02` f28, f25, f27). "Consider the opposite" is an evidence-backed boost (`P02` f25).
5. **Maintain a named dark-pattern ban list and CI lint rules.** Five families — nagging, obstruction, sneaking, hustle, disguised ads (`P07` f19); 15 types in the wild (`P07` f20); audit third-party widgets and SDKs too. Give cancel/unsubscribe parity with signup and never use sunk-cost "you have invested so much" (`P07` f12). Treat DSA Article 25 as a compliance floor with jurisdiction caveats (`P07` f23, wording verified).
6. **Hard-ban paid random rewards, near-miss celebrations and fake progress.** Near misses increase motivation to continue (`P23` f6); loot-box spending is *associated with* problem-gambling severity including in adolescents (`P23` f7–f11 — ban on precautionary/vulnerability grounds, never claim causation); endowed progress works by deception (`P19` f17, `P23` f20, `P24` f17). Show only real, verifiable steps.
7. **Every visible control must be real; attention is a protected resource.** No placebo buttons (`P19` f25); silent/digest delivery by default (`P20` f13, f15–f16); batch checking (`P21` f18, `P25` f4 — RCT evidence); reserve salience for genuine urgency (`P16` f6, f11, f20 — sound budget); "presence is not permission" (`P06` f9, `P25` f1–f3).

### C. Challenge dogma: make the evidence gate part of design

8. **Keep a claim register.** Every behavioural design rule cites a source, a confidence label and its replication status; retire rules whose evidence fails (`P02` f24 — Open Science Collaboration <50%; `P02` f23 publication bias; `P09` f21 — CLT's own replication crises). This report's §7 is the starter register.
9. **Name the mechanism before proposing a fix.** "Cognitive load" is not an explanation: say element interactivity, split attention, redundancy, channel competition or schema absence (`P09` f1–f9). For errors, say slip vs mistake and skill/rule/knowledge level (`P18` f1–f3). Boundary conditions go in the design-system docs.
10. **Test folklore in your own context; never recycle a recipe.** Hick's law has boundary conditions and its HCI relevance is contested (`P08` f2–f4); Gestalt "laws" are descriptive (`P15` f1–f2); line length, target size and XR transfer are context-specific (`P15` f23, `P08` f26–f28); age and culture are not personas (`P13` f6–f8, `P14` f3). Prefer ISO-style comprehension tests for icons (`P08` f21) and browser-based experiments (`P01-cognitive-architecture` tools) over opinion.

### D. Understand what humans dislike: design for the hard moments

11. **Attribute failure to the system, never the person.** Errors are consequences of latent conditions (`P18` f1); feedback aimed at the self can *reduce* performance in ~1/3 of cases (`P18` f6); wrap hard feedback in high standards + belief in the user (`P18` f14); attribute to a specific changeable condition and pair with a next action (`P18` f16, f7–f8); ban person-blaming copy (`P18` f20–f21).
12. **Design the mismatch, not the minority.** Communication difficulty lives in the mismatch (`P12-neurodiversity` f2–f5); changing the majority works (`f5`); make sensory load, motion, density, sound and time persistent per-user settings with OS defaults (`f16`, f7, f14); remove forced video-on/eye-contact/tone-policing (`f10`); provide detail and overview views rather than "correcting" local focus (`f8`, f25). Treat capacity as variable (`f11–f12`).
13. **Use ethnography to find disliked experience, not personas invented in a meeting room.** Situated action vs plans (`P25` f12), design ethnography (`P25` f22–f23), communities of practice (`P25` f16), and the household moral order of shared devices (`P25` f13–f14) are the method layer under "really understand". Pair with intersectional exclusion passes (`P14` f17–f18).

### E. 100x improvement and unseen-before interaction

14. **Make guidance competence-adaptive, not one-size-fits-all.** Expertise reversal (`P09` f11–f12) means the same text that helps a novice hurts an expert; domain-specific chunking means novices and experts see different structures (`P01-cognitive-architecture` f23); need for cognition differs (`P11` f9–f10). Ship annotation layers that fade (`P09` f14), an "advanced/compact" view, and a user-controlled depth dial. Provide worked examples before empty forms (`P09` f10), honest information scent instead of "Learn more" (`P09` f16), and genuine curiosity gaps (`P04` f20–f21).
15. **Engineer the ending and the transitions, not just the average.** Peak-end and duration neglect (`P03` f22, `P19` f5–f6) mean the worst spike and the final moment dominate memory: do hard verification early, end with an unmistakable calm "done", design the last screen deliberately (`P24` f5). Build deliberate entry/exit ramps (`P12-neurodiversity` f6), legible state changes (`P01-cognitive-architecture` f12; `P15` f4), honest wait feedback (`P19` f13–f16) and restorative pauses (`P21` f7–f11).

### 9.1 Before / after: three familiar UX patterns reframed

**Pattern 1 — Onboarding**

| Before (folklore / extraction) | After (findings) |
| --- | --- |
| Seven-step wizard, upfront email/consent wall, product tour, points for finishing. | **Demonstrate value first**: a real worked example before an empty form (`P09` f10). Ask one "when X → then Y" rule instead of a goal questionnaire (`P05` f10–f11, d = 0.65). Open a genuine curiosity gap the tool can honestly close (`P04` f20–f21). Scaffold then **fade** on demonstrated success, not elapsed time (`P09` f14; `P13` f4). Defer data collection until value is shown (`P17` f13–f15; `P07` f22). Test the governing metaphor with the actual audience (`P24` f7–f8; `P14` f19); never force one narrative depth (`P24` f4). Trigger habit-setting at real transitions (`P05` f8). |

**Pattern 2 — Notifications**

| Before (folklore / extraction) | After (findings) |
| --- | --- |
| Real-time push by default, red badges, vibration as "soft", streak preservation, "you have 3 unread". | **Silent/digest by default**, per-app and per-time-window rules user-owned (`P20` f13, f15–f16; `P21` f18; `P25` f4). Deliver at natural task boundaries — after a save, between steps, on idle — never mid-commit or mid-typing (`P20` f1, f6, f11). Enforce a **sound budget**: every alert actionable and rare, no rising tones for routine events (`P16` f11, f20–f21). Guarantee an acknowledgment path so silence is not ostracism (`P06` f9; `P25` f1–f3). Never weaponise own-name relevance (`P16` f2; `P01-cognitive-architecture` f8). |

**Pattern 3 — Error states**

| Before (folklore / extraction) | After (findings) |
| --- | --- |
| "Error 42 — Invalid input. You failed." Red alarm, public scoreboard, points lost, auto-dismiss. | Attribute to the **system/state** first (`P18` f1, f20); aim feedback at task/strategy/next step, not the self (`P18` f6, f8); add the high-standards + confidence frame (`P18` f14). Attribute to a specific changeable condition with the corrective action (`P18` f16); preserve input and offer one clear next action without rushing the post-error moment (`P18` f5, f7). Name the state precisely and calmly (`P24` f14); don't catastrophise — recovery is usually faster than users fear (`P03` f15). Add a quiet recovery beat, then a visible "done" (`P21` f9–f11; `P19` f5). For novel tasks give a safe sandbox with specific feedback rather than blocking the attempt (`P18` f18–f19). |

---

## 10. Gaps and limitations — this is not complete doctrine

### 10.1 Coverage gaps named by the supervisor (§6)

1. **Psychology of aesthetics / beauty / the "wow" response — HIGH priority.** Only scattered findings (aesthetic–usability in `P03` f23 and `P23` f29; processing fluency in `P09` f20; colour in `P15`). The fleet can say what is *not* offensive, but not how to make something thrilling.
2. **Design for joy / positive pleasure as an end in itself — HIGH.** Broaden-and-build (`P03` f19), nostalgia (`P03` f21), PERMA (`P21` f23), play (`P23`) touch it; no treatment of awe, humour, wonder or savouring as design goals. Centre of gravity is harm avoidance.
3. **Clinical / behavioural addiction and problematic technology use — HIGH.** Habit↔compulsion (`P05` f21), loot boxes (`P23` f7–f11) and screen-time associations (`P21` f14–f18) are fragments; no dedicated clinician-informed treatment of compulsive use, withdrawal/abstinence or "problematic use" assessment.
4. **Assistive technology / blindness / low vision / motor disability in depth — HIGH.** WCAG, NVDA and contrast are referenced but no dedicated, tested treatment of screen-reader interaction, switch access, motor impairment or severe low vision. "Design for humans first" cannot be fully claimed without it.
5. **Unified multisensory design psychology.** `P15` vision and `P16` sound/haptics are not integrated (sensory substitution, redundancy budgeting, multimodal load).
6. **UX writing / plain-language / microcopy psychology.** No dedicated domain on comprehension, tone, politeness, consent language.
7. **Navigation / wayfinding / spatial mental models.** Only touched in `P08`, `P09`, `P24`.
8. **Consolidated dark-pattern audit / engineering spec.** Knowledge exists in `P02`/`P06`/`P07`/`P17` but no single lint/checklist/CI artefact.
9. **Under-represented populations beyond WEIRD.** `P14` names the gap but cannot close it; `P14` f24 (next-billion users) is LOW confidence.

### 10.2 Structural limitations of the corpus

- **`interact` is the thinnest verb (~13/25) and `react` is scattered (~18/25).** Multi-person interaction through an interface and embodied/cross-modal interaction have no synthesis; no file links all six verbs to one design decision. §5 is a provisional matrix, not a certified framework.
- **Cross-sectional and correlational limits.** Loot-box→gambling (`P23` f7–f11), loneliness mortality (`P21` f16), social media and isolation (`P21` f15), technostress (`P21` f4–f6), screen-time associations (`P04` f24), locus-of-control/trace findings (`P11`), practice-theory rows (`P25`) are associations, not causal effects. The one strong causal screen finding (`P21` f17, Chang et al. crossover) was explicitly **downgraded**: generalising a small eReader sample to all screens/devices is a hypothesis, not a proven night-mode default.
- **WEIRD samples and generalisation.** Foundational effects were largely measured on Western undergraduates with simple stimuli, and the lab-to-interface leap is analogy, not derivation (`P01-cognitive-architecture` honesty notes; `P14` f1). Cultural scores are ecological fallacies (`P14` f3); colour and gesture meanings are local (`P14` f9, f13; `P15` f24).
- **Corpus duplication.** ~15 load-bearing findings re-researched 3–5× with inconsistent confidence labels; ~20% of effort was re-derivation. This report counts each occurrence (627) and does not pretend the corpus is de-duplicated.
- **P24 is MEDIUM VALUE** — predominantly literary-narrative analogy; keep "design the arc", "one metaphor per product", "never fake progress", "user as protagonist"; cut the scale/measurement trivia. Its four flagged references were completed and verified, so it is citable, but it is not a load-bearing evidence domain.
- **Auditor's watch-list claims must stay contested:** `P06` f16 (belonging intervention, N=92 single site), `P05` f11 (d=0.65, 79/94 tests with students), `P14` f6 (tightness–looseness causal story), `P17` f19–f21 (algorithm aversion vs appreciation, context-dependent), `P18` f11–f13 (growth-mindset near-zero after publication-bias correction), `P02` f20 (parole-judge decision fatigue).
- **Legal and context caveats.** DSA Article 25 and GDPR guidance are jurisdiction-specific; the loot-box ban is precautionary, not a proven causal claim; WHO/Pew figures are dated to the research window; `P10` animal-model findings and institutional explainers are lenses, never human UI causal facts; `P25` HIGH means canonical status and verifiability, **not** replicated effect sizes, and applying those theories is an interpretive act. This is design guidance, not legal advice.
- **Verification depth.** The certified set is 154 re-verified findings; the remaining ~473 findings were **not** re-audited. Full texts were often paywalled; verification rested on registry metadata plus abstracts. ~98% is an estimate, not a census.

**Explicit statement:** the fleet is a rigorously audited **guardrail library plus a first-pass doctrine**, not a complete psychology of interface design, and certainly not the invention layer the vision demands. The generative layer (§9) is this report's synthesis and must be tested in real products.

---

## 11. Recommendations and roadmap: making this a living open-source knowledge base

### 11.1 Structure the knowledge base as evidence, not prose

1. **One canonical entry per finding with a stable ID** (`P09-F11` style), frontmatter carrying: claim, source DOI/URL, confidence label, replication status, six-verb tags, vision clause, design implication, audit verdict (CONFIRMED / PARTIAL / DOWNGRADED / DEPRECATED) and a `last-verified` date. Keep the 25 domain files as the historical corpus; the canon is a derived, de-duplicated view.
2. **One label per consolidated finding.** Resolve the ~15 duplications with a single evidence owner per domain (e.g. Fitts belongs to `P08`, Hick–Hyman to `P08`, 7±2 to `P01-cognitive-architecture`, dark patterns to `P07`), cross-link the others, and retire the redundant rows from the canon while keeping them in the archive.
3. **Machine-readable index** (YAML/JSON) generating both the human reference pages and the CI checks — docs-as-code. A finding without a resolvable DOI/URL cannot be published.
4. **Contribution guide** requiring: primary source, confidence/caveat, explicit folklore status, and a named vision clause. Every new or changed finding must pass the evidence gate below.

### 11.2 Keep the evidence gate

5. **DOI/link resolver check in CI** against Crossref/OpenAlex at build time: fail on 404 or metadata mismatch (this is exactly what caught P03 f9 and P18 f4). Keep a local cache so rate limits do not become false failures.
6. **Change-triggered re-audit:** any edited finding row triggers metadata re-resolution and a human spot-check; no "claimed but not done" corrections accepted — the re-certifier's rule.
7. **Periodic random spot-check** (≥3 per domain per cycle, ≥36 per full cycle) specifically to find errors the targeted fix list missed — that is how the P19 author error was found.
8. **Claim register + replication watch:** retire or downgrade a rule when a replication fails (the 7±2, ego-depletion, growth-mindset, media-multitasking, collective-intelligence cases are the templates). Preserve the contested label in public copy.
9. **Publish the certification status and its date** with the corpus: "CERTIFIED 2026-11-28; 154/154 re-verified; ~98% estimated fleet-wide; unsampled findings not re-audited." Never let a badge outrun the evidence.

### 11.3 Commission the missing domains (priority order)

10. **Aesthetics / "wow" and the affective architecture of beauty** — the vision's sharpest unmet demand.
11. **Design for joy, awe, humour, wonder, savouring** — positive psychology of delight as an end in itself.
12. **Clinical / behavioural addiction and problematic technology use** — clinician-informed, with competency around vulnerability and minors.
13. **Assistive technology in depth** — screen readers, switch access, motor impairment, severe low vision; tested with real assistive tech.
14. Then: **unified multisensory design**, **UX writing/microcopy psychology**, **wayfinding and spatial mental models**, and **a consolidated dark-pattern engineering spec** (lint rules + review checklist + CI gate built from `P02`/`P06`/`P07`/`P17`).

### 11.4 Convert guardrails into inventions

15. **Build the "HUMANUXUI interaction patterns" document** the supervisor asked for: take each "never repeat mistakes" rule and produce a concrete, testable unseen-before interaction concept (e.g. *calm completion ritual*, *honest wait with real work*, *consent symmetry panel*, *blameless error recovery*, *competence-adaptive depth dial*, *sound-budget status language*). Test each with the browser-based tools already catalogued (`P01-cognitive-architecture`: PsychoPy, jsPsych, Gorilla, WebGazer; `P17`: Klaro, Plausible, Consent-O-Matic; `P15`: axe-core, pa11y-ci, CVD simulators). **Do not claim it is validated until it is measured.**

**Roadmap:** Phase 1 consolidate canon + stable IDs → Phase 2 automate the evidence gate → Phase 3 commission the four HIGH gaps → Phase 4 publish the interaction-pattern library with measured outcomes → Phase 5 quarterly replication/watch review. Keep the audit gate on every phase.

---

## 12. Full file index

Every file in `/home/nedaktov/Desktop/HUMANUXUI/psychology-research/`, with a one-line description.

| # | File | Description |
|---:|---|---|
| 1 | `00-spec.md` | Shared research contract: vision demands, exact output columns, quality rules, six verbs. |
| 2 | `P01-cognitive-architecture.md` | P01 cognitive architecture — 27 findings, 12 tools; attention/memory/mental models and folklore corrections. |
| 3 | `P02-decision-science.md` | P02 decision-making — 30/11; choice architecture as dual-use hazard; nudge vs boost. |
| 4 | `P03-emotional-psychology.md` | P03 affective science — 27/11; emotion, regulation, peak-end; fixed false Lerner & Keltner DOI (f9). |
| 5 | `P04-motivation.md` | P04 motivation — 25/14; SDT, flow, goals; engagement-KPI ban and autonomy synthesis (f25). |
| 6 | `P05-habit-and-behaviour-change.md` | P05 habits — 23/10; if–then plans, 21-day myth, habit↔compulsion; default downgrade applied. |
| 7 | `P06-social-psychology.md` | P06 social — 20/13; conformity, social proof, belonging vs engagement theatre. |
| 8 | `P07-persuasion-and-ethics.md` | P07 persuasion/ethics — 23/12; ethical-line register, dark-pattern taxonomy, GDPR/DSA; default downgrade applied. |
| 9 | `P08-hci-psychology.md` | P08 HCI — 30/12; laws vs heuristics vs folklore, icons, modality transfer. |
| 10 | `P09-cognitive-load.md` | P09 cognitive load — 22/14; mechanism-first discipline, expertise reversal, CLT replication caution. |
| 11 | `P10-neuroscience-of-interaction.md` | P10 neuroscience — 23/10; myth firewall, reverse inference, animal models flagged; 10% brain relabelled. |
| 12 | `P11-personality-individual-differences.md` | P11 individual differences — 25/15; no average user, honest ceiling on trace-based inference. |
| 13 | `PP12-neurodiversity.md` | P12 neurodiversity — 25/11; "design the mismatch, not the minority"; co-produced sources. |
| 14 | `P13-developmental-lifespan-psychology.md` | P13 lifespan — 23/12; digital-native myth, divergent trajectories, ageism; WHO/Pew figures verified. |
| 15 | `P14-cross-cultural-psychology.md` | P14 cross-cultural — 25/11; WEIRD critique, i18n as architecture, no nationality stereotyping. |
| 16 | `P15-visual-perception.md` | P15 visual perception — 24/21; Gestalt as heuristic, colour folklore, perceptual gates. |
| 17 | `P16-auditory-haptic-perception.md` | P16 sound/touch — 25/17; sound budget, cross-modal correctness; f16–f18 demoted to ethical warnings. |
| 18 | `P17-trust-and-risk-psychology.md` | P17 trust/risk — 24/18; surveillance as harm, affect heuristic, consent symmetry; 32.5% replication verified. |
| 19 | `P18-error-feedback-learning.md` | P18 error/feedback — 23/15; system-attribution, FIT, wise feedback; fixed false sepsis DOI (f4). |
| 20 | `P19-waiting-time-perception.md` | P19 waiting/time — 26/12; dead time as experience, honest progress; P19 author error fixed in f10/f11. |
| 21 | `P20-attention-and-interruption.md` | P20 attention — 28/12; attention residue, notification cost, contested multitasking honesty. |
| 22 | `P21-wellbeing-stress-digital-overload.md` | P21 well-being — 23/15; SWLS/PANAS/PERMA, causal-vs-correlational discipline; night-mode claim hedged. |
| 23 | `P22-group-collaboration-psychology.md` | P22 collaboration — 34/15; hidden profile, transactive memory; f28/f33/f34 excluded from canon. |
| 24 | `P23-play-gamification.md` | P23 play/gamification — 29/16; ethical vs exploitative mechanics, loot-box ban as association. |
| 25 | `P24-narrative-and-meaning.md` | P24 narrative — 20/10; story schema, metaphor, user as protagonist; MEDIUM VALUE, four refs completed. |
| 26 | `P25-anthropology-practice.md` | P25 anthropology/practice — 23/13; person-in-practice, ethnography; DOI corrections verified. |
| 27 | `supervisor-monitoring.md` | Vision-alignment supervisor report: 25-file scoring, verb matrix, top-10, gaps, A1–A15 audit list. |
| 28 | `auditor-verification.md` | First independent evidence audit: 118 sampled, 93.2%, 2 false citations, 6 stretches, NEEDS WORK. |
| 29 | `auditor-recertification.md` | Fix-verification audit: 12/12 corrections, 12/12 new citations, 35/36 spot-check, FINAL CERTIFIED 154/154. |
| 30 | `PSYCHOLOGY-FINAL-REPORT.md` | This file: counts, six-verb matrix, top-10, folklore register, QA story, doctrine playbook, gaps, roadmap. |

**Context files outside this directory** (not produced by this fleet): `HUMANUXUI Vision.md` (founding constant) and `research/00-master-plan.md` plus the 50-path research corpus in `research/` (practice paths the psychology evidence supports).

---

**End of report.** Headline: **25 files · 627 findings · 332 tools · 24/25 HIGH VALUE · 93.2% first audit → CERTIFIED 154/154 final · zero known false citations remain · four HIGH-priority coverage gaps still open.**
