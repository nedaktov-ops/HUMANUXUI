# Slice 3 — component analysis: mechanisms that make consent and anti-surveillance real

**Analyst**: ANALYST G-3 (custom recipe: privacy/security component hunter)
**Date**: 2026-11-29
**Inputs read in full**: `evidence/github-slice-3.json` (139 repos, slice 3), `scripts/hux_privacy.py`, `engine/js/primitives/symmetric-consent.js`
**Supporting local files read**: `engine/js/runtime.js`, `engine/js/adapters/storage.js`, `engine/js/package.json`, `justfile`, `canon/VOCABULARY.md` §1.1, `engine/validate_evidence_map.py` header
**Web budget**: exactly 15 repo pages fetched (limit respected). No URL or capability below was invented.

> **Status label: NOT PROVEN — analyst evidence, no gate claim.** No acceptance command in this
> document has been executed by this analysis. Every command is a *proposed* check, printed so a
> builder can run it after implementing the task. No code, no git operation and no credential was
> created, read or used while producing this file.

---

## 1. What "real, not declarative" means here

The two local artefacts under review state the desired behaviour but do not enforce it:

- `scripts/hux_privacy.py` is an **offline source-text regex scanner**. It scans only
  `engine/**`, `scripts/**`, `examples/**`, `prototypes/**`, `justfile`, `mkdocs.yml`; it strips
  comments and SPDX lines; it emits `LABEL = "NOT PROVEN — advisory, not a gate"`,
  `"advisory": true`, `"gate": false`, `"claim": "none"`. The `justfile` explicitly requires a
  caller-supplied clean root (`HUX_PRIVACY_ROOT`) because the real tree carries its own detection
  vocabulary — exit 0 is *not* expected on the working tree. It has no binary/archive scan, no
  history scan, no secret detector, no SBOM, no runtime enforcement, and no relaxation switch.
- `engine/js/primitives/symmetric-consent.js` returns an object whose `effects[key]` fields —
  `defaultChecked: false`, `valueDeliveredBeforeAsk: true`, `classWeight: 'equal'`,
  `oneClick: {accept:true, reject:true}`, `withdrawal: {samePlace:true, immediateLocalEffect:true}` —
  are **assertions about the UI**, not enforced effects. The pure function neither gates any
  side-effecting adapter nor propagates withdrawal to data already written by
  `engine/js/adapters/storage.js` (whose `clear()` only removes keys this instance wrote, with no
  TTL, retention policy or encryption). `engine/js/runtime.js` mounts `consent` as one of eleven
  equal `[data-hux]` behaviours; there is no global capability gate tying a consent decision to
  network or storage effects.

So the recurring gap in every row below is the same shape: **we describe the property in a returned
object or a report label; the superior component binds the property to an enforceable mechanism
and a failing test.**

**Vision clause** for every row is the ratified closed-set token
`anti-surveillance-local-first` (verified verbatim in `scripts/hux_privacy.py` line 50 and
`canon/VOCABULARY.md` §1.1, mapping to V1). No `Vn` string and no new token is used.

---

## 2. Component index

| # | Repo URL | Focus | Confidence |
|---:|---|---|---|
| 1 | https://github.com/fabiodalez-dev/FAZ-Cookie-Manager | consent enforcement + tested banner | HIGH |
| 2 | https://github.com/electerious/Ackee | privacy-preserving analytics / data minimisation | HIGH |
| 3 | https://github.com/trufflesecurity/trufflehog | secret scanning | HIGH |
| 4 | https://github.com/aboutcode-org/scancode-toolkit | SBOM / licence inventory | HIGH |
| 5 | https://github.com/licensee/licensee | fast licence allowlist | HIGH |
| 6 | https://github.com/actions/attest | keyless provenance attestation | MEDIUM |
| 7 | https://github.com/evilmartians/lefthook | local enforcement of checks | HIGH |
| 8 | https://github.com/anonaddy/anonaddy | revocable identity / mail data minimisation | HIGH |
| 9 | https://github.com/chatmail/core | local end-to-end encryption | HIGH |
| 10 | https://github.com/pi-hole/pi-hole | local network-level tracker blocking | HIGH |
| 11 | https://github.com/denoland/deno | capability-gated runtime defaults | MEDIUM |
| 12 | https://github.com/ajv-validator/ajv | strict schema validation / data minimisation | HIGH |
| 13 | https://github.com/remarkjs/remark-lint | AST-based verification instead of text regex | HIGH |
| 14 | https://github.com/spruceid/didkit | user-controlled identity (archived parent; successor named in its README) | MEDIUM |

