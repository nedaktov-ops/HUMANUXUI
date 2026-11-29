# RE-Slice 3 — anti-surveillance reverse engineering: mechanisms that enforce user control

**Agent**: RE-3 (custom recipe: anti-surveillance reverse engineer — find mechanisms that enforce
user control *technically*, not via policy text)
**Date**: 2026-11-29
**Inputs read in full**: `evidence/research-slice-3.json` (119 repos), `scripts/hux_privacy.py`,
`engine/js/primitives/consent-effect.js`
**Supporting local files read**: `scripts/hux_sbom.py`, `engine/js/adapters/storage.js`,
`engine/js/runtime.js`, `engine/evidence-bindings/consent-effect.json`, `canon/VOCABULARY.md` §1.1,
`evidence/component-analysis/slice-3.md`, `justfile`
**Web budget**: 18 URLs fetched — 16 GitHub repository pages plus 2 documentation sites linked
from those repositories. Every URL below is one that was actually fetched; every quote is copied
from fetched content. No URL, feature or quote was invented.

> **Status label: NOT PROVEN — reverse-engineering evidence, no gate claim.** No acceptance
> command was executed. No source file was modified; no git operation was run; no credential was
> created, read or used. Integration tasks below are *descriptions of work for a builder*, with an
> exact target path and an API shape — they are not implemented here.

---

## 1. Reading frame: assertion versus enforcement

The two artefacts named in the task state the desired property but do not bind it to a mechanism:

- `scripts/hux_privacy.py` is an offline source-text regex scanner over `engine/**`, `scripts/**`,
  `examples/**`, `prototypes/**`, `justfile`, `mkdocs.yml`. Its report carries
  `LABEL = "NOT PROVEN — advisory, not a gate"`, `"advisory": true`, `"gate": false`,
  `"claim": "none"`. `redact()` masks URL userinfo only; `code_view()` blanks comments and
  docstrings. It emits no credential detector, no binary/archive/history scan, no licence
  verification, no file hashes and no runtime effect — a finding is a *report row*, not a block.
- `engine/js/primitives/consent-effect.js` computes `granted`, `revoked`, per-purpose `effects`
  and a frozen `export`. Withdrawal calls `adapters.deleteNamespace(namespace)` and
  `adapters.stopBehaviours()`, but both adapters are caller-injected and neither the primitive nor
  `engine/js/runtime.js` ties a decision to a storage key, a script, or a behaviour mount.
  `withdrawal.effective` is a *computed assertion*; `createStorage().clear()` in
  `engine/js/adapters/storage.js` removes only keys in that instance's `owned` set (no TTL, no
  namespace sweep, no encryption), so "withdrawal removes state" is not established across
  instances or sessions. The runtime mounts `consent-effect` as one of thirteen equal declarative
  behaviours with no ordering or capability gate.

The recurring gap is therefore the same shape in every row: **we describe the property in a
returned object or a report label; the superior repository binds the property to an enforceable
mechanism.** This document records the binding mechanism only — no source code is vendored and no
commercial/cloud tier is proposed. Where a repository has a paid or hosted arm (Umami, Koko,
AppFlowy, Nextcloud, ownCloud, TruffleHog), only the self-hosted open-source core is in scope.

**Vision clause** for every row is the ratified closed-set token `anti-surveillance-local-first`
(verified verbatim at `canon/VOCABULARY.md` §1.1 line 40 and `scripts/hux_privacy.py` line 50,
mapping to V1). No `Vn` string and no new token is used as a clause value. **Confidence** uses the
closed enum `HIGH | MEDIUM | LOW` from `canon/VOCABULARY.md` §3.

---

## 2. Innovation index

| # | Repo URL | Enforcement family | Confidence |
|---:|---|---|---|
| 1 | https://github.com/orestbida/cookieconsent | consent — script gating before consent | HIGH |
| 2 | https://github.com/cavi-au/Consent-O-Matic | consent — per-category rule execution | HIGH |
| 3 | https://github.com/EFForg/privacybadger | consent — machine-readable opt-out signals | HIGH |
| 4 | https://github.com/umami-software/umami | self-hosted analytics — cookieless | MEDIUM |
| 5 | https://github.com/ibericode/koko-analytics | data minimisation — retention cleanup | HIGH |
| 6 | https://github.com/simplex-chat/simplex-chat | local encryption — no user identifiers | HIGH |
| 7 | https://github.com/perkeep/perkeep | local ownership — content-addressed store | MEDIUM |
| 8 | https://github.com/AppFlowy-IO/AppFlowy | local-first workspace — self-hosted data | MEDIUM |
| 9 | https://github.com/nextcloud/server | local encryption — server-side encryption | MEDIUM |
| 10 | https://github.com/owncloud/core | supply chain — signed commits, CI allowlist | MEDIUM |
| 11 | https://github.com/trufflesecurity/trufflehog | secret scanning — verified detection, fail code | HIGH |
| 12 | https://github.com/evilmartians/lefthook | local enforcement — pre-commit hooks | HIGH |
| 13 | https://github.com/aboutcode-org/scancode-toolkit | SBOM — full-text licence comparison | HIGH |
| 14 | https://github.com/tinyplex/tinybase | data minimisation — local-first schemas | HIGH |
| 15 | https://github.com/OpenHumans/open-humans | data minimisation — participant-controlled donation | LOW |
| 16 | https://github.com/w3c/did | identity — user-controlled identifiers | MEDIUM |

