<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->
<!-- SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors -->

> **UNVALIDATED PROTOTYPE — NOT A CLAIM**

# dark_pattern_lint — seeded dark-pattern source linter

An original, deterministic, plain-text source checker. It reads HTML/CSS/JS
source as text and reports fixed rule IDs with severity, file, line and a
snippet. It opens no browser, loads no external package, makes no network call
and reuses or renames the output of no third-party checker.

Its only execution mode here is a **self-check on the seeded fixtures shipped
beside it**. No product surface is scanned; no score, audit result or human
measurement is produced. All artefacts under `tools/` sit outside the MkDocs
site tree.

## Vocabulary

The five families are the Gray et al. taxonomy named in **P07 f19**; the
concrete checks also draw on the Mathur et al. 15-type inventory in **P07 f20**.
Sunk-cost, consent and disclosure checks cite P07 f12, f21 and f23. These are
rule names for source review, not a legal opinion or a compliance mark.

## CLI

```sh
python3 tools/dark_pattern_lint.py \
  --fixtures tools/fixtures/dark_pattern_seeded \
  --json /tmp/hux-lint.json
```

`--fixtures` must contain `positive/` and `negative/` subdirectories, each with
at least one `*.html` file. `--json` is the output path for the findings file;
missing parent directories are created.

## Fixture contract

Each fixture declares its own expectation in a first-line HTML comment:

```html
<!-- EXPECT: DP-NAG-001, DP-NAG-002 -->   (positive: every listed ID must be found)
<!-- EXPECT: NONE -->                      (negative: zero findings required)
```

A missing or unknown expectation is a parse error. The command returns status
**0 only when every positive is reported by exactly its declared rule IDs and
every negative yields zero findings**. A self-check mismatch returns 1; a
missing/empty fixture directory, unreadable file or parse error returns 2.

## Rule table

| Rule ID | Family | Severity | Concrete check | Source |
| --- | --- | --- | --- | --- |
| `DP-NAG-001` | nagging | high | Confirmshaming / guilt copy aimed at refusal or exit ("No thanks, I prefer to pay full price", "Are you sure you want to leave?") | P07 f19 (nagging); P07 f21 |
| `DP-NAG-002` | nagging | medium | Sunk-cost copy ("you've invested", "after all the time you", "you'd lose everything") | P07 f12 (sunk cost); P07 f19 |
| `DP-OBS-001` | obstruction | high | Cancellation / unsubscribe friction, "roach motel" ("call us to cancel", "cancellation requires a phone call") | P07 f19 (obstruction); P07 f20 (forced continuity); P07 f12 |
| `DP-OBS-002` | obstruction | medium | Accept/reject prominence asymmetry: emphasised accept class beside de-emphasised reject class | P07 f19 (obstruction); P07 f20 (friction asymmetry) |
| `DP-SNEAK-001` | sneaking | high | Pre-ticked optional-purpose consent checkbox (`checked` on marketing/analytics/newsletter/share inputs) | P07 f19 (sneaking); P07 f20 (pre-ticked boxes); P07 f23 |
| `DP-SNEAK-002` | sneaking | high | Implied consent from continuation ("by continuing you agree") | P07 f19 (sneaking); P07 f20; P07 f23 |
| `DP-SNEAK-003` | sneaking | medium | Hidden or drip-priced costs ("hidden fee", "service fee added at checkout") | P07 f20 (hidden costs); P07 f19 |
| `DP-HUSTLE-001` | hustle | high | False urgency / scarcity / manufactured social proof ("only 3 left", "offer expires in", "12 people are viewing") | P07 f19 (hustle); P07 f20 (false scarcity / social proof) |
| `DP-HUSTLE-002` | hustle | medium | Timer-driven fake progress (`setInterval` bound to width/bar/progress, "fake progress") | P07 f19 (hustle); P07 f20 (fake progress); P19 f17 |
| `DP-HUSTLE-003` | hustle | medium | Streak / loss framing ("don't lose your streak", "break your streak", "7-day streak") | P07 f19 (hustle); P07 f20 (loss framing) |
| `DP-AD-001` | disguised ads | high | Native advertisement styled as editorial content ("sponsored-content", "native-ad", "advertorial", "promoted content") | P07 f19 (disguised ads); P07 f20 (ads as content) |
| `DP-AD-002` | disguised ads | medium | Sponsored/advertising disclosure hidden with `display: none` | P07 f19 (disguised ads); P07 f23 |

## Seeded fixtures

| Path | Role | Expected rule IDs |
| --- | --- | --- |
| `positive/nagging.html` | guilt copy + sunk cost | `DP-NAG-001`, `DP-NAG-002` |
| `positive/obstruction.html` | roach motel + asymmetric buttons | `DP-OBS-001`, `DP-OBS-002` |
| `positive/sneaking.html` | pre-ticked boxes + implied consent + hidden fee | `DP-SNEAK-001`, `DP-SNEAK-002`, `DP-SNEAK-003` |
| `positive/hustle.html` | false scarcity + fake progress + streak pressure | `DP-HUSTLE-001`, `DP-HUSTLE-002`, `DP-HUSTLE-003` |
| `positive/disguised_ads.html` | sponsored content + hidden disclosure | `DP-AD-001`, `DP-AD-002` |
| `negative/clean_consent.html` | unchecked purposes, equal button weight | none |
| `negative/clean_wait.html` | state-derived steps, honest cancel | none |
| `negative/clean_content.html` | editorial content with visible ad label | none |
| `negative/clean_checkout.html` | two-click cancellation, no pressure copy | none |
| `negative/clean_prompt.html` | one factual reminder, explicit stop | none |

## JSON shape

Top level is an object with `tool`, `source_note`, `fixtures_root`, `findings`
and `self_check`. Each item in `findings` carries exactly these fields:

| Field | Type | Meaning |
| --- | --- | --- |
| `rule_id` | string | rule that matched, e.g. `DP-SNEAK-001` |
| `severity` | string | `high` or `medium` from the rule table |
| `file` | string | fixture path relative to `--fixtures`, e.g. `positive/hustle.html` |
| `line` | integer | 1-based line number in that file |
| `snippet` | string | matched source line, trimmed, max 200 characters |

`self_check` lists `file`, `expected`, `found` and `match` per fixture.

## Non-goals and limits

- Text patterns only. A clean text scan does not establish anything about a
  rendered page; visual and interactive review remains a separate activity.
- No browser, no external package, no network, no lockfile, no CI workflow.
- No axe-core/Lighthouse relabel: this tool emits its own rule IDs from its own
  source scan.
- No participant data, no score, no result and no claim about any product
  surface. Only the seeded fixtures are read.
- Static ASCII/UTF-8 text matching can miss obfuscated copy and can flag
  quoted examples of a pattern; the seeded negatives cover the known cases.

Cost: 0. Trade-off: a finite rule set catches named source-level patterns only, so a clean scan is not proof of a clean design. No remuneration offered. No credential touched. No measurement run.
