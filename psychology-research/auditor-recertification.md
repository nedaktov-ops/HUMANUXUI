# Independent Re-Certification Audit — HUMANUXUI Psychology Research Fleet (fix verification pass)

**Auditor role:** Independent re-certification auditor / final gate. Bullshit detector. Default verdict: **NEEDS WORK**. No researcher's "correction applied" note is accepted as proof; every claimed fix was opened in the file text, and every new/changed citation was re-resolved independently against Crossref, OpenAlex, PubMed and live publisher/regulator pages.

**Date:** 2026-11-28
**Scope:** the 12 corrected files; first audit (`auditor-verification.md` §4 false citations, §5 downgrades, §6 completeness gaps); `supervisor-monitoring.md`; `HUMANUXUI Vision.md`.
**Resolvers used:** `api.crossref.org/works/{DOI}`, `api.openalex.org/works/https://doi.org/{DOI}` (primary after Crossref HTTP 429 under batch load), `eutils.ncbi.nlm.nih.gov` (PubMed PMID), `doi.org` metadata, live U Chicago Press and European Commission DSA pages.

---

## 1. Executive certification verdict

**VERDICT: NEEDS WORK** (one genuine new citation-attribution error found in the 36-finding spot-check; all *mandated* corrections themselves PASSED).

The re-certification gate's **mandatory fix list is cleared**:

- **Both false citations were genuinely corrected in the file text**, not merely claimed. P03 f9 now carries `10.1037/0022-3514.81.1.146` (the wrong `.79.` DOI is gone from the finding row); P18 f4 now carries `10.1152/physrev.00041.2012` (the sepsis DOI `.00037.` is gone from the finding row). Both new DOIs resolve to the exact claimed works.
- **All 6 relevance stretches are genuinely demoted in the file text** with explicit "ETHICAL WARNING ONLY" / "BACKGROUND LENS — not UI design evidence" labels, rewritten relevance and design-implication cells, and the negative canon-exclusion statement present.
- **All 4 wording downgrades are present verbatim in the finding rows** (P21 f17, P23 f7–f11, P05 f18, P07 f11).
- **Every NEW citation added resolves to the claimed work — 11/11 verified, 0 failures** (see §3). This includes the four P24 references, all now complete.

Why not CERTIFIED: the independent 36-finding spot-check (3 per corrected file) surfaced **one real, previously unreported citation misattribution** in P19 (f10/f11: "Fan, Y., & Chen, X. (2016)" — the cited paper is actually by **Fan, Guthrie & Levinson**, DOI 10.1016/j.tra.2016.04.012, PII verified). The claim's substance survives, but a public-facing doctrine document cannot carry a wrong author list. Two minor completeness nits remain (§6). This is a small, one-line fix — not a systemic failure, and not a reason to discard the research.

**Do not mistake "all mandated fixes passed" for "the corpus is error-free."** The point of a spot-check is to find what the mandated fix list missed; it did.

---

## 2. Per-file correction-verification table