Repos 1–12, 14–16 appear in `evidence/research-slice-3.json` (some under a different-cased key;
the canonical `url` field is listed above and was fetched). Repo 13 is **not** in that slice: its
URL is present in `evidence/github-slice-3.json` and `evidence/github-link-inventory.json`; it is
listed here because the task explicitly prioritises SBOM and no SBOM-capable repo exists in the
119-repo slice. This provenance is stated rather than hidden.

---

## 3. Innovations

### 1 — CookieConsent: gating before execution

- **repo URL**: https://github.com/orestbida/cookieconsent
- **URL fetched**: https://github.com/orestbida/cookieconsent and its linked docs
  https://cookieconsent.orestbida.com/ (2026-11-29)
- **specific enforcement mechanism**: Scripts are held unexecuted until an explicit grant; the
  tool is a consent-management gate over *execution*, not a banner. It exposes a documented opt-out
  path and keyboard/screen-reader control, so refusal is an executable first-class path.
- **short evidence quote**: "Blocks scripts until explicit consent is given and provides clear opt out options."
- **gap**: `scripts/hux_privacy.py` reports a script as a finding but never detects whether a
  side-effecting mount is *reachable before a grant*; `engine/js/primitives/consent-effect.js`
  returns `effects[key].accepted` and `granted` but has no `gate` callback consulted by
  `engine/js/runtime.js`, so a non-granted purpose is merely labelled, not blocked.
- **concrete integration task**: Extend `engine/js/primitives/consent-effect.js` to return a
  `gate` object with shape `gate: { allow(purpose, action) -> boolean, denied: string[] }`,
  derived only from `decisions[key] === true` (default deny for any purpose/action pair not
  explicitly granted). In `engine/js/runtime.js`, add a `preConsent` phase that collects every
  side-effecting mount and defers it until `gate.allow(purpose, action)` is true; add a case to
  `engine/tests/js/consent-effect.test.mjs` asserting that an ungranted purpose yields zero
  adapter invocations and that refusal and acceptance are both one-step paths.
- **vision clause**: `anti-surveillance-local-first`
- **confidence**: HIGH — the "blocks scripts until explicit consent" claim is quoted from the
  fetched docs site. Caveat: adopt the gating model only; do not adopt any hosted service.

### 2 — Consent-O-Matic: rule-driven, per-category consent application

- **repo URL**: https://github.com/cavi-au/consent-o-matic (canonical `url`:
  https://github.com/cavi-au/Consent-O-Matic)
- **URL fetched**: https://github.com/cavi-au/Consent-O-Matic (2026-11-29)
- **specific enforcement mechanism**: Consent preferences are stored locally in the browser and
  *applied automatically* through declarative JSON rules against detected consent platforms. A
  rule has `detectors` plus ordered `methods` (`HIDE_CMP`, `OPEN_OPTIONS`, `DO_CONSENT`,
  `SAVE_CONSENT`) and a `consent` action with a fixed category alphabet (A–F, X) plus
  matcher/toggle-action pairs that verify and correct the on-screen state. This is enforcement by
  re-writing state to match a stored preference, not by displaying a choice.
- **short evidence quote**: "Your preferences and settings are stored directly in your browser" and
  "There are 4 methods supported by Consent-O-Matic. `OPEN_OPTIONS`, `DO_CONSENT`, `SAVE_CONSENT`, `HIDE_CMP`".
- **gap**: `engine/js/primitives/consent-effect.js` has a flat `decisions[key]` map but no stable
  category vocabulary and no verification pass that re-reads state after an adapter runs; its
  `export` records `ok` flags without confirming the post-condition. `scripts/hux_privacy.py`
  has no rule/state-drift detector at all.
