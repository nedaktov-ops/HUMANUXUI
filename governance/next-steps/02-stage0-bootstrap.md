# NEXT-STEP N02 — Stage 0 Bootstrap Specification

**Role:** NEXT-STEP AGENT N02 (bootstrap architect).
**Status:** Specification — ready to execute; no repository has been created yet.
**Date:** 2026-11-29.
**Scope:** the *exact* first-commit repository skeleton for HUMANUXUI, derived from the ADR. No framework, no premature tooling.
**Authority chain:** `HUMANUXUI Vision.md` (founding constant) → `future-stack/reviews/RECONCILIATION-ADR.md` v1.0 (sole authoritative build plan) → `governance/JOHARI-ANALYSIS.md` P0 → this document → `docs/decisions/ADR-0000.md` (to be created).

---

## 0. What this document is, and is not

- It is a **commit-level specification**: after it is executed, one `git` repository exists whose first commit contains the 78 certified corpus files **byte-for-byte unchanged** plus the minimum governance files that make the project an open-source repo.
- It is **not** a build plan for Stage 1+, not an implementation of the evidence gate, and not a licence-compliance certification.
- It **does not re-decide** anything the ADR already settled. Where the ADR is silent, §7 records the decision that must be made before the commands in §5 are run.

### Inputs read (provenance)

| Input | What it fixed for this document |
| --- | --- |
| `HUMANUXUI/HUMANUXUI Vision.md` | Open-source GitHub repo; human-first; anti-surveillance; local control; reversibility; no recycled recipes; "holy shit" bar; technology serves humans, never the reverse (tie-breaker). |
| `HUMANUXUI/governance/JOHARI-ANALYSIS.md` | P0 "execute Stage 0 now, nothing else before this"; the 78-file inventory; licence split; DCO 1.1; no git/CI/site today; REUSE tags would break "unchanged" if applied now. |
| `RECONCILIATION-ADR.md` §D1 Stage 0, §D2 C-01/C-02/C-07, §D3, §D4, §Compliance | Stored formats, licence classes, DCO/no-CLA, GitHub primary + Codeberg git mirror + Forgejo exit, bootstrap sequence, MkDocs NG decided-but-not-installed, banned classes, "no code/CI/backend at Stage 0". |

### The "78 files" — operational definition

The certified corpus is exactly these 78 files, counted from the tree on 2026-11-29:

| Group | Files | Content |
| --- | ---: | --- |
| Root | 2 | `HUMANUXUI Vision.md`, `HUMANUXUI Vision.docx` |
| `research/` | 15 | master plan, 10 path files, master table, 2 audits, final report |
| `psychology-research/` | 30 | 25 domain files (mixed `Pnn`/`pnn`/`psy-`/`12-` names), 2 audits, spec, supervisor, final report |
| `future-stack/` | 31 | spec, `fs-01…fs-26`, 3 review files, decision report |
| **Total** | **78** | **committed unchanged in the first commit** |

`governance/` (`JOHARI-ANALYSIS.md`, `next-steps/*.md`) is a **governance overlay created after that inventory**; it is not one of the 78 and is treated separately in §7-D4.

> **Note on the ADR's wording.** §D1 says "commit both corpora unchanged". Operationally that means all 78 files above — `future-stack/` is included. Do not read "both" as "two directories" and leave the stack research out.

---

## 1. Decisions already fixed — do not re-litigate

| Decision | Source | Stage 0 consequence |
| --- | --- | --- |
| CommonMark 0.31.2 + GFM 0.29 pipe tables, **no vendor extensions in stored files** | ADR §D1 | Do not add YAML frontmatter, MDX, or attributes to any corpus file. |
| JSON Schema 2020-12 contracts | ADR §D1 | No schema files created at Stage 0 (no contracts to express yet). |
| MADR 4.0.0 ADRs in `docs/decisions/` | ADR §D1 | ADR-0000 lives at `docs/decisions/ADR-0000.md`, not at root. |
| Code Apache-2.0 **or** MIT; prose CC BY-SA-4.0; data CC0-1.0 | ADR §D1, Johari P0.1 | `LICENSES/` carries four SPDX texts; root `LICENSE` is a policy map. |
| DCO 1.1, **no CLA** | ADR §D1, Johari P0.1 | `git commit -s`; CONTRIBUTING states the DCO and rejects CLAs. |
| REUSE spec 3.3 / CLI 6.3.0 | ADR §D1, C-07 | **Decision recorded now; CLI installed and corpus tagged later** (§6, §10). |
| GitHub primary, Actions substrate; Codeberg `git push --mirror` only; Forgejo exit | ADR §D1, C-02 | First commit is local; remote wiring is Stage 1. "Canonical" recorded in ADR-0000/0001 (§7-D3). |
| MkDocs NG 1.11.3 + NG Material 9.8.2 | ADR §D1, C-01 | **Decided, not installed.** No `mkdocs.yml` at Stage 0. |
| No framework, site generator, backend or database before bootstrap exists | ADR §D1, §Compliance | Hard exclusion — §6. |
| Evidence over assertion; no self-certification | ADR §Compliance, Johari | README/AGENTS state sampled scores with date + sample size; never a bare "certified". |

