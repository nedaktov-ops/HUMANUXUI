<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->
<!-- SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors -->

# RE-7 — human-first AI reverse engineering, research slice 7

**Date:** 2026-11-29 · **Agent:** RE-7 (custom recipe: find mechanisms that keep the *user* in control — provenance, approval, local inference — not engagement extraction)
**Input:** `evidence/research-slice-7.json` (slice 7, 118 repos, read in full).
**Target files analysed for gaps:** `scripts/hux_outcome.py`, `engine/python/hux_engine/cli.py`.
**Status:** advisory evidence only. **NOT PROVEN — no measurement, no gate, no success claim.** This document changed no code, ran no git command, handled no credential, and did not execute the project's verification gate. Every integration task below is a proposal for a future, ADR-approved stage; the Stage-0 freeze (`AGENTS.md` §3) still governs.

---

## 1. Method and honesty record

1. Read all 118 link records in `evidence/research-slice-7.json`; the `mechanism` field is empty in every record, so no mechanism below is copied from that file — each was re-derived from a fetched upstream source.
2. Webfetched **17 real repository URLs** (16 returned substantive repository content; 1 returned only a pointer and is excluded from evidence). Quotes below are short, verbatim excerpts of the fetched pages/READMEs. No quote is reconstructed from memory.
3. Traduced nothing: where a repository has a hosted/closed component (LiveKit Inference, Weights & Biases dashboard, Hugging Face Hub default, Databricks-managed MLflow, the shut-down Roo Code extension), that component is explicitly *excluded* — it is not a user-control mechanism.
4. Gap statements were checked against the current source of both target files and against `canon/schemas/finding.schema.json` / `canon/schemas/repo-entry.schema.json`.
5. ADR `future-stack/reviews/RECONCILIATION-ADR.md` v1.0 remains the sole build plan. Its ratified Stage-2 triggers already name local Ollama/llama.cpp/GGUF, AG-UI approval events, OSAID 1.0, read-only MCP (2026-07-28 stateless stdio), self-hosted measurement only, and long-term integrity via SWHIDs/local ArchiveBox — the integrations below are mapped to those triggers, not to new frameworks.

### Fetch log (URL → result)