- **concrete integration task**: Add a `verify` adapter to `engine/js/primitives/consent-effect.js`
  with shape `adapters.readState(purpose) -> boolean|undefined`; after `deleteNamespace` and
  `stopBehaviours`, call it per revoked purpose and set `withdrawal.effective` only when every
  revoked purpose reads back `false`. Freeze a category enum in a new
  `engine/js/primitives/consent-categories.js` (closed set mirroring the source's A–F/X idea,
  with no new token admitted). Add a state-drift case to
  `engine/tests/js/consent-effect.test.mjs`: a throwing/misreporting `readState` must force
  `effective: false`.
- **vision clause**: `anti-surveillance-local-first`
- **confidence**: HIGH — methods, rule structure, category list and local-only storage are quoted
  from the fetched README. Caveat: the source's optional "report a broken site" flow contacts an
  external host; do not adopt that path.

### 3 — Privacy Badger: opt-out as a machine-readable signal with escalation

- **repo URL**: https://github.com/efforg/privacybadger (canonical `url`:
  https://github.com/EFForg/privacybadger)
- **URL fetched**: https://github.com/EFForg/privacybadger (2026-11-29)
- **specific enforcement mechanism**: Emits Global Privacy Control and Do Not Track signals
  automatically, observes whether trackers honour them, and escalates to learned blocking when
  they do not. Potentially useful trackers are replaced by click-to-activate widgets, so the
  default state is inert and activation is an explicit user act.
- **short evidence quote**: "If trackers ignore these signals, Privacy Badger will learn to block them." and
  "click-to-activate replacements for potentially useful trackers".
- **gap**: Neither local artefact emits or checks any global opt-out signal.
  `scripts/hux_privacy.py` treats every analytics token as a finding without distinguishing a
  "signalled and honoured" path from an unchecked one; `consent-effect.js` has no notion of a
  default-inert widget or escalation when a downstream behaviour ignores withdrawal.
- **concrete integration task**: In `engine/js/primitives/consent-effect.js`, add an `emitSignal`
  adapter with shape `adapters.emitSignal({signal: 'GPC', purpose}) -> {invoked, ok}` and record it
  in `export.withdrawal` alongside `deleteNamespace`/`stopBehaviours`. In
  `engine/js/adapters/dom.js`, add a `clickToActivate` mount that renders an inert placeholder and
  only calls the underlying behaviour on an explicit activation event; register it in
  `engine/js/runtime.js` as `data-hux-click-to-activate`. Add a negative-control case in
  `engine/tests/js/consent-effect.test.mjs` where a downstream behaviour ignores the signal and
  the export must not claim `effective`.
- **vision clause**: `anti-surveillance-local-first`
- **confidence**: HIGH — GPC, DNT, learned blocking and click-to-activate are quoted from the
  fetched README.

### 4 — Umami: self-hosted, cookieless analytics as a local deployment

- **repo URL**: https://github.com/umami-software/umami
- **URL fetched**: https://github.com/umami-software/umami (2026-11-29)
- **specific enforcement mechanism**: Analytics are deployed on infrastructure the operator owns
  (source install / Docker Compose against their own PostgreSQL) and operate without cookies or
  cross-site identifiers, so measurement does not require a consent banner for tracking cookies.
- **short evidence quote**: "No cookies, no surveillance, self-hosted or in the cloud."
- **gap**: `scripts/hux_privacy.py` has no way to distinguish a cookieless local counter from an
  embedded third-party analytics token — both are findings under `TEL-*`/`URL-001`.
  `consent-effect.js` has no link to any measurement path, so a future counter could be mounted
  without a purpose grant.
- **concrete integration task**: Add a new advisory verifier `scripts/hux_private_metrics.py`
  (stdlib only; shape `collect(events, decisions, salt) -> aggregates`) that counts only events
  whose purpose is explicitly granted, keys by an in-memory salt that is never written to disk,
  and writes aggregates only under `/tmp/opencode/`. Add `scripts/hux_private_metrics.py.license`
  (REUSE sidecar) and `engine/tests/python/test_hux_private_metrics.py` asserting no raw UA, IP,
  domain or persistent salt appears in output. Do not wire a new recipe until the files are tracked.
- **vision clause**: `anti-surveillance-local-first`
- **confidence**: MEDIUM — the cookieless/self-hosted claim is quoted from the fetched README;
  no retention or hashing detail was verified in that page, so none is claimed here. Caveat: adopt
  the self-hosted core only, never the hosted cloud service.

### 5 — Koko Analytics: data minimisation with a scheduled retention sweep