---

## 2. Exact directory/file layout after Stage 0

```text
HUMANUXUI/                                ← git repo root, branch main
├── .gitignore                            NEW  config, SPDX: CC0-1.0
├── AGENTS.md                             NEW  prose, SPDX: CC-BY-SA-4.0
├── CONTRIBUTING.md                       NEW  prose, SPDX: CC-BY-SA-4.0  (DCO 1.1)
├── LICENSE                               NEW  prose policy map, SPDX: CC-BY-SA-4.0
├── LICENSES/                             NEW  canonical SPDX texts (verbatim)
│   ├── Apache-2.0.txt
│   ├── MIT.txt
│   ├── CC-BY-SA-4.0.txt
│   └── CC0-1.0.txt
├── README.md                             NEW  prose, SPDX: CC-BY-SA-4.0
├── SECURITY.md                           NEW  prose, SPDX: CC-BY-SA-4.0
├── HUMANUXUI Vision.md                   UNCHANGED  (1 of 78)
├── HUMANUXUI Vision.docx                 UNCHANGED  (2 of 78)
├── docs/
│   └── decisions/
│       └── ADR-0000.md                   NEW  prose, SPDX: CC-BY-SA-4.0 (MADR 4.0.0)
├── research/                             15 files, UNCHANGED  (3–17 of 78)
│   ├── 00-master-plan.md
│   ├── FINAL-REPORT.md
│   ├── MASTER-RESEARCH-TABLE.md
│   ├── paths-01-05.md … paths-46-50.md   (10 files)
│   ├── supervisor-audit.md
│   └── supervisor-reaudit.md
├── psychology-research/                  30 files, UNCHANGED  (18–47 of 78)
│   ├── 00-spec.md
│   ├── P02…P25 + p16 + P01-cognitive-architecture + PP12-neurodiversity.md   (23 files, names NOT normalised)
│   ├── auditor-recertification.md
│   ├── auditor-verification.md
│   ├── supervisor-monitoring.md
│   └── PSYCHOLOGY-FINAL-REPORT.md
├── future-stack/                         31 files, UNCHANGED  (48–78 of 78)
│   ├── 00-spec.md
│   ├── research/fs-01.md … fs-26.md      (26 files)
│   ├── reviews/RECONCILIATION-ADR.md      ← sole authoritative build plan
│   ├── reviews/reviewer-consistency.md
│   ├── reviews/supervisor-vision-check.md
│   └── STACK-DECISION-REPORT.md
└── governance/                           OVERLAY, added by the governance programme
    ├── JOHARI-ANALYSIS.md
    └── next-steps/
        ├── 02-stage0-bootstrap.md         ← this document
        └── … (other NEXT-STEP outputs present at execution time)
```

**File accounting after the first commit:** 78 unchanged corpus + 11 new bootstrap files (`.gitignore`, `AGENTS.md`, `CONTRIBUTING.md`, `LICENSE`, 4 × `LICENSES/*.txt`, `README.md`, `SECURITY.md`, `docs/decisions/ADR-0000.md`) + the governance overlay files present on disk. Verify with a *computed* expected count (§9), not a hard-coded one, because the NEXT-STEP set is still being written.

**Deliberately absent at Stage 0:** `.git/` internals aside — no `package.json`, `node_modules/`, `tsconfig.json`, `mkdocs.yml`, `.github/workflows/`, `.env`, `justfile`, lockfiles, `site/`, `dist/`, `.gitattributes`.

---

## 3. Content outlines — concrete, not aspirational

