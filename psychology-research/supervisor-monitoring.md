# HUMANUXUI Psychology Research Fleet — Supervisor Monitoring Report

**Role:** Supervisor / vision-alignment monitor (not a volume counter)
**Date:** 2026-11-28
**Corpus:** all 25 researcher files in `psychology-research/` + `HUMANUXUI Vision.md` + `00-spec.md`, read in full
**Scoring legend:** 0–10 per dimension. **VA** = Vision Alignment · **A** = Actionability · **H** = Honesty (self-reported flags only — see caveat) · **V** = six-verb coverage.
**Verdicts:** HIGH VALUE / MEDIUM VALUE / LOW VALUE / WASTED EFFORT.

---

## 0. Method and standing caveat

I judged every file against the founding constant, not against word count or citation count. The test applied to each finding: *can it plausibly change how a HUMANUXUI designer/designer-engineer thinks, feels, acts, reacts, interacts or builds?*

**Critical caveat on "honesty":** the H column scores how well each agent *self-reported* contested evidence, folklore and replication problems. These are **claims, not proof**. Every file asserts "every DOI was verified / no citation fabricated." That must be independently audited (§7). Several files rely on 2026-dated sources, admitted-unverified references, or institutional explainers rather than primary experiments.

---

## 1. Executive verdict

**The fleet is genuinely vision-serving, not volume padding — but it is lopsided.**

24 of 25 files deliver research that directly advances the vision; only one (P24) falls to MEDIUM VALUE. No file is wasted effort in its entirety. The fleet's dominant strength is exactly where the vision's sharpest demands live: an aggressive, repeated assault on design folklore (7±2, "dopamine = pleasure", colour psychology, digital natives, groupthink, collective intelligence, growth mindset, ego depletion, "brain drain"), a consistent anti-manipulation / anti-dark-pattern stance, and a hard line on measuring human outcomes instead of engagement metrics. That is "challenge dogma" and "never repeat mistakes done badly" executed with real rigour.

**Three systemic weaknesses keep this from an unqualified pass:**

1. **Defensive over generative.** The fleet is excellent at telling designers what *not* to do (dark patterns, folklore, surveillance, streaks) and thin on the vision's positive demand — "holy shit this is impressive", "unseen-before", "100x improve", "make the impossible feel magical". Almost no file generates a genuinely novel *interaction concept*; they mostly supply guardrails. P16 (sound/haptics), P24 (narrative), P25 (practice) and P19 (waiting-as-experience) are the exceptions, and even they are cautious rather than radical.
2. **Heavy duplication.** Roughly a dozen load-bearing findings are re-researched independently by 3–5 agents each (Fitts, Hick–Hyman, 7±2/Cowan, choice overload, inattentional/change blindness, peak-end, endowed progress, dark patterns, default effect, ego depletion, media multitasking, SDT, overjustification, self-efficacy, affect heuristic). This is real wasted fleet capacity. A consolidated "fleet canon" would have freed ~20% of effort for the under-covered areas in §6.
3. **Self-certified evidence.** The honesty notes are impressive but unverified. At least 15 claim clusters need independent audit (§7), concentrated in 2026-dated single studies, legal claims, and causal claims used to justify concrete design defaults (night mode, causal "screen harm", loot-box bans).

**Bottom line:** the vision-alignment monitor passes the fleet, with a mandatory audit gate before any of this becomes public-facing HUMANUXUI doctrine.

---

## 2. Per-file score table (25 rows)