---

## 3. Components

### 1 — FAZ-Cookie-Manager

- **repo URL**: https://github.com/fabiodalez-dev/FAZ-Cookie-Manager
- **what it does**: Free, open-source WordPress cookie-consent plugin (GPL-3.0); README states "cloud-free fork", browser-based cookie scanner, GDPR/ePrivacy, Google Consent Mode v2, IAB TCF v2.3; core consent features run locally, no account and no required cloud service.
- **superior mechanism**: Consent is *enforced and tested*, not just rendered. Reject All has equal visual weight to Accept All; categories are not pre-checked; scroll is not consent; consent expiry is capped at 180 days; a server-side blocker keeps non-necessary scripts blocked under opt-in law; consent logs store a SHA256 hash of the IP (no raw IP) with configurable retention (default 12 months); Playwright suites TF01–TF18 (cookie blocking, revocation, logging, GCM signals), P05 (ambiguous-label dark-pattern check), G07 (non-technical toggles OFF by default), I08 (technical cookies non-disableable), GCM01–GCM05 (default-denied → granted on accept → revoked) and VIS01–VIS09 are published as runtime checks.
- **our gap**: `symmetric-consent.js` asserts `classWeight: 'equal'`, `oneClick.reject: true` and `withdrawal.samePlace/immediateLocalEffect: true` but has no script-blocking path, no retention clock, no pseudonymous audit record and no negative-control test at runtime.
- **concrete code task with exact target path**: Modify `engine/js/primitives/symmetric-consent.js` to return an enforced `gate` object (a purpose → allowed-effects map) computed only from explicit grants; modify `engine/js/runtime.js` so no side-effecting mount receives effects for a non-granted purpose and so withdrawal invokes a purge callback; add `engine/tests/js/consent-enforcement.test.mjs` with equal-weight/reject-one-click/revocation-forwards-to-storage cases and a pre-checked asymmetric negative control.
- **acceptance command (proposed, not run)**: `node --test "engine/tests/js/*.test.mjs"`
- **vision clause**: `anti-surveillance-local-first`
- **confidence**: HIGH (README fetched 2026-11-29; equal weight, default-denied, hashed-IP logging and named test IDs are quoted from it). Caveat: optional definition/geo refresh features may contact GitHub, IAB Europe, MaxMind or AMP CDN — adopt only the local core, never the optional egress.

### 2 — Ackee

- **repo URL**: https://github.com/electerious/Ackee
- **what it does**: Self-hosted Node.js website analytics, MIT, described by the repo as "for those who care about privacy".
- **superior mechanism**: Data minimisation by construction. README: "No cookies: No unique user tracking and therefore no required cookie message"; tracked data is kept anonymised so visitors are not identifiable. The slice-3 mechanism record adds: hashes UA+domain with a **daily salt that is never stored**, and removes identifying data from earlier records when a visitor returns — so re-identification is actively destroyed rather than merely promised.
- **our gap**: We have no measurement path at all (correct for a no-egress project), but also no pattern for *consent-gated, anonymous, self-hosted* measurement if a future need arises; `symmetric-consent.js` has no link to any counter, and `hux_privacy.py` treats all analytics tokens as findings without distinguishing an anonymising local design.
- **concrete code task with exact target path**: Add `scripts/hux_private_metrics.py` (stdlib only): count only events whose purpose is explicitly granted, key by a daily salt generated in memory and never written, store only aggregates under `/tmp/opencode/`, and delete prior per-day fingerprint records on each rotation. Add `engine/tests/python/test_hux_private_metrics.py` asserting no raw UA/IP/domain and no persistent salt.
- **acceptance command (proposed, not run)**: `python3 -m unittest discover -s engine/tests/python`
- **vision clause**: `anti-surveillance-local-first`
- **confidence**: HIGH (README fetched; daily-salt detail is from the slice-3 JSON mechanism row). Caveat: do not adopt Ackee's hosted demo or Vercel/Netlify deployment paths; self-hosted core only.

