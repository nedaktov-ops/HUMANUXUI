<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->
<!-- SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors -->

> **UNVALIDATED PROTOTYPE — NOT A CLAIM** · **NOT PROVEN.**
> This is a licence/attribution record, not a psychometric certification.

# LICENCE-NOTE — calm instrument (project-defined proxy)

**Cost: 0. Trade-off: attribution is recorded in prose instead of shipping any third-party item text. No remuneration offered. No credential touched. No measurement run.**

## 1. Why this note exists

G1 §8(e) and G2 §8(e) require that **instrument licences and attributions be
recorded** before any claim is published; N05 §7 repeats the requirement for
every instrument used; P1 §4 calls for PANAS-NA to be **licence-checked**. A
licence note is therefore part of the instrument, not an optional appendix.
This file discharges that requirement for `calm_instrument.py` and records that
the composite is **not a validated calm scale**.

## 2. Status — non-validated, stated exactly

- The 0–100 output is a **project-defined proxy**, not a validated "calm"
  scale. No dedicated validated calm instrument exists (N05 §5.1; P1 §4).
- **No psychometric validity, reliability, norm, cut-off, diagnostic meaning or
  clinical interpretation is claimed.** No factor structure, no criterion
  validity, no sensitivity/specificity, no "validated" status.
- The fixed weights (0.50 / 0.30 / 0.20) are bookkeeping choices, **not**
  empirically derived coefficients. The formula is version-pinned at 0.1.0 and
  is not re-fitted to results.
- GATE-1 is **NOT GREEN** (0/5 sessions, axe-core NOT PROVEN) and GATE-2 is
  **blocked (0/6)**. Nothing produced here is gate evidence.
- Every program output carries the literal stamp `UNVALIDATED — NOT A CLAIM`;
  the self-test additionally carries `SYNTHETIC SENTINEL ONLY — NOT A
  MEASUREMENT — NOT PROVEN`.

## 3. Third-party instruments — attributed, NOT reproduced

| Instrument | Attribution as recorded in the certified corpus | Terms / status | What this tool actually uses |
| --- | --- | --- | --- |
| **PANAS** (Positive and Negative Affect Schedule) | Watson, D., Clark, L. A., & Tellegen, A. (1988). *Development and validation of brief measures of positive and negative affect: The PANAS scales.* **JPSP, 54**(6), 1063–1070. DOI `10.1037/0022-3514.54.6.1063`. Via `P21` f22 in `psychology-research/P21-wellbeing-stress-digital-overload.md` (confidence HIGH; caveat: not a clinical diagnostic; means differ by instruction/population). | Copyrighted instrument; **licence terms must be checked by the operator before any real administration**. This note does not relicense it and grants no rights to it. | **No PANAS item text is copied or embedded.** The tool accepts ten operator-supplied integers in [1, 5] as "PANAS-NA-style" inputs and applies its own documented arithmetic. It is an original scoring utility, not a PANAS implementation. |
| **PERMA-Profiler** | Butler, J., & Kern, M. L. (2016). *The PERMA-Profiler.* *International Journal of Wellbeing, 6*(3), 1–48. DOI `10.5502/ijw.v6i3.526`. Via `P21` f23. | Peer-reviewed; **commercial use requires permission**; authors advise reporting a profile, not a collapsed score. | **Context only.** No PERMA item text, profile or collapsed score is used or produced here. |
| **SWLS** (Satisfaction With Life Scale) | Diener, E., Emmons, R. A., Larsen, R. J., & Griffin, S. (1985). *Journal of Personality Assessment, 49*(1), 71–75. DOI `10.1207/s15327752jpa4901_13`. Via `P21` f21. | Free for research/practice with proper credit. | **Context only.** No SWLS item is used. |

The project's own situation items ("I felt rushed", "I knew what was
happening") are HUMANUXUI-authored prompts from N05 §5.1 / P1 §4; the tool
stores **no item wording at all**, only numeric inputs. No commercial
instrument's items were copied, adapted or translated.

## 4. Licence lane for the deliverable itself

- `calm_instrument.py`, `LICENCE-NOTE.md` and `README.md` are original works of
  the HUMANUXUI project, licensed **CC-BY-SA-4.0** with
  `SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors`, as declared in
  their SPDX headers. Full text: `LICENSES/CC-BY-SA-4.0.txt`; project policy:
  `LICENSE`.
- Third-party instruments listed in §3 **remain under their own terms**. This
  project licence applies only to the original code and documentation here; it
  must not be read as a licence grant for PANAS, PERMA-Profiler or SWLS.
- Reuse of this tool requires keeping the SPDX headers, this note, the proxy
  caveat and the output stamps intact. Removing a stamp to present a number as
  a measurement is out of scope and contrary to the construction exception.

## 5. Requirement trace

| Requirement | Source | Discharged by |
| --- | --- | --- |
| Record instrument licences/attributions before publishing | G1 §8(e); G2 §8(e) | §3 of this note |
| PANAS-NA licence-checked | P1 §4 | §3 PANAS row; operator must check terms before real use |
| Composite labelled project-defined proxy, never validated scale | N05 §5.1; P1 §4; PSYCHOLOGY-FINAL-REPORT §9 A1 | §2; README caveat; printed stamp |
| No copied third-party item text | Inherited corpus caveat (`P21` f22/f23) | §3; code accepts numbers only |
| No measurement while GATE-1 not green | Construction exception (f) | synthetic-sentinel self-test only; no participant data |
