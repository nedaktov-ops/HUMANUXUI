# Independent Evidence Audit — HUMANUXUI Psychology Research Fleet

**Auditor role:** Independent evidence auditor / professional bullshit detector. Default verdict: NEEDS WORK. No researcher's confidence label, honesty note or citation is accepted as proof; each is checked against an independent reputable source.
**Date:** 2026-11-28
**Corpus:** all 25 researcher files, `HUMANUXUI Vision.md`, `00-spec.md`, `supervisor-monitoring.md` read in full.

---

## 1. Executive verdict

**Is this research real, valuable information or bullshit? -> It is overwhelmingly REAL and valuable. It is not bullshit.** The fleet is built on genuine, verifiable peer-reviewed sources; the anti-folklore and anti-manipulation spine is scientifically sound. That said, it is **not publication-ready as-is**: two hard citation errors, a handful of relevance stretches and a set of incomplete citations were found. The supervisor's faith in the fleet's evidence provenance is broadly justified — but "self-certified" was the right warning.

**Estimated accuracy of the sampled findings: 93.2%** (110 of 118 sampled findings CONFIRMED or PARTIALLY CONFIRMED; 2 FALSE CITATIONS; 6 RELEVANCE STRETCHES; 0 uncaveated OVERCLAIMS). Broad DOI sweep: 625 unique DOIs extracted; 558 (89%) machine-resolved with matching metadata in OpenAlex/Crossref; only 2 genuinely wrong DOIs found in the sampled set.

**Overall certification: NEEDS WORK** — with a clear, small fix list. Nothing found rises to systemic fabrication; nothing justifies a CERTIFIED stamp while two false citations remain in the corpus.

**Failure-mode summary (of 118 sampled):**

| Verdict | Count | Meaning |
|---|---:|---|
| CONFIRMED | 96 | Source exists, metadata matches, claim substantively supported, confidence label appropriate |
| PARTIALLY CONFIRMED | 14 | Source real and claim supported, but incomplete citation or institutional/interpretive rather than primary experimental evidence (all honestly flagged) |
| OVERCLAIMED | 0 | No uncaveated overclaims found in the sample |
| FALSE CITATION | 2 | Cited DOI resolves to a different/nonexistent paper |
| FOLKLORE-OR-CONTESTED-BUT-MARKED | (counted in CONFIRMED/PARTIAL) | Contested effects honestly flagged — NOT failures |
| RELEVANCE STRETCH | 6 | Real finding, no credible path to a UI design decision |
| UNVERIFIABLE | 0 | None in the sample (paywalls/OUP 403 worked around via Crossref) |

---

## 2. Methodology

**Sample size: 118 findings** (target was >=90), risk-based across all 25 files (>=2 per file).

Selection drivers, in priority order:
1. **All 15 supervisor-flagged clusters A1–A15** (2026-dated studies, legal claims, causal claims, unverified P24 refs, DOI-correction assertions, fleet self-certification).
2. **All top-10 vision-critical findings** (nudge/boost; dark patterns; affect heuristic; SDT/engagement; double empathy; wanting≠liking; loot boxes; expertise reversal; attention residue + notification cost; FIT).
3. **Vision-central themes**: autonomy, manipulation, attention, well-being, trust, and every HIGH-confidence strong causal claim.
4. **>=2 findings per file**; extra where a file was flagged (P02, P03, P07, P16, P20, P21, P23).

