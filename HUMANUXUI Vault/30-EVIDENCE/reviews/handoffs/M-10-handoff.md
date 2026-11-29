<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->
<!-- SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors -->
<!-- Trace: HUX-BUILD-M-10-20261129 -->

# M-10 handoff — consolidated build synthesis (single-surface integrator + record keeper)

> **Agent ID:** CODE AGENT M-10 (*single-surface integrator + record keeper* — a moonshot tool not reachable from `hux verify` or the lab does not exist for users; no gate claimed green because an owner mandated progress). **Packet:** `MOONSHOT-BUILD-PLAN.md` §M-10.
> **Date:** 2026-11-29. **Root:** `/home/nedaktov/Desktop/HUMANUXUI`. **Cost: 0.**
> **Report label:** NOT PROVEN (offline fixtures) / NOT PROVEN — advisory evidence, not a gate.
> **Gates unchanged:** GATE-0 GREEN (caveated), GATE-1 NOT GREEN, GATE-2 blocked (0/6). No gate was run, advanced or recoloured.

## 1. Deliverables (named paths, present)

- `scripts/hux.py` — additive-only integration. Ten reachable lanes (`doctor`, `verify`, `build`, `status`, `foundry`, `challenge`, `prereg`, `capture`, `claim-gate`, `simulate`) plus two **opt-in** lanes added here (`verify-engine`, `verify-moonshot`); each new lane label ends in `NOT PROVEN (offline fixtures)`. `doctor`/`verify`/`build`/`status` and the core `verify` aggregate are unchanged.
- `justfile` — `verify-moonshot` plus one fail-closed target per tool (`verify-moonshot-{foundry,challenge,prereg,capture,claim-gate,simulate}`), each behind `_guard-moonshot`; refusal targets require exit 2. Core `verify` aggregate untouched; its five-line dependency contract is byte-identical.
- `engine/evidence-map.json` — `moonshot-patterns.json` merged as a dedicated top-level `moonshot` section (label/stamp/sources/advisory/patterns/bindings verbatim). Core `bindings` still **29 keys / 161 entries**, `label` and seven-file `sources` preserved; no primitive key widened, no claim smuggled.
- `engine/validate_evidence_map.py` — new field-for-field moonshot cross-check, canon resolution of all 23 entries, pattern-index agreement, and a leak guard against pattern-role entries in the core bindings.
- `tools/fixtures/evidence/drift-binding.json` + `.license` — regenerated from the merged map with exactly one canon drift (`verifiedCompletion[0].confidence` HIGH → LOW); SPDX-clean under `reuse lint-file`.
- `tests/verify_meta.bats` — verified-target count 23 → 30 with dated note in `ENGINE-DECISIONS.md` (M-10 addendum). `mkdocs.yml` — one nav link to the lab how-to (demo host only) + additive `exclude_docs` line for the conflicting lab README.
- Governance: PACE **D-041** appended to `PACE-DECISION-FRAMEWORK.md` (all four lanes; Result **PROVEN — implementation only; NOT a gate pass**), `MOONSHOT-STATUS.md` written, `ENGINE-DECISIONS.md` addendum appended.
- Handoffs: M-03, M-04, M-08 and this consolidated M-10 written; M-01/M-02/M-05/M-06/M-07/M-09 were already on disk. **Not touched:** canon/corpus/baseline/provenance (78-file manifest byte-identical), gate record, credentials, git, lockfile, generated pages, other packets' deliverables.

## 2. Exact acceptance commands — raw output + EXIT

All commands run 2026-11-29 from `ROOT`, foreground, offline, deterministic; raw stdout/stderr pasted verbatim (long captures noted with their retained path). The compiler is the session-default Python; no background process or server.

### Command 1 — `hux verify-moonshot` (all six lanes, exit 0)

```
$ python3 "$ROOT/scripts/hux.py" verify-moonshot --root "$ROOT" --format text
[hux] verify-moonshot
[hux] report label: NOT PROVEN (offline fixtures)
[hux] step foundry --check-contracts: EXIT=0 expected=0; NOT PROVEN (offline fixtures)
[hux] step challenge registered claim: EXIT=0 expected=0; NOT PROVEN (offline fixtures)
[hux] step prereg p1 skeleton: EXIT=0 expected=0; NOT PROVEN (offline fixtures)
[hux] step simulate seeded fixtures: EXIT=0 expected=0; NOT PROVEN (offline fixtures)
[hux] step capture refuses a synthetic row: EXIT=2 expected=2; NOT PROVEN (offline fixtures)
[hux] step claim-gate refuses an incomplete claim: EXIT=2 expected=2; NOT PROVEN (offline fixtures)
[hux] VERDICT: 6 moonshot lanes exercised (4 exit 0, 2 refusals exit 2); NOT PROVEN (offline fixtures)
EXIT=0
```