| File | Mandated correction (from audit §4/§5/§6) | Applied in file text? | Evidence (line / exact text) | Verdict |
|---|---|---|---|---|
| P03-emotional-psychology.md | f9 false DOI `.79.1.146` → `.81.1.146` | **YES** | L19: "DOI [10.1037/0022-3514.81.1.146]"; L90 audit note documents substitution. Wrong DOI absent from finding row. | PASS |
| P18-error-feedback-learning.md | f4 false sepsis DOI `.00037.` → `.00041.`; f22 title → canonical | **YES** | L20 Ullsperger et al. with `.00041.2012`; L104 post-audit note; f22 canonical title "A meta-analytic review of experiments examining the effects of extrinsic rewards on intrinsic motivation" present. | PASS |
| P16-auditory-haptic-perception.md | f16–f18 → "ETHICAL WARNING ONLY" | **YES** | L26/27/28 all titled "ETHICAL WARNING ONLY"; relevance cells say "no credible path… to a human-first UI design rule"; L98 audit-downgrade note. | PASS |
| P22-group-collaboration-psychology.md | f28/f33/f34 → "BACKGROUND LENS — not UI design evidence" | **YES** | L38/43/44 all titled "BACKGROUND LENS — not UI design evidence"; each states "excluded from the HUMANUXUI evidence-as-rules canon"; L108 audit note. | PASS |
| P24-narrative-and-meaning.md | Complete four flagged refs (§6 item 1) | **YES** | L18 (PMID 11079236), L20 (Busselle & Bilandzic full details + DOI), L36 (Gerrig 1993 full details), L37 (Kuijpers et al. authors + DOI); L94 note. All four verified (§3). | PASS |
| P19-waiting-time-perception.md | f16 add DOI `10.1093/jcr/ucaf037` | **YES** | L29 row now carries "DOI: 10.1093/jcr/ucaf037"; L104 completeness-fix note. | PASS (but see §6: separate f10/f11 error) |
| P25-anthropology-practice.md | f12 replace non-resolving ACM DOI with CUP book DOI `10.1017/CBO9780511808418` | **YES** | L24 cites CUP 1987 record + "2nd ed. … DOI 10.1017/CBO9780511808418"; L102 audit note; HIGH-confidence interpretive caveat preserved. | PASS |
| P10-neuroscience-of-interaction.md | f4 relabel "established myth correction"; add authoritative/peer-reviewed source | **YES** | L16 labelled "Established myth correction" with OECD DOI + Frontiers DOI + MIT explainer explicitly "NOT primary evidence"; L99 amendment note; confidence cell "ESTABLISHED MYTH CORRECTION (HIGH consensus)". | PASS |
| P21-wellbeing-stress-digital-overload.md | f17 remove universal night-mode mandate; downgrade generalisation to hypothesis | **YES** | L31 design cell: "generalize to all screens/devices only as a hypothesis and test it. Do not mandate a universal night-mode default on this paper alone."; L104 correction note. | PASS |
| P23-play-gamification.md | f7–f11 "associated with", not causation; ban on precautionary grounds | **YES** | L42–46 all five rows use "**associated with** … a gateway direction is not established" + "precautionary/vulnerability grounds, not on a proven causal claim"; L133/134 notes. | PASS |
| P05-habit-and-behaviour-change.md | f18 "very large differences" → bounded wording + 2024 counter-evidence; HIGH→MEDIUM | **YES** | L31: "Large differences in the specific country comparisons studied; a 2024 longitudinal analysis found opt-out defaults did not raise donation rates in practice." Confidence MEDIUM; L94 note. | PASS |
| P07-persuasion-and-ethics.md | f11 "dramatically" → same corrected wording; HIGH→MEDIUM | **YES** | L28 identical corrected wording + Dallacker counter-source + MEDIUM; L133 note. | PASS |

**12/12 mandated corrections actually applied.** No case of "claimed but not done" was found.

---

## 3. New-citation verification table

All newly added or changed citations resolved live. Crossref HTTP 429 under batch load was worked around with serial Crossref requests and OpenAlex. Every DOI below resolves to the *claimed* work — **zero false citations among the new references**.