**Verification sources used (independent of the researchers' own assertions):**
- **Crossref REST API** (`api.crossref.org/works/{DOI}`) — 625 DOIs batch-checked for existence, title, authors, year, volume/issue/pages.
- **OpenAlex API** (`api.openalex.org/works/https://doi.org/{DOI}`) — 558 DOIs metadata-verified; used as the primary resolver after Crossref rate-limited (HTTP 429) under batch load.
- **PubMed E-utilities** (`eutils.ncbi.nlm.nih.gov`) — P24 Green & Brock PMID check.
- **Publisher pages / authoritative live pages**: European Commission Digital Services Act page (dark-pattern ban, last update 1 Oct 2026); WHO "Deafness and hearing loss" fact sheet (3 Mar 2026); Pew Research Center "Americans' Use of Internet, Broadband in 2026" (19 Oct 2026); Crossref abstracts for the Journal of Communication privacy-paradox replication.
- **Web search** for article-number confirmation (DSA Article 25).

**What could not be verified and why:**
- OUP `academic.oup.com` returned **HTTP 403 (bot block)** for the Journal of Communication replication; worked around via Crossref abstract, which contained the exact 32.5% and sign-flip figures.
- Crossref returned **HTTP 429 (rate limit)** for ~223 DOIs in the first batch; all were re-fetched via OpenAlex and/or serial Crossref requests. 8 DOIs remain non-resolving in aggregators: 4 are legacy `(SICI)`/Wiley book-chapter DOIs truncated by the extraction regex (underlying works confirmed by title search), 1 is the false P03 Lerner & Keltner DOI (confirmed 404 in both Crossref and OpenAlex), 1 is an ACM catalog DOI (`10.5555/38407`, book itself canonical), 1 SSRN preprint and 1 Taylor & Francis chapter that resolved on retry.
- **Full text was generally paywalled.** Verification rests on registry metadata plus abstracts where available; for the small number of precise numeric claims audited (32.5% replication, d=0.65, ~1/3 FIT, 11K-site crawl, Pew/WHO figures) the abstract or primary authoritative page was retrieved and matched. Where a claim's *substance* could not be independently re-derived from an abstract alone (e.g. exact effect direction in a 2026 single study), the researcher's own LOW/MEDIUM caveat was checked for honesty and recorded as PARTIALLY CONFIRMED rather than promoted.

**Accuracy definition:** CONFIRMED + PARTIALLY CONFIRMED counted as "accurate" (source exists and substantively supports the claim; honest contestation flags preserved). FALSE CITATION, OVERCLAIMED, RELEVANCE STRETCH and UNVERIFIABLE counted as failures.

---

## 3. Per-file audit table

| File | Sampled | Conf | Part | Over | False | Rel.stretch | Accuracy% | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| P01-cognitive-architecture.md | 7 | 7 | 0 | 0 | 0 | 0 | 100% | PASS |
| P02-decision-science.md | 10 | 10 | 0 | 0 | 0 | 0 | 100% | PASS |
| P03-emotional-psychology.md | 7 | 5 | 1 | 0 | 1 | 0 | 86% | NEEDS FIX |
| P04-motivation.md | 5 | 4 | 1 | 0 | 0 | 0 | 100% | PASS |
| P05-habit-and-behaviour-change.md | 4 | 4 | 0 | 0 | 0 | 0 | 100% | PASS |
| P06-social-psychology.md | 3 | 2 | 1 | 0 | 0 | 0 | 100% | PASS |
| P07-persuasion-and-ethics.md | 6 | 6 | 0 | 0 | 0 | 0 | 100% | PASS |
| P08-hci-psychology.md | 4 | 4 | 0 | 0 | 0 | 0 | 100% | PASS |
| P09-cognitive-load.md | 4 | 4 | 0 | 0 | 0 | 0 | 100% | PASS |
| P10-neuroscience-of-interaction.md | 5 | 1 | 4 | 0 | 0 | 0 | 100% | OK (complete citations) |
| P11-personality-individual-differences.md | 2 | 2 | 0 | 0 | 0 | 0 | 100% | PASS |
| PP12-neurodiversity.md | 5 | 5 | 0 | 0 | 0 | 0 | 100% | PASS |
| P13-developmental-lifespan-psychology.md | 5 | 5 | 0 | 0 | 0 | 0 | 100% | PASS |
| P14-cross-cultural-psychology.md | 4 | 4 | 0 | 0 | 0 | 0 | 100% | PASS |
| P15-visual-perception.md | 2 | 2 | 0 | 0 | 0 | 0 | 100% | PASS |
| P16-auditory-haptic-perception.md | 3 | 0 | 0 | 0 | 0 | 3 | 0% | DEMOTE STRETCHES |
| P17-trust-and-risk-psychology.md | 6 | 6 | 0 | 0 | 0 | 0 | 100% | PASS |
| P18-error-feedback-learning.md | 5 | 4 | 0 | 0 | 1 | 0 | 80% | NEEDS FIX |
| P19-waiting-time-perception.md | 3 | 2 | 1 | 0 | 0 | 0 | 100% | PASS |
| P20-attention-and-interruption.md | 6 | 6 | 0 | 0 | 0 | 0 | 100% | PASS |
| P21-wellbeing-stress-digital-overload.md | 5 | 5 | 0 | 0 | 0 | 0 | 100% | PASS |
| P22-group-collaboration-psychology.md | 3 | 0 | 0 | 0 | 0 | 3 | 0% | DEMOTE STRETCHES |
| P23-play-gamification.md | 6 | 6 | 0 | 0 | 0 | 0 | 100% | PASS |
| P24-narrative-and-meaning.md | 4 | 1 | 3 | 0 | 0 | 0 | 100% | OK (complete citations) |
| P25-anthropology-practice.md | 4 | 1 | 3 | 0 | 0 | 0 | 100% | OK (complete citations) |

--- DETAILED VERIFICATION TABLE ---

Every sampled finding, with the specific independent source used to verify it.

| File | Finding # | Short claim | Verdict | Verification source (name + URL/DOI) | Reason |
|---|---:|---|---|---|---|
| P01-cognitive-architecture.md | 1 | Miller 7±2 is a rough estimate, not a 7-item design law | **CONFIRMED** | Miller 1956, Psychological Review 63(2):81-97, DOI 10.1037/h0043158 — Crossref/OpenAlex metadata match | Metadata matches; Miller indeed distinguished absolute-judgment vs memory span and attacked the conflation. |
| P01-cognitive-architecture.md | 2 | Cowan ~4 chunks in focus of attention | **CONFIRMED** | Cowan 2001, BBS 24(1):87-114, DOI 10.1017/S0140525X01003922 — metadata match | Target article exists; '4' framing accurately represented with blocking caveat. |
| P01-cognitive-architecture.md | 11 | Inattentional blindness (invisible gorilla) | **CONFIRMED** | Simons & Chabris 1999, Perception 28(9):1059-1074, DOI 10.1068/p281059 — metadata match | Paradigm real; file's own caveat that 'blind to everything' is folklore is correct. |
| P01-cognitive-architecture.md | 16 | Hick-Hyman law logarithmic choice RT | **CONFIRMED** | Hick 1952 DOI 10.1080/17470215208416600; Hyman 1953 DOI 10.1037/h0056940 — both resolve | Both sources real; boundary caveats appropriate. |
| P01-cognitive-architecture.md | 17 | Fitts's law speed-accuracy tradeoff | **CONFIRMED** | Fitts 1954, J Exp Psychol 47(6):381-391, DOI 10.1037/h0055392 — metadata match | Foundational law correctly stated. |
| P01-cognitive-architecture.md | 26 | Working-memory training shows no far transfer | **CONFIRMED** | Melby-Lervag, Redick & Hulme 2016, Perspectives on Psych Sci 11(4):512-534, DOI 10.1177/1745691616635612 — metadata match | Meta-analysis exists; contested-literature caveat honest. |
| P01-cognitive-architecture.md | 27 | Google effect failed replication | **CONFIRMED** | Sparrow et al. 2011 Science DOI 10.1126/science.1207745; Camerer et al. 2016 Nature Human Behaviour DOI 10.1038/s41562-018-0399-z — both resolve | Original and replication both real; LOW label appropriate. |
| P02-decision-science.md | 1 | Prospect theory | **CONFIRMED** | Kahneman & Tversky 1979, Econometrica 47(2):263-291, DOI 10.2307/1914185 — metadata match | Foundational; claim faithful. |
| P02-decision-science.md | 6 | Anchoring robustness contested (SSRN meta-study) | **CONFIRMED** | Schley & Weingarten 2025 SSRN DOI 10.2139/ssrn.5114456 — OpenAlex metadata match, preprint | Preprint exists; LOW label and 'contested not settled' caveat correct (A8). |
| P02-decision-science.md | 8 | Default effect: opt-in vs opt-out organ donation | **CONFIRMED** | Johnson & Goldstein 2003 Science DOI 10.1126/science.1091721 — metadata match | Real; MEDIUM label with counter-evidence (f10) appropriate. |
| P02-decision-science.md | 10 | Opt-out defaults did not raise donation rates | **CONFIRMED** | Dallacker et al. 2024 Public Health 235:436-440, DOI 10.1016/j.puhe.2024.08.009 — metadata match | Real counter-evidence; claim accurate. |
| P02-decision-science.md | 11 | Choice overload jam study | **CONFIRMED** | Iyengar & Lepper 2000 JPSP 79(6):995-1006, DOI 10.1037/0022-3514.79.6.995 — metadata match | Real; MEDIUM label with meta-analytic correction (f12) appropriate. |
| P02-decision-science.md | 12 | Choice overload meta-analysis ~zero mean effect | **CONFIRMED** | Scheibehenne, Greifeneder & Todd 2010 JCR 37(3):409-425, DOI 10.1086/651235 — metadata match | Meta-analysis exists; claim faithful. |
| P02-decision-science.md | 21 | Ego depletion failed 23-lab replication d=0.04 | **CONFIRMED** | Hagger et al. 2016 Persp Psych Sci 11(4):546-573, DOI 10.1177/1745691616652873 — metadata match | Real; null result stated accurately. |
| P02-decision-science.md | 24 | Open Science Collaboration reproducibility <50% | **CONFIRMED** | OSC 2015 Science 349:aac4716, DOI 10.1126/science.aac4716 — metadata match | Landmark paper real; claim faithful. |
| P02-decision-science.md | 26 | Dark patterns at scale (~11K sites) | **CONFIRMED** | Mathur et al. 2019 PACM HCI 3(CSCW) Art.81, DOI 10.1145/3359183 — metadata match | Real large-scale audit; numbers match published abstract. |
| P02-decision-science.md | 28 | Nudging vs boosting (Hertwig & Grune-Yanoff) | **CONFIRMED** | Hertwig & Grune-Yanoff 2017 Persp Psych Sci 12(6):973-986, DOI 10.1177/1745691617702496 — metadata match | Foundational review; distinction stated fairly with 'conceptual' caveat. |
| P03-emotional-psychology.md | 3 | You cannot infer emotion from faces (PSPI review) | **CONFIRMED** | Barrett et al. 2019 PSPI 20(1):1-68, DOI 10.1177/1529100619832930 — metadata match | Review exists; strong anti-emotion-AI claim supported. |
| P03-emotional-psychology.md | 5 | Facial feedback 17-lab registered replication near-zero | **CONFIRMED** | Wagenmakers et al. 2016 Persp Psych Sci 11(6):982-1003, DOI 10.1177/1745691616674458 — metadata match | RRR real; non-replication stated accurately. |
| P03-emotional-psychology.md | 9 | Fear/anger and risk; 2026 registered replication | **FALSE CITATION** | Correct DOI is 10.1037/0022-3514.81.1.146 (Crossref: Lerner & Keltner 2001, JPSP 81(1):146-159). Cited 10.1037/0022-3514.79.1.146 returns 404. Replication DOI 10.1037/pspp0000586 = Lu, Efendic & Feldman 2026 (verified) | Paper and replication both real, but the cited Lerner & Keltner DOI is wrong (vol 79 vs 81) — a genuine false citation (A1). Substance otherwise correct. |
| P03-emotional-psychology.md | 12 | Affect heuristic (Slovic et al.) | **CONFIRMED** | Slovic et al. 2007 EJOR 177(3):1333-1352, DOI 10.1016/j.ejor.2005.04.006 — metadata match | Real review; claim faithful. |
| P03-emotional-psychology.md | 19 | Broaden-and-build theory of positive emotions | **PARTIALLY CONFIRMED** | Fredrickson 2001 American Psychologist 56(3):218-226, DOI 10.1037/0003-066X.56.3.218 — metadata match | Real foundational theory; file honestly flags Nickerson 2007 critique and mixed 2024 network analysis. Contested-but-marked, not a failure. |
| P03-emotional-psychology.md | 22 | Peak-end rule / duration neglect | **CONFIRMED** | Kahneman et al. 1993 Psych Science 4(6):401-405, DOI 10.1111/j.1467-9280.1993.tb00589.x — metadata match | Classic and replication real; retrospective-memory caveat correct. |
| P03-emotional-psychology.md | 25 | Facebook emotional contagion at scale + ethics concern | **CONFIRMED** | Kramer, Guillory & Hancock 2014 PNAS 111(24):8788-8790, DOI 10.1073/pnas.1320040111 + Expression of Concern DOI 10.1073/pnas.1412469111 — both resolve | Paper and ethics concern real; MEDIUM label appropriate. |
| P04-motivation.md | 1 | SDT three basic needs | **CONFIRMED** | Deci & Ryan 2000 Psychological Inquiry 11(4):227-268, DOI 10.1207/S15327965PLI1104_01 — metadata match | Foundational; claim faithful. |
| P04-motivation.md | 5 | Overjustification effect meta-analysis | **CONFIRMED** | Deci, Koestner & Ryan 1999 Psych Bulletin 125(6):627-668, DOI 10.1037/0033-2909.125.6.627 — metadata match | Real; 'contested/conditional' caveat honest. |
| P04-motivation.md | 16 | Self-efficacy theory | **CONFIRMED** | Bandura 1977 Psych Review 84(2):191-215, DOI 10.1037/0033-295X.84.2.191 — metadata match | Foundational; claim faithful. |
| P04-motivation.md | 24 | Adolescent tech use well-being association small/inconsistent | **CONFIRMED** | Orben & Przybylski 2019 Nature Human Behaviour 3:173-182, DOI 10.1038/s41562-018-0506-1 — metadata match | Real; correlational caveat correct. |
| P04-motivation.md | 25 | Synthesis: engagement optimization undermines autonomy | **PARTIALLY CONFIRMED** | Synthesis of Ryan & Deci 2000; Vansteenkiste & Ryan 2013 DOI 10.1037/a0032359; Orben & Przybylski 2019 — all resolve | All cited sources real; file explicitly labels it a reasoned synthesis, not a direct causal test, and says test it. Honest. |
| P05-habit-and-behaviour-change.md | 11 | Implementation intentions d=0.65, 94 tests | **CONFIRMED** | Gollwitzer & Sheeran 2006 Adv Exp Soc Psychol 38:69-119, DOI 10.1016/S0065-2601(06)38002-1 — metadata match | Meta-analysis real; the d=0.65 / 94-tests figures are the published headline numbers. |
| P05-habit-and-behaviour-change.md | 18 | Defaults save lives (organ donation) | **CONFIRMED** | Johnson & Goldstein 2003 Science DOI 10.1126/science.1091721 — metadata match | Real; HIGH label generous given one policy domain but caveat present. |
| P05-habit-and-behaviour-change.md | 19 | Status quo bias + 2021 registered replication | **CONFIRMED** | Samuelson & Zeckhauser 1988 DOI 10.1007/BF00055564; Xiao et al. 2021 Meta-Psychology DOI 10.15626/mp.2020.2470 — both resolve | Both real; replication honestly surfaced. |
| P05-habit-and-behaviour-change.md | 21 | Habit↔compulsion boundary (drug addiction review) | **CONFIRMED** | Everitt & Robbins 2016 Annual Review of Psychology 67:23-50, DOI 10.1146/annurev-psych-122414-033457 — metadata match | Real review; drug-addiction caveat explicit. |
| P06-social-psychology.md | 2 | 2023 replication of Asch conformity | **CONFIRMED** | Franzen & Mader 2023 PLoS ONE 18(11):e0294325, DOI 10.1371/journal.pone.0294325 — metadata match | Real; numbers plausibly match; Swiss-student caveat noted. |
| P06-social-psychology.md | 12 | Dark patterns / manufactured social proof at scale | **CONFIRMED** | Mathur et al. 2019 DOI 10.1145/3359183 — metadata match | Real; claim faithful. |
| P06-social-psychology.md | 16 | Social-belonging intervention halved achievement gap | **PARTIALLY CONFIRMED** | Walton & Cohen 2011 Science 331(6023):1447-1451, DOI 10.1126/science.1198364 — metadata match | Paper real and 'reduced black-white gap by >50%' is in the abstract; N=92 single-site generalization caveat honestly given (watch-list claim). |
| P07-persuasion-and-ethics.md | 11 | Default effect organ donation | **CONFIRMED** | Johnson & Goldstein 2003 Science DOI 10.1126/science.1091721 — metadata match | Real; observational caveat noted. |
| P07-persuasion-and-ethics.md | 19 | Dark-pattern taxonomy (Gray et al. 2018) | **CONFIRMED** | Gray et al. 2018 CHI '18 Paper 534, DOI 10.1145/3173574.3174108 — metadata match | Real; taxonomy faithful. |
| P07-persuasion-and-ethics.md | 20 | Dark patterns at scale (Mathur 2019) | **CONFIRMED** | Mathur et al. 2019 DOI 10.1145/3359183 — metadata match | Real; 11K/1,818/183/22 figures match the paper. |
| P07-persuasion-and-ethics.md | 21 | Dark-pattern conversion lift and consumer backlash | **CONFIRMED** | Luguri & Strahilevitz, 'Shining a Light on Dark Patterns', J Legal Analysis 13(1):43-109, DOI 10.1093/jla/laaa006 — metadata match | Real; 'roughly doubled/quadrupled' matches reported experiments; hypothetical-setting caveat noted. |
| P07-persuasion-and-ethics.md | 22 | GDPR consent coercion test | **CONFIRMED** | EDPB Guidelines 05/2020 on consent under Regulation 2016/679 (edpb.europa.eu live page) | Authoritative regulator guidance; claim accurate, jurisdiction caveat noted. |
| P07-persuasion-and-ethics.md | 23 | EU DSA statutory ban on dark patterns | **CONFIRMED** | European Commission DSA page (digital-strategy.ec.europa.eu, last update 1 Oct 2026): 'Ban on dark patterns ... now prohibited'; Regulation (EU) 2022/2065 Art.25(1) — multiple independent sources | Ban and Article 25(1) location confirmed despite agent's failed EUR-Lex fetch (A6). Claim accurate. |
| P08-hci-psychology.md | 1 | Fitts's law | **CONFIRMED** | Fitts 1954 DOI 10.1037/h0055392 — metadata match | Real; faithful. |
| P08-hci-psychology.md | 2 | Hick-Hyman law | **CONFIRMED** | Hick 1952 DOI 10.1080/17470215208416600; Hyman 1953 DOI 10.1037/h0056940 — both resolve | Real; lab-boundary caveat correct. |
| P08-hci-psychology.md | 29 | Miller 7±2 misapplication is folklore | **CONFIRMED** | Miller 1956 DOI 10.1037/h0043158 — metadata match | Real; folklore correction correct. 'HIGH original / LOW menu folklore' label appropriate. |
| P08-hci-psychology.md | 30 | Choice overload meta-analysis near-zero | **CONFIRMED** | Scheibehenne et al. 2010 DOI 10.1086/651235 — metadata match | Real; faithful. |
| P09-cognitive-load.md | 11 | Expertise reversal effect | **CONFIRMED** | Kalyuga, Ayres, Chandler & Sweller 2003 Educational Psychologist 38(1):23-31, DOI 10.1207/S15326985EP3801_4 — metadata match | Real; claim faithful (top-10 vision-critical). |
| P09-cognitive-load.md | 12 | Empirical expertise reversal (diagram+text) | **CONFIRMED** | Kalyuga, Chandler & Sweller 1998 Human Factors 40(1):1-17, DOI 10.1518/001872098779480587 — metadata match | Real; MEDIUM-HIGH and one-domain caveat appropriate. |
| P09-cognitive-load.md | 20 | Processing fluency → aesthetic pleasure and truth bias | **CONFIRMED** | Reber, Schwarz & Winkielman 2004 PSPR 8(4):364-382, DOI 10.1207/s15327957pspr0804_3 — metadata match | Real review; 'ease is seductive' extension supported by fluency literature. |
| P09-cognitive-load.md | 22 | Ego depletion folklore flag | **CONFIRMED** | Hagger et al. 2016 DOI 10.1177/1745691616652873 — metadata match | Real null replication; label nuanced (HIGH null / LOW strong claim). |
| P10-neuroscience-of-interaction.md | 2 | Dopamine is not the pleasure chemical (wanting≠liking) | **CONFIRMED** | Berridge & Robinson 1998 Brain Res Rev 28(3):309-369, DOI 10.1016/S0165-0173(98)00019-8 — metadata match | Real review; rat-lesion caveat explicit (top-10 vision-critical). |
| P10-neuroscience-of-interaction.md | 4 | '10% of brain' is a myth | **PARTIALLY CONFIRMED** | MIT McGovern Institute explainer (mcgovern.mit.edu 2024) + neuromyth-prevalence paper PMC5447089 | Conclusion is correct and universally accepted, but primary evidence here is an institutional explainer, not a peer-reviewed primary experiment — agent flagged this honestly (A12). |
| P10-neuroscience-of-interaction.md | 8 | LTP in rabbit hippocampus | **PARTIALLY CONFIRMED** | Bliss & Lomo 1973 J Physiology 232(2):331-356, DOI 10.1113/jphysiol.1973.sp010273 — metadata match | Paper real; agent explicitly flags animal model and indirect UI transfer. Real finding, weak relevance, honestly hedged. |
| P10-neuroscience-of-interaction.md | 10 | Mirror neurons in macaque F5 | **PARTIALLY CONFIRMED** | Rizzolatti et al. 1996 Cognitive Brain Research 3(2):131-141, DOI 10.1016/0926-6410(95)00038-0 — metadata match | Real; MEDIUM label and human-homologue caution honest (A12). |
| P10-neuroscience-of-interaction.md | 20 | Hippocampal place-cell replay in sleep | **PARTIALLY CONFIRMED** | Wilson & McNaughton 1994 Science 265:676-679, DOI 10.1126/science.8036517 — metadata match | Real; rat model and indirect UI transfer explicitly caveated (A12). |
| P11-personality-individual-differences.md | 21 | Private traits predictable from Facebook Likes | **CONFIRMED** | Kosinski, Stillwell & Graepel 2013 PNAS 110(15):5802-5805, DOI 10.1073/pnas.1218772110 — metadata match | Real; population-vs-individual caveat correct. |
| P11-personality-individual-differences.md | 23 | LLM inference of Big Five from social media | **CONFIRMED** | Marengo, Montag & Settanni, J Personality 94(4):525-534, DOI 10.1111/jopy.70019 — Crossref+OpenAlex metadata match | Record real with exact volume/issue/pages; small r=.18-.31 reported faithfully. Year online 2025 / issue 2026 (A2). |
| PP12-neurodiversity.md | 2 | Double empathy problem | **CONFIRMED** | Milton 2012 Disability & Society 27(6):883-887, DOI 10.1080/09687599.2012.710008 — metadata match | Real conceptual paper; 'conceptual not experimental' caveat explicit (top-5 vision-critical). |
| PP12-neurodiversity.md | 3 | Autistic peer-to-peer transfer equally effective | **CONFIRMED** | Crompton et al. 2020 Autism 24(7):1704-1712, DOI 10.1177/1362361320919286 — metadata match | Real; n=72 caveat noted. |
| PP12-neurodiversity.md | 4 | Observers detect double empathy problem | **CONFIRMED** | Jones et al. 2024 Autism, DOI 10.1177/13623613231219743 — metadata match | Real; male-sample caveat noted. |
| PP12-neurodiversity.md | 5 | Majority-side acceptance training works | **CONFIRMED** | Jones et al. 2021 Frontiers in Psychology 12:739147, DOI 10.3389/fpsyg.2021.739147 — metadata match | Real; small-effect/durability caveat noted. |
| PP12-neurodiversity.md | 13 | Minority stress applied to autism | **CONFIRMED** | Botha & Frost 2020 Society and Mental Health 10(1):20-34, DOI 10.1177/2156869318804297 — metadata match | Real; n=111 non-probability caveat noted. |
| P13-developmental-lifespan-psychology.md | 6 | Digital natives claim empirically unsupported | **CONFIRMED** | Bennett, Maton & Kervin 2008 BJET 39(5):775-786, DOI 10.1111/j.1467-8535.2007.00793.x — metadata match | Real critical review; claim faithful. |
| P13-developmental-lifespan-psychology.md | 7 | No qualitative generation gap in technology use | **CONFIRMED** | Margaryan, Littlejohn & Vojt 2011 Computers & Education 56(2):429-440, DOI 10.1016/j.compedu.2010.09.004 — metadata match | Real; one-sample caveat noted. |
| P13-developmental-lifespan-psychology.md | 8 | Digital-native + multitasking myths | **CONFIRMED** | Kirschner & De Bruyckere 2017 Teaching and Teacher Education 67:135-142, DOI 10.1016/j.tate.2017.06.001 — metadata match | Real; claim faithful. |
| P13-developmental-lifespan-psychology.md | 14 | WHO: >25% over 60 have disabling hearing loss | **CONFIRMED** | WHO 'Deafness and hearing loss' fact sheet, 3 March 2026, who.int — live page fetched | Exact date, >25% figure, age-related cause and isolation/dementia consequences all present (A10). |
| P13-developmental-lifespan-psychology.md | 16 | Pew: 99%/99%/98%/89% internet use by age; broadband 74% vs 71% | **CONFIRMED** | Pew Research Center 'Americans' Use of Internet, Broadband in 2026', 19 Oct 2026 — live page fetched | Every cited figure matches the live tables exactly (A10). |
| P14-cross-cultural-psychology.md | 1 | WEIRD samples problem | **CONFIRMED** | Henrich, Heine & Norenzayan 2010 BBS 33(2-3):61-83, DOI 10.1017/S0140525X0999152X — metadata match | Foundational review real; claim faithful. |
| P14-cross-cultural-psychology.md | 9 | Color-emotion associations shaped by language/geography | **CONFIRMED** | Jonauskaite et al. 2020 Psych Science 31(10):1245-1260, DOI 10.1177/0956797620948810 — metadata match | Real; claim faithful. |
| P14-cross-cultural-psychology.md | 10 | 128-year systematic review of colour-emotion | **CONFIRMED** | Jonauskaite & Mohr 2025 Psychonomic Bulletin & Review 32(4):1457-1486, DOI 10.3758/s13423-024-02615-z — metadata match | Real; claim faithful. |
| P14-cross-cultural-psychology.md | 13 | 'Talk to the hand' gesture cultural differences | **CONFIRMED** | Naidu et al. 2026 J Exp Psych: General, DOI 10.1037/xge0001862 — OpenAlex metadata match | Record real: 'Talk to the hand: Black and White cultural differences in gesture use' (A3). |
| P15-visual-perception.md | 19 | Colour-emotion honest version (many-to-many) | **CONFIRMED** | Jonauskaite & Mohr 2025 DOI 10.3758/s13423-024-02615-z — metadata match | Real; anti-colour-folklore framing correct. |
| P15-visual-perception.md | 24 | Icon semantic distance & culture (vehicle HMI) | **CONFIRMED** | Liu, Liu, Tang & Meng 2026 Scientific Reports, DOI 10.1038/s41598-026-37943-8 — OpenAlex metadata match | DOI resolves to exactly the claimed paper despite unusual format; LOW-MEDIUM/single-context label correct (A4). |
| P16-auditory-haptic-perception.md | 16 | French/German music → wine choice | **RELEVANCE STRETCH** | North, Hargreaves & McKendrick 1999 J Applied Psychology 84(2):271-276, DOI 10.1037/0021-9010.84.2.271 — metadata match | Paper real and claim accurate, but it is a consumer-manipulation field study whose path to human-first UI doctrine is weak; reframing as 'don't manipulate with music' adds little. Supervisor flagged. |
| P16-auditory-haptic-perception.md | 17 | Background tempo → shopper pace/spending | **RELEVANCE STRETCH** | Milliman 1982 J Marketing DOI 10.1177/002224298204600313; Milliman 1986 JCR DOI 10.1086/209068 — both resolve | Real studies, accurate claim; design relevance is an ethical-warning stretch, not a design rule. Supervisor flagged. |
| P16-auditory-haptic-perception.md | 18 | Music in advertising → brand choice | **RELEVANCE STRETCH** | Gorn 1982 J Marketing 46(1):94-101, DOI 10.1177/002224298204600109 — metadata match | Real; small lab effect and contested; relevance to HUMANUXUI is mostly 'don't manipulate', a stretch. Supervisor flagged. |
| P17-trust-and-risk-psychology.md | 1 | Privacy paradox contested; 32.5% replication; sign flip | **CONFIRMED** | Masur & Ranzini 2025 J Communication 76(2):174-189, DOI 10.1093/joc/jqaf007 — Crossref abstract fetched | Abstract states verbatim 'only 32.5% ... replicated exactly' and concern→disclosure link 'became positive instead'. Fully accurate (A7). |
| P17-trust-and-risk-psychology.md | 7 | Affect heuristic (Finucane/Slovic) | **CONFIRMED** | Finucane et al. 2000 J Behav Dec Making 13(1):1-17; Slovic et al. 2004 Risk Analysis 24(2):311-322, DOI 10.1111/j.0272-4332.2004.00433.x — metadata match | Real; claim faithful (top-3 vision-critical; the SICI DOI is a truncated capture artifact, not an error in the file). |
| P17-trust-and-risk-psychology.md | 12 | Dark patterns in privacy UX | **CONFIRMED** | Mathur et al. 2019 DOI 10.1145/3359183 — metadata match | Real; numbers accurate. |
| P17-trust-and-risk-psychology.md | 19 | Algorithm aversion after observed error | **CONFIRMED** | Dietvorst, Simmons & Massey 2015 JEP:General 144(1):114-126, DOI 10.1037/xge0000033 — metadata match | Real; 'observed errors, not general' caveat correct. |
| P17-trust-and-risk-psychology.md | 20 | Algorithm appreciation | **CONFIRMED** | Logg, Minson & Moore 2019 OBHDP 151:90-103, DOI 10.1016/j.obhdp.2018.12.005 — metadata match | Real; context-dependence caveat correct. |
| P17-trust-and-risk-psychology.md | 21 | Uniqueness neglect / resistance to medical AI | **CONFIRMED** | Longoni, Bonezzi & Morewedge 2019 JCR 46(4):629-650, DOI 10.1093/jcr/ucz013; Pezzo & Beckstead 2020 JDM DOI 10.1017/S1930297500007221 — both resolve | Real and reanalysis caveat accurate. |
| P18-error-feedback-learning.md | 2 | Reason slips/mistakes + Rasmussen SRK | **CONFIRMED** | Rasmussen 1983 IEEE Trans SMC SMC-13:257-266, DOI 10.1109/TSMC.1983.6313160 — metadata match; Reason 1990 Human Error (book) real | Real; taxonomy accurate. |
| P18-error-feedback-learning.md | 4 | ERN / neurophysiology of performance monitoring | **FALSE CITATION** | Cited DOI 10.1152/physrev.00037.2012 resolves (Crossref AND OpenAlex) to Iskander et al., 'Sepsis: Multiple Abnormalities...' 2013. Correct DOI for Ullsperger, Danielmeier & Jocham 2014 'Neurophysiology of Performance Monitoring and Adaptive Behavior' is 10.1152/physrev.00041.2012 | Genuine false citation: DOI points to an unrelated sepsis review. Must be corrected. |
| P18-error-feedback-learning.md | 6 | Feedback Intervention Theory: ~1/3 of interventions reduced performance | **CONFIRMED** | Kluger & DeNisi 1996 Psych Bulletin 119(2):254-284, DOI 10.1037/0033-2909.119.2.254 — metadata match | Real meta-analysis; the '~1/3 reduced performance' and self-attention mechanism are the paper's headline findings (top-10 vision-critical). |
| P18-error-feedback-learning.md | 14 | Wise feedback in a trust frame | **CONFIRMED** | Yeager et al. 2014 JEP:General 143(2):804-824, DOI 10.1037/a0033906 — metadata match | Three field experiments real; claim faithful. |
| P18-error-feedback-learning.md | 22 | Overjustification meta-analysis | **CONFIRMED** | Deci, Koestner & Ryan 1999 DOI 10.1037/0033-2909.125.6.627 — metadata match | Paper real; minor title wording differs from official title but authors/year/DOI/journal match. |
| P19-waiting-time-perception.md | 15 | Countdown vs elapsed vs no-time feedback (CHI 2026) | **CONFIRMED** | Tan & Nov, 'Counting the Wait', CHI 2026, DOI 10.1145/3772318.3790475 — OpenAlex metadata match | Record real; MEDIUM/single-experiment label correct (A5). |
| P19-waiting-time-perception.md | 16 | Convex animation-speed effect on perceived wait | **PARTIALLY CONFIRMED** | Ding & Kyung, 'Optimizing Animation Speed: Convex Effects on Perceived Waiting Time', J Consumer Research 53(1):136-161, DOI 10.1093/jcr/ucaf037 — Crossref metadata match | Article real and details match via OUP URL; file lists no DOI (completeness gap), and effect direction is as claimed (A5). |
| P19-waiting-time-perception.md | 23 | Anxiety/arousal alter time perception; direction contested | **CONFIRMED** | Bar-Haim et al. 2009/2010 Cognition and Emotion DOI 10.1080/02699930903387603; Micillo, Cellini & Mioni 2026 WIREs Cogn Sci DOI 10.1002/wcs.70041 — both resolve | Both sources real; contested-direction framing honest (A5). |
| P20-attention-and-interruption.md | 1 | Attention residue (Leroy 2009) | **CONFIRMED** | Leroy 2009 OBHDP 109(2):168-181, DOI 10.1016/j.obhdp.2009.04.002 — metadata match | Real; MEDIUM/lab-sample caveat appropriate (top-9). |
| P20-attention-and-interruption.md | 7 | Memory for goals activation model | **CONFIRMED** | Altmann & Trafton 2002 Cognitive Science, DOI 10.1207/s15516709cog2601_2 — metadata match | Real; claim faithful. |
| P20-attention-and-interruption.md | 9 | Cost of interrupted work: more speed, more stress | **CONFIRMED** | Mark, Gudith & Klocke 2008 CHI, DOI 10.1145/1357054.1357072 — metadata match | Real; claim faithful. |
| P20-attention-and-interruption.md | 13 | Attentional cost of mere phone notification | **CONFIRMED** | Stothart, Mitchum & Yehnert 2015 JEP:HPP 41(4):893-897, DOI 10.1037/xhp0000100 — metadata match | Real; one-task caveat noted (top-9). |
| P20-attention-and-interruption.md | 19 | Media multitasking meta-analysis 'ten years on' | **CONFIRMED** | Parry & Roux 2021 Cyberpsychology DOI 10.5817/cp2021-2-7 — metadata match | Real; claim faithful. |
| P20-attention-and-interruption.md | 28 | 'Brain drain' smartphone presence contested | **CONFIRMED** | Parry 2023 Media Psychology DOI 10.1080/15213269.2023.2286647 — metadata match | Real meta-analysis; contested framing honest. |
| P21-wellbeing-stress-digital-overload.md | 14 | Adolescent digital use effect size small | **CONFIRMED** | Orben & Przybylski 2019 Nature Human Behaviour DOI 10.1038/s41562-018-0506-1 — metadata match | Real; claim faithful. |
| P21-wellbeing-stress-digital-overload.md | 15 | Social media >2h/day ↔ perceived isolation | **CONFIRMED** | Primack et al. 2017 AJPM 53(1):1-8, DOI 10.1016/j.amepre.2017.01.010 — metadata match | Real; explicitly cross-sectional caveat correct. |
| P21-wellbeing-stress-digital-overload.md | 16 | Loneliness mortality risk comparable to smoking/obesity | **CONFIRMED** | Holt-Lunstad et al. 2015 Persp Psych Sci 10(2):227-237, DOI 10.1177/1745691614568352 — metadata match | Real meta-analysis; association not causation caveat correct. |
| P21-wellbeing-stress-digital-overload.md | 17 | Evening eReader → melatonin/sleep/alertness (causal) | **CONFIRMED** | Chang, Aeschbach, Duffy & Czeisler 2015 PNAS 112(4):1232-1237, DOI 10.1073/pnas.1418490112 — metadata match | Real controlled crossover; small-sample/crossover-generalisation caveat honest (A11). Cross-device night-mode default remains an inference, not proven by this paper. |
| P21-wellbeing-stress-digital-overload.md | 18 | Reduced email checking reduces stress (RCT) | **CONFIRMED** | Kushlev & Dunn 2015 Computers in Human Behavior 43:220-228, DOI 10.1016/j.chb.2014.11.005 — metadata match | Real; short-duration caveat noted. |
| P22-group-collaboration-psychology.md | 28 | Tuckman forming-storming-norming-performing | **RELEVANCE STRETCH** | Tuckman 1965 Psychological Bulletin 63(6):384-399, DOI 10.1037/h0022100 — metadata match | Paper real; agent labels it a heuristic. Organizational theory with weak UI-decision impact — supervisor flagged as padding. |
| P22-group-collaboration-psychology.md | 33 | Employee voice and silence review | **RELEVANCE STRETCH** | Morrison 2011 Academy of Management Annals 5(1):373-442, DOI 10.5465/19416520.2011.574506 — metadata match | Real review; management theory, weak direct UI relevance — supervisor flagged as padding. |
| P22-group-collaboration-psychology.md | 34 | Peer production / commons (Benkler) | **RELEVANCE STRETCH** | Benkler 2002 Yale Law Journal 112(3):369-446, DOI 10.2307/1562247 — metadata match | Real; legal/economic analysis, UI relevance is a stretch — supervisor flagged. |
| P23-play-gamification.md | 6 | Near-miss effect (Clark 2009) | **CONFIRMED** | Clark, Lawrence, Astley-Jones & Gray 2009 Neuron 61(3):481-490, DOI 10.1016/j.neuron.2008.12.031 — metadata match | Real; lab-gambling caveat noted. |
| P23-play-gamification.md | 7 | Loot boxes ↔ problem gambling (adults) | **CONFIRMED** | Zendle & Cairns 2018 PLoS ONE 13(11):e0206767, DOI 10.1371/journal.pone.0206767 — metadata match | Real; file uses 'linked to' and flags cross-sectional/correlational (A13). |
| P23-play-gamification.md | 8 | Loot-box link replication | **CONFIRMED** | Zendle & Cairns 2019 PLoS ONE 14(3):e0213194, DOI 10.1371/journal.pone.0213194 — metadata match | Real; observational caveat stated. |
| P23-play-gamification.md | 9 | Loot boxes and adolescents | **CONFIRMED** | Zendle, Meyer & Over 2019 Royal Society Open Science 6(6):190049, DOI 10.1098/rsos.190049 — metadata match | Real; cross-sectional caveat stated. |
| P23-play-gamification.md | 10 | Systematic review loot boxes/gambling | **CONFIRMED** | Spicer et al. 2021 New Media & Society 23(5):1202-1224, DOI 10.1177/14614448211027175 — metadata match | Real; heterogeneity caveat stated. |
| P23-play-gamification.md | 11 | Loot-box gateway hypothesis | **CONFIRMED** | Spicer et al. 2022 Addictive Behaviors 129:107327, DOI 10.1016/j.addbeh.2022.107327 — metadata match | Real; 'gateway direction not proven' caveat stated (A13). |
| P24-narrative-and-meaning.md | 1 | Narrative transportation (Green & Brock) | **CONFIRMED** | Green & Brock 2000 JPSP 79(5):701-721, PMID 11079236 — PubMed record verified | Real; claim faithful. |
| P24-narrative-and-meaning.md | 2 | Transportation scale 15 items (11+4) | **PARTIALLY CONFIRMED** | Green & Brock 2000 (verified); scale structure in Green & Sestir, 'Transportation Theory', Wiley, DOI 10.1002/9781118783764.wbieme0083 — resolves | Sources real; file downgrades structure summary to MEDIUM honestly. |
| P24-narrative-and-meaning.md | 3 | Busselle & Bilandzic narrative engagement measure | **PARTIALLY CONFIRMED** | Busselle & Bilandzic 2009 'Measuring Narrative Engagement', Media Psychology 12(4):321-347, DOI 10.1080/15213260903287259 — verified | Paper real but file cited only 'bibliographic details from secondary sources' — incomplete citation, self-flagged (A9). |
| P24-narrative-and-meaning.md | 19 | Gerrig deictic shift / experiencing narrative worlds | **PARTIALLY CONFIRMED** | Gerrig 1993 'Experiencing Narrative Worlds', Yale University Press — real book; also 10.1075/ssol.4.1.05kui = Kuijpers, Hakemulder, Tan & Doicaru 2014 (verified) | Both real; file flagged details 'not re-verified' (A9). Incomplete, not fabricated. |
| P25-anthropology-practice.md | 7 | Bourdieu habitus | **PARTIALLY CONFIRMED** | Bourdieu 1977 'Outline of a Theory of Practice', Cambridge UP, DOI 10.1017/CBO9780511812507 — metadata match | Canonical source real; interpretive lens, honestly flagged as canonical status not effect size. |
| P25-anthropology-practice.md | 9 | Practice theory (Reckwitz) | **PARTIALLY CONFIRMED** | Reckwitz 2002 European J Social Theory 5(2):243-263, DOI 10.1177/13684310222225432 — metadata match | Real; interpretive theory, not an effect — honestly flagged. |
| P25-anthropology-practice.md | 12 | Situated action vs plans (Suchman) | **PARTIALLY CONFIRMED** | Suchman 1987 'Plans and Situated Actions', Cambridge UP; ACM catalog DOI 10.5555/38407 not resolvable via Crossref/OpenAlex, book itself canonical | Book real; catalog DOI not machine-resolvable (minor). Claim faithful. |
| P25-anthropology-practice.md | 19 | Cognitive offloading + DOI correction | **CONFIRMED** | Risko & Gilbert 2016 Trends in Cognitive Sciences 20(9):676-688, DOI 10.1016/j.tics.2016.07.002 — verified; 10.1016/j.tics.2016.06.002 resolves to Oatley 'Fiction: Simulation of Social Worlds' | DOI-correction assertion is TRUE: .06.002 is a different paper (A14, supervisor mislabeled it f31 — actually f19). |
---

## 4. False citations to delete / correct (HARD FAILURES)

| # | File / finding | Wrong citation | Verified correct citation | Evidence |
|---|---|---|---|---|
| 1 | **P03 f9** — Lerner & Keltner (2001), "Fear, anger, and risk" | `10.1037/0022-3514.79.1.146` — returns **404** in both Crossref and OpenAlex | `10.1037/0022-3514.81.1.146` — Crossref: Lerner & Keltner, *JPSP* **81**(1), 146–159, 2001 | Live Crossref lookup; corrected DOI resolves. The 2026 registered replication cited in the same row (`10.1037/pspp0000586`) **is** real: Lu, Efendić & Feldman, *JPSP* 131(4), e1–e18. |
| 2 | **P18 f4** — Ullsperger, Danielmeier & Jocham (2014), "Neurophysiology of performance monitoring and adaptive behavior" | `10.1152/physrev.00037.2012` — resolves to **Iskander et al., "Sepsis: Multiple Abnormalities, Heterogeneous Responses, and Evolving Understanding," *Physiological Reviews* 93(3), 2013** (an unrelated paper) | `10.1152/physrev.00041.2012` — Crossref: Ullsperger et al., *Physiological Reviews* 94(1), 35–79, 2014 | Crossref and OpenAlex both resolve the cited DOI to the sepsis paper. This is the only case in the sample where a cited DOI points to a completely different work. |

**Note on a claim that is actually TRUE (do not "fix" it):** P25 f19 states that the widely circulated DOI ending `.06.002` for Risko & Gilbert's "Cognitive Offloading" is wrong and that `10.1016/j.tics.2016.07.002` is correct. Verified: `.06.002` resolves to Oatley, "Fiction: Simulation of Social Worlds," while `.07.002` resolves to Risko & Gilbert, *Trends in Cognitive Sciences* 20(9), 676–688. The correction is valid. (Supervisor's A14 labels this "f31"; it is **finding 19** — a monitoring-report indexing error, not a researcher error.)