| # | File (agent) | VA | A | H | V | Verdict | One-line reason |
|---|---|:--:|:--:|:--:|:--:|---|---|
| 1 | `P01-cognitive-architecture.md` (P01 cognitive architecture) | 8 | 9 | 10 | 8 | **HIGH VALUE** | Corrects load-bearing folklore (7±2, Google effect, brain training) and grounds attention/memory limits in real mechanisms; a model "challenge dogma" file. |
| 2 | `P02-decision-science.md` | 10 | 10 | 9 | 9 | **HIGH VALUE** | Treats every choice-architecture effect as a dual-use hazard; nudge-vs-boost and the "whose goal?" test are the vision's anti-manipulation engine made operational. |
| 3 | `P03-emotional-psychology.md` | 9 | 8 | 8 | 9 | **HIGH VALUE** | Puts "pleasure without manipulation" at the centre: covert mood engineering and emotion-AI overclaim are named enemies; slightly high-level implications and one unread 2026 replication. |
| 4 | `P04-motivation.md` | 10 | 9 | 9 | 9 | **HIGH VALUE** | Autonomy as a hard constraint, engagement KPIs rejected, self-endorsement as the success metric — near-perfect vision fit. |
| 5 | `P05-habit-and-behaviour-change.md` | 9 | 9 | 9 | 9 | **HIGH VALUE** | Draws the habit↔compulsion line the vision needs and kills streak/21-day folklore with concrete forgiving-design rules. |
| 6 | `P06-social-psychology.md` | 9 | 9 | 9 | 9 | **HIGH VALUE** | Separates real connection from engagement theatre; fake social proof and ranking-as-cause are directly on-vision. |
| 7 | `P07-persuasion-and-ethics.md` | 10 | 10 | 9 | 9 | **HIGH VALUE** | The fleet's most actionable ethics artefact: a per-technique "legitimate use → dark-pattern inversion" register plus a named CI ban list. |
| 8 | `P08-hci-psychology.md` | 9 | 9 | 10 | 8 | **HIGH VALUE** | Best "law vs heuristic vs folklore" discipline (Doherty LOW, 7±2 folklore, Hick contested, XR transfer caution); cleanly falsifiable design rules. |
| 9 | `P09-cognitive-load.md` | 9 | 9 | 10 | 9 | **HIGH VALUE** | "Name the mechanism before proposing a fix" plus expertise-reversal and a self-critique of CLT replication — changes how a designer reasons, not just what they build. |
| 10 | `P10-neuroscience-of-interaction.md` | 9 | 7 | 10 | 7 | **HIGH VALUE** (with caveat) | Value is concentrated in the myth firewall (wanting≠liking, reverse inference, 10% brain, mirror-neuron critique); most neural findings have weak UI transfer and should not become design rules. |
| 11 | `P11-personality-individual-differences.md` | 10 | 9 | 9 | 9 | **HIGH VALUE** | "No average user" + on-device, user-owned adaptation and the honest r≈.18–.35 ceiling on profiling — directly serves human-first and anti-surveillance. |
| 12 | `PP12-neurodiversity.md` (P12) | 10 | 9 | 10 | 9 | **HIGH VALUE** | Strongest anti-dogma file: "design the mismatch, not the minority", co-produced sources, excluded folklore (RSD, SPD, dyslexia fonts), and genuinely buildable sensory/time controls. |
| 13 | `P13-developmental-lifespan-psychology.md` | 8 | 8 | 9 | 9 | **HIGH VALUE** | Digital-native myth and ageism debunked; strong anti-ageist design rules, though less central to anti-surveillance than the motivation/trust cluster. |
| 14 | `P14-cross-cultural-psychology.md` | 9 | 9 | 9 | 8 | **HIGH VALUE** | WEIRD critique + "universal as hypothesis" + i18n-as-architecture; refuses nationality stereotyping and fabricates no finance/colour citation. |
| 15 | `P15-visual-perception.md` | 8 | 9 | 9 | 8 | **HIGH VALUE** | Gestalt-as-heuristic, colour-folklore and Yarbus overclaim dismantled; hard perceptual constraints (crowding, CSF, CVD) become testable gates. |
| 16 | `P16-auditory-haptic-perception.md` (P16) | 8 | 9 | 9 | 8 | **HIGH VALUE** | The vision's most "unseen-before" channel: sound/touch made actionable with a sound budget and cross-modal correctness tests; market-manipulation studies flagged. |
| 17 | `P17-trust-and-risk-psychology.md` | 10 | 9 | 9 | 8 | **HIGH VALUE** | Directly attacks the vision's named harm (surveillance); delight-as-camouflage, consent symmetry and calibrated transparency are central. |
| 18 | `P18-error-feedback-learning.md` | 9 | 9 | 9 | 9 | **HIGH VALUE** | "Attribute failure to the system, never the person" is the vision's agency test at the moment of truth; FIT and wise feedback are concrete and robust. |
| 19 | `P19-waiting-time-perception.md` | 8 | 9 | 8 | 9 | **HIGH VALUE** | Turns dead time into human-first experience and bans fake progress/placebo buttons; several 2026 single studies cap evidence confidence. |
| 20 | `P20-attention-and-interruption.md` | 9 | 9 | 9 | 8 | **HIGH VALUE** | Scientific basis for protecting attention from the notification economy; "presence is not permission" and contested-multitasking honesty are strong. |
| 21 | `P21-wellbeing-stress-digital-overload.md` | 9 | 9 | 9 | 9 | **HIGH VALUE** | Supplies validated human-outcome instruments (SWLS/PANAS/PERMA) to replace engagement KPIs; clean causal-vs-correlational discipline and a real causal screen-harm finding. |
| 22 | `P22-group-collaboration-psychology.md` | 8 | 8 | 9 | 9 | **HIGH VALUE** | Useful collaboration-surface mechanisms (hidden profile, transactive memory, voice) and strong collective-intelligence/groupthink debunks; some org-theory padding. |
| 23 | `P23-play-gamification.md` | 10 | 9 | 9 | 9 | **HIGH VALUE** | Answers "pleasure without manipulation" head-on: ethical-vs-exploitative mechanic table, PBL evidence verdict, hard ban on paid random rewards. |
| 24 | `P24-narrative-and-meaning.md` | 7 | 6 | 6 | 7 | **MEDIUM VALUE** | Interesting but predominantly analogy from literary narrative to UI; agent admits search-quota gaps and several unverified citations; "design the arc / one metaphor" useful, much of the rest trivia for a designer. |
| 25 | `P25-anthropology-practice.md` | 8 | 7 | 9 | 8 | **HIGH VALUE** | Replaces the imagined isolated user with the person-in-practice and supplies ethnography as the method for "really understand what humans dislike"; theory rows are interpretive, not effect sizes. |