<!-- REUSE-IgnoreStart -->
Every new Markdown file begins with an SPDX comment as its **first line**, e.g. `<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->`. Canonical licence texts in `LICENSES/` are verbatim SPDX texts and carry no added header. No SPDX tag is added to any of the 78 corpus files at Stage 0 (§10-T1).
<!-- REUSE-IgnoreEnd -->

### 3.1 `README.md` — the front door

Must contain, in this order:

1. **Title + one-paragraph purpose** lifted from the Vision (lines 10–18): better human–internet interaction; best practices in UX/UI; open source; "no recycled recipes"; 100× improvement; technology as servant. Quote line 14's "open source GitHub repo" verbatim in substance.
2. **Status banner, honest:** `Stage 0 — repository skeleton only. No code, no site, no CI, no backend. Certification scores below are sampled judgements, with date and sample size; unsampled rows are not re-audited.`
3. **The three certified corpora** as a table with counts and the exact published scores: research 1,566 entries @ 96.4% / 0 FAIL; psychology 627 findings @ 154/154; future-stack 457 recommendations @ 315 HIGH / 129 MEDIUM / 13 LOW, CERTIFIED after 22 conflicts closed.
4. **Builder's entry point (load-bearing sentence):** `The sole authoritative build plan is future-stack/reviews/RECONCILIATION-ADR.md. The files future-stack/research/fs-01.md … fs-26.md are EVIDENCE, not instructions; where they conflict, the ADR wins.` This satisfies Johari P0.2.
5. **Stage map:** Stage 0 bootstrap (done) → Stage 1 evidence gate (`just verify`, not built) → Stage 2 trigger-earned layers. State the named triggers briefly; do not describe them as planned work with dates.
6. **Licence summary:** code `Apache-2.0 OR MIT`; prose `CC BY-SA-4.0`; data `CC0-1.0`; DCO 1.1, no CLA; link to `LICENSE` and `LICENSES/`.
7. **Principles:** human-first, anti-surveillance, local control, reversible, open source at every layer; link to Vision and `governance/JOHARI-ANALYSIS.md`.
8. **Contributing / security / decisions links** to `CONTRIBUTING.md`, `SECURITY.md`, `docs/decisions/`.

### 3.2 `LICENSE` + `LICENSES/` — policy, not a single blob

`LICENSE` is a short policy map, not a substitute for the texts:

- Table: file class → SPDX ID → where it applies (source code / docs & prose / data tables & corpora) → canonical text path in `LICENSES/`.
- Statement that **per-file SPDX tags govern** where present, and that this file is the human-readable summary.
- DCO 1.1 / no-CLA sentence pointing to CONTRIBUTING.
- Honest gap note: `The 78 certified corpus files are committed unchanged and therefore untagged at Stage 0; REUSE tagging is a separately verified Stage-1 commit.` (§10-T1).
- `LICENSES/` contains exactly four verbatim SPDX texts: `Apache-2.0.txt`, `MIT.txt`, `CC-BY-SA-4.0.txt`, `CC0-1.0.txt`. Do not hand-write them; fetch from the SPDX license-list-data canonical texts (§5 step 4).

### 3.3 `CONTRIBUTING.md` — DCO 1.1 and the anti-drift rules

Required sections:

1. **Developer Certificate of Origin 1.1** — include the DCO 1.1 certificate text (or its full text by reference to `https://developercertificate.org/` plus the operative clauses), followed by: `Every commit MUST carry Signed-off-by: Real Name <email> (git commit -s). No CLA will be required or accepted.`
2. **Authority rule:** `Before building, read RECONCILIATION-ADR.md v1.0 only. Do not treat fs-*.md as instructions. Amendments follow the ADR's five-step procedure; version-only snapshot skew is not evidence of change in kind.`
3. **Immutability rule for Stage 0:** `Do not rewrite, frontmatter-add to, rename or normalise any of the 78 corpus files in the bootstrap commit.` Filename normalisation and master-table regeneration are follow-up commits with their own verification (§6).
4. **Banned classes (ADR §D4), short table:** no CLA/copyright assignment; no CC BY-SA on code, SSPL/Elastic/BUSL, AGPL-by-default; no Vercel Hobby / GA4 / adtech / session replay / keypress logging / cookie walls; no hosted AI as primary inference, no autonomous write-access agents, no Copilot-style manuscript egress; no proprietary docs/search/analytics SaaS as the only path; no `llms.txt` treated as a standard; no self-certification or HTTP-200-as-live.
5. **Evidence over assertion:** independent re-auditor who is not the author; negative controls; publish score + date + sample size + "unsampled not re-audited".
6. **Setup pointer:** Stage-1 tooling (`just`, `mise`, REUSE CLI 6.3.0) is described as *future*, not a prerequisite to contribute documentation today.