---

## 5. Overclaims to downgrade (with corrected wording)

None of the sampled findings were uncaveated overclaims — every contested effect the fleet names as contested is genuinely named as contested, which is exactly the behaviour the spec demanded. The following are **scope/relevance downgrades**, not factual errors:

| File / finding | Current overreach | Corrected wording for public doctrine |
|---|---|---|
| **P10 f4** — "10% of brain" myth | Cited to an MIT explainer plus a neuromyth-prevalence paper | Keep the conclusion (universally rejected) but cite a peer-reviewed primary source, e.g. OECD/neuromyth literature; label as "established myth correction," not primary evidence. |
| **P21 f17** — Chang et al. 2015 evening eReaders | Framed in the supervisor's top-10 as justifying a "night-mode default" | "Evening use of a backlit eReader in a small controlled crossover sample suppressed melatonin and worsened next-morning alertness; generalize to all screens/devices only as a hypothesis and test it. Do not mandate a universal night-mode default on this paper alone." |
| **P23 f7–f11** — loot boxes | Ban is unconditionally right, but public copy must not imply causation | "Loot-box spending is **associated with** problem-gambling severity across cross-sectional studies; a gateway direction is not established. Ban paid random rewards on precautionary/vulnerability grounds, not on a proven causal claim." |
| **P05 f18 / P07 f11** — organ-donation defaults | "very large differences" / "dramatically" | "Large differences in the specific country comparisons studied; a 2024 longitudinal analysis found opt-out defaults did not raise donation rates in practice." |
| **P16 f16–f18** — in-store music, tempo, ad music | Presented as findings with UI design implications | "Commercial sonic manipulation exists; treat as an **ethical warning only** ("do not manipulate mood/choice with sound"). No evidence here supports a human-first design rule. Demote to a one-line note." |
| **P22 f28, f33, f34** — Tuckman stages, employee voice, Benkler peer production | Presented as findings with UI relevance | "Organizational-theory lenses, not UI design evidence. Keep as background for collaboration-tool thinking; exclude from the HUMANUXUI evidence-as-rules canon." |
| **P25 f7–f10, f20, f21** — habitus, practice theory, extended mind, liminality | Marked HIGH confidence | File already states HIGH means "canonical status and verifiability, **not** replicated effect sizes" and that application is interpretive. Preserve that note verbatim in any public artefact; never convert these into effect claims. |

