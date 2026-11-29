<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->
<!-- SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors -->
<!-- Trace: HUX-BUILD-M-NN-20261129-M01 -->

# M-01 handoff — `hux foundry`: offline cross-domain concept engine

> **Agent ID:** CODE AGENT M-01 (*fail-closed CLI implementer*, CW-2 + GV-1 record). **Packet:** `MOONSHOT-BUILD-PLAN.md` §M-01.
> **Date:** 2026-11-29. **Root:** `/home/nedaktov/Desktop/HUMANUXUI`. **Seed:** `20261129`. **Cost: 0.**
> **Status:** implementation evidence only. **Report label:** NOT PROVEN — advisory, not a validated outcome.
> **Gates unchanged:** GATE-0 GREEN (caveated), GATE-1 NOT GREEN, GATE-2 blocked (0/6). No gate was run, advanced or claimed.

---

## 1. Deliverables (named files only)

- `scripts/hux_foundry.py` — stdlib-only, version `0.1.0`, stamp `NOT PROVEN — advisory, not a validated outcome`. Offline, read-only, seed-deterministic (`random.Random(seed)` only; no clock, network, credential, git, LLM or unseeded draw). Loads canon via `hux_engine.search_findings`, `hux_engine.findings_for_ids`, `hux_engine.get_finding`; opens `engine/evidence-map.json` in text read mode only.
- `tools/fixtures/foundry/positive.json` — three contracts from the real seed-20261129 run; all cited IDs resolve.
- `tools/fixtures/foundry/negative-verbatim.json` — same three contracts with `contract[0].name = "verifiedCompletion"`; negative control, must be refused with exit 2.
- `evidence/foundry-run.json` — raw JSON of acceptance command 1 (copied byte-for-byte from stdout).
- `scripts/hux.py` — **minimal opt-in shim** (see §5 honest limits): `main()` delegates a leading `foundry` token to `hux_foundry.main()`. This was required to make the packet's mandated acceptance commands runnable before M-10 registers the full lane; `doctor|verify|build/status` are untouched.

No corpus/canon/baseline/provenance file, gate record, justfile, credential, lockfile or other packet's file was written.

## 2. Interface contract (GV-1 ADR-style record, dated 2026-11-29)

**Decision.** `hux foundry --root ROOT --seed 20261129 [--format json|text] [--fixture FILE] [--expect-contracts N] [--check-contracts]` emits zero or more interaction contracts. Each contract carries `id`, `name`, `source_domains`, `finding_ids` (≥3 resolving IDs), `transplant_statement`, `mechanism`, `anti_pattern_avoided`, `falsifiable_control`, `acceptance_test` (one sentence, unrun), `guardrail_ids` and `stamp`. The packet's mandated fields and the plan §M-01 field list are emitted together, not traded off.

**Recombination rule.** Every candidate draws ≥3 findings from ≥3 DIFFERENT canon domains. `name` is composed from two domain short-codes plus a structural noun, then asserted not to equal any of the five banned primitive names verbatim (`verifiedCompletion`, `honestProgress`, `symmetricConsent`, `blamelessError`, `adaptiveDepth`). `mechanism` and `anti_pattern_avoided` are copied from canon row text (`claim`, `design_implication`, `confidence_note`), never invented. A seeded negative-control arm name is recorded in `falsifiable_control`. `--check-contracts` performs a second explicit resolve-and-refuse pass.

**Refusal contract.** Exit `0` = contracts emitted. Exit `2` = usage/input error, unresolved ID, verbatim banned name, <3 contracts, <3 distinct domains, missing required field, forbidden claim language or wrong stamp. No fail-open, cache, suppression or forced-success switch.

**Alternatives considered.** (a) Copy the five existing primitive names — rejected: recycled recipe, not a foundry. (b) Single-domain selection — rejected: fails the cross-domain recombination requirement. (c) Free-text novelty claims — rejected: no measurement, no claim. **Consequences.** Candidates are hypotheses for later measurement under a green GATE-1, an applicable GATE-2 check and a named non-author sign-off; none is supplied here.