- **repo URL**: https://github.com/ibericode/koko-analytics
- **URL fetched**: https://github.com/ibericode/koko-analytics (2026-11-29)
- **specific enforcement mechanism**: Statistics are collected and stored entirely on the
  operator's own server with no personal data; returning visitors are detected without cookies;
  a stated feature periodically deletes historical data older than a configured number of months
  or years. The collection endpoint bypasses the CMS, reducing what is processed at all.
- **short evidence quote**: "no personal data is processed or stored, everything runs on your own server and can be used without cookies" and
  "Periodically clean-up historical data older than a specified number of months or years."
- **gap**: `scripts/hux_privacy.py` never checks retention — a store can accumulate indefinitely
  and still produce no findings. `consent-effect.js` claims `withdrawal.removesState` from an
  adapter's `ok` flag but has no retention clock and no server-side sweep.
- **concrete integration task**: In `engine/js/adapters/storage.js`, extend `createStorage()` with
  an optional `retentionMs` field and an exported `sweep(now) -> {removed, kept}` shape that
  deletes owned keys older than the window; keep the existing synchronous contract. In
  `engine/js/primitives/consent-effect.js`, add `adapters.sweep(retentionMs)` to the withdrawal
  sequence and include its result in `export.withdrawal`. Add a case to
  `engine/tests/js/storage.test.mjs` with an injected clock asserting that expired keys are gone
  and that `clear()` and `sweep()` differ.
- **vision clause**: `anti-surveillance-local-first`
- **confidence**: HIGH — both claims are quoted from the fetched README. Caveat: the repo has a
  paid Pro tier; only the open-source GPL core is in scope.

### 6 — SimpleX Chat: local data ownership plus identifiers that do not exist

- **repo URL**: https://github.com/simplex-chat/simplex-chat
- **URL fetched**: https://github.com/simplex-chat/simplex-chat (2026-11-29)
- **specific enforcement mechanism**: The protocol uses disposable unidirectional queues and no
  persistent user identifier — not even a random number — so servers hold no user records and no
  social graph. All user data lives on the client device; relays hold messages only transiently
  until receipt. Double-ratchet end-to-end encryption with an additional layer protects content
  that must transit.
- **short evidence quote**: "SimpleX has no identifiers assigned to the users - not even random numbers." and
  "SimpleX stores all user data on client devices, the messages are only held temporarily on SimpleX relay servers until they are received."
- **gap**: `scripts/hux_privacy.py` detects no identifier or persistence-shape primitive — a
  stable ID written to storage is invisible to it. `consent-effect.js` always namespaces effects
  under a constant `hux-consent` value when no namespace is supplied, with no per-purpose or
  per-session separation, so state can correlate across contexts.
- **concrete integration task**: In `engine/js/primitives/consent-effect.js`, change
  `namespaceText()` so the default namespace includes a caller-supplied ephemeral session id and
  expose `export.namespaceScope: 'session'|'persistent'`; require an explicit opt-in for
  `'persistent'`. In `scripts/hux_privacy.py`, add a stdlib rule family `ID-*` detecting writes of
  stable identifiers to storage (token assembled via `cat()` like the existing rules, advisory
  severity, no relaxation flag). Add cases in `engine/tests/js/consent-effect.test.mjs` and
  `engine/tests/python/test_evidence_map.py` as appropriate; never add an allowlist that turns a
  hit into a pass.
- **vision clause**: `anti-surveillance-local-first`
- **confidence**: HIGH — both quotes are from the fetched README. Caveat: this is a design
  precedent for identifier minimisation, not a recommendation to vend a messaging stack.

### 7 — Perkeep: personal storage with explicit client/server trust configuration

- **repo URL**: https://github.com/perkeep/perkeep
- **URL fetched**: https://github.com/perkeep/perkeep and its linked docs
  https://perkeep.org/doc/ (2026-11-29)
- **specific enforcement mechanism**: Storage is a system the user runs and configures
  themselves; the client requires a configuration file to connect "securely" to a chosen server,
  and the architecture documents JSON signing and blob storage as first-class layers. Access and
  sync are decisions of the owner rather than defaults of a vendor.
- **short evidence quote**: "your personal storage system for life: a way of storing, syncing, sharing, modelling and backing up content" and
  "Clients need this configuration file to securely connect to your Perkeep server(s)".
- **gap**: `scripts/hux_privacy.py` never inspects where a write is directed — same-source and
  remote-sink writes look identical if the transport is injected. `consent-effect.js` treats all
  adapters as trusted functions and records only `invoked`/`ok`, never the destination of the
  deleted or written namespace.