(Full 569-line capture at `/tmp/opencode/acc/verify-moonshot.txt`.)

### Command 2 — one-entry-point lane check (all ten lanes reachable)

```
$ python3 "$ROOT/scripts/hux.py" --help
usage: hux.py [-h]
              {doctor,verify,build,status,challenge,verify-engine,verify-moonshot}
One truthful entry point for HUMANUXUI offline checks.
  doctor   verify   build   status   challenge   verify-engine   verify-moonshot
```

`foundry`, `prereg`, `capture`, `claim-gate` and `simulate` are additive dispatch shims in `main()` (unchanged from M-01/M-05/M-07) and were each re-run with the documented exit codes in Command 1. Every lane label carries `NOT PROVEN`.

### Command 3 — `just verify-moonshot` (exit 0, raw tail)

```
$ just --justfile "$ROOT/justfile" verify-moonshot
      "stamp": "SYNTHETIC — NOT HUMAN DATA — NOT A CLAIM"
    }
  ],
  "seed": 20261129,
  "stamp": "NOT PROVEN — synthetic fixture, not human data",
  "verdict": "PLUMBING EXERCISED — NOT PROVEN for any human outcome",
  "version": "0.1.0"
}
HUX verify-moonshot: six opt-in lanes exercised (report label: NOT PROVEN - offline fixtures)
EXIT=0
```

(Full 561-line capture at `/tmp/opencode/acc/just-verify-moonshot.txt`.)

### Command 4 — core `hux verify` unchanged (exit 0)

```
$ python3 "$ROOT/scripts/hux.py" verify
[hux] step just verify: EXIT=0
[hux] step prototype_check.py: EXIT=0
[hux] step just verify-engine: EXIT=0
[hux] step engine-js: node --test: EXIT=0
[hux] step engine-py: python3 -m unittest: EXIT=0
[hux] step hux_privacy.py (clean /tmp fixture) [NOT PROVEN]: EXIT=0
[hux] step hux_outcome.py calm --limit 1 [NOT PROVEN]: EXIT=0
[hux] step validate_tokens.py [NOT PROVEN]: EXIT=0
[hux] step hux_engine.py stats [NOT PROVEN]: EXIT=0
[hux] step hux_sbom.py [NOT PROVEN]: EXIT=0
[hux] step hux_ledger.py --report [NOT PROVEN]: EXIT=0
[hux] step hux_pwa.py --site-dir /tmp/opencode/hux-pwa-fixture --out /tmp/opencode/hux-pwa-out [NOT PROVEN]: EXIT=0
[hux] step hux_energy.py --bytes 1024 [NOT PROVEN]: EXIT=0
[hux] step at_transcript.py (valid /tmp fixture) [NOT PROVEN]: EXIT=0
[hux] step hux_variance.py variance --command python3 -c print(1) [NOT PROVEN]: EXIT=0
[hux] step hux_infer.py infer --check (refusal check) [NOT PROVEN]: EXIT=0
[hux] step hux_content_id.py content-id /tmp fixture [NOT PROVEN]: EXIT=0
[hux] step hux_offline_audit.py --site-dir /tmp/opencode/hux-pages [NOT PROVEN]: EXIT=0
[hux] VERDICT: all invoked checks exited 0; NOT PROVEN (offline fixtures)
EXIT=0
```

Aggregate step-and-verdict trace is **byte-identical** before and after integration: SHA-256 `3912018e80c41beb59b95bbf4ff95f750ba33186e10bcceffde6d0c9fc490f5b` for both runs (no new step entered the aggregate). Full raw output differs only in the Bats test title (count amendment) and per-test millisecond timings; captures: `/tmp/opencode/hux-verify-before.txt` and `/tmp/opencode/acc/hux-verify.txt`.

### Command 5 — Bats meta suite (exit 0)