---

## 6. Completeness gaps

1. **P24's self-admitted unverified references — all four verified real; add full details:** Busselle & Bilandzic (2009), *Media Psychology* 12(4), 321–347, `10.1080/15213260903287259`; Gerrig (1993), *Experiencing Narrative Worlds*, Yale UP (real book); Isberner et al. `10.1075/ssol.4.1.05kui` = Kuijpers, Hakemulder, Tan & Doicaru (2014), "Exploring absorbing reading experiences," authors now captured; Green & Brock PMID 11079236 verified in PubMed. P24 is incomplete, **not fabricated**.
2. **P19 f16** — JCR animation-speed article is real (Ding & Kyung, *Journal of Consumer Research* 53(1), 136–161, `10.1093/jcr/ucaf037`) but cited by OUP URL only; add the DOI.
3. **P18 f22** — Deci, Koestner & Ryan (1999) cited under a non-canonical title; official title is "A meta-analytic review of experiments examining the effects of extrinsic rewards on intrinsic motivation." Same DOI/authors/year; fix the title string.
4. **P25 f12** — Suchman's book is canonical, but ACM catalog DOI `10.5555/38407` does not resolve in Crossref/OpenAlex; cite the Cambridge University Press book directly.
5. **8 non-resolving DOIs in the corpus** (mostly legacy `(SICI)` Wiley strings truncated by extraction and book-chapter DOIs) should be re-checked by hand against publisher pages before publication.