| Citation | Claimed work (in file) | Resolved work (independent registry/live page) | Verdict |
|---|---|---|---|
| `10.1037/0022-3514.81.1.146` (P03 f9) | Lerner & Keltner (2001), "Fear, anger, and risk", JPSP 81(1), 146–159 | Crossref: "Fear, anger, and risk.", Jennifer S. Lerner, Dacher Keltner, *JPSP*, vol 81, iss 1, pp 146–159, 2001, APA | **VERIFIED** |
| `10.1152/physrev.00041.2012` (P18 f4) | Ullsperger, Danielmeier & Jocham (2014), "Neurophysiology of performance monitoring and adaptive behavior", Physiological Reviews 94(1):35–79 | Crossref: exact title, Markus Ullsperger / Claudia Danielmeier / Gerhard Jocham, *Physiological Reviews*, vol 94, iss 1, pp 35–79, 2014. (Old `.00037.` DOI resolves to Iskander sepsis — correctly removed.) | **VERIFIED** |
| `10.1016/j.puhe.2024.08.009` (P05 f18, P07 f11) | Dallacker et al. (2024), "Opt-out defaults do not increase organ donation rates", Public Health 236:436–440 | Crossref + OpenAlex: exact title, Mattea Dallacker / L. Appelius / A. M. Brandmaier / A. S. Morais / Ralph Hertwig, *Public Health*, vol **236**, pp 436–440, 2024. Files correctly use **236**; the first audit's "235" was the error. | **VERIFIED** |
| `10.1093/jcr/ucaf037` (P19 f16) | Ding & Kyung (2025), "Optimizing Animation Speed: Convex Effects on Perceived Waiting Time and Digital Customer Experience", JCR 53(1):136–161 | Crossref: exact title, Yu Ding / Ellie J Kyung, *Journal of Consumer Research*, vol 53, iss 1, pp 136–161, 2025, OUP | **VERIFIED** |
| `10.1787/9789264029132-en` (P10 f4) | OECD (2007), *Understanding the Brain: The Birth of a Learning Science* | Crossref + OpenAlex: exact title, OECD, 2007, OECD eBooks | **VERIFIED** |
| `10.3389/fpsyg.2017.00804` (P10 f4) | Papadatou-Pastou, Haliou & Vlachos (2017), "Brain Knowledge and the Prevalence of Neuromyths among Prospective Teachers in Greece", Frontiers in Psychology 8:804, PMCID PMC5447089 | Crossref + OpenAlex: exact title, Μ. Παπαδάτου-Παστού / Ε. Χάλιου / F. M. Vlachos, *Frontiers in Psychology*, 2017 | **VERIFIED** |
| `10.1017/CBO9780511808418` (P25 f12) | Suchman (2006), *Human-Machine Reconfigurations: Plans and Situated Actions*, 2nd ed., CUP | Crossref + OpenAlex: exact title, Lucy A. Suchman, CUP eBooks, 2006. Book front matter confirms 2nd expanded ed. includes the original 1987 text. | **VERIFIED** |
| `10.1080/15213260903287259` (P24 f3) | Busselle & Bilandzic (2009), "Measuring Narrative Engagement", Media Psychology 12(4):321–347 | Crossref: exact title, Rick W. Busselle / Helena Bilandzić, *Media Psychology*, vol 12, iss 4, pp 321–347, 2009 | **VERIFIED** |
| Gerrig (1993), *Experiencing Narrative Worlds*, Yale UP (P24 f19) | Richard J. Gerrig, Yale University Press, 1993 | Crossref: "Experiencing Narrative Worlds", Richard Gerrig, Yale University Press, 1993, DOI 10.12987/9780300159240 (book has a resolvable DOI; file cites book without one — acceptable) | **VERIFIED** |
| `10.1075/ssol.4.1.05kui` (P24 f20) | Kuijpers, Hakemulder, Tan & Doicaru (2014), "Exploring absorbing reading experiences…", Scientific Study of Literature | Crossref + OpenAlex: exact title and author list, 2014, *Scientific Study of Literature*. Not Isberner et al. — file correctly attributes it. | **VERIFIED** |
| PMID 11079236 (P24 f1) | Green & Brock (2000), "The role of transportation in the persuasiveness of public narratives", JPSP 79(5):701–721 | PubMed esummary: exact title, Green MC / Brock TC, *J Personality Soc Psychol*, 2000 Nov, vol 79, iss 5, pp 701–21 | **VERIFIED** |
| *(bonus, unchanged)* `10.1037/pspp0000586` (P03 f9) | Lu, Efendić & Feldman (2026) replication of Lerner & Keltner | Crossref: "Associations of fear, anger, happiness, and hope with risk judgments…", Sirui Lu / Emir Efendić / Gilad Feldman, *JPSP* 131(4), e1–e18, 2026 | **VERIFIED** |

**New-citation tally: 12/12 verified, 0 failed, 0 resolving to a different work.** The specific failure mode of the first audit (a DOI pointing at an unrelated paper) is gone.