## 3. Exact acceptance commands — raw output + EXIT

All four commands were run on 2026-11-29 from `ROOT`, foreground, offline, with the session-default Python. Raw stdout/stderr is pasted verbatim below.

### Command 1 — generate with explicit check (JSON)

```
$ python3 "$ROOT/scripts/hux.py" foundry --root "$ROOT" --seed 20261129 --check-contracts --format json
{
  "command": "hux foundry",
  "version": "0.1.0",
  "stamp": "NOT PROVEN — advisory, not a validated outcome",
  "seed": 20261129,
  "mode": "generate",
  "fixture": null,
  "inputs": {
    "findings": "canon/data/findings.jsonl",
    "evidence_map": "engine/evidence-map.json",
    "read_only": true
  },
  "method": "seeded cross-domain recombination; candidates are hypotheses, not outcomes",
  "domain_count": 25,
  "source_domains_used": [
    "P01-cognitive-architecture",
    "P03-emotional-psychology",
    "P07-persuasion-and-ethics",
    "P14-cross-cultural-psychology",
    "P17-trust-and-risk-psychology",
    "P21-wellbeing-stress-digital-overload",
    "P22-group-collaboration-psychology"
  ],
  "contract_count": 3,
  "check": {
    "performed": true,
    "result": "constraints satisfied — advisory, not a validated outcome",
    "ids_re_resolved": 9
  },
  "contracts": [
    {
      "id": "FOUNDRY-20261129-01",
      "name": "Cognitive-Architecture-Cross-Cultural-Psychology-Handoff",
      "source_domains": [
        "P01-cognitive-architecture",
        "P14-cross-cultural-psychology",
        "P22-group-collaboration-psychology"
      ],
      "finding_ids": [
        "P01-F11",
        "P14-F06",
        "P22-F03"
      ],
      "transplant_statement": "Transplant the finding-implied move 'Announce important changes at a task boundary or in the current focus; add motion/size contrast, and never make safety-critical info purely incidental.' from P01-cognitive-architecture onto the P14-cross-cultural-psychology decision surface, holding P22-group-collaboration-psychology as a constraint.",
      "mechanism": "Mechanism grounded in P01-F11: When attention is engaged by one task, people routinely fail to see a fully visible, unexpected object — the famous \"invisible gorilla\". Applied as: Announce important changes at a task boundary or in the current focus; add motion/size contrast, and never make safety-critical info purely incidental.",
      "anti_pattern_avoided": "Avoid the failure mode recorded in P16-F07: Source caveat: heavily replicated; magnitude varies by person and stimulus.",
      "falsifiable_control": "Negative control: a seeded arm omitting the transplanted cue and instead applying optimistic-done, predicted to show no benefit or a reversal.",
      "acceptance_test": "Acceptance test (one sentence, unrun): with a seeded negative control, compare task-success and calm traces against P14-F06 and P22-F03 as secondary guardrails; a null or reversed difference would refute this candidate.",
      "guardrail_ids": [
        "P16-F07",
        "P07-F20",
        "P14-F06",
        "P22-F03"
      ],
      "stamp": "NOT PROVEN — advisory, not a validated outcome"
    },
    {
      "id": "FOUNDRY-20261129-02",
      "name": "Persuasion-And-Ethics-Wellbeing-Stress-Digital-Overload-Dial",
      "source_domains": [
        "P07-persuasion-and-ethics",
        "P21-wellbeing-stress-digital-overload",
        "P01-cognitive-architecture"
      ],
      "finding_ids": [
        "P07-F03",
        "P21-F17",
        "P01-F06"
      ],
      "transplant_statement": "Transplant the finding-implied move 'Use a real \"was/now\" price only if the original price was genuinely charged; ban invented list prices and fake \"concession\" discounts.' from P07-persuasion-and-ethics onto the P21-wellbeing-stress-digital-overload decision surface, holding P01-cognitive-architecture as a constraint.",
      "mechanism": "Mechanism grounded in P07-F03: Refuse an oversized request first and people are more likely to accept the smaller request you actually wanted: 54.1% versus 33.3% in one experiment. Applied as: Use a real \"was/now\" price only if the original price was genuinely charged; ban invented list prices and fake \"concession\" discounts.",
      "anti_pattern_avoided": "Avoid the failure mode recorded in P18-F16: Source caveat: foundational theory with broad empirical support.",
      "falsifiable_control": "Negative control: a seeded arm omitting the transplanted cue and instead applying timer-driven, predicted to show no benefit or a reversal.",
      "acceptance_test": "Acceptance test (one sentence, unrun): with a seeded negative control, compare task-success and calm traces against P21-F17 and P01-F06 as secondary guardrails; a null or reversed difference would refute this candidate.",
      "guardrail_ids": [
        "P18-F16",
        "P09-F04",
        "P21-F17",
        "P01-F06"
      ],
      "stamp": "NOT PROVEN — advisory, not a validated outcome"
    },
    {
      "id": "FOUNDRY-20261129-03",
      "name": "Trust-And-Risk-Psychology-Emotional-Psychology-Interval",
      "source_domains": [
        "P17-trust-and-risk-psychology",
        "P03-emotional-psychology",
        "P21-wellbeing-stress-digital-overload"
      ],
      "finding_ids": [
        "P17-F14",
        "P03-F20",
        "P21-F01"
      ],
      "transplant_statement": "Transplant the finding-implied move 'Test consent UI for comprehension, not just for a recorded click; shorten and layer the information.' from P17-trust-and-risk-psychology onto the P03-emotional-psychology decision surface, holding P21-wellbeing-stress-digital-overload as a constraint.",
      "mechanism": "Mechanism grounded in P17-F14: A two-stage usability assessment found that consent interfaces often fail awareness and comprehension, pushing users toward \"okay, whatever\" disengagement and contributing to privacy fatigue. Applied as: Test consent UI for comprehension, not just for a recorded click; shorten and layer the information.",
      "anti_pattern_avoided": "Avoid the failure mode recorded in P14-F03: Source caveat: peer-reviewed methodological critique, widely cited.",
      "falsifiable_control": "Negative control: a seeded arm omitting the transplanted cue and instead applying asymmetric-consent, predicted to show no benefit or a reversal.",
      "acceptance_test": "Acceptance test (one sentence, unrun): with a seeded negative control, compare task-success and calm traces against P03-F20 and P21-F01 as secondary guardrails; a null or reversed difference would refute this candidate.",
      "guardrail_ids": [
        "P14-F03",
        "P14-F21",
        "P03-F20",
        "P21-F01"
      ],
      "stamp": "NOT PROVEN — advisory, not a validated outcome"
    }
  ],
  "note": "Candidates are hypotheses to be measured later under a green GATE-1 and applicable GATE-2 check; no outcome is claimed here."
}
EXIT=0
```

