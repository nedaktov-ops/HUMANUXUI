<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->
<!-- SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors -->

# Slice 7 — human-first AI component analysis

**NOT PROVEN — advisory evidence, not a measurement, not a gate.**

- **Analyst:** G-7, custom recipe *human-first AI component hunter*.
- **Input:** `evidence/github-slice-7.json` (138 repos, slice 7), `engine/python/hux_engine/cli.py`, `scripts/hux_outcome.py`, plus the repo's `justfile`, `AGENTS.md`, `canon/VOCABULARY.md`, `scripts/`, `engine/js/` and prototype layout.
- **Verification:** 14 canonical repo URLs were webfetched on 2026-11-29 (within the ≤15 cap). Every URL below is copied verbatim from the slice's `url` field. Capabilities are stated only where the fetched README or the slice record supports them. No URL or capability is invented.
- **Scope discipline:** this document is analysis only. No code was written, no git command was run, no credential was used, and no acceptance command was executed. Every acceptance command is a **proposal for a future implementer**, not a reported pass.
- **Selection rule:** mechanisms that make AI a tool under user control — local/on-device inference, provenance, override and approval — are in. Hosted inference, vendor lock-in and surveillance are out (see §3).

## 0. How to read the fields

Each component carries eight fields: **repo URL | what it does | superior mechanism | our gap | concrete code task with exact target path | acceptance command | vision clause | confidence**.

- **Vision clause** uses the ratified V1–V9 index in `canon/VOCABULARY.md` §1 and, in parentheses, the crosswalk token from §2 where one exists. `Vn` strings are never written as `vision_clauses` values in canon records.
- **Confidence** is about the *evidence for the mechanism*, not about a build being ready: `HIGH` = fetched README explicitly documents the mechanism and the project is active; `MEDIUM` = mechanism documented but repo is emerging, small, or has a version caveat; `LOW` = research artefact only. All 14 remain advisory until independently re-verified.

## 1. Component register (14)

### C1 — In-browser LLM inference with model-artifact integrity

- **Repo URL:** https://github.com/mlc-ai/web-llm
- **What it does:** A high-performance in-browser LLM inference engine. Everything runs in the browser with no server, accelerated by WebGPU; OpenAI-API-compatible chat completions with streaming, JSON mode and seeding; Web Worker and Service Worker engines; built-in open model families (Llama, Phi, Gemma, Mistral, Qwen) plus custom MLC models; Apache-2.0.
- **Superior mechanism:** inference stays on the user's device, and the **model binary itself is verified before load** — an optional `integrity` field on `ModelRecord` verifies config, WASM and tokenizer against SRI hashes and throws `IntegrityError` on mismatch (`onFailure: "error"` default). A Service Worker keeps the model cached across visits, so the tool keeps working offline. The OpenAI-compatible surface lets the UI swap models without rewriting callers.
- **Our gap:** `engine/python/hux_engine/cli.py` is a read-only, offline source-text auditor and `scripts/hux_outcome.py` is a canon query lens; there is no inference runtime, no model registry and no model-binary verification. `scripts/provenance_check.py` only diffs corpus checksum manifests, not executable artifacts.
- **Concrete code task (exact target path):** add `engine/js/adapters/local-inference.js` exposing `loadModel(modelId, integrity)` and `complete(messages, {stream})` against a local/WebGPU engine, plus `engine/js/primitives/model-provenance.js` that verifies declared SRI hashes and fails closed before any load; wire exports in `engine/js/index.js`; cover with `engine/tests/js/local-inference.test.mjs`.
- **Acceptance command (proposed, not executed):** `node --test engine/tests/js/local-inference.test.mjs`
- **Vision clause:** V1 — Humans first; technology is the servant (token `anti-surveillance-local-first`); V2 — Open-source GitHub repo for designers (token `open-source`).
- **Confidence:** HIGH.

### C2 — Fully offline speech stack across embedded platforms