| # | Repo (from slice 7) | URL actually fetched | Result |
| ---: | --- | --- | --- |
| 1 | huggingface/transformers.js | `https://github.com/huggingface/transformers.js` | content |
| 2 | tensorflow/tfjs-models | `https://github.com/tensorflow/tfjs-models` | content |
| 3 | mozilla/translations | `https://github.com/mozilla/translations` | content |
| 4 | alphacep/vosk-api | `https://github.com/alphacep/vosk-api` | content |
| 5 | fairlearn/fairlearn | `https://raw.githubusercontent.com/fairlearn/fairlearn/main/README.rst` | content |
| 6 | interpretml/interpret | `https://raw.githubusercontent.com/interpretml/interpret/main/README.md` | content |
| 7 | GoogleChrome/lighthouse-ci | `https://raw.githubusercontent.com/GoogleChrome/lighthouse-ci/main/README.md` | content |
| 8 | mlflow/mlflow | `https://github.com/mlflow/mlflow` | content (a `README.rst` raw fetch 404'd first; repo page used) |
| 9 | RooCodeInc/Roo-Code | `https://raw.githubusercontent.com/RooCodeInc/Roo-Code/main/README.md` | content |
| 10 | livekit/agents | `https://raw.githubusercontent.com/livekit/agents/main/README.md` | content |
| 11 | langflow-ai/langflow | `https://raw.githubusercontent.com/langflow-ai/langflow/main/README.md` | content |
| 12 | holepunchto/hypercore | `https://github.com/holepunchto/hypercore` | content |
| 13 | ajv-validator/ajv | `https://raw.githubusercontent.com/ajv-validator/ajv/master/README.md` | content |
| 14 | electerious/ackee | `https://raw.githubusercontent.com/electerious/ackee/master/README.md` | content |
| 15 | ArchiveBox/ArchiveBox | `https://raw.githubusercontent.com/ArchiveBox/ArchiveBox/master/README.md` | content |
| 16 | 4darsh-Dev/CogniGaurd | `https://github.com/4darsh-Dev/CogniGaurd` | content |
| 17 | colinhacks/zod | `https://raw.githubusercontent.com/colinhacks/zod/main/README.md` | **pointer only** (`packages/zod/README.md`); excluded from evidence |

### Index of innovations (15)

| # | Repo | Control mechanism family | Confidence |
| ---: | --- | --- | --- |
| 1 | transformers.js | local inference / remote-off switch | HIGH |
| 2 | tfjs-models | local inference / usable-by-humans API | MEDIUM |
| 3 | mozilla/translations | provenance / model registry + log-derived lineage | HIGH |
| 4 | vosk-api | local inference / offline-only, small footprint | HIGH |
| 5 | fairlearn | eval harness / human trade-off, refusal to auto-score | HIGH |
| 6 | interpretML | provenance / exact explanations, editable by experts | HIGH |
| 7 | lighthouse-ci | eval harness / regression budgets + diff | HIGH |
| 8 | mlflow | provenance / experiment + prompt lineage (self-hosted) | MEDIUM |
| 9 | livekit/agents | approval-adjacent / turn-taking, self-hosted, event tests | MEDIUM |
| 10 | langflow | approval events / step-by-step control, MCP export | HIGH |
| 11 | hypercore | provenance / signed append-only log, quorum, local-only data | HIGH |
| 12 | ajv | provenance / strict schema + standalone validation | MEDIUM |
| 13 | ackee | anti-surveillance / cookieless, anonymised, self-hosted | HIGH |
| 14 | ArchiveBox | provenance / durable local snapshots, local-only mode | HIGH |
| 15 | CogniGaurd | local inference / on-device dark-pattern classification | LOW |

---

## 2. Innovations (each: repo · URL fetched · mechanism · evidence · gap · integration · vision · confidence)

### 1. A hard "no remote models" switch in a local inference runtime

- **Repo URL:** `https://github.com/huggingface/transformers.js` (slice path 20, practice 20.1)
- **URL fetched:** `https://github.com/huggingface/transformers.js`
- **Specific mechanism:** The browser runtime exposes an explicit configuration flag that *forbids* fetching models from a hosted hub and restricts model loading to a local path, alongside a local WASM backend path. This is an opt-in fail-closed switch, not a privacy policy statement: `env.allowRemoteModels = false` + `env.localModelPath` + `env.backends.onnx.wasm.wasmPaths`. Compute stays on the user's CPU/WASM or GPU/WebGPU; no server is required for inference.
- **Evidence quote:** "Disable the loading of remote models from the Hugging Face Hub:" and "Run 🤗 Transformers directly in your browser, with no need for a server!"
- **Gap in `scripts/hux_outcome.py` / `engine/python/hux_engine/cli.py` (both target files):** Both tools are already network-free by construction, but neither *asserts or stamps* that fact. `hux_outcome._envelope()` emits no egress field; `cli._json_payload()` emits no egress field; `build_parser()` and `_build_parser()` expose no `--offline-only` switch. A user reading an envelope cannot tell whether the run was local-only, and there is no fail-closed guard if a future contributor adds a remote model call.
- **Concrete integration task (proposal, no code written):** In `scripts/hux_outcome.py`, extend `def _envelope(outcome, rows, total, limit, *, offline_only: bool = True) -> dict[str, Any]` with `"egress": "none"` and `"offline_only": offline_only`; add `--offline-only` (default on) to `build_parser()`. In `engine/python/hux_engine/cli.py`, add the same key to `_json_payload()` and a module-level invariant `NETWORK_CALLS = 0` documented as "no network is performed by any code path in this file"; mirror the flag in `_build_parser()`/`_run_audit()`. Code shape: a pure dict-key addition plus one argparse flag — **no new framework**; use the ADR-ratified local runtime (Ollama/llama.cpp/GGUF) if an actual model is ever needed, never the hosted hub default.
- **Vision clause (ratified token):** `anti-surveillance-local-first`; secondary `open-source`.
- **Confidence:** HIGH — the flag and its exact wording are on the fetched repo page; the gap is verified against the current envelopes.

### 2. Pretrained models packaged so non-experts can act locally

- **Repo URL:** `https://github.com/tensorflow/tfjs-models` (slice path 20, practice 20.1)
- **URL fetched:** `https://github.com/tensorflow/tfjs-models`
- **Specific mechanism:** Each model is shipped as an installable package with a demo and source, and the API deliberately hides tensor internals so a designer — not only an ML engineer — can invoke it. Models can be used directly or in transfer learning, i.e. the human can re-fit the tool rather than accept a vendor's output.
- **Evidence quote:** "In general, we try to hide tensors so the API can be used by non-machine learning experts."
- **Gap:** `hux_outcome._select()` uses hard-coded keyword tuples in `OUTCOME_LENSES` with no human-readable account of *why* each needle exists, so a designer cannot edit or re-fit the lens. `cli._render_text()` prints rule IDs and snippets but no "what this rule means in plain language" field beyond `rule["description"]`, which it drops.
- **Concrete integration task:** In `scripts/hux_outcome.py`, add a `LENS_NOTES: dict[str, str]` beside `OUTCOME_LENSES` and include `"lens_note": LENS_NOTES[outcome]` in `_envelope()`; code shape `LENS_NOTES = {"calm": "<advisory rationale>", ...}` — a data table, not a scoring rubric. In `engine/python/hux_engine/cli.py`, add `"description": rule["description"]` to each finding in `_scan()` and render it in `_render_text()` under the snippet. No tensor/ML code is introduced.
- **Vision clause:** `human-first`; secondary `open-source`.
- **Confidence:** MEDIUM — mechanism quote is exact; the "hide internals" analogy to a lens-editing UI is an interpretation, not an upstream claim.

### 3. Model registry as a machine-readable lineage artifact

- **Repo URL:** `https://github.com/mozilla/translations` (slice path 36, practice 36.3)
- **URL fetched:** `https://github.com/mozilla/translations`
- **Specific mechanism:** Models are published with a registry UI **and a JSON index**, under an explicit open licence, and training metrics are extracted from logs by a tracked module — provenance is a rebuildable artifact rather than a prose claim. Translation itself is client-side (Bergamot lineage), so the model serves the user without shipping their text to an inference vendor.
- **Evidence quote:** "Marian training metrics are parsed from logs and published using a custom module within the `tracking` directory." and "The model files are distributed under the MPL 2.0 license."
- **Gap:** `hux_outcome.PROVEN_FIELDS` copies only `id, confidence, replication_status, audit_verdict, source_provenance` — it **omits** `canon_version`, `evidence_key`, `content_hash` and `source_cell_sha256`, all of which exist in `canon/schemas/finding.schema.json`. A copied row therefore cannot be tied to the canon build that produced it. `cli._json_payload()` records `version` (tool) but no canon version or rule-table digest.
- **Concrete integration task:** In `scripts/hux_outcome.py`, extend `PROVEN_FIELDS` to `("id", "confidence", "replication_status", "audit_verdict", "source_provenance", "canon_version", "evidence_key", "content_hash", "source_cell_sha256")`; `_verbatim()` stays `{field: row[field] for field in PROVEN_FIELDS}` — no derivation. In `engine/python/hux_engine/cli.py`, add `"lineage": {"canon_version": ..., "rules_sha256": ..., "tool_version": __version__}` to `_json_payload()`; source `canon_version` via the existing `canon.load_findings()` rows, never a hardcoded constant. Code shape: additive dict keys only.
- **Vision clause:** `anti-surveillance-local-first`; secondary `open-source`.
- **Confidence:** HIGH — registry JSON, licence and log-parsing module are on the fetched page; the omitted schema fields are verified against the local schema.

### 4. Offline-first, small-footprint inference that runs on the user's device

- **Repo URL:** `https://github.com/alphacep/vosk-api` (slice path 14, practice 14.3)
- **URL fetched:** `https://github.com/alphacep/vosk-api`
- **Specific mechanism:** Speech recognition is explicitly offline; the model is small enough for Raspberry Pi/Android, streams with zero latency, and the user can reconfigure vocabulary and identify speakers — the capability is local, bounded and user-tunable rather than metered by a cloud API.
- **Evidence quote:** "Vosk is an offline open source speech recognition toolkit." and "Vosk models are small (50 Mb) but provide continuous large vocabulary transcription, zero-latency response with streaming API, reconfigurable vocabulary and speaker identification."
- **Gap:** Neither target tool states a *resource/capability bound* for any future local-AI path. `hux_outcome.build_parser()` has `--limit` for output rows but no bound on model size or egress; `cli._build_parser()` has no analogous guard. Without a bound, a future "advisory classifier" could silently become a hosted call.
- **Concrete integration task:** Add a documented constant in each target with the shape `LOCAL_INFERENCE_CONTRACT = {"egress": "none", "max_checkpoint_bytes": <ratified threshold>, "fallback": "keyword-lens-only"}`; in `hux_outcome.main()` and `cli._run_audit()`, include that contract in the emitted envelope and **fail closed with exit 2** if a configured checkpoint exceeds the bound or is not a local path. Code shape: one constant + one envelope key + one guard; adopt the ADR-ratified local runtime only when its Stage-2 trigger fires.
- **Vision clause:** `anti-surveillance-local-first`; secondary `challenge-dogma`.
- **Confidence:** HIGH for the upstream mechanism; the numeric threshold is deliberately left to ratification (not invented).

### 5. Fairness as a human trade-off, with an explicit refusal to collapse it to a score

- **Repo URL:** `https://github.com/fairlearn/fairlearn` (slice path 27, practice 27.3)
- **URL fetched:** `https://raw.githubusercontent.com/fairlearn/fairlearn/main/README.rst`
- **Specific mechanism:** The library supplies metrics *and* mitigations but explicitly states that quantitative fairness metrics cannot capture the sociotechnical question, and hands the decision back to a human to compare strategies and make trade-offs for their own scenario. This is the anti-engagement-extraction pattern: instrument, then refuse to auto-decide.
- **Evidence quote:** "Our goal is to enable humans to assess different mitigation strategies and then make trade-offs appropriate to their scenario." and "Fairness is fundamentally a sociotechnical challenge."
- **Gap:** `hux_outcome.py` already refuses to score (BANNER: "NOT PROVEN — advisory evidence, not a measurement and not a gate"), but the *reason* is a docstring, not an emitted field; `_emit_text()` prints the banner without the trade-off rationale. `cli._render_text()` prints `severity` per finding, which a reader could mistake for a certified risk score despite `LABEL`.
- **Concrete integration task:** In `scripts/hux_outcome.py`, add `TRADEOFF_NOTE` next to `BANNER` and emit `"tradeoff_note"` from `_envelope()` / `_emit_text()`; keep `_select()` rank-free. In `engine/python/hux_engine/cli.py`, rename the rendered column label from `severity` to `advisory-severity` in `_render_text()` and add `"severity_note": "filed category, not a measured risk score"` to each finding in `_scan()`. Code shape: string constants and label changes; **no score, no ranking, no gate**.
- **Vision clause:** `human-first`; secondary `challenge-dogma`.
- **Confidence:** HIGH — both quotes are verbatim from the fetched README; the gap is visible in the two render functions.

### 6. Exact explanations, editable by domain experts, plus a private variant

- **Repo URL:** `https://github.com/interpretml/interpret` (slice path 28, practice 28.2)
- **URL fetched:** `https://raw.githubusercontent.com/interpretml/interpret/main/README.md`
- **Specific mechanism:** Glassbox Explainable Boosting Machines produce *exact* explanations and are editable by domain experts; individual predictions and global behaviour are shown in a dashboard; a differentially private variant exists for sensitive data. The human can inspect and *change* the model rather than merely receive a verdict.
- **Evidence quote:** "EBMs produce exact explanations and are editable by domain experts." and "If you need to keep your data private, use Differentially Private EBMs"
- **Gap:** `hux_outcome._select()` tests `any(needle in _searchable_text(row) ...)` and drops *which* needle matched — the reader cannot see why a row was selected. `cli._scan()` attaches `advisory_findings` with only `{"id", "title"}` even though `_resolve_advisory()` already resolved `confidence` and `audit_verdict`.
- **Concrete integration task:** In `scripts/hux_outcome.py`, change `_select()` to return `list[tuple[dict[str, Any], list[str]]]` of `(row, matched_needles)` and project `"matched_needles"` in `_verbatim()` (an explanatory field, not a new score). In `engine/python/hux_engine/cli.py`, populate each finding's `advisory_findings` with the already-resolved `confidence` and `audit_verdict` from `advisory[token]` in `_scan()`, keeping the verbatim label semantics of `canon.LABEL`. Code shape: tuple return + additive citation keys.
- **Vision clause:** `human-first`; secondary `anti-surveillance-local-first`.
- **Confidence:** HIGH — quotes and gap both directly verified.

### 7. Assertion budgets and version-to-version diffs as an evaluation harness

- **Repo URL:** `https://github.com/GoogleChrome/lighthouse-ci` (slice path 06, practice 6.1)
- **URL fetched:** `https://raw.githubusercontent.com/GoogleChrome/lighthouse-ci/main/README.md`
- **Specific mechanism:** Results are persisted, asserted against budgets, and compared across versions so regressions become visible; accessibility and offline support are among the asserted dimensions. Crucially the harness reports a diff for a human to act on rather than silently changing the site.
- **Evidence quote:** "Set and keep performance budgets on scripts and images." and "Prevent regressions in accessibility, SEO, offline support, and performance best practices."
- **Gap:** `cli._run_audit()` emits absolute findings only; there is no baseline comparison, so a reader cannot see what changed between two scans. `hux_outcome` has no evaluation harness for the lens itself (e.g., whether a needle still matches the intended canon rows after a rebuild).
- **Concrete integration task:** Add `engine/python/hux_engine/baseline.py` with `def compare(current: list[dict[str, Any]], baseline: list[dict[str, Any]]) -> dict[str, list[dict[str, Any]]]` returning `{"new": [], "fixed": [], "unchanged": []}` keyed by `(file, line, rule_id)`; add `--baseline <json>` to `cli._build_parser()` and call `compare()` inside `_run_audit()`, stamping the result `"advisory delta only — NOT PROVEN"`. In `scripts/hux_outcome.py`, add an optional `--baseline` to `build_parser()` reusing the same shape for row ids. No CI gate is created.
- **Vision clause:** `challenge-dogma`; secondary `human-first`.
- **Confidence:** HIGH — features are on the fetched README; the absence of baseline logic is verified in both target files.

### 8. Self-hosted experiment and prompt lineage instead of a hosted LLM ledger

- **Repo URL:** `https://github.com/mlflow/mlflow` (slice path 28, practice 28.2)
- **URL fetched:** `https://github.com/mlflow/mlflow`
- **Specific mechanism:** Versioned prompts with lineage, experiment tracking and a model registry; the platform is explicitly vendor-neutral and can run on a local server ("uvx mlflow server"). The control property is that the *record of what happened* is owned by the operator. **Excluded:** its AI Gateway, Databricks workspace and hosted demo are not user-control mechanisms and are not proposed here.
- **Evidence quote:** "Version, test, and deploy prompts with full lineage tracking." and "being an open-source platform, MLflow is vendor-neutral"
- **Gap:** `cli._json_payload()` carries `files_scanned`, `vocabulary_source` and `advisory_resolution` but no digest of the scanned bytes, so an advisory report cannot be tied to the exact input it assessed. `hux_outcome._envelope()` carries the needle list but not the canon version.
- **Concrete integration task:** In `engine/python/hux_engine/cli.py`, add `target_digest` to `_json_payload()` computed as `sha256` over the ordered `(display_path, file_bytes)` pairs already gathered by `_collect_files()` — a local hash over local bytes, no network. In `scripts/hux_outcome.py`, add `"canon_version"` to `_envelope()` from the first matched row's canon field. Code shape: `hashlib.sha256` over existing in-memory data + two additive envelope keys; do **not** install or start MLflow at Stage 0 — adopt only the *lineage shape* under ADR Stage-2.
- **Vision clause:** `anti-surveillance-local-first`; secondary `open-source`.
- **Confidence:** MEDIUM — upstream lineage features are verified; "use the shape, not the platform" is a project-fit judgement constrained by the Stage-0 freeze.

### 9. Turn-taking that reduces interruption, with an event-assertion test harness

- **Repo URL:** `https://github.com/livekit/agents` (slice path 14, practice 14.2)
- **URL fetched:** `https://raw.githubusercontent.com/livekit/agents/main/README.md`
- **Specific mechanism:** A transformer-based turn detector decides when the user has finished, explicitly to reduce interruptions; the stack is fully open source and self-hostable; and tests assert a sequence of typed events (`is_function_call`, `is_message`, judge) rather than a single final answer. **Excluded:** LiveKit Inference / hosted model endpoints — the self-hostable path is the one that matters here.
- **Evidence quote:** "Semantic turn detection: Uses a transformer model to detect when a user is done with their turn, helps to reduce interruptions." and "Builtin test framework: Write tests and use judges to ensure your agent is performing as expected."
- **Gap:** Both target CLIs are single-shot and non-cancellable in their documented interface: `hux_outcome.main()` and `cli.main()` run to completion; a long `repos --text` scan or a long `audit` cannot be interrupted with a partial, honestly-labelled result. There is no event-level test harness for emitted envelopes.
- **Concrete integration task:** In `engine/python/hux_engine/cli.py`, add `--partial-on-interrupt` to `_build_parser()` and catch `KeyboardInterrupt` in `main()` to emit a stamped partial envelope with `"status": "interrupted — NOT PROVEN"`, exit 2 (never exit 0); mirror the flag in `hux_outcome.build_parser()`/`main()`. Separately add `tests/test_cli_events.py` asserting ordered output events with plain `assert` on emitted dict keys (no LLM judge, because a hosted judge would violate the exclusions). Code shape: exception handler + deterministic test file.
- **Vision clause:** `human-first`; secondary `anti-surveillance-local-first`.
- **Confidence:** MEDIUM — quotes are exact; mapping "turn detection" to CLI interruptibility is an analogy, not an upstream feature.

### 10. Step-by-step control and read-only tools exposed through MCP

- **Repo URL:** `https://github.com/langflow-ai/langflow` (slice path 28, practice 28.3)
- **URL fetched:** `https://raw.githubusercontent.com/langflow-ai/langflow/main/README.md`
- **Specific mechanism:** A local interactive playground gives step-by-step control; components are source-editable; and any flow can be deployed as an MCP server with one line, i.e. the human decides which tool surface agents get. Official releases disable automatic login by default — an approval gate before use.
- **Evidence quote:** "Interactive playground to immediately test and refine your flows with step-by-step control." and "Deploy as an MCP server and turn your flows into tools for MCP clients."
- **Gap:** `hux_outcome._select()` gives no per-needle insight at run time (only the aggregated selection block in `_envelope()`), and neither tool exposes an agent-facing surface. The ADR has already ratified a **read-only, stateless stdio MCP server** as the agent-access layer, but no such server exists for these two command surfaces.
- **Concrete integration task:** Add `--explain-steps` to `hux_outcome.build_parser()` that, in `_select()`, records `(field, needle, bool)` per test and prints the trace before rows (shape: `Trace(fields=..., tests=[(needle, hit), ...])`). Add a new read-only server `engine/python/hux_engine/mcp_server.py` with two tools, `hux_outcome(outcome: str)` and `hux_audit(path: str)`, both calling the existing functions and returning the stamped envelopes verbatim; **no write tool, no network egress** (matches ADR §Stage-2 "MCP 2026-07-28 stateless stdio, read-only tools"). Code shape: thin wrappers, no new framework at Stage 0.
- **Vision clause:** `human-first`; secondary `open-source`.
- **Confidence:** HIGH — both quotes and the read-only MCP pattern are verified upstream and in the ADR.

### 11. Signed append-only log with a local-only data partition and signer quorum

- **Repo URL:** `https://github.com/holepunchto/hypercore` (slice path 31, practice 31.3)
- **URL fetched:** `https://github.com/holepunchto/hypercore`
- **Specific mechanism:** Integrity is verifiable in real time via signed Merkle trees; the manifest supports a quorum of signers (approval by threshold, not a single authority); a discovery key lets peers find data without leaking the verifying key; and a "User Data" store is explicitly local and non-replicated. This is provenance with user-held authority, not a certificate authority.
- **Evidence quote:** "Uses signed merkle trees to verify log integrity in real time." and "User Data is a key-value store that is persisted locally and is not replicated with the Hypercore."
- **Gap:** `cli._run_audit()` writes `--report` with a plain `report.write_text(...)` — mutable, unsigned, and with no record of which run produced it. `hux_outcome.main()` emits to stdout only. Neither has a run ledger, so an advisory packet cannot later be checked for silent alteration.
- **Concrete integration task:** Add `engine/python/hux_engine/run_ledger.py` with `def append(entry: dict[str, Any], path: Path) -> dict[str, str]` writing one JSON line carrying `prev_hash`, `entry_hash = sha256(canonical_json(entry) + prev_hash)`, and `label`, refusing to rewrite existing lines (open with `a` mode only). Add `--ledger <jsonl>` to `cli._build_parser()` and `hux_outcome.build_parser()`; call `append()` after successful emit. Code shape: append-only JSONL hash chain — **explicitly provenance, never a gate or self-certification**; genesis `prev_hash` is a fixed documented zero value.
- **Vision clause:** `anti-surveillance-local-first`; secondary `challenge-dogma`.
- **Confidence:** HIGH — quoted features are on the fetched page; the gap is the literal `write_text` call in `_run_audit()`.

### 12. Strict schema validation with standalone validators

- **Repo URL:** `https://github.com/ajv-validator/ajv` (slice path 27, practice 27.2)
- **URL fetched:** `https://raw.githubusercontent.com/ajv-validator/ajv/master/README.md`
- **Specific mechanism:** JSON Schemas are compiled into validators, strict mode rejects ambiguous schemas, schemas can be validated against a meta-schema, and standalone validation code can be generated — so the contract travels with the artifact and can be checked without the original tool. The user can verify an output without trusting the emitter.
- **Evidence quote:** "Ajv generates code to turn JSON Schemas into super-fast validation functions that are efficient for v8 optimization." and "validates schemas against meta-schema"
- **Gap:** `canon.py` validates *inputs* at load time, but the *output envelopes* are not schema-checked: `hux_outcome._emit_json()` just calls `json.dumps`, and `cli._emit_stamped_json()` likewise. A future edit could add or drop an envelope key with no detection.
- **Concrete integration task:** Add `canon/schemas/envelope.schema.json` (JSON Schema 2020-12, `"additionalProperties": false`, required `label|banner`, `command`, `count`, `rows`) and a validator hook with shape `def validate_envelope(obj: dict[str, Any]) -> None` in a new `engine/python/hux_engine/envelope.py`; call it at the top of `hux_outcome._emit_json()` and `cli._emit_stamped_json()`, raising `AuditError`-equivalent on mismatch so the tool fails closed (exit 2). Standalone-code generation is deferred — a new build step is not justified at Stage 0.
- **Vision clause:** `open-source`; secondary `human-first` (a checkable contract is a checkable promise).
- **Confidence:** MEDIUM — upstream mechanism verified; the exact envelope schema is a proposal, not a ratified contract.

### 13. Cookieless, anonymised, self-hosted measurement — or none at all

- **Repo URL:** `https://github.com/electerious/ackee` (slice path 46, practice 46.2)
- **URL fetched:** `https://raw.githubusercontent.com/electerious/ackee/master/README.md`
- **Specific mechanism:** Analytics run on the operator's own server, data is kept anonymised, and there is explicitly no unique-user tracking — therefore no consent banner is even necessary. The control property is that *measurement cannot identify a person* and the operator owns the store.
- **Evidence quote:** "No cookies: No unique user tracking and therefore no required cookie message" and "Ackee keeps tracked data anonymized to avoid that users are identifiable"
- **Gap:** Both tools correctly contain no telemetry, but neither makes that an asserted, testable property of its output envelope. `hux_outcome._envelope()` and `cli._json_payload()` say nothing about measurement, so a future contributor could add a "helpful" ping without contradicting any documented contract. The ADR says measurement is **none at launch** and only self-hosted/aggregate later.
- **Concrete integration task:** Add `"telemetry": "none"` to `_envelope()` (`hux_outcome.py`) and `_json_payload()` (`cli.py`), and add a static test `tests/test_no_egress.py` that greps the two source files for socket/http/telemetry imports and fails if any appear (a negative control in the ADR's sense). Code shape: one envelope key + one static negative-control test; do not install Ackee — adopt the *no-identifiable-measurement* rule.
- **Vision clause:** `anti-surveillance-local-first`; secondary `human-first`.
- **Confidence:** HIGH — quotes exact; envelope gap verified.

### 14. Durable local snapshots in open formats, with a local-only mode

- **Repo URL:** `https://github.com/ArchiveBox/ArchiveBox` (slice path 48, practice 48.2)
- **URL fetched:** `https://raw.githubusercontent.com/ArchiveBox/ArchiveBox/master/README.md`
- **Specific mechanism:** Pages are preserved locally in standard, redundant formats (HTML, JSON, PDF, WARC, SQLite) that remain readable without the tool itself; the third-party archive upload is opt-out-able for local-only mode. Provenance survives the death of the tool — the opposite of a vendor-held record. This is already named in the ADR's long-term-integrity row.
- **Evidence quote:** "no complex proprietary formats, all data is readable without needing to run ArchiveBox" and "can be disabled for local-only mode"
- **Gap:** `cli._run_audit()` persists only a single mutable JSON report; it does not preserve the scanned source bytes, the rule table, or the advisory resolution together, so a later reader cannot reconstruct what was assessed. `hux_outcome` persists nothing.
- **Concrete integration task:** Add `engine/python/hux_engine/snapshot.py` with `def write_snapshot(report: dict[str, Any], sources: list[tuple[str, bytes]], out_dir: Path) -> Path` emitting `index.json`, `report.json`, `sources.sha256` (one `sha256:<hex>` per display path) and a plain-text `README.txt` explaining the fields; add `--snapshot <dir>` to `cli._build_parser()` and an analogous flag to `hux_outcome.build_parser()`. Default behaviour is strictly local; **no third-party upload, no WARC writer yet** (deferred under the ADR's long-term-integrity trigger). Code shape: stdlib file writes into a named directory.
- **Vision clause:** `anti-surveillance-local-first`; secondary `open-source`.
- **Confidence:** HIGH — quotes exact; ADR already ratifies local ArchiveBox/WARC as the integrity direction.

### 15. Fine-tuned, locally-run dark-pattern candidate generation — with a caution

- **Repo URL:** `https://github.com/4darsh-Dev/CogniGaurd` (slice path 19, practice 19.3)
- **URL fetched:** `https://github.com/4darsh-Dev/CogniGaurd`
- **Specific mechanism:** A web extension uses a fine-tuned BERT classifier trained on a dark-pattern dataset to flag manipulative wording; the project documents local setup and keeps the trained checkpoint in a public model space. The user-control element is a *local classifier that flags candidates for a human*, not an autonomous blocker. **Caution:** the repo is small (21 stars at fetch time), its dataset is not described in the fetched page, and a model endpoint would be hosted if used as-is here — only the local-checkpoint pattern is eligible.
- **Evidence quote:** "empower users by identifying and combatting dark patterns on various websites" and "BERT Model: Fine-tuned for sophisticated pattern recognition."
- **Gap:** `cli._scan()` relies exclusively on regex `patterns` and the two `SourceInspector` structural checks; it has no opt-in candidate generator and no field distinguishing a regex hit from a locally-inferred candidate.
- **Concrete integration task:** Add `engine/python/hux_engine/ml_candidates.py` with `def score_candidates(text: str, checkpoint_path: Path) -> list[dict[str, Any]]` returning `{"span", "label", "score", "source": "local-model"}` and **refusing** any path that is a URL/remote id (raise `AuditError`); wire `--ml-candidates <path>` into `cli._build_parser()`/`_scan()` so candidates are appended with `"provenance": "advisory candidate only"`, never a confidence/verdict upgrade, and the existing BANNER/LABEL still applies. Use the ADR-ratified local runtime and per-checkpoint licence verification; no hosted inference. Code shape: one new module + one opt-in flag; validation harness from innovation 7 required before any claim.
- **Vision clause:** `human-first`; secondary `anti-surveillance-local-first`.
- **Confidence:** LOW — the classification claim is the upstream project's own statement, no independent performance evidence was fetched, and integration is only a design sketch.

---

## 3. Cross-cutting observation (not an innovation)

The strongest repeated mechanism is **"give the human the record, not the verdict."** Mozilla publishes a registry JSON; Fairlearn hands trade-offs back; InterpretML makes models editable; Hypercore makes integrity locally verifiable; ArchiveBox keeps bytes readable without its own tool; Ackee removes identifiability. The mirror image in the target code is already correct in principle — `BANNER` and `LABEL` refuse measurement — but the *machine-readable* fields that would let a human actually trace a row (canon version, content hash, matched needle, target digest, run ledger) are mostly absent. That is the highest-value, lowest-risk integration seam, and it requires no new framework and no network.

## 4. Explicitly excluded (do not adopt under this recipe)

- Hosted inference endpoints and per-query model APIs, including LiveKit's hosted inference examples, Hugging Face Hub remote-model default, and any LLM-judge service.
- Vendor lock-in surfaces: managed MLflow/Databricks workspace, hosted W&B training dashboard, Google Analytics-style hosted analytics, a hosted dark-pattern classifier endpoint.
- The shut-down Roo Code extension (`"The Roo Code Extension was shut down on May 15th."` — fetched): its mode separation was noted during research but **not** promoted to an innovation because the extension's availability depended on a vendor; it is recorded here only as a reversal-risk lesson that reinforces local-first tooling.
- Any score, ranking, certification, gate claim, or "validated" label derived from this report.

## 5. Limits of this evidence

- 15 innovations from 16 substantive fetches out of 118 slice-7 records; the remaining 102 records were not fetched in this pass. Absence of an innovation for a repo is not a finding about that repo.
- All claims are as of 2026-11-29 from the listed URLs; upstream pages can change.
- No proposed integration has been implemented, executed, or verified. `just verify` was not run; nothing here is a PASS.