### 3.4 `SECURITY.md` — honest, no theatre

1. **Supported versions:** `Stage 0 has no released software; no supported-version matrix yet. This section is updated at first publication.` Do not fabricate an SLA.
2. **Reporting:** private disclosure via GitHub Security Advisories / private vulnerability reporting on the primary forge; never open a public issue for an unpatched vulnerability. State that the repo is GitHub-primary with a Codeberg git mirror so reporters know where to aim.
3. **Response commitment:** a truthful, modest commitment (e.g. "acknowledge within a working week; no fix until independently verified") — not a made-up 24-hour promise.
4. **Scope note:** the current asset is documentation/corpora; the main risks are supply-chain and link/ licence decay, not a running service.
5. **Tooling boundary:** no SAST/SCA service that uploads the corpus to a vendor at Stage 0 (ADR §D3 Copilot substitution, §D4). Security tooling arrives Stage 1 with pinned, local-first tools.

### 3.5 `AGENTS.md` — instructions to AI agents in the repo

1. **Read first, in order:** Vision → `RECONCILIATION-ADR.md` → `docs/decisions/` → this file. `fs-*.md` are evidence only.
2. **Tie-breaker rule:** when a decision is ambiguous, choose the option that is open source at every layer, human-first, anti-surveillance, local-first and reversible; never the more fashionable one.
3. **Stage-0 freeze:** do not add a framework, generator, backend, analytics, CI workflow or lockfile; do not modify any of the 78 corpus files; do not apply SPDX tags to them in this commit.
4. **Dependency direction:** authoritative plan → evidence → code (when code exists). Never let a tool's default redefine the plan.
5. **Format rules:** CommonMark + GFM pipe tables, no vendor extensions in stored files; MADR 4.0.0 in `docs/decisions/`; JSON Schema 2020-12 when contracts exist.
6. **Commit rule:** `git commit -s`, DCO 1.1, no CLA; no self-certification; evidence with date + sample size.
7. **Banned known traps** (short list mirroring CONTRIBUTING §4) and the instruction to stop and ask when a requested tool falls in a banned class or an ADR §D4 row.

### 3.6 `docs/decisions/ADR-0000.md` — MADR 4.0.0, first decision record

Use the MADR 4.0.0 skeleton exactly:

- **Title:** `ADR-0000: Bootstrap HUMANUXUI as an open-source repo and adopt the reconciled ADR as the sole build plan`
- **Status:** `Accepted — 2026-11-29. Supersedes none. Amendments only via RECONCILIATION-ADR.md §Amendment procedure.`
- **Context and Problem Statement:** 78 certified files, three corpora, one reconciled stack, zero repo/CI/code; Vision's constants; no provenance or rollback today.
- **Decision Drivers:** open source at every layer; human-first; anti-surveillance; reversible; no recycled recipe; evidence over assertion; smallest reversible first commit.
- **Considered Options:** (a) bootstrap-and-freeze (chosen); (b) build the MkDocs site first (rejected — corpus-blind frontmatter codemod, C-01); (c) generate repo from a framework template (rejected — recycled recipe); (d) Codeberg-canonical (rejected — C-02).
- **Decision Outcome / Chosen option:** record the Stage-0 decisions as one block — stored formats; licence classes; DCO/no-CLA; GitHub primary + Codeberg mirror + Forgejo exit; 78 files unchanged; MkDocs NG **decided but not installed**; no framework/CI/backend/analytics; canonicality recorded per §7-D3.
- **Positive Consequences:** provenance and rollback exist; one build plan; reversible exit ramps preserved; no hyped tool adopted without evidence.
- **Negative Consequences:** no site/search on day one; REUSE tagging and filename normalisation are knowingly postponed; MkDocs NG bus factor 1 accepted (Hugo escape hatch kept).
- **Pros and Cons of the Options** table, then **Links** to Vision, RECONCILIATION-ADR, JOHARI-ANALYSIS, this specification.

### 3.7 `.gitignore` — minimal, non-destructive

Only entries that prevent accidental junk in the first commit; nothing that hides project files:

```text
# SPDX-License-Identifier: CC0-1.0
# OS / editor
.DS_Store
Thumbs.db
*.swp
*~
.idea/
.vscode/
# Runtime/build (not created at Stage 0, but harmless to declare)
__pycache__/
*.py[cod]
.venv/
node_modules/
.env
.env.*
site/
dist/
build/
*.log
```

Do **not** ignore `LICENSES/`, `docs/`, `governance/`, any corpus directory, or the Vision files. `.gitattributes` is intentionally absent (§6).

---

## 4. Prerequisites before running §5

- A real name and email for the DCO sign-off (must match `Signed-off-by:`).
- Network access for the four SPDX licence texts, or locally cached canonical copies. Do not paraphrase licence text.
- Confirmation of the §7 "must decide now" defaults (or explicit overrides).
- Ensure no global Git hook rewrites files (templates/formatters). If a mutating hook exists, use the one-commit `core.hooksPath` override shown in §5 step 7 and record it in ADR-0000.

---

## 5. Exact command sequence — create repo and make the first commit

> Every command is run from `/home/nedaktov/Desktop/HUMANUXUI`. Nothing below edits the 78 corpus files. Step 1 and step 8 produce the proof.

**Step 1 — snapshot the corpus (before).**

```bash
cd /home/nedaktov/Desktop/HUMANUXUI
find research psychology-research future-stack -type f -print0 \
  | sort -z | xargs -0 sha256sum > /tmp/hux-corpus-before.sha256
printf '%s\n' 'HUMANUXUI Vision.md' 'HUMANUXUI Vision.docx' \
  | while IFS= read -r f; do sha256sum "$f"; done >> /tmp/hux-corpus-before.sha256
wc -l /tmp/hux-corpus-before.sha256        # must print 78
```

**Step 2 — initialise.**

```bash
git init -b main
git config user.name  "YOUR REAL NAME"
git config user.email "you@example.com"     # DCO identity, no CLA
```

**Step 3 — create the skeleton directories and the bootstrap files** using the outlines in §3 (heredocs or editor; write them exactly once, no formatter passes):

```bash
mkdir -p LICENSES docs/decisions
# write: .gitignore, AGENTS.md, CONTRIBUTING.md, LICENSE, README.md, SECURITY.md,
#        docs/decisions/ADR-0000.md   (contents per §3; SPDX first line on each .md)
```

**Step 4 — fetch the canonical SPDX licence texts (verbatim).**

```bash
for id in Apache-2.0 MIT CC-BY-SA-4.0 CC0-1.0; do
  curl -fsSL "https://raw.githubusercontent.com/spdx/license-list-data/main/text/${id}.txt" \
    -o "LICENSES/${id}.txt"
done
# Fallback: copy from a trusted local SPDX cache; never hand-type licence text.
# Sanity check: each file is non-empty and begins with its licence title.
wc -l LICENSES/*.txt
```

**Step 5 — pre-flight: prove the corpus is still pristine before staging.**

```bash
find research psychology-research future-stack -type f -print0 | sort -z \
  | xargs -0 sha256sum > /tmp/hux-corpus-precommit.sha256
printf '%s\n' 'HUMANUXUI Vision.md' 'HUMANUXUI Vision.docx' \
  | while IFS= read -r f; do sha256sum "$f"; done >> /tmp/hux-corpus-precommit.sha256
diff -u /tmp/hux-corpus-before.sha256 /tmp/hux-corpus-precommit.sha256 \
  && echo 'PRE-FLIGHT: corpus unchanged'
```

**Step 6 — stage explicitly (never `git add .` blindly on a new repo with an empty ignore file).**

```bash
git add .gitignore AGENTS.md CONTRIBUTING.md LICENSE LICENSES README.md SECURITY.md \
        docs/decisions/ADR-0000.md \
        'HUMANUXUI Vision.md' 'HUMANUXUI Vision.docx' \
        research psychology-research future-stack governance
git status --short                 # inspect: only intended paths, 78 corpus files as A)
```

**Step 7 — first commit, DCO-signed, hooks neutralised for this one commit only.**

```bash
git -c core.hooksPath=/dev/null commit -s \
  -m 'chore(stage-0): bootstrap repo, governance and ADR-0000; 78 corpus files unchanged'
```

`-s` adds `Signed-off-by: REAL NAME <you@example.com>`. The `core.hooksPath` override guarantees no formatter/hook rewrites a corpus file; record this one-off in ADR-0000 and re-enable hooks from Stage 1.

**Step 8 — post-commit proof: corpus unchanged by the whole operation.**