- **Repo URL:** https://github.com/k2-fsa/sherpa-onnx
- **What it does:** Speech-to-text, TTS, speaker diarization/ID/verification, spoken-language ID, audio tagging, VAD, keyword spotting, source separation and forced alignment, running **locally without an internet connection** through onnxruntime. Twelve programming languages; Android, iOS, HarmonyOS, Raspberry Pi, RISC-V, NPUs and WebAssembly; Apache-2.0. Its README documents downstream apps that run in-process with per-companion model configuration and "no cloud, no accounts".
- **Superior mechanism:** "offline" is the design constraint, not a fallback mode — the same engine spans tiny embedded targets and desktops, and model selection is user configuration. Voice input therefore need not become a vendor cloud service.
- **Our gap:** there is no audio path anywhere in the repo. `scripts/hux_privacy.py` detects egress vocabulary but cannot transcribe or detect voice activity locally.
- **Concrete code task (exact target path):** add `engine/python/hux_engine/offline_speech.py` — a fail-closed STT/VAD adapter requiring an explicit `--model-dir` and an `offline_only` flag that rejects any network-capable engine — with binding `engine/evidence-bindings/offline-speech.json` and test `engine/tests/python/test_offline_speech.py`.
- **Acceptance command (proposed, not executed):** `python3 -m unittest discover -s engine/tests/python -p 'test_offline_speech.py'`
- **Vision clause:** V1 — Humans first; technology is the servant (token `anti-surveillance-local-first`); V2 — Open-source GitHub repo for designers.
- **Confidence:** HIGH.

### C3 — Tool-call approval cards as a UI primitive

- **Repo URL:** https://github.com/assistant-ui/assistant-ui
- **What it does:** An open TypeScript/React library for AI chat UX: composable `Thread`/`Message`/`Composer` primitives, streaming and accessibility, **generative UI that renders tool calls as React components, collects inline human approvals, and exposes safe frontend actions**, with editable messages. MIT. Runtime adapters include the Vercel AI SDK, AG-UI/A2A, OpenCode and Ollama. (Its optional `assistant-cloud` telemetry/persistence tier is explicitly *not* part of this recommendation.)
- **Superior mechanism:** approval is a first-class, user-visible step before an agent action takes effect, and the runtime adapter makes a local model (Ollama) or a local agent (OpenCode) a peer of hosted providers rather than an afterthought.
- **Our gap:** `prototypes/consent-symmetry/` demonstrates symmetric consent statically, but there is no surface where an AI-proposed tool call is shown, edited, allowed or denied, and no record of that decision.
- **Concrete code task (exact target path):** add `engine/js/primitives/tool-approval.js` plus `prototypes/tool-approval/index.html`, `prototypes/tool-approval/app.js`, `prototypes/tool-approval/README.md`, rendering an Allow / Edit / Deny card and appending the decision to a local audit event; add `engine/tests/js/tool-approval.test.mjs`. No cloud adapter, no telemetry.
- **Acceptance command (proposed, not executed):** `node --test engine/tests/js/tool-approval.test.mjs && just verify-prototypes`
- **Vision clause:** V1 — Humans first; technology is the servant (token `human-first`); V2 — Open-source GitHub repo for designers.
- **Confidence:** HIGH.

### C4 — Schema-first, validated and retried model output

- **Repo URL:** https://github.com/567-labs/instructor
- **What it does:** Defines the data you need as a Pydantic model, asks the LLM for those fields, and **validates the response**; failed validation is retried with the Pydantic error as feedback; supports partial streaming and nested objects, and the same API works with local Ollama models. MIT.
- **Superior mechanism:** the model's output is untrusted until it conforms to a user-authored schema, and the retry loop is driven by machine-readable validation errors — a typed contract between model and human, usable entirely on-device.
- **Our gap:** `canon/schemas/` has JSON Schema 2020-12 for *stored canon rows*, but nothing validates live model output before it reaches a prototype or the canon, and there is no bounded retry-with-feedback path.
- **Concrete code task (exact target path):** add `engine/python/hux_engine/typed_output.py` with `validate_response(payload, schema)` returning path-coded errors and a bounded retry policy; bind the schema path in `engine/evidence-bindings/typed-output.json`; test `engine/tests/python/test_typed_output.py`.
- **Acceptance command (proposed, not executed):** `python3 -m unittest discover -s engine/tests/python -p 'test_typed_output.py'`
- **Vision clause:** V1 — Humans first; technology is the servant (token `human-first`); V9 — Understand disliked experience; challenge dogma (token `challenge-dogma`).
- **Confidence:** HIGH.

### C5 — Externalised, reviewable policy for agent actions