### 3 — trufflehog

- **repo URL**: https://github.com/trufflesecurity/trufflehog
- **what it does**: Open-source secret discovery/classification/validation/analysis tool (AGPL-3.0), v3.100.1 per slice-3 JSON.
- **superior mechanism**: 800+ secret types with **live verification** that eliminates false positives; scans filesystems, Git history, issue/PR comments, archives and images; `--fail` gives an unambiguous non-zero (exit 183); `--sarif` output integrates with code-scanning UIs; release artifacts are checksummed and cosign-signed.
- **our gap**: `hux_privacy.py` detects *network and telemetry primitives* but has no credential/secret detector. Secret-shaped strings in notes, fixtures or generated evidence would be invisible to it. Its `redact()` masks URL userinfo only.
- **concrete code task with exact target path**: Add `scripts/hux_secret_scan.py` (stdlib only, no network, no verification): detect common credential shapes, print SHA-256 fingerprints and file:line only — never the raw value, mirroring `redact()` in `hux_privacy.py`; emit `evidence/secret-scan.json` with `label`, `gate: false`, `claim: "none"`; add a benign fake secret at `fixtures/secret-fixture.txt` and a regression test at `engine/tests/python/test_secret_scan.py`.
- **acceptance command (proposed, not run)**: `python3 scripts/hux_secret_scan.py --root . --format json --report /tmp/opencode/secret-scan.json`
- **vision clause**: `anti-surveillance-local-first`
- **confidence**: HIGH (README fetched; 800+, verification, SARIF, `--fail` and cosign signing quoted from it). Caveat: TruffleHog's *verification* sends candidate secrets to provider APIs — that is egress, so the local gate must use `--no-verification` semantics; do not run hosted scans.

### 4 — scancode-toolkit

- **repo URL**: https://github.com/aboutcode-org/scancode-toolkit
- **what it does**: AboutCode project (Apache-2.0 overall, CC-BY-4.0 reference datasets), v32.5.0 per slice-3 JSON; detects licences, copyrights, dependencies and packages in source *and binary* files.
- **superior mechanism**: Standards-based, auditable inventory: full licence-text comparison rather than approximate regex/probabilistic matching; outputs JSON, YAML, HTML, **CycloneDX and SPDX**; Package URLs; 30,000+ tests per commit; funded by NLnet/EC — i.e. the composition of the software is a generated artefact, not a prose claim.
- **our gap**: We have `LICENSES/`, REUSE sidecars and `evidence/licence-inventory.csv`, but no SPDX/CycloneDX SBOM for the 139-repo slice or the engine, so provenance of components cannot be machine-checked.
- **concrete code task with exact target path**: Add `scripts/hux_sbom.py` (stdlib only): walk the project tree, read `LICENSES/` and `*.license` sidecars, emit an SPDX-JSON document to `/tmp/opencode/sbom.spdx.json` with package name, version, licence concluded and file checksums; add `engine/tests/python/test_sbom.py` asserting every sidecar appears exactly once and no licence is `NOASSERTION` where a sidecar exists.
- **acceptance command (proposed, not run)**: `python3 scripts/hux_sbom.py --root . --out /tmp/opencode/sbom.spdx.json && python3 -m json.tool /tmp/opencode/sbom.spdx.json >/dev/null`
- **vision clause**: `anti-surveillance-local-first`
- **confidence**: HIGH (README fetched; SPDX/CycloneDX output, full-text matching and 30,000+ tests quoted from it).

### 5 — licensee