```
$ bats "$ROOT/tests/verify_meta.bats"
1..17
ok 1 entry point: four core fail-closed verify targets, no skip or hidden workflow
ok 2 gate exits non-zero on a corrupted fixture (twice: no cached false green)
ok 3 negative control: clean fixtures and behaving controls exit zero with expected verdicts
ok 4 ZB-A02 (i): thirty invocable verify targets; aggregate stays offline
ok 5 ZB-A02 (ii): simulated resolver failure exits non-zero twice (no cached green)
ok 6 ZB-A02 (iii): no skip flag in justfile
ok 7 ZB-A02 guard: empty or unset contact and missing resolver fail closed
ok 8 I-3 P08-f04: 'et al.' means ordered prefix, not a permissive author match
ok 9 I-3 P25-f02: a quoted nickname is not harvested as the whole title
ok 10 I-3 surname folding: NFKD, particles and suffixes normalise, errors do not
ok 11 I-3 historic controls still fail closed: E1/E2/E3 tokens and four verdicts
ok 12 I-3 empty in-file author list never passes the 'et al.' prefix rule
ok 13 I-4 fail_input: missing evidence/config.json fails closed without crashing
ok 14 P-3 (i): hux.py has no bypass switch and exposes exactly four subcommands
ok 15 P-3 (ii): missing site directory fails closed in hux verify and verify-site
ok 16 P-3 (iii): corrupted prototype copy fails verify-prototypes twice
ok 17 P-F1: absent node makes prototype_check fail closed (no pass on SKIP)
EXIT=0
```

### Command 6 — validator, real merged map (exit 0) and drift fixture (exit 1, negative control)

```
$ python3 "$ROOT/engine/validate_evidence_map.py" --map "$ROOT/engine/evidence-map.json" --findings "$ROOT/canon/data/findings.jsonl" --rules "$ROOT/engine/python/hux_engine/rules.json"
NOT PROVEN — advisory evidence, not a gate
NOTE: binding-file drift cross-check: ENFORCED against 7 files (95 source entries, 0 drift finding(s))
NOTE: moonshot binding cross-check: ENFORCED against moonshot-patterns.json (23 entries, 0 drift finding(s)); merged section field-for-field, no pattern-role leak into the 29-key core
NOTE: rule-ID cross-check: ENFORCED against engine/python/hux_engine/rules.json (12 rule IDs)
E-06 evidence map OK
version: 0.1.0
label: NOT PROVEN — advisory evidence, not a gate
bindings: 29
finding references checked: 279
rule-ID keys checked: 12
binding files cross-checked: attention-sound.json, wait-recovery.json, wayfinding-locale.json, consent-effect.json, mergeable-state.json, consent-gate-dnt.json, delta-pairing.json
source entries cross-checked: 95
moonshot entries cross-checked: 23
consolidated primitive keys: consentEffect, consentGate, dntSignal, encodeDelta, informationScent, localeReadiness, mergeableState, protectedAttention, recoveryGuarantee, soundBudget, trustedPairing, waitQuality
section 1.1 seeds resolved: 39
verbatim canon fields: confidence/replication_status/audit_verdict/source_provenance
NOT PROVEN — advisory evidence, not a gate
EXIT=0
```

```
$ python3 "$ROOT/engine/validate_evidence_map.py" --map "$ROOT/tools/fixtures/evidence/drift-binding.json" --findings "$ROOT/canon/data/findings.jsonl" --rules "$ROOT/engine/python/hux_engine/rules.json"
ERROR: binding['verifiedCompletion'][0]: confidence not verbatim from canon (entry='LOW', canon='HIGH')
E-06 FAIL: 1 error(s); evidence map NOT ACCEPTED. NOT PROVEN — advisory evidence, not a gate
NOT PROVEN — advisory evidence, not a gate
NOTE: binding-file drift cross-check: ENFORCED against 7 files (95 source entries, 0 drift finding(s))
NOTE: moonshot binding cross-check: ENFORCED against moonshot-patterns.json (23 entries, 0 drift finding(s)); merged section field-for-field, no pattern-role leak into the 29-key core
NOTE: rule-ID cross-check: ENFORCED against engine/python/hux_engine/rules.json (12 rule IDs)
EXIT=1
```

The drift fixture fails for the single intended reason; all 23 moonshot entries, the seven source files and the 39 section 1.1 seeds remain intact.

### Command 7 — SPDX / REUSE (exit 0 on the changed SPDX-bearing files)

```
$ reuse lint-file scripts/hux.py engine/evidence-map.json engine/validate_evidence_map.py tools/fixtures/evidence/drift-binding.json tools/fixtures/evidence/drift-binding.json.license
EXIT=0
```