- **Repo URL:** https://github.com/open-policy-agent/opa
- **What it does:** A general-purpose, open-source declarative policy engine (Rego) for context-aware decisions — "can user X call operation Y on resource Z?" Services query it and enforce the returned allow/deny. Go SDK, REST API and WASM; CNCF graduated; a third-party Cure53 security audit is published; Apache-2.0.
- **Superior mechanism:** authorization/approval rules live as reviewable data/code outside the application, decisions are explicit queries, and a WASM build allows in-process, on-device evaluation — no hosted policy service is required.
- **Our gap:** `scripts/hux_privacy.py` is a detector and `scripts/watch.py` correctly marks proposals `gate=none`, but there is no user-controlled decision layer for what an agent may do. This repo's Stage-0 freeze forbids adding a framework or dependency, so the first step must stay stdlib-only.
- **Concrete code task (exact target path):** add `engine/python/hux_engine/policy_gate.py` — a pure-stdlib, deny-by-default JSON policy table at `engine/policy/agent-actions.json` requiring explicit human approval for write actions, with a documented ADR-gated Rego/WASM adapter as a later option; test `engine/tests/python/test_policy_gate.py`.
- **Acceptance command (proposed, not executed):** `python3 -m unittest discover -s engine/tests/python -p 'test_policy_gate.py'`
- **Vision clause:** V1 — Humans first; technology is the servant (token `human-first`); V2 — Open-source GitHub repo for designers.
- **Confidence:** HIGH.

### C6 — Explainability with quality metrics and certification

- **Repo URL:** https://github.com/Trusted-AI/AIX360
- **What it does:** IBM's open toolkit for interpretability/explainability of datasets and models: data, local and global, direct and post-hoc methods (LIME, SHAP, CEM, Anchors-style methods, rule models), a published **taxonomy tree** ("no single approach to explainability works best"), proxy **faithfulness and monotonicity metrics**, and a black-box **certification** method for local explanations (Ecertify). Apache-2.0 with a supplementary-license folder.
- **Superior mechanism:** it does not merely produce an explanation — it offers metrics and certification so a reader can ask whether the explanation is faithful. That is provenance for the explanation itself.
- **Our gap:** `hux_outcome.py` deliberately states "no score, no metric, no outcome assessment", and selected rows carry `source_provenance` but nothing about *why a lens matched* beyond hidden needles.
- **Concrete code task (exact target path):** add `engine/python/hux_engine/explanation.py` that, for every selected finding, emits an advisory explanation record (rule/lens id, verbatim matched spans, cited finding ids, and explicit "not a measurement" metadata); test `engine/tests/python/test_explanation.py`.
- **Acceptance command (proposed, not executed):** `python3 -m unittest discover -s engine/tests/python -p 'test_explanation.py'`
- **Vision clause:** V9 — Understand disliked experience; challenge dogma (token `challenge-dogma`); V1 — Humans first.
- **Confidence:** MEDIUM (mechanism explicit in README; per-algorithm Python-version pinning is a real maintenance caveat).

### C7 — Disaggregated error/fairness/counterfactual assessment

- **Repo URL:** https://github.com/microsoft/responsible-ai-toolbox
- **What it does:** A suite of assessment dashboards: error analysis that discovers underperforming data cohorts, a fairness dashboard using group-fairness metrics, interpretability, counterfactual "what-if" analysis, causal analysis and data-balance views. MIT; integrates Fairlearn, InterpretML, DiCE and EconML.
- **Superior mechanism:** evaluation is **disaggregated by cohort** and includes counterfactual questions ("what would have to change for a different outcome?"), so harm to a subgroup is visible instead of hidden in an aggregate score.
- **Our gap:** `just verify` is binary fixture verification; outcome lenses are keyword selection, not assessment; there is no cohort view and no counterfactual view for design decisions.
- **Concrete code task (exact target path):** add `engine/python/hux_engine/counterfactual.py` that, for a given canon row, emits an advisory "if field X changed, this lens would/would not match" record with verbatim evidence and the same NOT-PROVEN banner; test `engine/tests/python/test_counterfactual.py`.
- **Acceptance command (proposed, not executed):** `python3 -m unittest discover -s engine/tests/python -p 'test_counterfactual.py'`
- **Vision clause:** V9 — Understand disliked experience; challenge dogma; V1 — Humans first.
- **Confidence:** HIGH.

### C8 — Structured explanation objects with method metadata