- **repo URL**: https://github.com/licensee/licensee
- **what it does**: MIT Ruby gem/CLI that detects a project's SPDX licence from LICENSE files, package manifests and READMEs; v10.1.0 per slice-3 JSON.
- **superior mechanism**: Fast enough for every PR: exact match first, then Sørensen–Dice similarity to flag a modified licence text; explicit rule that a bare copyright notice means *unlicensed* (all rights retained) rather than guessing permissive terms; OpenSSF Scorecard/Best Practices badges and pure filesystem scanning (no cloud).
- **our gap**: We assert "open source at every layer" in prose but have no allowlist check that fails when a dependency or vendored snippet carries an unknown or bare-copyright licence.
- **concrete code task with exact target path**: Add `scripts/hux_license_allowlist.py` (stdlib only): read `LICENSES/` plus each `*.license` sidecar, require an SPDX identifier from a committed allowlist, and fail closed on bare copyright-only text; add `fixtures/license-negative.txt` and a case in `engine/tests/python/test_license_allowlist.py`.
- **acceptance command (proposed, not run)**: `python3 scripts/hux_license_allowlist.py --root . --format text`
- **vision clause**: `anti-surveillance-local-first`
- **confidence**: HIGH (README fetched; matching strategy and bare-copyright rule quoted from it).

### 6 — actions/attest

- **repo URL**: https://github.com/actions/attest
- **what it does**: MIT GitHub Action (v4.2.2 per slice-3 JSON) that generates signed in-toto attestations binding an artifact's name+digest to a predicate.
- **superior mechanism**: **Keyless signing** with a short-lived Sigstore-issued certificate — no maintainer-held private key to lose or leak; three modes (SLSA build provenance, SBOM attestation from SPDX/CycloneDX, custom predicate); verification via `gh attestation verify`; artifacts are saved as Sigstore bundles with a digest, so "this bytes came from this build" is a checkable fact.
- **our gap**: `scripts/provenance_check.py` exists, but no released artefact is bound to a digest-backed predicate; our anti-egress stance makes hosted OIDC signing inappropriate for the runtime path.
- **concrete code task with exact target path**: Extend `scripts/provenance_check.py` (offline verification only) to parse a Sigstore/in-toto bundle, recompute the subject SHA-256 from the local artefact, and fail closed on digest mismatch, missing predicate or unknown issuer; do **not** add hosted signing, OIDC token requests or any network call. Add `engine/tests/python/test_provenance_check.py` with a tampered-digest negative control.
- **acceptance command (proposed, not run)**: `python3 scripts/provenance_check.py --root . --format text`
- **vision clause**: `anti-surveillance-local-first`
- **confidence**: MEDIUM (README fetched; the *pattern* is verified, but adopting the hosted/Sigstore issuance path would conflict with the no-egress doctrine — verification-only is the local adaptation).

### 7 — lefthook

- **repo URL**: https://github.com/evilmartians/lefthook
- **what it does**: MIT, single dependency-free Go binary (v2.2.4); language-agnostic Git hook manager driven by a committed `.lefthook.yml`.
- **superior mechanism**: The checks are installed on every contributor's machine from **config committed to the repo**, with pre-commit/pre-push jobs, glob filters, tags and `lefthook run <group>`; no cloud service and no paid plan. The slice-3 row records the honest limit: developers can bypass with `--no-verify`, so CI remains authoritative.
- **our gap**: Our advisory checkers (`verify-privacy`, `verify-outcome`, `verify-canon`) are invocable `just` recipes off the gate; nothing runs the fast evidence lane on a contributor's machine before a change lands.
- **concrete code task with exact target path**: Add `.lefthook.yml` at the project root with a `pre-commit` job that runs `just doctor` and the advisory checkers, plus a `pre-push` job that runs `bats tests/verify_meta.bats`; document in `CONTRIBUTING.md` that a local hook is advisory and `just verify` remains authoritative (no bypass relaxation).
- **acceptance command (proposed, not run)**: `just doctor && bats tests/verify_meta.bats`
- **vision clause**: `anti-surveillance-local-first`
- **confidence**: HIGH (README fetched; committed config, single binary and parallel jobs quoted from it). No credential or hosted service required.

### 8 — anonaddy