```bash
find research psychology-research future-stack -type f -print0 | sort -z \
  | xargs -0 sha256sum > /tmp/hux-corpus-after.sha256
printf '%s\n' 'HUMANUXUI Vision.md' 'HUMANUXUI Vision.docx' \
  | while IFS= read -r f; do sha256sum "$f"; done >> /tmp/hux-corpus-after.sha256
diff -u /tmp/hux-corpus-before.sha256 /tmp/hux-corpus-after.sha256 \
  && echo 'PROVEN: all 78 corpus files byte-for-byte unchanged'
git log -1 --format=fuller
git show --stat --oneline HEAD
```

**Step 9 — remotes (optional, only after Step 8 passes).** Do not push in this step; the ADR records GitHub primary with a Codeberg `git push --mirror` mirror, but wiring/enforcement is Stage 1. If a remote is added now, record it in ADR-0000 as a fact, not as CI.

---

## 6. What must NOT be added yet

| Not added at Stage 0 | Why | Named trigger / where it belongs |
| --- | --- | --- |
| **Framework** (Next.js, Astro, React app, MDX, Vite config) | No interactive UI requirement exists; ADR C-01 corpus-blind choice rejected. | A real interactive island or shipped CLI → Stage 2 (Astro 7.4.x optional; Hugo 0.170.1 escape hatch). |
| **Site generator install / `mkdocs.yml`** | Publisher is *decided* (MkDocs NG 1.11.3 + NG Material 9.8.2), not installed; no zero-frontmatter rewrite performed. | First publication → Stage 2. |
| **Backend / database / HTTP API** | ADR §D1 "no backend at Stage 0"; no named external consumer. | Named consumer → OpenAPI 3.1.2 deferred (C-11); local data layers Stage 2. |
| **CI beyond the minimum** — i.e. **zero** `.github/workflows/` at Stage 0 | Enforcement substrate is Stage 1; no `just verify` yet to run. | `just verify` exists → Stage 1 with SHA/workflow-lockfile pinned actions. |
| **Analytics / measurement** (GA4, Plausible, heatmaps, session replay, cookie walls) | Vision anti-surveillance; ADR D4 ban; measurement "None at launch" (C-20). | A named decision the metric informs, self-hosted aggregate-only. |
| **Lockfiles, dependency bots (Dependabot/Renovate), Semgrep/CodeQL/REUSE CLI install** | Tool-pinning belongs to first lockfile / Stage 1; running both bots banned (C-09). | Stage 1 evidence gate; REUSE CLI 6.3.0 at first tag pass. |
| **`.gitattributes`, formatters, linters that rewrite files** | Any of these could touch the 78 files and break the "unchanged" proof. | Stage 1, after a checksum gate. |
| **SPDX tags on the 78 corpus files** | Would modify them; REUSE compliance becomes a separate, re-verified commit. | Stage 1 dedicated commit (§10-T1). |
| **Filename normalisation (`P01-cognitive-architecture`→`P01`, etc.), master-table regeneration** | Johari P0.3 is *next cycle*, not the bootstrap commit; would change corpus bytes. | P1 next cycle, separately verified. |
| **Hosted AI inference, Copilot-style review, Open WebUI, adtech, proprietary docs/SaaS, `llms.txt` as standard, WCAG 3 target** | ADR §D3 substitutions and §D4 permanent bans. | Never (unless ADR §Amendment procedure ratifies a change). |
| **CLA, copyright assignment** | ADR §D1 "DCO 1.1, no CLA"; D4 ban. | Never. |

---

## 7. Must decide now (before §5 is run)