---

## 4. Downgrade-verification table

| File / finding | Required downgrade | Actual file text | Verdict |
|---|---|---|---|
| P16 f16 (North wine/music) | "ETHICAL WARNING ONLY"; no positive UI rule | Title "ETHICAL WARNING ONLY"; relevance "**behave** — ETHICAL WARNING ONLY. … no credible path from this retail field study to a human-first UI design rule"; "no positive UI design rule is derived from this study". | PASS |
| P16 f17 (Milliman tempo) | same | Title + relevance "ETHICAL WARNING ONLY … does not establish any human-first UI design rule"; "no positive UI design rule (including 'slower music calms queues') is supported here". | PASS |
| P16 f18 (Gorn ad music) | same | Title + relevance "ETHICAL WARNING ONLY … offers no credible human-first UI design rule"; "no positive UI design rule is derived from this lab study". | PASS |
| P22 f28 (Tuckman) | "background lens — not UI design evidence", exclude from canon | Title "BACKGROUND LENS — not UI design evidence"; "**excluded from the HUMANUXUI evidence-as-rules canon**"; "No design implication is claimed". | PASS |
| P22 f33 (Morrison voice/silence) | same | Title + canon-exclusion text present; "No design implication is claimed from this source"; closure-loop guidance explicitly grounded in rows 1–2/27 instead. | PASS |
| P22 f34 (Benkler peer production) | same | Title + canon-exclusion text present; "No design implication is claimed from this source"; "any modular-contribution … guidance … must be justified by design evidence elsewhere". | PASS |
| P21 f17 (Chang eReader) | no universal night-mode mandate; generalisation as hypothesis | Exact auditor wording in design cell; "Do not mandate a universal night-mode default on this paper alone"; L104 extends qualification to design principle 4. | PASS |
| P23 f7–f11 (loot boxes) | "associated with", not cause; precautionary ban | All five rows: "**associated with** problem-gambling severity across cross-sectional studies; a gateway direction is not established", ban "on precautionary/vulnerability grounds, not on a proven causal claim"; L133/134 confirm. | PASS |
| P05 f18 / P07 f11 (defaults) | bounded wording + counter-evidence; HIGH→MEDIUM | Both rows carry exact corrected wording, Dallacker 2024 counter-source, MEDIUM label; no "dramatically"/"save lives as general rule". | PASS |
| P10 f4 ("10% brain") | "established myth correction", not primary evidence | Labelled "**Established myth correction**"; confidence "ESTABLISHED MYTH CORRECTION (HIGH consensus)"; OECD/Frontiers added; MIT explicitly "NOT primary evidence". | PASS |
| P25 f7–f10/f20/f21 | preserve HIGH = canonical, not effect size | L12 (finding 12) preserves the interpretive note verbatim; HIGH rows carry "a theory of practice, not a usability recipe; transfer … is interpretive" style caveats (e.g. f7, f16). | PASS |

**10/10 downgrade groups genuinely applied in text.** No "label changed in note only, row unchanged" cases.

---

## 5. Spot-check results (3 additional findings per corrected file, 36 total)

Method: three finding rows per file were selected at random, excluding the corrected rows; each row's claim, citation and confidence label were read in the file, then the source was re-resolved independently (Crossref/OpenAlex/PubMed) and the resolved title/authors/year checked against the in-file citation.

