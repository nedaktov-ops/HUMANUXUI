<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->
<!-- SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors -->
<!-- Trace: HUX-BUILD-M-03-20261129 -->

# M-03 handoff — runnable interaction lab using the 17 primitives and runtime

> **Agent ID:** CODE AGENT M-10 (*single-surface integrator + record keeper*, recording the M-03 surface). **Packet:** `MOONSHOT-BUILD-PLAN.md` §M-03.
> **Date:** 2026-11-29 (re-run by M-10). **Root:** `/home/nedaktov/Desktop/HUMANUXUI`. **Cost: 0.**
> **Report label:** NOT PROVEN — advisory, not a validated outcome.
> **Gates unchanged:** GATE-0 GREEN (caveated), GATE-1 NOT GREEN, GATE-2 blocked (0/6). No gate was run, advanced or claimed.

## 1. Deliverables (named paths, present)

- `labs/interaction-lab/index.html`, `lab.js`, `lab.css`, `README.md`, `package.json` — zero-dependency static host; `bootHux` + `STAMP` imported from `../../engine/js/runtime.js`, 17 default arms from the barrel, controls imported only from individual primitive files behind `data-hux-control="true"`.
- `labs/interaction-lab/tests/lab.test.mjs` — six fail-closed DOM-harness checks (banner/stamp, 17 mounts + 17 inert control hosts, no network, import-not-copy, reduced motion, explicit control mount).
- This handoff. **Not touched:** corpus/canon/baseline/provenance, gate record, other packets' files; no git, credential, network, measurement or claim.

## 2. Exact acceptance commands — raw output + EXIT

All commands run on 2026-11-29 from `ROOT`, foreground, offline, session-default Node. Raw stdout/stderr pasted verbatim; the long Engine JS run is pasted as its raw summary tail (114 named checks, 0 fail) to keep the handoff readable — the complete 124-line capture is retained at `/tmp/opencode/acc/node-engine-tests.txt`.

### Command 1 — JS Engine suite (exit 0)

```
$ node --test "$ROOT/engine/tests/js/*.test.mjs"
✔ waitQuality default: objective latency and retrospective rating are separate records (2.782424ms)
✔ waitQuality default: rating is asked only after completion (0.530885ms)
✔ waitQuality is deterministic and rejects malformed inputs safely (3.076275ms)
✔ waitQuality negative arm fakes progress and asks early; default does neither (0.571105ms)
ℹ tests 114
ℹ suites 0
ℹ pass 114
ℹ fail 0
ℹ cancelled 0
ℹ skipped 0
ℹ todo 0
ℹ duration_ms 766.022279
EXIT=0
```

### Command 2 — lab suite (exit 0)

```
$ node --test "$ROOT/labs/interaction-lab/tests/lab.test.mjs"
✔ shipped page carries banner, stamp, all 17 default mounts and 17 inert control hosts (3.219602ms)
✔ page is offline and local: no network calls, URLs, analytics or remote assets (0.774155ms)
✔ lab.js imports bootHux and STAMP from the runtime and reimplements nothing (1.139416ms)
✔ index.html boots 17 default arms with stamps and no claim tokens (39.964502ms)
✔ pref-reduced-motion is honoured and sets no inline transition (4.865278ms)
✔ lab.js mounts the negative-control arm only after an explicit click (11.031253ms)
ℹ tests 6
ℹ suites 0
ℹ pass 6
ℹ fail 0
ℹ cancelled 0
ℹ skipped 0
ℹ todo 0
ℹ duration_ms 186.99616
EXIT=0
```

### Command 3 — no network call in lab JS (no findings, exit 1 recorded as clean)

```
$ grep -R -nE 'fetch\(|https?://' "$ROOT/labs/interaction-lab" --include='*.js'
EXIT=1
```

Exit 1 is the expected "no lines" result for a search, recorded as **no findings**, not as a lab failure. No background process or server was started.

### Command 4 — declarative mount count (exit 0)

```
$ grep -c 'data-hux-' "$ROOT/labs/interaction-lab/index.html"
35
EXIT=0
```

35 `data-hux-` attributes on the page (≥17 distinct default mounts plus the stamp and inert control hosts), satisfying the ≥17 requirement.

## 3. Verdict (implementation only)

**PROVEN — implementation only; NOT a gate pass.** Both suites exit 0; all 17 default arms mount through `bootHux`, no control arm is active by default, and no network call exists in lab JS. This proves plumbing, **not** any human outcome, impressiveness or accessibility.

## 4. Honest limits

- The lab is a static inspection surface: no participant, seat, session, measurement, score or sign-off. It is not a validated interface and makes no accessibility claim.
- Control arms are inert until explicitly clicked; the test detects absence by default, not user behaviour.
- Node per-test millisecond timings are nondeterministic; only counts and exit codes are evidence.
- Site linking is packaging only; the lab is the product and the site is a demo host.

## 5. Stop-condition status

No stop condition fired: no primitive body copied into the lab, no network call, no control mounted by default, no outcome wording. GATE truth unchanged. No corpus edit, credential or git command.