Whole-tree `reuse lint` still exits 1 on 13 pre-existing, unlicensed JSON fixture/output files (e.g. `tools/fixtures/{foundry,challenge,synthetic}/*.json`, `evidence/{foundry-run,simulate-run}.json`, `HUMANUXUI Vault/.obsidian/graph.json`; `/tmp/opencode/reuse-lint-final.txt`); that is recorded as **NOT PROVEN**, not silently claimed clean. The corpus has zero bad/missing licenses. New handoffs and `MOONSHOT-STATUS.md` carry SPDX headers.

### Command 8 — manifest + provenance (exit 0 / exit 0)

```
$ python3 "$ROOT/scripts/manifest.py" --out /tmp/opencode/hux-corpus-before.sha256
manifest: lines=78 expect=78
EXIT=0
$ python3 "$ROOT/scripts/manifest.py" --out /tmp/opencode/hux-corpus-after.sha256
manifest: lines=78 expect=78
EXIT=0
$ python3 "$ROOT/scripts/provenance_check.py" --before /tmp/opencode/hux-corpus-before.sha256 --after /tmp/opencode/hux-corpus-after.sha256
provenance_check: diff -u /tmp/opencode/hux-corpus-before.sha256 /tmp/opencode/hux-corpus-after.sha256
provenance_check: before_lines=78 after_lines=78
PROVENANCE: PROVEN - before and after are byte-identical (empty diff).
EXIT=0
```

The 78 certified corpus files were not edited.

### Command 9 — strict site build (exit 0)

```
$ python3 -m mkdocs build --strict --site-dir /tmp/opencode/hux-lab-site
INFO    -  Cleaning site directory
INFO    -  Building documentation to directory: /tmp/opencode/hux-lab-site
INFO    -  Doc file 'docs/how-to/run-the-interaction-lab.md' contains a link to 'engine/js/README.md' which is excluded from the built site.
INFO    -  Documentation built in 6.40 seconds
EXIT=0
```

### Command 10 — all ten handoffs exist (exit 0)

```
$ for f in M-01 M-02 M-03 M-04 M-05 M-06 M-07 M-08 M-09 M-10; do test -f "$H/$f-handoff.md" || exit 1; done
EXIT=0
```

All ten M-01…M-10 handoffs exist. SPDX check of the new/SPDX-bearing M-10 artefacts:

```
$ reuse lint-file scripts/hux.py engine/evidence-map.json engine/validate_evidence_map.py tools/fixtures/evidence/drift-binding.json tools/fixtures/evidence/drift-binding.json.license "HUMANUXUI Vault/40-OPERATIONS/MOONSHOT-STATUS.md" "$H/M-03-handoff.md" "$H/M-04-handoff.md" "$H/M-08-handoff.md" "$H/M-10-handoff.md"
/home/nedaktov/.local/lib/python3.12/site-packages/reuse/project.py:332: PendingDeprecationWarning: '.reuse/dep5' is deprecated. You are recommended to instead use REUSE.toml. Use `reuse convert-dep5` to convert.
  warnings.warn(
EXIT=0
```

## 3. Verdict (implementation only)

**PROVEN — implementation only; NOT a gate pass.** Every tool is reachable from the one entry point and from an invocable just target; the merged bindings validate and the drift fails; the aggregate is byte-identical at the step level; the corpus manifest is unchanged; the strict build passes. No gate was run, no human outcome measured, no "wow"/validated/accessible claim made.

## 4. Honest limits

- `verify-moonshot` exercises plumbing only: foundry candidates and simulated rows are hypotheses/fixtures, never results or participants.
- Two refusal targets deliberately exit 2; that exit is the observation, not a softened failure.
- Whole-tree `reuse lint` is not clean (pre-existing); only SPDX-bearing changed files were verified.
- The literal M-08 token grep hits mandated negations; recorded as a spec tension, not a claim.
- GATE-1 is NOT GREEN and GATE-2 is blocked (0/6); any outcome claim still needs both gates, O-01…O-06 and a named non-author sign-off.
- AS-1/AS-2/AS-3 verdicts are advisory; no human certifier was invented.

## 5. Stop-condition status

No stop condition fired: no aggregate change without an ADR (none made), no new workflow YAML, no gate recolour, no push, no corpus edit, no credential, no claim token in a claim field. Construction exception expires 2026-12-13; no renewal is claimed here.

**Dated correction (2026-11-29):** whole-project `reuse lint` now exits 0 (538/538) after fixture sidecars were added. Earlier exit-1 notes are historical snapshots. No gate advanced.