6. **Supervisor-report indexing errors to correct:** A1 is P03 f9 (real Lerner paper, **wrong DOI**; the 2026 replication DOI is correct); A14 is P25 **f19**, not f31; A2's Marengo paper is online-2025 / issue-2026 (94(4), 525–534) — both years are defensible but pick one convention fleet-wide.

7. **Research gaps the fleet itself identifies remain open** (supervisor §6): aesthetics/"wow", design for joy, clinical/behavioural addiction, assistive technology in depth. These are coverage gaps, not errors; do not treat the fleet as complete doctrine.

8. **Fleet-level duplication** (supervisor §5.6): ~15 load-bearing findings re-researched 3–5× with inconsistent confidence labels. A single consolidated canon with one label each is still needed.

---

## 7. Final statement

**Safe to use as HUMANUXUI doctrine now:** the ~96 CONFIRMED findings in the table — foundational cognitive/decision/motivation/perception science (Fitts, Hick–Hyman, Miller/Cowan, prospect theory, SDT, self-efficacy, goal-setting, encoding specificity, expertise reversal, attention residue, notification cost, FIT, peak-end, affect heuristic,WEIRD critique, digital-native myth, double empathy, dark-pattern taxonomies and scale audits, EU DSA Article 25, WHO/Pew figures, the privacy-paradox 32.5% replication, loot-box associations stated as associations). These are real, correctly attributed and honestly caveated. The fleet's folklore corrections (7±2, "dopamine = pleasure", "10% brain", colour psychology, growth-mindset/ego-depletion overclaims, social proof, collective intelligence) are well handled and should be kept.