### Command 2 — positive fixture (text)

```
$ python3 "$ROOT/scripts/hux.py" foundry --root "$ROOT" --seed 20261129 --fixture "$ROOT/tools/fixtures/foundry/positive.json" --expect-contracts 3 --format text
NOT PROVEN — advisory, not a validated outcome
[hux foundry] version=0.1.0 seed=20261129 mode=fixture contracts=3 domains_used=7 corpus_domains=25
[hux foundry] inputs read-only: canon/data/findings.jsonl, engine/evidence-map.json
[hux foundry] fixture validation against canon; candidates are hypotheses, not outcomes
--- contract 1 ---
id=FOUNDRY-20261129-01 name=Cognitive-Architecture-Cross-Cultural-Psychology-Handoff
source_domains=P01-cognitive-architecture,P14-cross-cultural-psychology,P22-group-collaboration-psychology
finding_ids=P01-F11,P14-F06,P22-F03
transplant_statement=Transplant the finding-implied move 'Announce important changes at a task boundary or in the current focus; add motion/size contrast, and never make safety-critical info purely incidental.' from P01-cognitive-architecture onto the P14-cross-cultural-psychology decision surface, holding P22-group-collaboration-psychology as a constraint.
mechanism=Mechanism grounded in P01-F11: When attention is engaged by one task, people routinely fail to see a fully visible, unexpected object — the famous "invisible gorilla". Applied as: Announce important changes at a task boundary or in the current focus; add motion/size contrast, and never make safety-critical info purely incidental.
anti_pattern_avoided=Avoid the failure mode recorded in P16-F07: Source caveat: heavily replicated; magnitude varies by person and stimulus.
falsifiable_control=Negative control: a seeded arm omitting the transplanted cue and instead applying optimistic-done, predicted to show no benefit or a reversal.
acceptance_test=Acceptance test (one sentence, unrun): with a seeded negative control, compare task-success and calm traces against P14-F06 and P22-F03 as secondary guardrails; a null or reversed difference would refute this candidate.
guardrail_ids=P16-F07,P07-F20,P14-F06,P22-F03
stamp=NOT PROVEN — advisory, not a validated outcome
--- contract 2 ---
id=FOUNDRY-20261129-02 name=Persuasion-And-Ethics-Wellbeing-Stress-Digital-Overload-Dial
source_domains=P07-persuasion-and-ethics,P21-wellbeing-stress-digital-overload,P01-cognitive-architecture
finding_ids=P07-F03,P21-F17,P01-F06
transplant_statement=Transplant the finding-implied move 'Use a real "was/now" price only if the original price was genuinely charged; ban invented list prices and fake "concession" discounts.' from P07-persuasion-and-ethics onto the P21-wellbeing-stress-digital-overload decision surface, holding P01-cognitive-architecture as a constraint.
mechanism=Mechanism grounded in P07-F03: Refuse an oversized request first and people are more likely to accept the smaller request you actually wanted: 54.1% versus 33.3% in one experiment. Applied as: Use a real "was/now" price only if the original price was genuinely charged; ban invented list prices and fake "concession" discounts.
anti_pattern_avoided=Avoid the failure mode recorded in P18-F16: Source caveat: foundational theory with broad empirical support.
falsifiable_control=Negative control: a seeded arm omitting the transplanted cue and instead applying timer-driven, predicted to show no benefit or a reversal.
acceptance_test=Acceptance test (one sentence, unrun): with a seeded negative control, compare task-success and calm traces against P21-F17 and P01-F06 as secondary guardrails; a null or reversed difference would refute this candidate.
guardrail_ids=P18-F16,P09-F04,P21-F17,P01-F06
stamp=NOT PROVEN — advisory, not a validated outcome
--- contract 3 ---
id=FOUNDRY-20261129-03 name=Trust-And-Risk-Psychology-Emotional-Psychology-Interval
source_domains=P17-trust-and-risk-psychology,P03-emotional-psychology,P21-wellbeing-stress-digital-overload
finding_ids=P17-F14,P03-F20,P21-F01
transplant_statement=Transplant the finding-implied move 'Test consent UI for comprehension, not just for a recorded click; shorten and layer the information.' from P17-trust-and-risk-psychology onto the P03-emotional-psychology decision surface, holding P21-wellbeing-stress-digital-overload as a constraint.
mechanism=Mechanism grounded in P17-F14: A two-stage usability assessment found that consent interfaces often fail awareness and comprehension, pushing users toward "okay, whatever" disengagement and contributing to privacy fatigue. Applied as: Test consent UI for comprehension, not just for a recorded click; shorten and layer the information.
anti_pattern_avoided=Avoid the failure mode recorded in P14-F03: Source caveat: peer-reviewed methodological critique, widely cited.
falsifiable_control=Negative control: a seeded arm omitting the transplanted cue and instead applying asymmetric-consent, predicted to show no benefit or a reversal.
acceptance_test=Acceptance test (one sentence, unrun): with a seeded negative control, compare task-success and calm traces against P03-F20 and P21-F01 as secondary guardrails; a null or reversed difference would refute this candidate.
guardrail_ids=P14-F03,P14-F21,P03-F20,P21-F01
stamp=NOT PROVEN — advisory, not a validated outcome
NOT PROVEN — advisory, not a validated outcome
EXIT=0
```