| ID | Decision required | Recommendation / default | Why now |
| --- | --- | --- | --- |
| D1 | Repo root and branch | Root = `/home/nedaktov/Desktop/HUMANUXUI` itself; branch `main`. | Determines every path in §2/§5; avoids a nested repo. |
| D2 | Code licence form | Dual-license `Apache-2.0 OR MIT` (ADR permits either; dual is maximal and reversible). | Fix before writing `LICENSE`/tags; no code yet, so choice is cheap now. |
| D3 | Where "canonical forge" is recorded | ADR-0000 records GitHub-primary + Codeberg mirror + Forgejo exit and states canonicality is a *social* fact; **reserve ADR-0001** for its later ratification with fs-07's governance warning attached. Do not invent a second live default. | ADR §D1 says ADR-0001; Stage 0 creates only ADR-0000. Resolve the numbering explicitly. |
| D4 | Are the governance overlay files in the first commit? | **Yes — include `governance/` in the first commit**, but state in ADR-0000 that they are an overlay, not part of the 78 certified files. (Alternative: commit them as a clearly labelled second commit; choose once and record it.) | They already exist on disk; leaving them untracked defeats "no silent edits" (Johari unknown-unknown on provenance). |
| D5 | DCO signer identity | Real name + email matching `Signed-off-by`. | DCO is a legal certificate; anonymous sign-offs are invalid. |
| D6 | Hook policy for the one-off commit | Use the `core.hooksPath` override if any global hook mutates files; otherwise run normal hooks. Record the choice in ADR-0000. | Guarantees the §9 checksum proof. |
| D7 | SPDX tag mechanism for *new* files only | HTML comment on line 1 of each new `.md`; `# SPDX-...` in `.gitignore`; no tags on corpus. | Establishes REUSE-ready practice without touching the 78. |

**Already decided — do not reopen:** the three licence *classes* (code/prose/data), DCO/no-CLA, GitHub primary + mirror, MkDocs NG decision-not-install, the 78-file freeze, and the Stage 0 "no framework/CI/backend" gate.

---

## 8. Defer (with trigger)

| Deferred item | Trigger that earns it |
| --- | --- |
| Stage 1 evidence gate (`just verify`, `just` 1.59.0 + `mise` 2026.11.14) | Stage 0 committed and proven. |
| Resolver chain (Crossref → OpenAlex → Europe PMC/PubMed), ≥80% floor, negative controls, independent re-auditor, ≥3 random findings/file | First verification run; never fail open. |
| REUSE CLI 6.3.0 install + SPDX tagging of the 78 files; SPDX/REUSE catalogue scan | Dedicated post-bootstrap commit with its own checksum gate. |
| Derived rebuildable canon (JSONL + SQLite 3.54.1, UUIDv5/ RFC 9562, Parquet), Python 3.15.2 + Pydantic 2 ETL | Evidence gate producing machine-readable results. |
| Lockfile supply-chain floor (CycloneDX 1.7 / SPDX 3.0.1 export, SLSA v1.2 Build L2, Dependabot default) | First lockfile. |
| Filename normalisation + regenerated `MASTER-RESEARCH-TABLE.md` | P1 maintenance cycle. |
| MkDocs NG 1.11.3 + NG Material 9.8.2 site (zero content rewrite, offline search, `llms.txt`/`.md` twins) | First publication; domain/DNS acquired. |
| GitHub Actions enforcement with pinned actions; Codeberg mirror wiring | Stage 1 gate exists. |
| Accessibility floor (WCAG 2.2 AA; axe-core smoke only; real NVDA/Orca/VoiceOver) | Any accessibility claim. |
| Discovery (robots.txt RFC 9309, Atom 1.0, sitemap, `llms.txt` v2.1 **as proposal**, JSON-LD 1.1) | First public site. |
| TypeScript 7.0.x on Node 26.13.1, Vitest/Playwright, Go 1.27.4 conditional binary | Real interactive island / shipped CLI / profiler > 2 s. |
| Local data/sync (Dexie + SQLite WASM 3.54.1-build1 + OPFS → Yjs/Automerge), hosting (Pages/Caddy), MCP read-only server, local Ollama/llama.cpp AI, measurement | Their named Stage 2 triggers in ADR §D1. |
| OpenAPI 3.1.2 contract; release automation | Named external consumer / first published package (C-11, C-21). |
| Generative / "wow" layer (three named patterns: calm completion, honest wait, consent symmetry), four HIGH psychology gaps, invention sprint | Commissioned research + measurement; vision's sharpest unmet demand, explicitly open — never claimed satisfied at Stage 0. |

---

## 9. Verification checklist

Run after Step 8; every line must produce the stated evidence before any "Stage 0 done" claim.

