<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->
<!-- SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors -->

# PUBLISH-RECIPE — strict build and gh-pages push (construction exception, C-07)

> **Recorder:** Code agent C-07 (*packaging gatekeeper* — publish the labels with
> the pages; publish no claim about the work). This file is a **recipe only**.
> No build was run, no git command was executed, no push was made and no
> credential was read, printed or stored by the writing agent.
>
> **Status vocabulary:** a check that cannot run is **NOT PROVEN**, never `PASS`.
> Every command below is `NOT PROVEN` for C-07 until `nedaktov-ops` executes it
> after explicit human confirmation and pastes the raw output. This recipe
> does **not** run a gate and does **not** advance GATE-1 or GATE-2.

---

## 1. Scope note — mandatory reading before any command

Publishing `prototypes/index.md` is **packaging**: it publishes labels and
honest `UNVALIDATED / NOT PROVEN` status strips with the pages. It is **not** a
claim about the work, not validation, not certification and not gate evidence.
GATE-1 remains **NOT GREEN** (0/5 sessions `NOT RUN`; axe-core smoke only) and
GATE-2 remains **blocked (0/6)**. No "wow", "100×", "accessible", "validated"
or conformance claim may be attached to this publication.

**Supervisor scope ruling is required before step 3.** Per
`CONSTRUCTION-PLAN.md` §2 (C-07) and §3.2(vi), the Custom-Recipe Supervisor
must explicitly rule whether publishing the index is in-exception packaging
(allowed) or a prohibited "claim about the work" (out of scope). If the ruling
is **out**, fall to the PACE **Alternate** lane (`D-039`): hold a guardrail-only
index in the vault, publish **nothing**, and require a new owner decision. AI
supervisor/reviewer output is advisory only and is never an approval.

## 2. Pinned stack

MkDocs NG **1.11.3** + NG Material **9.8.2** (pinned in `mkdocs.yml` →
`extra.pinned_versions` and `evidence/build-strict.md`). Site URL:
`https://nedaktov-ops.github.io/HUMANUXUI/`. The `gh-pages` branch holds
**site files only** (`OWNER-DECISIONS.md` §1 row 5); no code, tests, vault,
scripts or sidecars. Exclusions stay untouched: `/scripts/`, `/tools/`,
`/HUMANUXUI Vault/`, `/invention/`, `/tests/`, `/fixtures/`, `LICENSES`,
`*.license` (and the other patterns in `mkdocs.yml` → `exclude_docs`).

## 3. Exact commands — executed only by `nedaktov-ops` after human confirmation

### Step 1 — strict build (exit 0 required)

```sh
python3 -m mkdocs build --strict --site-dir /tmp/hux-site
```

Record the exit code, MkDocs version and built-page count. Do not proceed on a
non-zero exit.

### Step 2 — zero-rewrite proof (78 → 78, empty diff required)

```sh
python3 scripts/manifest.py --out /tmp/hux-c-current.sha256
diff -u evidence/baseline-current.sha256 /tmp/hux-c-current.sha256
```

The diff must be empty with exit 0 (`78` lines before and after). An empty diff
is the proof that the 78 certified corpus files were not rewritten; never
assert it. Paste both raw outputs.

### Step 3 — push site files only to `gh-pages`

Only after the supervisor scope ruling in §1 is in-exception, human
confirmation is given, and steps 1–2 are pasted as passing. Use an isolated
worktree so the main working tree is untouched. No agent handles a credential;
the operator uses their own authenticated git session.

```sh
cd /home/nedaktov/Desktop/HUMANUXUI
git worktree add --detach /tmp/hux-gh-pages gh-pages
rsync -a --delete --exclude='.git' /tmp/hux-site/ /tmp/hux-gh-pages/
cd /tmp/hux-gh-pages
git add -A
git commit -m "docs: publish strict build (unvalidated prototypes index)"
git push origin HEAD:gh-pages
cd /home/nedaktov/Desktop/HUMANUXUI
git worktree remove --force /tmp/hux-gh-pages
```

`--exclude='.git'` protects the worktree's git metadata during `--delete`.
Verify the remote branch contains site files only (no code/tests/vault/scripts/
sidecars). Paste the raw `git push` and post-push tree output; a failed push is
recorded as failed, never hidden.

## 4. Boundary after publication

Publication is a hosting fact, not a gate. The six artefacts remain
`UNVALIDATED PROTOTYPE — NOT A CLAIM` / `NOT PROVEN` until a separate,
gate-backed programme validates or kills them. No measurement, session, score,
badge or claim runs here.

Cost: 0. Trade-off: packaging labels with the pages improves discoverability without implying validity. No remuneration offered. No credential touched. No measurement run.