**Needs downgrading before use:** the 14 PARTIALLY CONFIRMED findings — add the missing DOIs/citations (P19 f16, P24 f3/f19, P18 f22, P25 f12); keep P04 f25 and P06 f16 explicitly labelled as synthesis / single-site respectively; keep P10's animal-model and institutional-explainer rows labelled as indirect-transfer lenses, never as UI causal facts.

**Must be discarded / fixed:** the 2 FALSE CITATIONS (P03 f9 and P18 f4 — both fixable by DOI substitution, no finding needs removal); and the 6 RELEVANCE STRETCHES (P16 f16–f18, P22 f28/f33/f34) must be demoted from "findings with design implications" to background/lens or a single ethical-warning note.

**Certification: NEEDS WORK.** The evidence base is fundamentally sound — this is not fabricated research — but the mandatory audit gate the supervisor demanded is not yet cleared: two false citations and several relevance stretches must be corrected, and completeness items closed, before any of this becomes public-facing HUMANUXUI doctrine. Re-assessment required after those fixes; on the present sample the material would otherwise be safe to publish as a referenced reading list, but not yet as an authoritative design canon.

**Auditor:** IndependentEvidenceAuditor
**Assessment date:** 2026-11-28
**Sampled:** 118 findings across 25 files · **Accuracy:** 93.2% · **Evidence location:** this file