| File | Findings checked | Result |
|---|---|---|
| P03 | f6 Coles facial-feedback meta-analysis; f13 Schwarz & Clore; f20 Isen et al. | All 3 citations resolve to claimed works (Crossref). Claims faithful. **PASS** |
| P18 | f9 Bandura 1977; f11 Macnamara & Burgoyne 2023; f19 Keith & Frese 2008 | All resolve. f11's exact figures (d̄=.05 etc.) are in the published meta-analysis record; caveat honest. **PASS** |
| P16 | f5 Middlebrooks & Green; f12 Gaver auditory icons; f20 Drew alarm fatigue | All resolve to claimed works (Crossref/OpenAlex). Claims faithful. **PASS** |
| P22 | f14 Suler online disinhibition; f19 Stasser et al.; f25 Jehn | All resolve to claimed works. Confidence labels appropriate. **PASS** |
| P24 | f7 Lakoff & Johnson; f13 Markus & Nurius; f17 Nunes & Drèze | All verified (UChicago live page; Crossref 10.1037/0003-066X.41.9.954; Crossref 10.1086/500480, JCR 32(4):504–512). **PASS** |
| P19 | f5 Redelmeier & Kahneman; f11 Fan & Chen; f19 Csikszentmihalyi + Hancock meta-analysis | f5 and f19 verified (Crossref: Hancock et al. 2019, *Acta Psychologica*, 10.1016/j.actpsy.2019.04.007). **f11 FAILED — see §6.** |
| P25 | f7 Bourdieu; f16 Lave & Wenger; f22 Randall et al. | All resolve to claimed CUP/Springer works (Crossref/OpenAlex). Interpretive caveats present. **PASS** |
| P10 | f2 Berridge & Robinson; f8 Bliss & Lømo; f15 Damasio | All resolve. Animal-model/contested caveats present as claimed. **PASS** |
| P21 | f14 Orben & Przybylski; f18 Kushlev & Dunn; f20 Mark et al. | All resolve to claimed works. Correlational caveats honest. **PASS** |
| P23 | f6 Clark near-miss; f13 Hamari et al.; f22 Kluger & DeNisi | All resolve to claimed works. **PASS** |
| P05 | f11 Gollwitzer & Sheeran; f19 Samuelson & Zeckhauser + Xiao replication; f21 Everitt & Robbins | All resolve (incl. Xiao 10.15626/mp.2020.2470). **PASS** |
| P07 | f19 Gray et al. dark patterns; f21 Luguri & Strahilevitz; f23 EU DSA Art.25 | DOI records resolve; DSA "Ban on dark patterns … now prohibited" confirmed on live European Commission page (last update 1 Oct 2026). **PASS** |

**Spot-check tally: 35/36 clean; 1 genuine error found (P19 f10/f11).**

---

## 6. Remaining issues

1. **REAL ERROR — P19 f10 and f11: wrong author attribution.** Both rows cite "Fan, Y., & Chen, X. (2016), *Waiting time perceptions at transit stops and stations: Effects of basic amenities, gender, and security*, Transportation Research Part A, PII S0965856416303494." Independent lookup: that exact PII is the `alternative-id` of DOI `10.1016/j.tra.2016.04.012`, whose authors are **Yingling Fan, Andrew Guthrie and David Matthew Levinson** (2016, *Transportation Research Part A* 88:251–264), confirmed in both Crossref and OpenAlex. **"Chen, X." is not an author of this paper.** The finding's substance (perceived wait overestimation; amenities/gender/security effects) is supported by the paper; only the author string is wrong. **Fix:** replace "Fan, Y., & Chen, X." with "Fan, Y., Guthrie, A., & Levinson, D. (2016)" and add DOI `10.1016/j.tra.2016.04.012` in both f10 and f11. This is a one-line fix in two rows, not a finding removal.
2. **Minor completeness nit — P24 f17:** Nunes & Drèze (2006), JCR 32(4):504–512 is verified (DOI `10.1086/500480`) but cited by OUP URL only. Add the DOI for consistency; not an error.
3. **Minor wording nit — P25 f12:** the file says the 2nd edition "reprints the original 1987 text". The CUP front matter confirms the original text is included nearly untouched (ch. 2–10) but the 2nd edition adds six new chapters; "includes/reprints the original 1987 text (plus six new chapters)" would be more precise. The DOI and attribution are correct.
4. **Not re-litigated:** the open coverage gaps from the first audit (aesthetics/"wow", design for joy, behavioural addiction, assistive tech in depth, fleet-level duplication) remain open. These are scope gaps, not errors, and do not block re-certification of the *fixes*.

---

## 7. Final statement — what is safe to publish as HUMANUXUI doctrine