- **Repo URL:** https://github.com/SeldonIO/alibi
- **What it does:** A source-available Python library of black-box and white-box, local and global explanation methods — Anchors, CEM, counterfactuals, ALE, partial dependence, Kernel/Tree SHAP, Trust Scores and linearity measure. Each explanation is an `Explanation` object with `meta` (explainer metadata and hyperparameters) and `data` (the computed explanation), so the method and its settings travel with the result.
- **Superior mechanism:** the `meta`/`data` split is a small, decisive provenance pattern: a consumer can see *which method and parameters* produced an explanation, and instance-specific Trust Scores expose model confidence rather than presenting a bare answer as authoritative.
- **Our gap:** `scripts/hux_outcome.py` already records needles in its envelope (good), but not method identity/version, and rows carry no method metadata.
- **Concrete code task (exact target path):** add `engine/python/hux_engine/explanation_record.py` defining a `meta`/`data` envelope for outcome and audit output, and update `scripts/hux_outcome.py` to emit it; test `engine/tests/python/test_explanation_record.py`.
- **Acceptance command (proposed, not executed):** `python3 -m unittest discover -s engine/tests/python -p 'test_explanation_record.py' && python3 scripts/hux_outcome.py autonomy --format json --limit 1`
- **Vision clause:** V9 — Understand disliked experience; challenge dogma; V1 — Humans first.
- **Confidence:** HIGH.

### C9 — Open, offline advisory provenance for component versions

- **Repo URL:** https://github.com/google/osv-scanner
- **What it does:** An officially supported frontend to the OSV database: scans source directories, lockfiles, containers and licenses; each advisory comes from an open authoritative source (GitHub Security Advisories, RustSec, Ubuntu notices) in machine-readable OSV format and can be improved by anyone. Crucially it has an **`--offline` mode** against a local database, and states that no source code is transmitted to its supplementary API. Apache-2.0.
- **Superior mechanism:** auditable advisory data with a traceable authoritative source *and* a fully offline operating mode — provenance without egress.
- **Our gap:** `evidence/github-slice-7.json` records version strings inside `mechanism` prose and `scripts/resolve_live.py` is a network live path requiring an owner contact. There is no machine-readable, source-linked advisory record for those component claims and no mandatory-offline audit.
- **Concrete code task (exact target path):** add `scripts/hux_component_audit.py` — an offline-only reader of `evidence/github-slice-7.json` emitting OSV-like rows `{id, url, version_claim, source_cell, resolved_at, verdict}`, with `--offline` required and any network attempt a hard non-zero; test `engine/tests/python/test_component_audit.py`.
- **Acceptance command (proposed, not executed):** `python3 scripts/hux_component_audit.py --offline --root "$PWD" --format text`
- **Vision clause:** V8 — Never repeat what was bad; learn from it (token `no-recycled-recipes`); V2 — Open-source GitHub repo for designers; V9 — Challenge dogma.
- **Confidence:** HIGH.

### C10 — Local SBOM, secrets and misconfiguration in one binary

- **Repo URL:** https://github.com/aquasecurity/trivy
- **What it does:** A single open-source scanner for known vulnerabilities, SBOM, IaC misconfigurations, sensitive information/secrets and software licenses across container images, filesystems, git repositories, VMs and Kubernetes; Apache-2.0; supports local databases and machine-readable output so CI can gate on HIGH/CRITICAL while reporting the rest.
- **Superior mechanism:** one local, single-binary tool produces an inventory (SBOM) **and** secret/misconfiguration findings with structured output — the inventory itself is the provenance record for what the project actually uses.
- **Our gap:** there is no component inventory derived from `evidence/github-slice-7.json`; `scripts/hux_privacy.py` checks egress vocabulary in source but cannot enumerate components or secrets.
- **Concrete code task (exact target path):** add `scripts/hux_sbom.py` producing a plain JSON component inventory from `evidence/github-slice-7.json` with each row's source file and line recorded; test `engine/tests/python/test_hux_sbom.py`.
- **Acceptance command (proposed, not executed):** `python3 scripts/hux_sbom.py --root "$PWD" --out /tmp/opencode/hux-sbom.json && python3 -c "import json;print(len(json.load(open('/tmp/opencode/hux-sbom.json'))['components']))"`
- **Vision clause:** V8 — Never repeat what was bad; learn from it; V2 — Open-source GitHub repo for designers.
- **Confidence:** HIGH.

### C11 — Replayable typed event history and a local MCP-shaped bridge