- **repo URL**: https://github.com/anonaddy/anonaddy
- **what it does**: AGPL-3.0 open source behind addy.io, with a documented self-hosting path; anonymous email forwarding with deletable aliases.
- **superior mechanism**: Data minimisation with a *user-operated kill switch*: a different alias per site identifies who sold your data; deactivating or deleting an alias stops delivery permanently; emails are stored only on failed delivery and only if the user opted in; account deletion removes recipients, aliases, domains and user details; shared-domain aliases cannot be linked to a user; inbound mail is encrypted with the user's own GPG/OpenPGP key including attachments and protected headers; README explicitly lists "no adverts, no analytics or trackers, no third-party content".
- **our gap**: `storage.js` writes JSON envelopes with no TTL, no namespace-wide purge and no encryption at rest; `symmetric-consent.js` claims `immediateLocalEffect` on withdrawal but cannot retract data already persisted.
- **concrete code task with exact target path**: Modify `engine/js/adapters/storage.js` to add `expire(key, ttlMs)` and `purgeNamespace()` that remove **all** keys with the namespace prefix (not only the `owned` set), and to encrypt values through injected WebCrypto AES-GCM primitives when a key is supplied; add `engine/tests/js/storage-retention.test.mjs` covering TTL expiry, namespace purge and ciphertext-at-rest inspection.
- **acceptance command (proposed, not run)**: `node --test "engine/tests/js/*.test.mjs"`
- **vision clause**: `anti-surveillance-local-first`
- **confidence**: HIGH (README fetched; alias deletion, no-stored-mail-by-default, GPG and no-analytics claims quoted from it). Caveat: study the self-hosting pattern only — do not add any hosted service dependency.

### 9 — chatmail/core