- **concrete integration task**: In `engine/js/primitives/consent-effect.js`, require adapters to
  expose `adapters.describeTarget(namespace) -> {backend, owner, remote: boolean}` and refuse to
  mark `removesState: true` when `remote === true` unless the purpose was explicitly granted for
  remote handling. In `engine/js/adapters/storage.js`, add a `remote: false` field to the frozen
  handle returned by `createStorage()` and keep `prefer` limited to the existing
  `indexeddb|localstorage|memory` set. Add a case in `engine/tests/js/storage.test.mjs` proving a
  remote-marked driver is rejected by the consent gate.
- **vision clause**: `anti-surveillance-local-first`
- **confidence**: MEDIUM — the personal-storage and secure-client-config claims are quoted; the
  fetched docs list JSON signing and blob storage but do not state an at-rest cipher, so no
  encryption claim is made here.

### 8 — AppFlowy: local-first workspace with a documented self-host path

- **repo URL**: https://github.com/appflowy-io/appflowy (canonical `url`:
  https://github.com/AppFlowy-IO/AppFlowy)
- **URL fetched**: https://github.com/AppFlowy-IO/AppFlowy (2026-11-29)
- **specific enforcement mechanism**: The product's stated control mechanism is deployment
  choice — a documented step-by-step self-hosting route and native clients — so the data plane
  stays under the user's control rather than a vendor's default cloud.
- **short evidence quote**: "AppFlowy is the AI workspace where you achieve more without losing control of your data" and
  "Self-hosting AppFlowy".
- **gap**: `scripts/hux_privacy.py` scans only source text and cannot verify a deployment claim;
  `consent-effect.js` has no notion of "where the data lives", so a grant can cover a remote
  backend unintentionally.
- **concrete integration task**: Add a deployment-invariant check to
  `scripts/hux_privacy.py`: a `DEP-*` advisory rule (stdlib, same `cat()` fragment discipline)
  that flags any new executable URL outside an explicitly committed local-endpoint allowlist, and
  emit `deployment: 'self-hosted-asserted'` in the report scope. In
  `engine/js/primitives/consent-effect.js`, add `export.withdrawal.dataResidency` derived from
  `adapters.describeTarget()`. Add a negative-control case in
  `engine/tests/js/consent-effect.test.mjs` where the adapter reports a remote target and the
  export must not claim local control.
- **vision clause**: `anti-surveillance-local-first`
- **confidence**: MEDIUM — control-of-data claim and self-hosting link are quoted; no specific
  cryptographic mechanism was verified in the fetched page. Caveat: exclude the vendor cloud.

### 9 — Nextcloud Server: encryption as an advertised server capability

- **repo URL**: https://github.com/nextcloud/server
- **URL fetched**: https://github.com/nextcloud/server (2026-11-29)
- **specific enforcement mechanism**: A self-hosted server whose stated security posture combines
  built-in encryption mechanisms with two-factor authentication and a public bug-bounty process;
  the repository also carries a REUSE licence badge and a `REUSE.toml`, making component
  provenance inspectable alongside the runtime controls.
- **short evidence quote**: "Security with our encryption mechanisms, HackerOne bounty program and two-factor authentication." and
  "You can store your files, contacts, calendars, and more on a server of your choosing."
- **gap**: `scripts/hux_privacy.py` cannot verify that a stored value is encrypted — plaintext and
  ciphertext look identical to a regex scanner. `consent-effect.js` deletes namespaces but never
  states whether the underlying adapter encrypted them at rest.
- **concrete integration task**: In `engine/js/adapters/storage.js`, add an optional
  `encrypt` adapter with shape `encrypt.serialize(value) -> string` /
  `encrypt.deserialize(raw) -> value`, applied inside the existing `serialize()`/`deserialize()`
  functions, and expose `encrypted: boolean` on the frozen handle. Keep synchronous semantics and
  use only a caller-supplied Web Crypto bridge — never a local cipher. Add a case in
  `engine/tests/js/storage.test.mjs` asserting that an injected bridge round-trips and that a
  raw storage read does not equal the plaintext.
- **vision clause**: `anti-surveillance-local-first`
- **confidence**: MEDIUM — encryption mechanisms and self-chosen server are quoted from the
  README; the fetched page does not name the cipher or key management, so none is asserted.
  Caveat: exclude Nextcloud Enterprise and hosted sign-up.

### 10 — ownCloud Core: supply-chain control enforced by policy in CI

- **repo URL**: https://github.com/owncloud/core
- **URL fetched**: https://github.com/owncloud/core (2026-11-29)
- **specific enforcement mechanism**: Two machine-checkable contributor rules: every commit must
  be PGP/GPG signed and carry a DCO sign-off, and workflows may only use a closed allowlist of
  action sources. This makes provenance of what enters the tree an enforceable condition rather
  than a statement in a README.