**Tally:** HIGH VALUE 24 · MEDIUM VALUE 1 · LOW VALUE 0 · WASTED EFFORT 0.

**Score distribution (means):** VA ≈ 8.9 · A ≈ 8.7 · H ≈ 9.1 · V ≈ 8.7. The uniformly high H is precisely why the audit gate in §7 is mandatory — it is self-assessed.

---

## 3. Six-verb coverage matrix (fleet-wide)

Coverage is judged on **substantive treatment that drives a design decision**, not on whether the verb was tagged in a relevance column (most files tag all six).

| Verb | Fleet coverage | Where it is strongest | Supervisor note |
|---|---|---|---|
| **think** | **WELL COVERED** (25/25) | P01, P02, P08, P09, P11, P14 | Deepest and most duplicated. Risk is over-coverage and repeated re-derivation of the same cognitive limits. |
| **feel** | **WELL COVERED** (~22/25) | P03, P04, P12, P17, P21 | Strong on affect, stress, appraisal and well-being instruments. |
| **act** | **WELL COVERED** (~22/25) | P04, P05, P18, P19 | Strong on habit, implementation intentions, goal-setting, feedback. |
| **react** | **ADEQUATELY COVERED** (~18/25) | P15, P16, P20, P10, P18 | Usually folded into *feel* or *act* rather than treated as a distinct involuntary response layer (attention capture, alarm/looming, ERN). No file builds a unified "reaction budget" the way P20 builds an interruption budget. |
| **interact** | **THINNEST** (~13/25, and mostly one-way) | P06, P22, P25, P16, P11 | Most files mean "user operates interface", not genuine dyadic/multi-person interaction. Real multi-actor interaction is confined to social/group/practice files, and cross-modal interaction to P16. No file makes *interact* as design-decisive as *act*. |
| **behave** | **WELL COVERED** (~20/25) | P05, P06, P17, P21, P23 | Strong at longitudinal/habit level, but often conflated with *act* (single action vs repeated pattern). |

**Thinnest areas, named:**
1. **`interact`** — genuine multi-person interaction through an interface, and embodied/cross-modal interaction. Fragmented across P06/P22/P25/P16; no synthesis.
2. **`react`** — the distinct automatic/involuntary response layer is scattered across perception and attention files and rarely drives a standalone design rule.
3. **Cross-verb integration** — no file offers one framework linking all six verbs to a single design decision. Coverage is per-file tagging, not fleet-level synthesis. This is a genuine gap given the spec asks agents to "map findings to the six verbs".