- **Repo URL:** https://github.com/katabase-ai/katakit
- **What it does:** An open TypeScript dev kit for voice-to-visual interfaces. Plugins expose RxJS observables, methods and effects; applications own their UI, input sources, model connections and storage. The core is built around **validated, replayable typed event history** (`EventLogPlugin`, `persistence`, local transcription); it ships a work-in-progress **MCP App** starter. Apache-2.0. (Only 2 stars at fetch time — a seed, not a mature dependency.)
- **Superior mechanism:** an append-only event log is the shared, inspectable record of what the AI saw and did; replay makes AI participation auditable and reversible, and the application (not the model) owns storage and model connections. It is the closest thing in this slice to a user-controlled MCP pattern.
- **Our gap:** no interaction history exists in the prototypes; `scripts/watch.py` lists WebMCP as `watch-only` with `gate=none`, and there is no MCP bridge of any kind.
- **Concrete code task (exact target path):** add `engine/js/primitives/event-history.js` (validated append, `replay()`, `export()`) and `engine/js/adapters/mcp-bridge.js` (local tool manifest + mandatory approval callback, no auto-execution), with `engine/tests/js/event-history.test.mjs` and `engine/tests/js/mcp-bridge.test.mjs`.
- **Acceptance command (proposed, not executed):** `node --test engine/tests/js/event-history.test.mjs engine/tests/js/mcp-bridge.test.mjs`
- **Vision clause:** V1 — Humans first; technology is the servant (token `human-first`); V4 — Out-of-the-box; no recycled recipes (token `no-recycled-recipes`).
- **Confidence:** MEDIUM (mechanism documented in README; repo is a 2-star seed and its MCP App is explicitly WIP).

### C12 — Confirmation, repair and undo for voice actions

- **Repo URL:** https://github.com/VoiceUI-js/JSVoice
- **What it does:** A framework-agnostic voice-command SDK whose default is **on-device Whisper tiny** in a Web Worker via Transformers.js (no audio leaves the device); optional vendor Web Speech is an explicit `engineMode: 'native'`. It ships a confirmation overlay for dangerous commands, a repair module for "that's not what I meant", an undo stack viewer, and a documented rule that a denied microphone permission is **not** bypassed or silently fallen back. MIT.
- **Superior mechanism:** recovery is a UI primitive — dangerous commands require confirmation, misunderstood commands open a repair suggestion modal, and applied changes are undoable; refusal to bypass a denied permission is the same fail-closed ethic as this repo's auditor. (Caveat: the README mixes v2.4 feature descriptions with package version 1.1.0, so treat version claims as unverified.)
- **Our gap:** `prototypes/consent-symmetry/` handles pre-action consent; nothing handles post-action "that's not what I meant" or undo of an AI-suggested change.
- **Concrete code task (exact target path):** add `engine/js/primitives/repair-and-undo.js` and `prototypes/voice-repair/index.html`, `prototypes/voice-repair/app.js`, `prototypes/voice-repair/README.md`, with a repair modal and an undoable local state change and no vendor speech engine; test `engine/tests/js/repair-and-undo.test.mjs`.
- **Acceptance command (proposed, not executed):** `node --test engine/tests/js/repair-and-undo.test.mjs && just verify-prototypes`
- **Vision clause:** V1 — Humans first; technology is the servant (token `human-first`); V8 — Never repeat what was bad; learn from it.
- **Confidence:** MEDIUM (mechanism documented; internal version inconsistency in README).

### C13 — Local, durable archive of cited sources

- **Repo URL:** https://github.com/ArchiveBox/ArchiveBox
- **What it does:** Self-hosted web archiving that saves HTML, PNG, PDF, TXT, JSON, WARC, SQLite and git clones of cited URLs; CLI, Python API and REST API; standard formats readable without the tool, no proprietary silo; archive.org submission can be disabled for local-only operation. MIT.
- **Superior mechanism:** the user owns a durable local copy of the evidence a claim cites, so provenance survives link rot and vendor changes; plain files and folders make the archive portable.
- **Our gap:** `scripts/provenance_check.py` diffs checksum manifests only; `scripts/watch.py` records an 89% URL-resolution baseline ratchet, i.e. citations decay. There are no durable local copies of the cited pages or repos.
- **Concrete code task (exact target path):** add `scripts/hux_archive_citations.py` that reads `evidence/github-link-inventory.json` and writes plain JSON + WARC-style snapshot stubs under `evidence/archive/` with URL, resolved_at, sha256 and source cell, defaulting to `--no-egress`; test `engine/tests/python/test_archive_citations.py`.
- **Acceptance command (proposed, not executed):** `python3 scripts/hux_archive_citations.py --root "$PWD" --dry-run && python3 -m unittest discover -s engine/tests/python -p 'test_archive_citations.py'`
- **Vision clause:** V1 — Humans first; technology is the servant (token `anti-surveillance-local-first`); V8 — Never repeat what was bad; V9 — Challenge dogma.
- **Confidence:** HIGH.

### C14 — Criteria-driven "overseer" eval for conversational dark patterns