- **short evidence quote**: "All commits **must** be PGP/GPG signed." and
  "GitHub Actions Policy: Workflows may only use actions that are (a) owned by `owncloud`, (b) created by GitHub (`actions/*`), or (c) verified in the GitHub Marketplace."
- **gap**: `scripts/hux_privacy.py` has no provenance field in its report and no way to flag an
  unverified third-party artifact; `engine/js/primitives/consent-effect.js` records adapter
  `ok` flags but not who supplied the adapter, so an untrusted callback can satisfy a consent
  export.
- **concrete integration task**: Extend `scripts/hux_sbom.py` (the existing CycloneDX-lite tool,
  not a new file) with a `provenance` field per component shaped
  `{signature: 'signed'|'unsigned', origin: 'first-party'|'verified-marketplace'|'unknown'}` and
  make `unknown` force `NOASSERTION`. Extend `engine/tests/python/test_sbom.py` with an unsigned
  component row that must not be marked shippable. Do not add a git hook here: this agent does no
  git operation.
- **vision clause**: `anti-surveillance-local-first`
- **confidence**: MEDIUM — both rules are quoted from the fetched README. Caveat: the repository
  is under commercial stewardship; adopt the self-hosted AGPL core and the two policy rules only.

### 11 — TruffleHog: secret detection with a distinct failure exit code

- **repo URL**: https://github.com/trufflesecurity/trufflehog
- **URL fetched**: https://github.com/trufflesecurity/trufflehog (2026-11-29)
- **specific enforcement mechanism**: Classifies 800+ credential shapes; provides a separate
  `--fail` exit code (183) so a hit is unambiguous to automation; offers `--no-verification`,
  SARIF output for inline PR findings, filesystem/git-history/archives/images scanning, and
  cosign-signed release checksums. The separation of *detection* from *verification* matters:
  verification performs provider API calls (egress), so the local posture must use the former.
- **short evidence quote**: "TruffleHog classifies over 800 secret types, mapping them back to the specific identity they belong to." and
  "The `--fail` flag will return an 183 error code if valid credentials are found."
- **gap**: `scripts/hux_privacy.py` is a network/telemetry detector only — a credential-shaped
  string in a note, fixture or generated evidence is invisible to it; its `redact()` masks only
  URL userinfo. `consent-effect.js` is unrelated to discovery and must not be extended with a
  scanner; the gap belongs in a separate advisory tool.
- **concrete integration task**: Add `scripts/hux_secret_scan.py` (stdlib only, no network, no
  verification, no git) with shape `scan(root) -> findings` where each finding carries
  `{file, line, detector_id, sha256_fingerprint, severity, vision_clause}` and *never* the raw
  value; emit a report with `label`, `advisory: true`, `gate: false`, `claim: "none"`. Add
  `scripts/hux_secret_scan.py.license`, a benign fixture under `fixtures/secret-fixture.txt`, and
  `engine/tests/python/test_secret_scan.py`. Use a distinct non-zero exit for hits, mirroring the
  source's 183 idea without invoking the source tool.
- **vision clause**: `anti-surveillance-local-first`
- **confidence**: HIGH — the 800+ classification, `--fail` 183, `--no-verification`, SARIF and
  cosign statements are quoted from the fetched README. Caveat: never enable verification (it
  sends candidate credentials to provider APIs) and never use the hosted Enterprise product.

### 12 — Lefthook: fast local hooks as the enforcement point

- **repo URL**: https://github.com/evilmartians/lefthook
- **URL fetched**: https://github.com/evilmartians/lefthook (2026-11-29)
- **specific enforcement mechanism**: A single dependency-free binary runs configured checks
  locally in parallel, with per-job file/glob filters, tags and explicit `run` targets — so a
  policy becomes a pre-commit/pre-push condition rather than a document. It also offers a
  `lefthook-local.yml` skip override; that feature is a *relaxation switch* and is explicitly
  **not** adopted here.
- **short evidence quote**: "It is single dependency-free binary which can work in any environment." and
  "If you are a frontend/backend developer and want to skip unnecessary commands or override something in Docker."
- **gap**: `scripts/hux_privacy.py` explicitly has "no fix mode and no relaxation switch", but it
  is advisory and therefore runs only when someone invokes it; there is no local pre-commit
  binding. `consent-effect.js` has no hook concept.
- **concrete integration task**: Extend the existing `scripts/controls.py` (do not create a new
  hook runner) with a pure function `local_checks() -> tuple[str, ...]` listing the offline
  checks that should run before a change lands, and a `no_skip` invariant that rejects any config
  entry whose effect is to skip one of them. Add `engine/tests/python/test_controls.py` cases
  proving a skip entry fails closed. No git hook is installed by this agent; the file is a
  specification for a builder to wire.