---

## 4. Top 10 most vision-critical findings

| # | Finding | File | Why it matters to the vision |
|---|---|---|---|
| 1 | **Nudging vs Boosting** (Hertwig & Grüne-Yanoff, 2017) — prefer building user competence over silent steering | `P02-decision-science.md` (f28) | The constructive design doctrine for "pleasure without manipulation": technology serves the human's decision, not the platform's conversion target. Turns anti-manipulation from a ban into a build instruction. |
| 2 | **Dark patterns at scale + the per-technique ethical-line register** (Mathur 2019; Gray 2018) | `P07-persuasion-and-ethics.md` (f19–f21, §3) | Proves manipulation is industrialised and gives a named banned vocabulary + CI lint rules — the literal "never repeat mistakes done badly" clause of the vision, made enforceable. |
| 3 | **Affect heuristic: a delightful interface can make surveillance feel safe** (Finucane/Slovic) | `P17-trust-and-risk-psychology.md` (f7) | The sharpest trap for a "holy shit this is impressive" product: beauty suppresses risk perception. Forces sensitive data practices to be stated early — delight must not become camouflage. |
| 4 | **Engagement optimisation undermines autonomy** (SDT synthesis: Ryan & Deci; Vansteenkiste & Ryan; Orben & Przybylski) | `P04-motivation.md` (f25) | Names the mechanism by which an AI/data-optimised internet replaces self-endorsed motives with outward locus of causality. Justifies banning engagement KPIs and requiring an autonomy impact assessment. |
| 5 | **Double empathy problem / "design the mismatch, not the minority"** (Milton 2012) | `PP12-neurodiversity.md` (f2–f5) | The purest "challenge dogma" finding: the old mistake was blaming the minority. Makes mutual intelligibility a system property and refuses to make neurodivergent users perform the bridge. |
| 6 | **Wanting is not liking — dopamine is not the pleasure chemical** (Berridge & Robinson 1998) | `P10-neuroscience-of-interaction.md` (f2) | Refuses the "dopamine hit" engagement narrative at the mechanism level and redirects measurement to calm/satisfaction/task success — directly serves "pleasure without manipulation" and human-outcome metrics. |
| 7 | **Loot boxes / near-miss → problem gambling; ban paid random rewards** (Clark 2009; Zendle & Cairns 2018/2019) | `P23-play-gamification.md` (f6–f11) | The hardest ethical red line in the fleet: the exact point where "play" becomes extraction from vulnerable users and minors. Gives an unambiguous ban, not a heuristic. |
| 8 | **Expertise reversal effect — what helps a beginner can hurt an expert** (Kalyuga et al. 2003) | `P09-cognitive-load.md` (f11–f12) | The master caution for "100x improvement": one interface cannot be maximally simple for everyone. Forces competence-adaptive progressive disclosure instead of one recycled on-boarding recipe. |
| 9 | **Attention residue + the cost of merely receiving a notification** (Leroy 2009; Stothart 2015) | `P20-attention-and-interruption.md` (f1, f13) | Gives a scientific basis for treating attention as a finite human resource the product must protect — the direct inverse of the notification/data-extraction economy the vision exists to reverse. |
| 10 | **Feedback Intervention Theory — ~1/3 of feedback interventions reduced performance** (Kluger & DeNisi 1996) | `P18-error-feedback-learning.md` (f6, f14) | "Aim feedback at the task, never at the self" is the vision's agency test at the moment of error, and the finding proves more feedback is not better feedback — it must be measured, not assumed. |

**Runners-up worth citing:** P01 f1–f2 (Miller 7±2 correction); P03 f22 (peak-end — "engineer the ending"); P05 f21 (habit↔compulsion boundary); P14 f1 (WEIRD samples); P11 f20–f22 (the honest ceiling on digital-trace profiling); P25 f12/f22 (situated action + ethnography as the method for "really understand what humans dislike"); P13 f6–f8 (digital-native myth).

---

## 5. Wasted-effort / off-vision content

**No entire file qualifies as wasted effort.** The following specific segments are the closest to "interesting-but-useless" or off-vision and should be trimmed or reframed before they enter HUMANUXUI doctrine:

1. **`P24-narrative-and-meaning.md` as a whole — MEDIUM VALUE.** Most findings are literary-narrative research (transportation, story grammar, narrative identity, Gerrig's deictic shift, fiction-as-social-simulation) transferred to UI by analogy. The agent itself admits: search quota hit; Busselle & Bilandzic (2009) DOI unconfirmed; Gerrig (1993) details not re-verified; Isberner (2019) journal name not fully verified; author list for `10.1075/ssol.4.1.05kui` not captured. **Irony worth flagging:** the file lists "lore that changes nothing the user can do" as a dislike, yet much of the file is about lore/transportation. Keep "design the arc", "one metaphor per product", "never fake progress", "user as protagonist"; cut the scale/measurement trivia.
2. **`P16` findings 16–18 — marketing-flavoured.** In-store music → French wine (North 1999); background tempo → supermarket spending (Milliman 1982/86); music in advertising → brand choice (Gorn 1982). These are consumer-manipulation studies. The file reframes them as ethical warnings, which rescues them, but they add little beyond "don't manipulate with music" — already implied by the vision. Candidate for demotion to a one-line "commercial sonic manipulation is a dark pattern" note.
3. **`P22` organizational-theory padding.** Tuckman's forming–storming–norming–performing (f28), employee voice/silence review (f33), and peer-production economics (f34, Benkler) are management/organizational theory whose UI decision impact is weak; the agent itself flags Tuckman as a heuristic and groupthink as folklore-grade.
4. **`P25` grand-theory rows.** Bourdieu habitus/practical sense (f7–f8), practice theory (f9–f10), SCOT (f18), liminality/Communitas (f21), extended mind (f20) are canonical but interpretive. The agent states "HIGH confidence refers to canonical status and verifiability, **not** replicated effect sizes" and "applying them to interface design is an interpretive act." Keep the ethnography method (f22–f23) and the situated-action reframe (f12); treat the rest as lens, not evidence.
5. **`P10` neural mechanism rows with weak UI transfer.** LTP in rabbit (f8), place-cell replay in rat (f20), interoceptive lamina-I account (f14), free-energy principle (f16), predictive coding (f17) — real neuroscience, but "animal model / theoretical, human UI transfer indirect" is the agent's own caveat. Valuable only as the myth firewall; do not let these become design rules.
6. **Fleet-level duplication (the real waste).** Independently re-researched, sometimes with conflicting confidence labels: Fitts's law (P01 f17, P08 f1); Hick–Hyman (P01 f16, P08 f2–f4, P09 f17); 7±2/Cowan (P01 f1–f2, P08 f29, P09 f4–f5, P15 f14–f15); choice overload (P02 f11–f12, P08 f30, P09 f18); inattentional blindness (P01 f11, P09 f19, P10 f7, P15 f3); change blindness (P01 f12, P15 f4); peak-end (P03 f22, P19 f5–f6); endowed progress (P19 f17, P23 f20, P24 f17); dark patterns (P02 f26, P06 f12, P07 f19–f21, P17 f12); default effect (P02 f7–f10, P05 f18–f19, P07 f11); ego depletion (P02 f21, P09 f22); media multitasking (P01 f15, P20 f17–f20); SDT (P04, P18 f23, P23 f1–f2); overjustification (P04 f5–f8, P18 f22, P23 f3); self-efficacy (P04 f16, P18 f9); affect heuristic (P03 f12, P17 f7); "measure human outcomes not engagement" (nearly every file). Consolidate into a fleet canon; redirect the freed effort to §6 gaps.

---

## 6. Gaps — important psychology no agent covered, or covered too thinly

1. **Psychology of aesthetics / beauty / the "wow" response (HIGH priority).** The vision explicitly demands "holy shit this is impressive", "elegant, intelligent, creative, unseen-before". Only scattered single findings exist (aesthetic–usability in P03 f23 and P23 f29; processing fluency in P09 f20; colour in P15). No dedicated domain on visual design craft, composition, typography character, or the affective architecture of beauty. The fleet can tell designers what is *not* offensive but not how to make something thrilling.
2. **Design for joy / positive pleasure as an end in itself (HIGH).** "Interaction not only pleasurable, but a new way of using things" is under-served. P03 (broaden-and-build, nostalgia), P21 (PERMA), P23 (play) touch it; there is no positive-psychology-of-delight file, no treatment of awe, humour, wonder, or savouring as design goals. The fleet's centre of gravity is harm avoidance.
3. **Clinical / behavioural addiction and problematic technology use (HIGH).** The habit↔compulsion boundary (P05 f21), loot boxes (P23 f7–f11) and screen-time associations (P21 f14–f18) are fragments. No dedicated domain on behavioural addiction, compulsive use, withdrawal/abstinence, or clinician-informed "problematic use" assessment — surprising given "pleasure without manipulation" and anti-engagement are the vision's core.
4. **Assistive technology / blindness / low vision / motor disability in depth (HIGH).** Neurodiversity (P12), lifespan (P13) and visual perception (P15) reference WCAG, NVDA and contrast, but no file does a dedicated, tested treatment of screen-reader interaction, motor impairment, switch access, or severe low vision. "Design for humans first" cannot be fully claimed without it.
5. **Unified multisensory design psychology.** P15 covers vision, P16 sound/haptics, but no file integrates them into one cross-modal design discipline (sensory substitution, redundancy budgeting, multimodal attention load). The vision's "new dimension of UX" would benefit from treating all channels as one system.
6. **UX writing / plain-language / microcopy psychology.** Naming and metaphor appear in P24, readability in P13, affect labelling in P03/P24, but there is no dedicated domain on the psychology of words in interfaces (comprehension, tone, politeness, error copy, consent language). Given the vision's "understand what humans dislike", this is a notable omission.
7. **Navigation / wayfinding / spatial mental models.** P08 (icons, mental models), P09 (information scent), P24 (metaphor) touch it; no dedicated treatment of wayfinding, orientation, and large-information-architecture comprehension.
8. ** Consolidated dark-pattern audit / engineering spec.** The knowledge exists (P02/P06/P07/P17) but is scattered across four files. No single operational artefact — a lint rule set, a review checklist, a CI gate — consolidates it. This is an integration gap, not a research gap.
9. **Under-represented populations beyond WEIRD.** P14 names the structural gap honestly but cannot fix it: non-Western, low-literacy, low-bandwidth, shared-device and disability populations remain studied via a handful of large connected societies. P14 f24 (next-billion users) is LOW confidence. This is a literature gap the fleet correctly identifies but does not close.

---

## 7. Claims that MUST be independently audited

These are not accusations of fabrication — they are claims whose status is load-bearing for the vision or whose verification the agent could not complete. **Audit before any becomes public HUMANUXUI doctrine.**

| # | Claim | File | Why it must be audited |
|---|---|---|---|
| A1 | Lerner & Keltner (2001) "fear/anger and risk" re-tested by a 2026 registered replication, `10.1037/pspp0000586` | P03 f9 | Agent explicitly says the DOI appeared in Crossref but **did not read the paper's results**. Verify the paper exists and what it found. |
| A2 | Marengo et al. (2026), LLM personality inference from social media, *J. Personality* 94(4) 525–534, `10.1111/jopy.70019` | P11 f23 | Very recent, exact volume/issue/pages claimed, one national sample. Verify the record. |
| A3 | Naidu et al. (2026), "Talk to the hand", *JEP:General* 155(2) 388–402, `10.1037/xge0001862` | P14 f13 | Very recent, exact details; used to justify a gesture-alternative design rule. Verify. |
| A4 | Liu et al. (2026), icon semantic distance, *Scientific Reports*, `10.1038/s41598-026-37943-8` | P15 f24 | DOI format unusual; agent labels evidence LOW–MEDIUM and single-context. Verify DOI resolves to the claimed paper. |
| A5 | Three 2025/2026 timing studies: CHI 2026 "Counting the Wait" `10.1145/3772318.3790475`; JCR 53(1) 136 animation-speed (2025); Micillo et al. 2026 WIREs `10.1002/wcs.70041` | P19 f15, f16, f23 | Recent, single-study, and used to justify concrete progress-indicator defaults. Verify all three records and effect directions. |
| A6 | EU DSA Article 25 statutory ban on dark patterns | P07 f23 | Agent admits the full EUR-Lex text fetch failed twice and says exact sub-clause wording must be re-read before legal reliance. Do not state as law without checking. |
| A7 | 2025 *Journal of Communication* privacy-paradox replication reproducing only 32.5% of effects, with the key concern→disclosure link flipping positive | P17 f1 | Central contested claim, used to justify "measure behaviour not stated preference". Verify the replication and the numbers. |
| A8 | Schley et al. 2025 anchoring meta-study, SSRN preprint `10.2139/ssrn.5114456` | P02 f6 | Preprint, LOW confidence, and the agent did not verify a canonical failed replication. Keep flagged; do not promote. |
| A9 | All admittedly unverified references in P24: Busselle & Bilandzic (2009) DOI; Gerrig (1993) details; Isberner (2019) journal name; `10.1075/ssol.4.1.05kui` author list | P24 | Agent explicitly flags search-quota and failed PDF fetches. Verify or remove before publication. |
| A10 | WHO hearing-loss fact sheet dated 3 Mar 2026 (>25% over 60) and Pew broadband figures dated 19 Oct 2026 (99%/98%/89%) | P13 f14, f16 | Authoritative but dated within the research window and used to justify concrete inclusion claims. Verify the live pages and figures. |
| A11 | Chang et al. 2015 PNAS evening eReader → melatonin/sleep/alertness — strong causal claim used to justify a night-mode default | P21 f17 | Agent calls it the file's strongest causal evidence, but small lab sample; cross-device generalisation is an inference. Verify sample and effect before mandating defaults. |
| A12 | Animal-model findings presented with human design implications (RPE f1, LTP f8, place-cell replay f20, mirror neurons f10) and the "10% brain" debunk resting on an MIT explainer + neuromyth-prevalence paper | P10 | Audit that no public HUMANUXUI material states these as human causal facts; confirm the myth debunk is not dressed as primary evidence (agent flagged it as institutional). |
| A13 | Loot-box → problem-gambling and near-miss claims used to justify a hard ban (Zendle & Cairns; Clark) | P23 f6–f11 | Overwhelmingly cross-sectional/correlational. Audit that public copy says "linked to", never "causes", while keeping the ban. |
| A14 | Claim that the commonly repeated Risko & Gilbert DOI ending `.06.002` is wrong and the correct one is `10.1016/j.tics.2016.07.002` | P25 f31 | A DOI-correction assertion by the agent; verify which resolves to the real paper. |
| A15 | **Fleet-wide self-certification:** every file asserts "every DOI verified / no citation fabricated" and lists wrong DOIs it "corrected" | all 25 | These are self-reports. Spot-audit a random sample of DOIs and URLs per file, and verify each claimed correction (e.g. P02's four, P08's Doherty, P25's Risko & Gilbert, P07's Berdichevsky). |

**Additional claims to keep contested in any public artefact (auditor's watch-list):** P06 f16 (Walton & Cohen belonging intervention "halved the achievement gap", N=92 single site); P05 f11 (implementation intentions d=0.65, 79/94 tests students); P14 f6 (tightness–looseness ecological-threat causal story); P17 f19–f21 (algorithm aversion vs appreciation — context-dependent, not one dial); P18 f11–f13 (growth-mindset near-zero after publication-bias correction); P02 f20 (parole-judge decision fatigue, contested).

---

## 8. Supervisor's final recommendation

1. **Accept** 24 HIGH VALUE files into the HUMANUXUI evidence base; **hold** P24 for trimming/re-verification before inclusion.
2. **Run the §7 audit gate** (15 clusters) before any finding is published externally or encoded as a design rule.
3. **Consolidate duplicated findings** into a single fleet canon with one confidence label each, to stop re-deriving the same folklore corrections.
4. **Commission the missing domains** in §6, prioritising (1) aesthetics/"wow", (2) design for joy, (3) behavioural addiction, (4) assistive tech in depth — these are where the vision is currently unserved.
5. **Convert the fleet's defensive strength into generative output**: a "HUMANUXUI interaction patterns" document that turns "never repeat mistakes" into concrete unseen-before interaction concepts. The research is ready; the invention layer is not.

**Pipeline status:** ON_TRACK, with mandatory audit gate. **Quality confidence:** HIGH on vision alignment, MEDIUM on evidence provenance (self-certified, not yet independently verified).