- **Repo URL:** https://github.com/esbenkc/DarkGPT
- **What it does:** A research artefact, *Seemingly Human: Dark Patterns in ChatGPT*, that asks how business incentives can produce dark patterns reducing human autonomy. It publishes an explicit 17-item criteria list (anthropomorphization, privacy zuckering, platform lock-in, cost optimisation via shortened answers, and others), separates claims testable from outside vs not, and runs an **overseer evaluation** with multi-boolean annotation inspired by Machiavelli. MIT; 21 stars. Its own implementation calls hosted OpenAI/Gemini models — **that part is excluded**; only the criteria-and-overseer pattern is recommended.
- **Superior mechanism:** an independent evaluator scores an interaction against an explicit, human-readable criteria table and returns per-criterion verdicts with evidence spans — an eval harness for manipulation rather than a vague "trust us" claim.
- **Our gap:** `hux_privacy.py` detects egress vocabulary, and `hux-engine audit` has DP-* rules for source text, but neither evaluates a conversational product against an explicit autonomy-erosion criteria table.
- **Concrete code task (exact target path):** add `engine/python/hux_engine/dark_pattern_eval.py` plus criteria table `engine/dark-pattern-criteria.json`, evaluating local prototype/app text deterministically (or via the local adapter from C1 only) and emitting per-criterion verdicts with verbatim evidence; test `engine/tests/python/test_dark_pattern_eval.py`.
- **Acceptance command (proposed, not executed):** `python3 -m unittest discover -s engine/tests/python -p 'test_dark_pattern_eval.py'`
- **Vision clause:** V9 — Understand disliked experience; challenge dogma (token `challenge-dogma`); V8 — Never repeat what was bad; learn from it.
- **Confidence:** MEDIUM (criteria and method explicit in README; small hackathon research artefact with hosted inference in the original).

## 2. Priority order for a future implementer

| Priority | Components | Why |
| --- | --- | --- |
| 1 — control over inference | C1, C2, C3, C5, C11, C12 | Local execution, approval, override and policy: these change who is in charge. |
| 2 — provenance and assessment | C4, C6, C7, C8, C9, C10, C13, C14 | Make claims traceable and evaluate harm without hosted services. |

## 3. Exclusions and coverage gaps (recorded, not silently omitted)

- **MCP:** no MCP-specific repo exists in slice 7. `scripts/watch.py` lists WebMCP as `watch-only` / `gate=none`, and C11's MCP App is a WIP. Therefore **no MCP component with a verified repo URL is claimed here**; the composite local bridge at `engine/js/adapters/mcp-bridge.js` (C11) is the proposed path, with no invented upstream URL.
- **Hosted inference / lock-in:** the hosted backends inside instructor (non-Ollama providers), assistant-cloud in assistant-ui, the OpenAI/Gemini evaluators in DarkGPT, and aider's default hosted flow are **not** adopted. Where a repo's README documents such a mode, only the local/self-hosted path or the mechanism is taken.
- **Surveillance:** `TadasBaltrusaitis/OpenFace` (facial/emotion biometrics) is excluded on the anti-surveillance tie-breaker in `AGENTS.md` §2; it is named here only because it appears in the slice.
- **Anti-patterns recorded in the evidence itself:** `osano/cookieconsent` is described in the slice as a notice banner without category-level script blocking; `slsa-framework/slsa-verifier` is recorded as "no longer actively maintained" with a pre-1.0 replacement; `nodejs/node` v27 alpha is recorded as never ship to contributors. None is proposed as a superior component.
- **Stage-0 constraint:** all tasks above are descriptions for a future implementer, not changes made here. Any dependency, framework, workflow or lockfile addition remains subject to the ADR and `AGENTS.md` §3 and §7; the policy task C5 deliberately starts stdlib-only.

## 4. Evidence boundary

- Source slice: `evidence/github-slice-7.json` — 138 entries; the URL strings above are copied from its `url` fields.
- Fetched and read on 2026-11-29: 14 canonical repository pages (C1–C14). No other repository was fetched for this analysis.
- Codebase facts were read, not inferred: `engine/python/hux_engine/cli.py`, `scripts/hux_outcome.py`, `scripts/provenance_check.py`, `scripts/watch.py`, `justfile`, `AGENTS.md`, `canon/VOCABULARY.md`, `engine/js/` and `prototypes/`.
- Every acceptance command is proposed and unexecuted. No build, gate, test result, deployment, credential or git operation is claimed. This document is advisory evidence only; re-verify versions and mechanisms before adopting any component.