- **vision clause**: `anti-surveillance-local-first`
- **confidence**: HIGH — the binary/parallel/filters claims and the local skip feature are quoted
  from the fetched README. Caveat: adopt local execution only; reject the skip override.

### 13 — ScanCode Toolkit: SBOM derived by full-text comparison

- **repo URL**: not in `evidence/research-slice-3.json`; present in
  `evidence/github-slice-3.json` and `evidence/github-link-inventory.json` as
  https://github.com/aboutcode-org/scancode-toolkit
- **URL fetched**: https://github.com/aboutcode-org/scancode-toolkit (2026-11-29)
- **specific enforcement mechanism**: Provenance is a generated artefact, not prose: full
  red-line comparison against a licence-text database instead of approximate regex; detection in
  source *and binary* files; Package URLs; output as CycloneDX or SPDX; 30,000+ tests per commit.
- **short evidence quote**: "does a full comparison (also known as diff or red line comparison) between a database of license texts and your code instead of relying only on approximate regex patterns" and
  "You can save your scan results as **JSON, YAML, HTML, CycloneDX or SPDX**".
- **gap**: `scripts/hux_sbom.py` already emits CycloneDX-lite, but licence status is copied from
  `evidence/licence-inventory.csv` (`spdx_status`) and component hashes are absent — the SBOM
  describes what a CSV says, not what a full-text comparison established. `hux_privacy.py` has no
  component inventory at all.
- **concrete integration task**: Extend `scripts/hux_sbom.py`: add a `hashes: [{"alg":"SHA-256","content":...}]`
  field per component by hashing the matching `LICENSES/<id>.txt`; add a machine-derived
  `license_evidence` field with shape `{method: 'full-text'|'declared', matched_file, ok}` and
  force `NOASSERTION` when `method != 'full-text'` and the token is not in `EXTRA_SPDX_IDS`.
  Extend `engine/tests/python/test_sbom.py` to assert every component has a hash and that a
  declared-only licence is NOASSERTION. Keep the existing no-network, no-write-to-ROOT rules.
- **vision clause**: `anti-surveillance-local-first`
- **confidence**: HIGH — full-text comparison, SPDX/CycloneDX output and 30,000+ tests are quoted
  from the fetched README. Caveat: adopt the mechanism, not the tool's optional server app or
  commercial support.

### 14 — TinyBase: schemas and mergeable state keep data local by construction

- **repo URL**: https://github.com/tinyplex/tinybase
- **URL fetched**: https://github.com/tinyplex/tinybase (2026-11-29)
- **specific enforcement mechanism**: Data lives on the device and works offline; sync is an
  explicit `MergeableStore`/CRDT operation rather than an implicit cloud default. Tables and values
  are constrained by runtime schemas that reject unexpected shapes, and the library reports 100%
  test coverage. This is data minimisation enforced by a schema and by opt-in synchronisation.
- **short evidence quote**: "local-first apps: where data is stored locally on the user's device and that can be run offline." and
  "TinyBase is a reactive in-memory data store with persistence and synchronization for local-first JavaScript and TypeScript apps that need to feel instant, work offline, and stay consistent when they come back online."
- **gap**: `engine/js/adapters/storage.js` accepts any JSON-serialisable value with no schema and
  offers only `write`/`readBack`/`clear`; `consent-effect.js` cannot revoke an individual cell,
  only whole namespaces via injected callbacks. `scripts/hux_privacy.py` has no schema-drift check.
- **concrete integration task**: In `engine/js/adapters/storage.js`, add an optional `schema`
  argument with shape `{validate(key, value) -> boolean}` applied in `write()` before `active.set`,
  and add `remove(key)` to the frozen handle so a withdrawal can delete one purpose's key without
  clearing the instance. In `engine/js/primitives/consent-effect.js`, add
  `adapters.removePurposeKey(purpose)` to the withdrawal sequence and record its result per
  purpose in `export`. Add schema-rejection and single-key-revocation cases to
  `engine/tests/js/storage.test.mjs` and `engine/tests/js/consent-effect.test.mjs`.
- **vision clause**: `anti-surveillance-local-first`
- **confidence**: HIGH — the local-first/offline summary, runtime schemas and 100% coverage claim
  are quoted from the fetched README.

### 15 — Open Humans: participant-controlled data donation

- **repo URL**: https://github.com/openhumans/open-humans (canonical `url`:
  https://github.com/OpenHumans/open-humans)