- **repo URL**: https://github.com/chatmail/core
- **what it does**: Open-source Rust core used by chatmail/Delta Chat apps; implements low-level network and encryption protocols behind a stdio JSON-RPC server.
- **superior mechanism**: Encryption is a transport property, not a setting: README lists "security-audited end-to-end encryption with rPGP and Autocrypt and SecureJoin protocols", secure TLS setup, and "a simulation- and real-world tested P2P group membership protocol **without requiring server state**"; reproducible static `deltachat-rpc-server` binaries; fuzz tests via `cargo bolero`.
- **our gap**: Consent receipts and decision records are plain JSON in returned objects and local storage; there is no tamper-evidence, no key controlled by the user and no verifiable withdrawal.
- **concrete code task with exact target path**: Add `engine/js/primitives/consent-receipt.js` (no dependencies; use WebCrypto's SHA-256 and AES-GCM, **not** custom crypto): seal a decision record under a locally generated key, expose `verify(receipt)` and `revoke(receipt)` that deletes the ciphertext, and make the receipt cover purpose, timestamp and decision; add `engine/tests/js/consent-receipt.test.mjs` with tampered-ciphertext and revoke-then-unreadable cases.
- **acceptance command (proposed, not run)**: `node --test "engine/tests/js/*.test.mjs"`
- **vision clause**: `anti-surveillance-local-first`
- **confidence**: HIGH (README fetched; rPGP/Autocrypt/SecureJoin, no-server-state group protocol and fuzzing quoted from it). Licence not asserted here — the fetched page links a LICENSE file without stating its identifier in text.

### 10 — pi-hole

- **repo URL**: https://github.com/pi-hole/pi-hole
- **what it does**: Free, open-source network-wide DNS sinkhole ("a black hole for Internet advertisements"), running on hardware the user owns.
- **superior mechanism**: Blocking happens **before a browser ever makes the request** and without client-side software: it also blocks in non-browser locations (mobile apps, smart TVs), uses local allow/deny lists and regex, caches DNS locally, and has an auditable bash CLI — "you are the sole person in control of your privacy". No account, no cloud, no paid tier.
- **our gap**: `hux_privacy.py` only inspects source text; nothing observes what the built page actually attempts at runtime in a browser, so a future remote script would be caught only if it appears as a literal token.
- **concrete code task with exact target path**: Add `tests/egress-canary.bats` that boots `examples/tidy-note/app.js` and `prototypes/consent-symmetry/app.js` in Node with stubbed `fetch`, `XMLHttpRequest`, `WebSocket` and `sendBeacon` globals that record and throw, then asserts zero attempted calls across all mounts and after withdrawal; store the result at `evidence/egress-canary.json` with an advisory label.
- **acceptance command (proposed, not run)**: `bats tests/egress-canary.bats`
- **vision clause**: `anti-surveillance-local-first`
- **confidence**: HIGH (README fetched; DNS sinkhole, no client software, non-browser blocking, local lists and free/open-source quoted from it).

### 11 — deno

- **repo URL**: https://github.com/denoland/deno
- **what it does**: MIT JavaScript/TypeScript/WebAssembly runtime built on V8/Rust/Tokio, described as having "secure defaults".
- **superior mechanism**: Permissions are enforced by the runtime, not by convention. The README's own example requires `deno run --allow-net server.ts` — network access is denied unless explicitly granted, so "no egress" is a property of the execution environment rather than a comment in the code.
- **our gap**: `bootHux()` mounts every `[data-hux]` element unconditionally; adapters accept injected I/O but there is no capability token, so any future adapter could reach a network or storage API without a grant.
- **concrete code task with exact target path**: Modify `engine/js/runtime.js` to introduce an explicit capability object granted by default to nothing; pass only the capabilities named in a granted consent purpose to each mount; add `engine/tests/js/runtime-capabilities.test.mjs` proving that a mount with no grant cannot call an injected network capability and that withdrawal revokes it.
- **acceptance command (proposed, not run)**: `node --test "engine/tests/js/*.test.mjs"`
- **vision clause**: `anti-surveillance-local-first`
- **confidence**: MEDIUM (README fetched and the `--allow-net` permission model is quoted; the slice-3 JSON records that Deno announced joining Cloudflare, LTS ended after 2026-04-30 and runtime development is planned to stop — adopt the *pattern*, not a new runtime dependency).

### 12 — ajv

- **repo URL**: https://github.com/ajv-validator/ajv
- **what it does**: MIT JSON Schema validator (v8.20.0 per slice-3 JSON) for Node and browser, supporting draft-2020-12 and JSON Type Definition.
- **superior mechanism**: Strict-mode validation with `additionalProperties: false` and a `removeAdditional` data-modifying option: an unexpected field becomes an error or is stripped rather than silently travelling downstream. Also validates schemas against the meta-schema, generates standalone validation code, and publishes a "Security considerations" document — a boundary check that reduces data creep mechanically.
- **our gap**: `symmetric-consent.js` accepts arbitrary `purposes` and `decisions` keys (it only skips null/undefined ids) and emits an object containing whatever fields callers supply; nothing rejects an unknown tracking field.
- **concrete code task with exact target path**: Add `canon/schemas/consent-decision.schema.json` (closed object: only `purpose`, `accepted`, `stamp`; `additionalProperties: false`) and `scripts/hux_schema_check.py` (stdlib-only Ajv-equivalent strict validator); modify `engine/js/primitives/symmetric-consent.js` to reject or strip unknown decision fields before building `effects`. Add `engine/tests/python/test_consent_schema.py` with an extra-field negative control. Note `engine/js/package.json` declares zero dependencies — do not add `ajv` as a runtime dependency.
- **acceptance command (proposed, not run)**: `python3 scripts/hux_schema_check.py --root . --format text && node --test "engine/tests/js/*.test.mjs"`
- **vision clause**: `anti-surveillance-local-first`
- **confidence**: HIGH (README fetched; strict mode, `additionalProperties: false`, `removeAdditional`, meta-schema validation and security doc quoted from it).

### 13 — remark-lint (unified / mdast)

- **repo URL**: https://github.com/remarkjs/remark-lint
- **what it does**: MIT monorepo of ~70 markdown lint rules and three presets, built on unified/remark and inspecting the mdast **abstract syntax tree**.
- **superior mechanism**: Structural checks instead of regex scraping: rules inspect parsed nodes, are configured as warning/error with `--frail` making warnings fail a build, and the README's Security section states that linting **does not change the tree** (no XSS opening) while warning honestly that suppression comments can hide messages and make builds "fail or pass".
- **our gap**: `hux_privacy.py` hand-rolls a comment/docstring blanking lexer (`code_view`) and applies line regexes; a construct it does not model can slip through. Its own docstring forbids relaxation switches, but there is no independent structural cross-check.
- **concrete code task with exact target path**: Add `engine/tests/python/test_privacy_ast_parity.py` that constructs adversarial source snippets (tokens inside template literals, concatenated fragments, comment-like text inside strings, URLs in attributes) and asserts `hux_privacy.scan()` findings match an expected table; add `scripts/hux_privacy_ast_check.mjs` (stdlib-only Node parser using the existing ESM package, no new dependency) that walks the same fixtures structurally and reports divergences. **Do not** add `<!--lint disable-->`-style suppression support — the checker must keep its no-relaxation property.
- **acceptance command (proposed, not run)**: `python3 -m unittest discover -s engine/tests/python && node --test "engine/tests/js/*.test.mjs"`
- **vision clause**: `anti-surveillance-local-first`
- **confidence**: HIGH (README fetched; AST-based rules, `--frail`, non-mutating security note and suppression caveat quoted from it).

### 14 — spruceid/didkit → successor `ssi`

- **repo URL**: https://github.com/spruceid/didkit (archived 2025-07-10; its README names the actively deployed successor at https://github.com/spruceid/ssi — URL taken from that README, not constructed)
- **what it does**: Cross-platform decentralized-identity and Verifiable Credential toolkit written in Rust, with CLI/HTTP/FFI bindings; DIDKit underwent a Trail of Bits security review (2022-03-14).
- **superior mechanism**: Identity and credentials are held by the person rather than issued by a central registry; key material and verification stay in a portable library with an audit record, so "who consented" can be proven without a platform account.
- **our gap**: Consent decisions have no subject bound to a key the user controls; a receipt from `symmetric-consent.js` cannot be verified by anyone but the producer, and withdrawal is not cryptographically linkable to the original grant.
- **concrete code task with exact target path**: Extend `engine/js/primitives/consent-receipt.js` (from row 9) with a locally generated WebCrypto signing key pair: sign the receipt, expose `verifyWith(publicKey)` offline, and ensure withdrawal publishes a signed revocation record; add `engine/tests/js/consent-receipt-identity.test.mjs` covering verify, tamper and revoke. No registry, no hosted resolver, no credentials.
- **acceptance command (proposed, not run)**: `node --test "engine/tests/js/*.test.mjs"`
- **vision clause**: `anti-surveillance-local-first`
- **confidence**: MEDIUM (DIDKit page fetched; the successor `ssi` was **not** separately fetched, so only the archived parent's capabilities are directly evidenced).

---

## 4. Explicitly rejected as *not* superior (avoid these as adoptions)

- **https://github.com/schlomoh/cookieConsent** — README fetched: archived by owner 2025-02-13; MIT; provides a banner/modal with `onAccept`/`onDecline` callbacks and category checkboxes but **no script-blocking or enforcement path**. This is the declarative shape we already have. Do not adopt as the consent mechanism.
- **https://github.com/denoland/deno as a dependency** — see row 11 caveat; pattern only.
- **https://github.com/actions/attest hosted issuance** — see row 6 caveat; offline verification only.
- **Any hosted/paid analytics, telemetry or surveillance service** — none appears in the 14 rows; every analytics/tracking capability listed above is self-hosted, local or pattern-only.

---

## 5. Hand-off notes

1. Every row's "our gap" is derived from the three files named in the header plus the supporting
   engine files; none asserts a project capability that was not read.
2. Keep the label `NOT PROVEN — advisory, not a validated outcome` on every new artefact until a
   builder actually runs the proposed acceptance command and records the raw output.
3. Do not convert any proposed check into the gate. `just verify` remains the gate; the privacy,
   secret, SBOM, licence and provenance lanes stay advisory unless a separate ratified decision
   changes that.
4. No new dependency should be added to `engine/js/package.json` (currently `dependencies: {}`),
   and no proposed command requires a network connection or a credential.