### Command 3 — negative control, verbatim banned name (text)

```
$ python3 "$ROOT/scripts/hux.py" foundry --root "$ROOT" --seed 20261129 --fixture "$ROOT/tools/fixtures/foundry/negative-verbatim.json" --format text
REFUSED: contract[0].name reuses verbatim banned primitive name 'verifiedCompletion'
ERROR: contract validation failed (1 issue(s))
NOT PROVEN — advisory, not a validated outcome
EXIT=2
```

The command intentionally refuses: stdout is empty, the refusal and STAMP go to stderr, exit 2. This is the required negative control, not a failure of the build.

### Command 4 — stamp present in raw evidence

```
$ grep -F 'NOT PROVEN' "$ROOT/evidence/foundry-run.json"
  "stamp": "NOT PROVEN — advisory, not a validated outcome",
      "stamp": "NOT PROVEN — advisory, not a validated outcome"
      "stamp": "NOT PROVEN — advisory, not a validated outcome"
      "stamp": "NOT PROVEN — advisory, not a validated outcome"
EXIT=0
```

### Determinism re-check (supporting, not an extra acceptance command)

Two runs at seed `20261129` produce identical contracts (compared after removing the optional `check` field). Three contracts, 3 finding IDs each, 7 distinct domains used, all stamps uniform, all cited IDs resolve through `hux_engine.findings_for_ids`.