- [ ] **Repo exists, branch main:** `git rev-parse --is-inside-work-tree` → `true`; `git branch --show-current` → `main`.
- [ ] **Working tree clean:** `git status --porcelain` → empty output.
- [ ] **78 files unchanged (hard proof):** `/tmp/hux-corpus-before.sha256` vs `/tmp/hux-corpus-after.sha256` → `diff` exits 0, prints nothing; manifest has exactly 78 lines.
- [ ] **All 78 tracked:** for every hash in the manifest, `git ls-files --error-unmatch <path>` succeeds; none show as deleted.
- [ ] **Expected file count:** `(git ls-files | wc -l)` equals `78 + 11 new bootstrap files + N governance overlay files`, where N is counted from `find governance -type f | wc -l` — no unexplained files.
<!-- REUSE-IgnoreStart -->
- [ ] **New files present and tagged:** each new `.md` line 1 is an SPDX comment; `LICENSES/{Apache-2.0,MIT,CC-BY-SA-4.0,CC0-1.0}.txt` exist and are non-empty; `.gitignore` line 1 is `# SPDX-License-Identifier: CC0-1.0`.
<!-- REUSE-IgnoreEnd -->
- [ ] **No corpus file was retagged:** `grep -rl 'SPDX-License-Identifier' research psychology-research future-stack 'HUMANUXUI Vision.md' 'HUMANUXUI Vision.docx'` → no output.
- [ ] **DCO signed:** `git log -1 --pretty=%B` contains `Signed-off-by: <real name> <real email>`; it is a single-parent root commit.
- [ ] **Commit contents as intended:** `git show --stat --oneline HEAD` lists `.gitignore`, `AGENTS.md`, `CONTRIBUTING.md`, `LICENSE`, `LICENSES/*`, `README.md`, `SECURITY.md`, `docs/decisions/ADR-0000.md`, the 78 corpus files, and `governance/`; nothing else.
- [ ] **No `.gitignore` hiding project files:** `git check-ignore -v LICENSES/Apache-2.0.txt README.md docs/decisions/ADR-0000.md governance/JOHARI-ANALYSIS.md 'HUMANUXUI Vision.md'` → no output.
- [ ] **Exclusions hold:** `find . -path ./.git -prune -o \( -name package.json -o -name mkdocs.yml -o -name justfile -o -name '*.lock' -o -path './.github/workflows*' -o -name .env \) -print` → no output.
- [ ] **README authority sentence present:** exact statement that `RECONCILIATION-ADR.md` is the sole build plan and `fs-*.md` are evidence.
- [ ] **CONTRIBUTING DCO present:** contains DCO 1.1 text/reference, `git commit -s`, "no CLA", and the ADR authority + banned-class rules.
- [ ] **ADR-0000 is MADR 4.0.0-shaped** with Status, Context, Drivers, Options, Outcome, Consequences, Links.
- [ ] **No secrets in tree:** `git grep -nEi '(api[_-]?key|secret|password|BEGIN [A-Z ]*PRIVATE KEY)' -- . ':!LICENSES'` → reviewed empty or benign.
- [ ] **Honest status:** README states Stage 0 has no code/site/CI/backend and that certification is sampled with date + sample size.

A failed line is reported as **not proven yet**; it is never called a pass.

---

## 10. Known tensions resolved honestly

- **T1 — REUSE vs "unchanged".** The ADR pins REUSE spec 3.3 / CLI 6.3.0 at Stage 0, but adding SPDX headers to the 78 files would break the first-commit proof and violates the bootstrap freeze. Resolution: **record** the REUSE decision and tag only new files now; tagging the corpus is a dedicated Stage-1 commit with its own checksum gate. This is a deliberate, documented gap, not a silent omission.
- **T2 — "two corpora" vs 78.** ADR §D1's shorthand is interpreted as all 78 files; `future-stack/` is included (§0).
- **T3 — ADR-0000 vs ADR-0001.** Only ADR-0000 is created at Stage 0; ADR-0001 is reserved for the canonical-forge social record (§7-D3).
- **T4 — Governance overlay.** `governance/` files post-date the 78-file inventory. They are committed but explicitly excluded from the certified corpus and its score claims (§7-D4).
- **T5 — Normalisation.** The Johari P0 item "normalise filenames / regenerate master table" is **not** part of the bootstrap commit; it changes bytes and is P1 (§6).
- **T6 — Publisher.** MkDocs NG is decided but nothing is installed; "decided" must not be reported as "site exists" (ADR §Compliance, evidence over assertion).

---

## Bottom line

Stage 0 is a *provenance* act, not a product act: one locally initialised `main` branch, a DCO-signed first commit containing 11 minimal governance files plus the 78 certified files byte-for-byte unchanged, and an ADR-0000 that records the stack decisions without installing any of them. Ship nothing else — no framework, no site, no CI, no backend, no analytics — until the named triggers in §8 are earned and the §9 checklist is green.