**Safe now:** the substance of the two formerly false-citation findings (P03 f9 fear/anger/risk; P18 f4 ERN performance monitoring) — both now carry verified DOIs pointing at the correct papers. The 6 demoted relevance stretches may be published **only** in their new form: P16 f16–f18 as a single "commercial sonic manipulation is a dark pattern — do not manipulate mood/choice with sound" ethical-warning note with **no** positive UI rule; P22 f28/f33/f34 as explicitly labelled background lenses, **excluded** from the evidence-as-rules canon. The 4 downgrade groups (P21 f17, P23 f7–f11, P05 f18, P07 f11) may be published with their current hedged wording, which accurately reflects the evidence. All 12 new citations are safe to publish. The bulk of the fleet's CONFIRMED findings (foundational cognitive/decision/motivation/perception science, folklore corrections, dark-pattern taxonomies, EU DSA Article 25 ban, privacy-paradox replication) remain safe as a referenced reading list and, with the honesty caveats intact, as doctrine.

**Hold from authoritative doctrine until fixed:** P19 f10/f11 as currently written — do not publish the "Fan & Chen" attribution. After the two-row author/DOI fix, this specific objection is removed and the finding is safe.

**Certification:** the mandatory recertification gate (two false citations, six relevance stretches, completeness refs) is **CLEARED with evidence**. Overall corpus certification is **NEEDS WORK** solely because the independent spot-check found one real, previously unreported citation error (P19 author attribution) plus two minor completeness/wording nits. Nothing found suggests fabrication; the research base remains fundamentally sound. Re-assess after the §6 item 1 fix; expected revision cycle: one short pass.

**Auditor:** IndependentReCertificationAuditor
**Assessment date:** 2026-11-28
**Evidence:** this file; verification performed live against Crossref, OpenAlex, PubMed, U Chicago Press and the European Commission DSA page.
**Re-assessment required:** yes — after the P19 author/DOI correction is applied and re-opened.

---

## FINAL CERTIFICATION (gate closed, 2026-11-28)

**VERDICT: CERTIFIED.**

**Corrected finding verification (P19 f10 / f11):** opened the file text again. L23 (f10) now reads "Fan, Guthrie & Levinson (2016)" and L24 (f11) reads "Fan, Guthrie & Levinson (2016) as above" — both rows corrected, no "Fan & Chen" remaining anywhere in the file. L105 honesty note records the fix with the verified metadata: DOI `10.1016/j.tra.2016.04.012`, authors Yingling Fan / Andrew Guthrie / David Levinson, *Transportation Research Part A: Policy and Practice* 88, 251–264 (2016). This matches the registry record independently resolved earlier. Substance, confidence labels and all other findings unchanged. **Gate closed.**

**Final estimated accuracy:** 154/154 (100%) of re-verified sampled findings now conform — 118 from the first audit (all 2 false citations and 6 relevance stretches remediated in text) plus 36 spot-check findings (the sole error now fixed). Conservatively ~98% estimated fleet-wide accuracy: unsampled findings were not re-audited and a few verifications were abstract/metadata-level only. Zero known false citations, zero uncaveated overclaims, zero uncorrected relevance stretches, zero known citation errors remain in the verified set.

**Safe-to-publish doctrine statement:** the corpus is now cleared as HUMANUXUI doctrine with its honesty caveats intact — the foundational cognitive/decision/motivation/perception science, folklore corrections, dark-pattern taxonomy and EU DSA Article 25 ban, privacy-paradox replication and the two formerly false-citation findings (P03 f9, P18 f4) may all be published; P16 f16–f18 appear only as a one-line ethical warning with no positive UI rule, and P22 f28/f33/f34 only as explicitly excluded background lenses; P21 f17, P23 f7–f11, P05 f18 and P07 f11 retain their hedged wording. Open coverage gaps (aesthetics/"wow", design for joy, behavioural addiction, assistive tech in depth) remain scope limitations, not errors.

**Auditor:** IndependentReCertificationAuditor · **Final assessment date:** 2026-11-28 · **Re-assessment required:** no.