- **URL fetched**: https://github.com/OpenHumans/open-humans (2026-11-29)
- **specific enforcement mechanism**: The slice JSON describes this as a participant-owned
  data-donation platform; the repository structure (`private_sharing/`, `public_data/`,
  `data_import/`) separates private connections from public contributions, which is the
  enforcement-relevant shape: a participant decides which source connects and what becomes public.
- **short evidence quote**: "This repository contains the code for the Open Humans Website." — the
  fetched README is setup-oriented; the "participant-owned data-donation platform" wording comes
  from `evidence/research-slice-3.json`, **not** from the README, and is attributed accordingly.
- **gap**: `scripts/hux_privacy.py` cannot tell a private-purpose write from a public one;
  `consent-effect.js` has a binary `granted/withdrawn` decision but no scope field distinguishing
  "local use" from "shared with a named recipient", so a grant can be over-broad.
- **concrete integration task**: In `engine/js/primitives/consent-effect.js`, add a `scope` field
  per purpose with a closed set `{"local", "named-recipient"}` and require an explicit recipient
  identifier when scope is `named-recipient`; include `scope` in `export.effects`. In
  `scripts/hux_privacy.py`, add an advisory `SHARE-*` rule family flagging write calls that pass an
  external recipient without a corresponding scope grant. Add a negative-control case in
  `engine/tests/js/consent-effect.test.mjs` where a `local` scope is used with a remote recipient
  and `effective` must be false.
- **vision clause**: `anti-surveillance-local-first`
- **confidence**: LOW — the participant-ownership characterisation is from the slice JSON summary,
  not verified in the fetched README; only the directory separation is directly observed. Treat
  this row as a hypothesis to re-verify before incorporation.

### 16 — W3C DID: identifiers that do not depend on a central registry

- **repo URL**: https://github.com/w3c/did
- **URL fetched**: https://github.com/w3c/did (2026-11-29)
- **specific enforcement mechanism**: A specification whose identifiers are controlled by their
  holder rather than issued by a central registry; the slice JSON records the "without a central
  registry" property. Enforcement is structural — resolution is bound to a document the holder
  controls, not to an account at a service.
- **short evidence quote**: "This is the repository of the W3C’s specification on Decentralized Identifier Specification v1.0, developed by the DID Working Group."
- **gap**: `scripts/hux_privacy.py` has no identifier-origin rule; `consent-effect.js` derives its
  default namespace from a constant string, so the namespace is not holder-controlled.
- **concrete integration task**: In `engine/js/primitives/consent-effect.js`, make `namespace`
  an opaque, caller-supplied handle validated as a non-empty string with no embedded personal
  data, and add `export.namespaceOrigin: 'caller'|'default'`; default namespaces must be marked
  `'default'` and cannot be used for a `named-recipient` scope. Add a case in
  `engine/tests/js/consent-effect.test.mjs` asserting that a default namespace with a remote
  recipient is rejected.
- **vision clause**: `anti-surveillance-local-first`
- **confidence**: MEDIUM — the repository identity and spec version are quoted from the README;
  the "without a central registry" characterisation is from `evidence/research-slice-3.json`, not
  verified in that README.

---

## 4. Cross-cutting observations

1. **Consent enforcement (rows 1–3)**: all three bind a stored preference to an action —
   execution gating, state re-writing, or signal-then-block. Our primitive only *reports* a
   decision. The smallest correct change is a `gate.allow()` consulted before any mount and a
   post-condition read-back before `effective` is exported.
2. **Local encryption and ownership (rows 6–9)**: the recurring mechanism is that data stays on a
   device/server the user chose and that transport or identity is explicitly configured. None of
   the fetched pages supports a claim about a specific at-rest cipher for our engine; any
   encryption adapter must be injected, never invented.
3. **Secret scanning and SBOM (rows 10–13)**: the strong pattern is a *distinct machine verdict*
   — exit 183, `NOASSERTION`, full-text match, signed checksums. Our existing tools emit advisory
   JSON with `gate: false`; that is honest but cannot block. Keep the advisory label and add
   machine-checkable fields (fingerprints, hashes, provenance) rather than claiming a gate.
4. **Data minimisation and self-hosted analytics (rows 4, 5, 14–16)**: retention sweeps, schemas
   and scope-limited grants are mechanisms; "no surveillance" in prose is not. Where a source has
   a hosted or paid tier, only the self-hosted open-source core was read and cited.
5. **Do not import relaxation paths**: Lefthook's local skip override and TruffleHog's live
   verification are exactly the "flag that turns a hit into a pass" / egress paths that
   `hux_privacy.py` refuses by construction. They are recorded as anti-patterns, not adopted.

**End of record. No gate claim is made.**