## 4. Verdict (implementation level only)

**Tested and observed:** commands 1 and 2 exit 0 with three contracts, each with three canon-resolving finding IDs from three different domains, a mechanism copied from canon text, an anti-pattern caveat copied from a cited finding, a one-sentence unrun acceptance test and the mandated stamp. Command 3 (verbatim `verifiedCompletion`) exits 2. Command 4 finds the stamp in the raw evidence file. Contract check re-resolves nine IDs successfully.

**Not observed and not claimed:** no interaction was implemented in a product, no participant or seat was involved, no outcome/effect/score/"wow"/100×/novelty was measured or asserted, no gate was run or greened. **NOT PROVEN — advisory, not a validated outcome.**

## 5. Honest limits

- Candidate mechanisms are recombinations of advisory canon text; the canon's own `PARTIAL`/`SINGLE_STUDY` labels are not upgraded. Coherence of a transplanted pair is a hypothesis, not a design recommendation.
- `anti_pattern_avoided` copies a finding's `confidence_note` (a recorded caveat). It is source-grounded but is not a tested design rule.
- The `hux.py` shim in §1 is a local integration step outside the plan's named deliverable list, added solely so the four mandated acceptance commands are runnable now. M-10 owns the full seven-command registration; it should extend or replace this single delegation. The aggregate `hux verify` behaviour is unchanged.
- Audit/reproduction (AS-1/AS-2/AS-3) has not returned; AI self-report is not certification. A named non-author human sign-off is required at a real gate and is not supplied here.

## 6. Stop-condition status

| Stop trigger | Status |
| --- | --- |
| Invented finding ID | Not triggered — all IDs resolved via `findings_for_ids`; missing IDs exit 2. |
| "wow"/unseen-before/novel/100× claim | Not triggered — forbidden claim-language scan + no such token emitted. |
| Network / paid model / LLM call | Not triggered — stdlib only, no socket or external call. |
| `--check-contracts` failing | Not triggered — explicit check satisfied (advisory only). |
| Corpus/canon/baseline byte change | Not triggered — all named inputs opened read-only. |
| Credential or git/gh use | Not triggered — none executed. |
| Measurement while GATE-1 NOT GREEN | Not triggered — no measurement performed. |
| Two workers needing the same file | Watched — M-01 touched only its named files plus the noted entry-point delegation; M-10 has not run. |

*End of M-01-handoff.md. Report label: NOT PROVEN — advisory, not a validated outcome. Gates unchanged.*
