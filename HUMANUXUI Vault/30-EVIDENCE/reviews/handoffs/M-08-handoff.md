<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->
<!-- SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors -->
<!-- Trace: HUX-BUILD-M-08-20261129 -->

# M-08 handoff — docs and findability for the lab

> **Agent ID:** CODE AGENT M-10 (*single-surface integrator + record keeper*, recording the M-08 surface). **Packet:** `MOONSHOT-BUILD-PLAN.md` §M-08.
> **Date:** 2026-11-29 (re-run by M-10). **Root:** `/home/nedaktov/Desktop/HUMANUXUI`. **Cost: 0.**
> **Report label:** NOT PROVEN — advisory, not a validated outcome.
> **Gates unchanged:** GATE-0 GREEN (caveated), GATE-1 NOT GREEN, GATE-2 blocked (0/6). No gate was run, advanced or claimed.

## 1. Deliverables (named paths, present)

- `engine/js/README.md` — one-import surface documents all 17 arms, `bootHux`, `data-hux-*`, adapters, storage contract and the control-arm rule.
- `docs/how-to/run-the-interaction-lab.md` — findable how-to with a copyable snippet and the prototype stamp; no measurement, outcome or claim.
- `mkdocs.yml` — **one** nav entry linking the how-to as a demo host only (line 107), plus an explicit `exclude_docs` line for `labs/interaction-lab/README.md` (added by M-10 so `mkdocs build --strict` no longer aborts on the README/`index.html` URL conflict). No generated page was hand-edited.
- This handoff. **Not touched:** corpus/canon/baseline/provenance, `docs/generated/*`, gate record, other packets' files; no analytics, no gate claim.

## 2. Exact acceptance commands — raw output + EXIT

### Commands 1–2 — import surface discoverable (exit 0)

```
$ grep -F 'bootHux' "$ROOT/engine/js/README.md"
import { bootHux, STAMP } from './engine/js/hux.js';
// hux.js re-exports the barrel, the DOM mount adapters, bootHux and STAMP.
bootHux();
## Declarative use: `bootHux()` and `data-hux-*`
`bootHux()` mounts every `[data-hux]` host under a root. There is no DOM access
bootHux();
const api = bootHux(document.getElementById('lab-root'));
bootHux(root, options);
bootHux({ root, adapters, write, readBack, report, onDone, onDecision,
bootHux();                       // resolves globalThis.document at call time
  resolves, `bootHux` throws `TypeError('bootHux requires a root with querySelectorAll')`.
  optional: pass it through `bootHux({ storage })` or call it directly and hand
EXIT=0
```

```
$ grep -F 'data-hux-control' "$ROOT/engine/js/README.md"
| `data-hux-control="true"` | Mounts that behaviour's labelled negative-control arm. Absent/false by default. Also accepts `1`, `yes` or an empty value. |
`data-hux-control="true"` (or `control: true`) is explicitly set.
EXIT=0
```

### Command 3 — strict build (exit 0 after the additive exclude line)

```
$ python3 -m mkdocs build --strict --site-dir /tmp/opencode/hux-lab-site
INFO    -  Cleaning site directory
INFO    -  Building documentation to directory: /tmp/opencode/hux-lab-site
INFO    -  Doc file 'docs/how-to/run-the-interaction-lab.md' contains a link to 'engine/js/README.md' which is excluded from the built site.
INFO    -  Documentation built in 6.40 seconds
EXIT=0
```

(The pinned Material-for-MkDocs end-of-life banner precedes the INFO lines; it is not a warning counted by strict mode.)

### Command 4 — banned tokens in the how-to (honest result)

```
$ grep -R -nE 'validated|wow|100×|accessible' "$ROOT/docs/how-to/run-the-interaction-lab.md"
7:> **UNVALIDATED PROTOTYPE — NOT A CLAIM.** `NOT PROVEN — advisory, not a validated outcome`.
8:> **No measurement, no validated claim.** The lab is a static inspection surface, not a
23:`NOT PROVEN — advisory, not a validated outcome`.
92:- **No measurement, no validated claim.** There is no participant, seat, session,
96:- No "wow", 100× or conformance claim is made. No page here claims to be accessible.
100:Trace: HUX-BUILD-M-08-20261129 · `NOT PROVEN — advisory, not a validated outcome`.
EXIT=0
```

**Honest note:** the literal grep is **not** empty, so the packet's "returns no lines" expectation is not met as written. Every hit is a mandated disclaimer or a negation — the fixed lab stamp `NOT PROVEN — advisory, not a validated outcome` (§1.3) and explicit "No … claim" sentences. There is **no positive claim token** in the document. This is recorded as a spec tension with the mandated stamp, **not** as a green result and **not** as a claim; no text was edited to game the grep.

### Command 5 — nav link present (exit 0)

```
$ grep -n 'run-the-interaction-lab' "$ROOT/mkdocs.yml"
107:  - Run the interaction lab (demo host only): docs/how-to/run-the-interaction-lab.md
EXIT=0
```

## 3. Verdict (implementation only)

**PROVEN — implementation only; NOT a gate pass.** The import surface is discoverable, the copyable how-to is linked in nav, and the strict build exits 0. The site is a **demo host only**; a linked page is residue, not the deliverable and not evidence.

## 4. Honest limits

- The literal token grep hits disclaimer text; no positive `wow`/validated/accessible claim exists, but the grep expectation itself is NOT PROVEN as written.
- The excluded `engine/js/README.md` link is reported as INFO by MkDocs; the import surface is read from disk, not presented as a site feature.
- No measurement, participant, sign-off or conformance result; the nav change adds no gate progress.

## 5. Stop-condition status

No stop condition fired: no `docs/generated/` edit, no gate claim in docs, strict build exits 0. GATE truth unchanged; no corpus edit, credential or git command.
