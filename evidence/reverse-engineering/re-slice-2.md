<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->
<!-- SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors -->

# RE-2 — reverse-engineering slice 2 (local-first / data mechanisms)

**Date:** 2026-11-29. **Agent:** REVERSE-ENGINEERING AGENT RE-2 (custom recipe: local-first/data reverse engineer — isolate the mechanism, not the marketing; idempotence, portability and user ownership are the bar).

**Status:** `NOT PROVEN — advisory, not a validated outcome`. This is a research note: 15 reverse-engineered mechanisms, evidence quotes, and proposed integration tasks. No implementation was performed, no gate was run or claimed, no code, git operation, credential, secret, network write, canon row, schema, or another agent's file was touched. No package was installed, imported, downloaded or invoked; the mechanisms were read from fetched public documentation and are described, not copied.

**Source slice:** `evidence/research-slice-2.json` (119 repos, slice 2). Every repo below is an entry in that file. **19 distinct repos were actually fetched** (GitHub page and/or raw README/raw source), exceeding the 14-repo minimum. One fetch (`astoilkov/use-local-storage-state`, `main` README) returned HTTP 404 and is not used as evidence.

---

## 1. Fetch log (exact URLs requested, all 2026-11-29)

| # | Repo (slice URL) | Exact URL fetched | Result |
| ---: | --- | --- | --- |
| 1 | `https://github.com/yjs/yjs` | `https://raw.githubusercontent.com/yjs/yjs/main/README.md` and `https://github.com/yjs/yjs` | 200 + GitHub page |
| 2 | `https://github.com/rocicorp/repc` | `https://raw.githubusercontent.com/rocicorp/repc/main/README.md` | 200 (archived notice) |
| 3 | `https://github.com/syncthing/syncthing` | `https://raw.githubusercontent.com/syncthing/syncthing/main/README.md` and `https://github.com/syncthing/syncthing` | 200 + GitHub page |
| 4 | `https://github.com/ipfs/kubo` | `https://raw.githubusercontent.com/ipfs/kubo/master/README.md` | 200 |
| 5 | `https://github.com/dexie/Dexie.js` | `https://raw.githubusercontent.com/dexie/Dexie.js/master/README.md` | 200 |
| 6 | `https://github.com/photoprism/photoprism` | `https://raw.githubusercontent.com/photoprism/photoprism/develop/README.md` | 200 |
| 7 | `https://github.com/bluesky-social/atproto` | `https://raw.githubusercontent.com/bluesky-social/atproto/main/README.md` | 200 |
| 8 | `https://github.com/nostr-protocol/nips` | `https://raw.githubusercontent.com/nostr-protocol/nips/master/README.md` | 200 |
| 9 | `https://github.com/treeverse/lakeFS` | `https://raw.githubusercontent.com/treeverse/lakeFS/master/README.md` | 200 — **excluded**, see §4 |
| 10 | `https://github.com/rt2zz/redux-persist` | `https://raw.githubusercontent.com/rt2zz/redux-persist/master/README.md` | 200 (redirected maintainer) |
| 11 | `https://github.com/TiddlyWiki/TiddlyWiki` | `https://raw.githubusercontent.com/TiddlyWiki/TiddlyWiki/master/README.md` | 200 |
| 12 | `https://github.com/rrweb-io/rrweb` | `https://raw.githubusercontent.com/rrweb-io/rrweb/master/README.md` | 200 |
| 13 | `https://github.com/html5lib/html5lib-python` | `https://raw.githubusercontent.com/html5lib/html5lib-python/master/README.rst` | 200 |
| 14 | `https://github.com/bitwarden/server` | `https://raw.githubusercontent.com/bitwarden/server/master/README.md` | 200 |
| 15 | `https://github.com/shssoichiro/oxipng` | `https://raw.githubusercontent.com/shssoichiro/oxipng/master/README.md` | 200 (repo now `oxipng/oxipng`) |
| 16 | `https://github.com/snowplow/snowplow` | `https://raw.githubusercontent.com/snowplow/snowplow/master/README.md` | 200 — **excluded**, see §4 |
| 17 | `https://github.com/kobotoolbox/kpi` | `https://raw.githubusercontent.com/kobotoolbox/kpi/master/README.md` | 200 |
| 18 | `https://github.com/matomo-org/matomo` | `https://raw.githubusercontent.com/matomo-org/matomo/HEAD/README.md` | 200 |
| 19 | `https://github.com/terrastruct/d2` | `https://raw.githubusercontent.com/terrastruct/d2/master/README.md` | 200 |
| — | `https://github.com/astoilkov/use-local-storage-state` | `https://raw.githubusercontent.com/astoilkov/use-local-storage-state/main/README.md` | **404 — not used** |

Quotes below are verbatim substrings of the fetched text (line-wrapping normalised); where the fetched text was a GitHub-rendered page, the quote is from the rendered README content on that page.

---

## 2. Target surface audited (the "gap" side of every row)

- `engine/js/adapters/storage.js`: synchronous KV adapter; backend order `indexeddb → localstorage → memory`; physical key is `JSON.stringify([namespace, key])`; payload is a JSON envelope `{ hux: 1, value }`; returns a frozen handle `{ backend, namespace, write, readBack, clear }`; `clear()` removes only keys this instance wrote (`owned` set). Deliberately synchronous so `engine/js/primitives/verified-completion.js` cannot mistake a Promise for bytes. **No** schema version, migration, delta/log API, content addressing, tombstone/soft delete, timestamps, conflict surfacing, export/import, cursor/iteration, or cross-instance reconciliation. The IndexedDB path is available only via an injected synchronous bridge (`indexedDB.syncStore(namespace)`); otherwise it silently falls through to localStorage then an in-process Map.
- `engine/js/primitives/mergeable-state.js` + `engine/js/index.js`: a pure per-key LWW-register merge with total order `(counter, actor, canonical value)`, content-addressed dedup and conflict reporting exists as a primitive and is exported from the barrel; it is **not wired** to the storage adapter or the canon rebuild.
- Canon pipeline (`canon/schemas/*.json`, `canon/VOCABULARY.md`, `canon/data/*.jsonl`): JSON Schema pinned to 2020-12; closed enums; `canon_version`; UUIDv5 over a frozen namespace; two deliberately distinct SHA-256 hashes (`content_hash` vs `source_cell_sha256`); quarantine ⇒ zero numerator; two clean rebuilds byte-identical; archive row counts 627 findings / 1,566 repo entries unchanged; generated canon is rebuildable and hand-edits are a gate failure. Gaps repeatedly cited below: no portable signed export bundle, no incremental/delta rebuild path, no local lookup index keyed by `evidence_key`, no machine-checkable determinism artefact, no schema-drift alert, no replayable quarantine register.
- Closed vision-token vocabulary used below (from `canon/VOCABULARY.md` §1.1): `human-first`, `anti-surveillance-local-first`, `open-source`, `no-recycled-recipes`, `elegance-and-delight`, `hundred-x-improvement`, `challenge-dogma`.

---

## 3. Fifteen innovations

### 3.1 yjs/yjs — CRDT updates as commutative, idempotent, content-addressed deltas with state-vector diffing

- **Repo URL:** `https://github.com/yjs/yjs`
- **URL fetched:** `https://raw.githubusercontent.com/yjs/yjs/main/README.md` and `https://github.com/yjs/yjs`
- **Specific innovative mechanism:** A document is a log of binary *updates*, not a mutable value. Updates are commutative and idempotent, so they may be applied in any order and any number of times. A per-client state vector names the next expected clock, letting two peers compute only the missing difference (`diffUpdate` / `encodeStateAsUpdate` with a target vector) **without loading the document into memory**; `mergeUpdates` folds many updates into one while removing duplicate content. V2 update format gives a more compact portable encoding with converters to/from V1. This is the concrete mechanism behind the already-adopted `mergeableState` primitive: convergence does not depend on arrival order or a central server.
- **Evidence quote:** "Document updates are commutative and idempotent. This means that they can be applied in any order and multiple times." / "Yjs implements two update formats. By default you are using the V1 update format. You can opt-in into the V2 update format which provides much better compression."
- **Gap in `storage.js` and canon pipeline:** `storage.js` exposes only `write`/`readBack`/`clear` over whole opaque JSON values; replaying a write is not a no-op notification and there is no update log, no vector/clock, no ordering-independent replay, and no way to export a portable delta stream. Canon rebuild is full-file only; a concurrent research edit cannot be merged into the canon without a full rebuild, and no artefact proves two rebuilds are byte-identical beyond an assertion.
- **Concrete integration task (target path + code shape):** In `engine/js/adapters/storage.js`, add a sibling pure helper exported as `replayUpdateLog({ base, updates }) -> { state, applied, conflicts, stamp }` that keeps the synchronous contract, delegates the per-key ranking to `mergeableState` from `engine/js/primitives/mergeable-state.js`, and returns a frozen result; add an `updates(key)` read shape returning the ordered update list and a compact `stateVector(updates)` shape (per-actor max counter) beside the existing `readBack`. In `engine/tests/js/`, add a permutation test (three arrival orders, one result) and a replay-idempotence test. For the canon pipeline, add a proposed rebuild-report shape in `canon/` documentation only: `rebuildReport({ twoRuns, byteIdentical, conflictCount })` — not implemented here.
- **Vision clause:** `anti-surveillance-local-first`, `open-source`, `hundred-x-improvement`.
- **Confidence:** **HIGH** — the commutative/idempotent property and the state-vector API are stated directly in fetched text; the integration fits an existing primitive in the repo. No claim of interoperability with Yjs itself.

### 3.2 syncthing/syncthing — peer-to-peer continuous sync with a ranked "safety before convenience" contract

- **Repo URL:** `https://github.com/syncthing/syncthing`
- **URL fetched:** `https://raw.githubusercontent.com/syncthing/syncthing/main/README.md` and `https://github.com/syncthing/syncthing`
- **Specific innovative mechanism:** Continuous file synchronisation between peers with **no central service** (GitHub topics: `p2p`, `peer-to-peer`, `synchronization`). Its distinguishing design move is an *ordered* goal contract: "safe from data loss" and "secure against attackers" rank above "easy to use" and "automatic", so an optimisation is invalid if it conflicts with a higher goal. Signed releases with an automatic signature check provide upgrade integrity. For our purposes the transferable mechanism is the explicit precedence rule plus peer-to-peer reconciliation of a directory, not any cloud relay.
- **Evidence quote:** "The goals are listed in order of importance, the most important ones first." / "Protecting the user's data is paramount. We take every reasonable precaution to avoid corrupting the user's files." / "Syncthing should run on every common computer."
- **Gap in `storage.js` and canon pipeline:** `storage.js` silently degrades backend (`indexeddb → localstorage → memory`) without exposing the degradation to the caller beyond a `backend` string; there is no "no data loss" precedence rule, no sync metadata, and no way to tolerate an offline peer without losing writes. The canon pipeline has fail-closed verification but no documented ordered invariant list that says which goal wins when freshness conflicts with correctness.
- **Concrete integration task (target path + code shape):** In `engine/js/adapters/storage.js`, add a frozen `BACKEND_PRECEDENCE` rationale to the header comment and a `degraded` boolean field to the returned handle (true when the active backend is `memory`), so callers can refuse a write that would only survive in-process; keep `prefer` and backend order unchanged. In `canon/VOCABULARY.md` §8 (invariants a rebuild must hold), add a single ordered precedence sentence: archive counts, then schema validity, then UUID uniqueness, then byte-identical two-run output — as documentation, not a new token.
- **Vision clause:** `anti-surveillance-local-first`, `human-first`, `challenge-dogma`.
- **Confidence:** **MEDIUM** — the ranked-goal mechanism and P2P nature are directly quoted; block-level exchange internals were not fetched, so no claim is made about them.

### 3.3 ipfs/kubo — content addressing (CID/DAG) as the portable identity of a record

- **Repo URL:** `https://github.com/ipfs/kubo`
- **URL fetched:** `https://raw.githubusercontent.com/ipfs/kubo/master/README.md`
- **Specific innovative mechanism:** Data is named by the hash of its content (CID), arranged in DAGs, with UnixFS for files/directories and an opinionated interoperability stance. Retrieval can be *trustless and verifiable*: a gateway returns bytes plus enough structure to check the CID locally. Optional FUSE mounts expose the content-addressed store as local filesystems. The mechanism of interest is not the network; it is **address = hash of canonical bytes**, which makes a copy verifiable without trusting the copier.
- **Evidence quote:** "It takes an opinionated approach to content-addressing (CIDs, DAGs) that maximizes interoperability" / "trustless verifiable retrieval".
- **Gap in `storage.js` and canon pipeline:** `storage.js` keys are arbitrary strings and values are wrapped in `{ hux: 1, value }` with no integrity hash; a corrupted or swapped payload deserialises successfully as long as the envelope parses. Canon already computes `content_hash` and `source_cell_sha256` as deliberately distinct SHA-256 values, but there is no portable bundle that carries an entry plus its hash so a consumer can verify it offline.
- **Concrete integration task (target path + code shape):** In `engine/js/adapters/storage.js`, add non-breaking pure helpers `contentKey(value) -> 'sha256:<hex>'` over the existing canonical JSON serialisation and `verifyPayload(raw, expectedHash) -> boolean`, used only when a caller supplies an expected hash; do not change `serialize`/`deserialize` output. In `canon/`, propose an export-manifest shape `exportManifest({ version, entries: [{ evidence_key, content_hash, locator }], rootHash })` documented in `canon/VOCABULARY.md` §6, with no canon data written.
- **Vision clause:** `anti-surveillance-local-first`, `open-source`, `challenge-dogma`.
- **Confidence:** **HIGH** for the content-addressing mechanism (quoted); **MEDIUM** for the specific integration shape (design proposal, not observed in the repo).

### 3.4 dexie/Dexie.js — schema versioning and bulk operations at the local IndexedDB boundary

- **Repo URL:** `https://github.com/dexie/Dexie.js`
- **URL fetched:** `https://raw.githubusercontent.com/dexie/Dexie.js/master/README.md`
- **Specific innovative mechanism:** A thin wrapper over standard IndexedDB that declares a versioned schema (`db.version(1).stores(...)`) and exposes bulk methods (`bulkPut`, `bulkAdd`, `bulkDelete`) which exploit a lesser-known IndexedDB feature to avoid listening to every `onsuccess` event. It works across browsers, Electron, Capacitor and PWAs, and works around engine bugs. The transferable mechanism: the *storage layer owns the schema version*, so a shape change is an explicit upgrade step rather than silent data rot. (Dexie Cloud is a commercial add-on and is deliberately **not** part of this finding.)
- **Evidence quote:** "IndexedDB is the portable database for all browser engines." / "Dexie.js works around bugs in the IndexedDB implementations, giving a more stable user experience." / "Its bulk methods ... take advantage of a lesser-known feature in IndexedDB that makes it possible to store stuff without listening to every onsuccess event."
- **Gap in `storage.js` and canon pipeline:** `storage.js` has a `hux: 1` envelope but no version negotiation, no migration path, and no bulk/cursor read; a value written by an older shape is indistinguishable from a current one. Canon pins JSON Schema 2020-12 and has a `canon_version` field, but there is no documented rule for what a rebuild does when an ingested row carries a future or older `canon_version`.
- **Concrete integration task (target path + code shape):** In `engine/js/adapters/storage.js`, extend the existing envelope with an optional per-record `schema` field while keeping `hux: 1` readers working (`deserialize` accepts both shapes), and add `migrate(key, upgrader) -> { applied, from, to }` plus `bulkWrite(entries) -> count` shapes that reuse `write` semantics and keep the whole module synchronous. In `canon/schemas/repo-entry.schema.json`, add a prose `description` sentence (no new required field, no enum change) saying a rebuild must reject a `canon_version` it does not recognise rather than coerce it.
- **Vision clause:** `open-source`, `elegance-and-delight`, `hundred-x-improvement`.
- **Confidence:** **MEDIUM** — schema versioning and bulk behaviour are directly quoted; the migration shape is an adaptation, not a copied API.

### 3.5 photoprism/photoprism — local index derived from files, with metadata merge and file-level access

- **Repo URL:** `https://github.com/photoprism/photoprism`
- **URL fetched:** `https://raw.githubusercontent.com/photoprism/photoprism/develop/README.md`
- **Specific innovative mechanism:** A self-hosted library that keeps the original files authoritative and builds a *searchable local index* over them: metadata is extracted and **merged** from Exif, XMP and other sources; search filters combine labels, location, resolution, colour and quality; WebDAV clients can open, edit and delete files directly as if local. The index is derived and rebuildable, not the source of truth. (Membership extras and cloud hosting are excluded; the self-hosted community edition is the subject.)
- **Evidence quote:** "Metadata can be extracted and merged from Exif, XMP, and other sources like Google Photos" / "WebDAV clients ... can connect directly to PhotoPrism, allowing you to open, edit, and delete files from your computer as if they were local" / "we will never sell your data".
- **Gap in `storage.js` and canon pipeline:** `storage.js` has no index, no secondary lookup, no iteration over keys, and no notion of derived-vs-authoritative data; the `owned` set tracks only keys written in the current instance. The canon has SQLite/JSONL outputs but no local index mapping `evidence_key` or locator → rows for fast, offline lookup, and no documented metadata-merge rule for multiple sources describing one entity.
- **Concrete integration task (target path + code shape):** In `engine/js/adapters/storage.js`, add an optional in-memory index shape `buildIndex({ entries, by }) -> Map<key, [physicalKeys]>` built from a new `entries()` iterator over `owned`, plus `lookup(index, key) -> value[]`; keep it pure and synchronous and never mutate stored values. In `canon/`, add a documentation-only index contract to `canon/VOCABULARY.md`: an `evidence_key`-keyed lookup table is derived from the canon and must never be edited by hand.
- **Vision clause:** `anti-surveillance-local-first`, `human-first`, `hundred-x-improvement`.
- **Confidence:** **MEDIUM** — the metadata-merge and derived-index behaviour is quoted; internals of the index were not fetched.

### 3.6 bluesky-social/atproto — portable identity and a schema-defined personal data repository

- **Repo URL:** `https://github.com/bluesky-social/atproto`
- **URL fetched:** `https://raw.githubusercontent.com/bluesky-social/atproto/main/README.md`
- **Specific innovative mechanism:** A decentralised protocol where third-party software is first-class ("never locked out"), built on DIDs/handles, **Lexicon** schemas (JSON files in a schema definition language similar to JSON Schema/OpenAPI), and a repository implemented with a Merkle Search Tree. A Personal Data Server can be self-hosted, so the account's repository is portable and verifiable rather than a hosted silo. The mechanism of interest is the *schema-defined, content-addressed personal repository*, not the app view or the hosted service.
- **Evidence quote:** "custom feeds, federated services, and alternative clients are all built against the same APIs, so developers are never locked out of the ecosystems they help build" / "Lexicons ... are JSON files in the Lexicon schema definition language, similar to JSON Schema or OpenAPI" / "repository & Merkle Search Tree".
- **Gap in `storage.js` and canon pipeline:** `storage.js` namespaces are plain strings with no ownership, no schema binding and no verifiable structure; a key can be moved between namespaces only by copy. Canon schemas are pinned and closed but records carry no signed/structured repository root; portability is a JSONL dump rather than a self-describing bundle.
- **Concrete integration task (target path + code shape):** In `engine/js/adapters/storage.js`, add an `exportNamespace(namespace) -> { version, entries: [{ key, value, schema?, hash? }] }` shape and a matching `importNamespace(bundle, { verify }) -> { applied, rejected }` that refuses unknown versions and is pure apart from writes; no network, no DID resolution. In `canon/`, document a portable-bundle shape in `canon/VOCABULARY.md` §6 that carries `canon_version`, schema IDs, `evidence_key`, `content_hash` and `source_provenance` per entry.
- **Vision clause:** `anti-surveillance-local-first`, `open-source`, `challenge-dogma`.
- **Confidence:** **MEDIUM** — portability/Lexicon/MST are quoted; the export/import shape is a proposed adaptation, and no ATProto code was fetched or used.

### 3.7 nostr-protocol/nips — addressable replaceable events and set reconciliation for offline peers

- **Repo URL:** `https://github.com/nostr-protocol/nips`
- **URL fetched:** `https://raw.githubusercontent.com/nostr-protocol/nips/master/README.md`
- **Specific innovative mechanism:** Events have deterministic identities; **addressable replaceable events** (kind 30000–30383, including kind `30078` application-specific data) let a later signed event deterministically supersede an earlier one for the same key — an offline-safe last-write-wins rule with an explicit author. **NIP-77 Negentropy Syncing** reconciles two peers' sets by exchanging compact set summaries rather than full histories. Governance requires "a single way of doing each thing" and backwards compatibility; all NIPs are public domain.
- **Evidence quote:** "NIP-77: Negentropy Syncing" / "kind `30078` — Application-specific Data" / "They should be optional and backwards-compatible" / "All NIPs are public domain."
- **Gap in `storage.js` and canon pipeline:** `storage.js` keys are not addressable across peers and have no actor/timestamp, so two offline writers cannot deterministically supersede one another; the existing `mergeableState` does this in-memory but is not reachable from the adapter. Canon dedup has `duplicate_of`/`canonical_owner` and a human-approval register, but there is no compact way for two offline researchers to reconcile which findings they each hold before a rebuild.
- **Concrete integration task (target path + code shape):** In `engine/js/adapters/storage.js`, add `addressOf({ namespace, key, actor }) -> string` and `supersedes(candidate, incumbent) -> boolean` shapes using the same `(counter, actor, canonical value)` total order as `mergeableState`, and a `digest(keys) -> { count, fingerprint }` summary shape for set comparison; all pure, no relay, no crypto. Wire the ordering function to import `mergeableState` semantics rather than reimplementing it. In `canon/VOCABULARY.md` §7, document that `duplicate_of` aliases are addressable by `evidence_key` and require human approval before retirement (no token added).
- **Vision clause:** `anti-surveillance-local-first`, `no-recycled-recipes`, `open-source`.
- **Confidence:** **MEDIUM** — the addressable-kind and negentropy mechanisms are visible in the fetched index; the detailed wire format of NIP-77 was not fetched, so no claim is made about it.

### 3.8 TiddlyWiki/TiddlyWiki — the portable single-file document

- **Repo URL:** `https://github.com/TiddlyWiki/TiddlyWiki`
- **URL fetched:** `https://raw.githubusercontent.com/TiddlyWiki/TiddlyWiki/master/README.md`
- **Specific innovative mechanism:** A wiki whose *output is one self-contained HTML file*: source files are joined by a build command into a single artefact that a user can email, copy to a USB stick, and open offline with no server. The portable unit is the file itself; no database export step exists because there is no separate database. (This is Classic 2.x; TiddlyWiki5 is a separate rewrite.)
- **Evidence quote:** "TiddlyWiki's source code is split up into a number of separate files which are then joined together by the `npm run build-core` command ... to produce a single HTML file."
- **Gap in `storage.js` and canon pipeline:** `storage.js` has no export at all — data lives in a backend chosen at runtime, and `clear()` can drop it. Canon export is JSONL plus SQLite with separate `.license` sidecars; there is no single-file, self-describing bundle a designer can carry without tooling.
- **Concrete integration task (target path + code shape):** In `engine/js/adapters/storage.js`, add `exportFile(namespace) -> { filename, mimeType, bytes }` and `importFile(bundle) -> { applied, rejected, version }` shapes that serialise the `{ hux: 1, value }` envelopes under stable sorted keys, include a small manifest header, and refuse a bundle whose declared version is unsupported; keep output byte-stable for identical input. In `canon/`, document a proposed single-file export shape in `canon/VOCABULARY.md` §6 that embeds schema version, canon version and licence sidecar text.
- **Vision clause:** `human-first`, `anti-surveillance-local-first`, `elegance-and-delight`.
- **Confidence:** **HIGH** for the single-file mechanism (quoted); **MEDIUM** for the proposed export shape.

### 3.9 rrweb-io/rrweb — snapshot plus incremental mutations as a serializable, replayable log

- **Repo URL:** `https://github.com/rrweb-io/rrweb`
- **URL fetched:** `https://raw.githubusercontent.com/rrweb-io/rrweb/master/README.md`
- **Specific innovative mechanism:** Split recording into (a) a **snapshot** that converts DOM and state into a serializable structure with unique identifiers, and (b) a stream of incremental mutations; the replay side rebuilds the snapshot and applies the stream. Multiple page loads can be chained into one recording, and the roadmap includes deduplication of a large number of sessions and a token-efficient format. The transferable mechanism is *base snapshot + ordered delta + deterministic rebuild*, with identifiers that survive serialisation. (Hosted rrweb cloud is excluded.)
- **Evidence quote:** "The snapshot is used to convert the DOM and its state into a serializable data structure with a unique identifier; the rebuilding feature is to rebuild the snapshot into corresponding DOM." / "Multiple page loads can be chained together into a single recording."
- **Gap in `storage.js` and canon pipeline:** `storage.js` stores whole values and offers no snapshot/delta distinction, no stable IDs, and no replay function; two writers produce unrelatable blobs. Canon rebuild starts from the archive each time (correct but expensive) and has no documented checkpoint/delta format, so every verification is a full pass.
- **Concrete integration task (target path + code shape):** In `engine/js/adapters/storage.js`, add pure helpers `snapshot(values) -> { base, deltas }` and `restore({ base, deltas }) -> values` with stable per-key identifiers; make `restore(snapshot(values))` byte-identical for sorted input and make replay of a duplicate delta a no-op. Add tests in `engine/tests/js/` for replay, reordering and duplicate deltas. In `canon/`, document a checkpoint shape in `canon/VOCABULARY.md` §6 whose hash is the `content_hash` of the checkpoint, not of the source cell.
- **Vision clause:** `hundred-x-improvement`, `elegance-and-delight`, `no-recycled-recipes`.
- **Confidence:** **MEDIUM** — snapshot/delta/chain architecture is quoted; no claim about rrweb's internal encoding or its cloud service.

### 3.10 rt2zz/redux-persist — versioned persistence with explicit migrations and a state reconciler

- **Repo URL:** `https://github.com/rt2zz/redux-persist`
- **URL fetched:** `https://raw.githubusercontent.com/rt2zz/redux-persist/master/README.md` (fetched content shows the project now maintained under `endograph/redux-persist`; cited slice URL kept verbatim)
- **Specific innovative mechanism:** Persisted state is *versioned*: migrations upgrade stored state when its shape changes, a **state reconciler** defines exactly how stored state merges with initial state (default one level), a documented **storage format** carries a compatibility promise, and storage engines are pluggable (localStorage/sessionStorage built in, IndexedDB/filesystem via engines). A logout reset must happen inside the persisted reducer so the reset state itself is saved — an explicit rule against losing the `_persist` marker.
- **Evidence quote:** "Versioned. Migrations upgrade stored state when its shape changes" / "State reconcilers — how stored state merges with initial state" / "Storage format — what's stored, and the compatibility promise".
- **Gap in `storage.js` and canon pipeline:** `storage.js` has an envelope version but no migration dispatch and no stated merge policy between a stored value and a fresh default; `write` simply overwrites. Canon has `canon_version` but no documented "reconciler" that says exactly how a rebuilt row meets a prior row, and no storage-format compatibility promise for consumers.
- **Concrete integration task (target path + code shape):** In `engine/js/adapters/storage.js`, add `reconcile({ stored, fresh, policy }) -> value` with a single documented default policy (stored wins unless its schema is older than the migration target) and `migrate(key, migrations) -> { applied, from, to }`, both pure and synchronous; document the envelope compatibility promise in the file header. In `canon/VOCABULARY.md` §8, add a one-sentence rebuild reconciliation rule referencing `canon_version` — no new enum value.
- **Vision clause:** `elegance-and-delight`, `human-first`, `open-source`.
- **Confidence:** **MEDIUM** — mechanisms are quoted; the maintainer move is noted so identity is not overclaimed.

### 3.11 html5lib/html5lib-python — portable parsing pinned to a living standard with an external conformance corpus

- **Repo URL:** `https://github.com/html5lib/html5lib-python`
- **URL fetched:** `https://raw.githubusercontent.com/html5lib/html5lib-python/master/README.rst`
- **Specific innovative mechanism:** A pure-Python parser designed to conform to the WHATWG HTML specification as browsers implement it, able to emit into several tree types (ElementTree, minidom, lxml), with an explicit `transport_encoding` input for streams from HTTP. Crucially, the **test corpus lives in a separate repository included as a submodule**, so conformance data is versioned independently of the implementation. The transferable mechanism: a portable format is only portable if a pinned, external conformance corpus checks parse/serialise round-trips.
- **Evidence quote:** "designed to conform to the WHATWG HTML specification, as is implemented by all major web browsers" / "Test data are contained in a separate html5lib-tests repository and included as a submodule".
- **Gap in `storage.js` and canon pipeline:** `storage.js` pins its envelope (`hux: 1`) but has no conformance corpus and no explicit encoding contract beyond "JSON-serialisable"; corrupt payload detection is a single shape check. Canon pins JSON Schema dialect 2020-12 and counts zero schema errors, but there is no separately versioned conformance fixture set for the canonicalisation rules behind `content_hash`.
- **Concrete integration task (target path + code shape):** In `engine/tests/js/`, add a fixture-driven conformance directory shape `engine/tests/js/fixtures/storage/` with cases for: envelope v1, corrupt payload, `undefined`, cycle, `__proto__`, and non-string key; expose a shape `conformanceCase({ name, raw, expected })`. In `canon/`, document in `canon/VOCABULARY.md` §6 that canonicalisation test vectors are versioned separately from generated canon rows, so a dialect change cannot silently reinterpret old hashes.
- **Vision clause:** `challenge-dogma`, `open-source`, `hundred-x-improvement`.
- **Confidence:** **HIGH** for the conformance-corpus mechanism (quoted); the fixture shape is a proposal.

### 3.12 matomo-org/matomo — self-hosted analytics whose data stays in the owner's database and is reachable by API

- **Repo URL:** `https://github.com/matomo-org/matomo`
- **URL fetched:** `https://raw.githubusercontent.com/matomo-org/matomo/HEAD/README.md`
- **Specific innovative mechanism:** GPLv3 analytics installed on the user's own webserver, storing data in the user's own database, with **all statistics obtainable through its Analytics API**; features are plugins that can be added or removed. This is the clean "user ownership" pattern: local storage plus a complete programmatic export path, so the UI is never the only way to get one's data out. (Matomo Cloud is excluded.)
- **Evidence quote:** "You own your web analytics data: since Matomo is installed on your server, the data is stored in your own database and you can get all the statistics using the powerful Matomo Analytics API." / "Matomo features are built inside plugins: you can add new features and remove the ones you don't need."
- **Gap in `storage.js` and canon pipeline:** `storage.js` has `readBack` for a single key but no enumeration, no API-shaped export and no plugin boundary; a designer cannot retrieve everything the adapter holds without knowing every key. Canon publishes JSONL/SQLite but has no documented read API contract for consumers and no per-domain plugins.
- **Concrete integration task (target path + code shape):** In `engine/js/adapters/storage.js`, add `listKeys() -> string[]` returning only `owned` physical keys decoded back to logical keys, and `exportAll() -> { version, entries: [{ key, value }] }` built from `readBack`; keep the frozen handle frozen by returning new objects, never internal state. In `canon/`, document a read-contract shape in `canon/VOCABULARY.md` §8 stating that every canon row is reachable through a stable key (`evidence_key`) in an exported bundle.
- **Vision clause:** `anti-surveillance-local-first`, `human-first`, `open-source`.
- **Confidence:** **HIGH** for the data-ownership/API mechanism (quoted); the adapter shape is a proposal.

### 3.13 terrastruct/d2 — deterministic text-as-source with browser-free multi-format export

- **Repo URL:** `https://github.com/terrastruct/d2`
- **URL fetched:** `https://raw.githubusercontent.com/terrastruct/d2/master/README.md`
- **Specific innovative mechanism:** A diagram scripting language where the **source text is the canonical artefact** and rendering to SVG, PNG, GIF, MP4, WebM, PDF, PPTX and ASCII/Unicode text happens without a browser. A structural grammar, lexical grammar and conformance cases are published for parser authors; reduced-motion and no-telemetry behaviour are explicit ("does not use an internet connection after installation, except to check for version updates"). The transferable mechanism: one portable text source, many deterministic exports, with grammar-level conformance cases.
- **Evidence quote:** "D2 renders SVG, PNG, GIF, MP4, WebM, PDF, PowerPoint (.pptx), and text diagrams (.txt) without a browser." / "Parser and editor authors can use the structural grammar ..., and conformance cases" / "Does D2 collect telemetry? — No".
- **Gap in `storage.js` and canon pipeline:** `storage.js` has no text-source/derived-rendering split and no export formats; canon outputs JSONL + SQLite but has no human-readable portable text form with a published grammar and conformance cases, and no explicit no-telemetry statement at the storage layer (though the file itself uses no network).
- **Concrete integration task (target path + code shape):** In `engine/js/adapters/storage.js`, add a canonical text projection `toText(namespace) -> string` with sorted keys and stable JSON values, and document that rendering/export is derived and never authoritative. In `canon/`, add a documentation-only `canon/VOCABULARY.md` §6 shape for a human-readable text projection of a finding (id, claim, evidence locators, verdict) whose hash must equal the row's `content_hash` when canonicalised.
- **Vision clause:** `elegance-and-delight`, `no-recycled-recipes`, `open-source`.
- **Confidence:** **HIGH** for the mechanism (quoted); **MEDIUM** for projection into this repo.

### 3.14 shssoichiro/oxipng — lossless portable-file optimisation with a "safe" metadata policy and a pre-commit gate

- **Repo URL:** `https://github.com/shssoichiro/oxipng`
- **URL fetched:** `https://raw.githubusercontent.com/shssoichiro/oxipng/master/README.md`
- **Specific innovative mechanism:** A multithreaded **lossless** PNG/APNG optimiser usable as CLI or library, with a `strip safe` mode that removes only metadata guaranteed never to affect rendering, and a documented pre-commit hook integration so the optimisation is enforced at commit time rather than by instruction. `--alpha` is explicitly flagged as technically lossy and therefore opt-in — an honest lossless/lossy boundary.
- **Evidence quote:** "Oxipng is a multithreaded lossless PNG/APNG compression optimizer." / "'Safe' removes only metadata that will never affect rendering of the image." / "technically a lossy transformation and may be unsuitable for some specific applications".
- **Gap in `storage.js` and canon pipeline:** `storage.js` rewrites nothing and has no notion of a safe vs. lossy transformation; its envelope is stable, but there is no automated check that exports stay byte-stable. Canon requires two byte-identical rebuilds but documents no *guard* that rejects a transformation which would change derived content while preserving the source cell.
- **Concrete integration task (target path + code shape):** In `engine/js/adapters/storage.js`, add a pure `normaliseForExport(value) -> value` shape that removes only keys explicitly marked as transient (currently none) and rejects any transformation with an unproven semantic effect; document the safe/lossy boundary in the header. In `canon/`, add a documentation-only invariant to `canon/VOCABULARY.md` §8: any normalisation that changes `content_hash` must be treated as lossy and require a human decision.
- **Vision clause:** `hundred-x-improvement`, `challenge-dogma`, `elegance-and-delight`.
- **Confidence:** **HIGH** for the mechanism (quoted); **LOW** for direct applicability to a JSON KV store (the policy is the transferable part).

### 3.15 kobotoolbox/kpi — portable form schema (XForm) plus a machine-readable schema endpoint

- **Repo URL:** `https://github.com/kobotoolbox/kpi`
- **URL fetched:** `https://raw.githubusercontent.com/kobotoolbox/kpi/master/README.md`
- **Specific innovative mechanism:** An open form/data platform (Digital Public Good) whose units are portable **XForm** definitions, with a machine-readable OpenAPI schema served at a stable path (`/api/v2/schema/`) and admin reports emitted as CSV. Submissions are counted in XForms; a query parser filters assets by a documented Boolean syntax. The transferable mechanism: *the form definition is a portable document, the API schema is publicly readable, and tabular export is a first-class output* — an open data pipe rather than a hosted silo.
- **Evidence quote:** "Raw schema: `/api/v2/schema/`" / "Full list of users ... File being created is a CSV" / "number of deployed projects (XForm count), number of submissions".
- **Gap in `storage.js` and canon pipeline:** `storage.js` has no schema endpoint or schema identifier in its envelope and no tabular export. Canon has JSON Schema files on disk and JSONL data, but no documented machine-readable endpoint/manifest that tells a consumer which schema version a given export conforms to.
- **Concrete integration task (target path + code shape):** In `engine/js/adapters/storage.js`, add `schemaOf(key) -> string|null` reading the optional `schema` field introduced in §3.4, and `toRows(entries) -> { columns: string[], rows: object[] }` for a flat, deterministic tabular export; keep both pure. In `canon/`, document a schema-manifest shape in `canon/VOCABULARY.md` §6 listing each export file, its `$id`, dialect 2020-12 and canon version — documentation only.
- **Vision clause:** `open-source`, `human-first`, `hundred-x-improvement`.
- **Confidence:** **MEDIUM** — XForm/CSV/schema-endpoint facts are quoted; no form internals were fetched.

---

## 4. Deliberate exclusions (the bar applied)

These repos are in the slice and were fetched, but are **not** listed as innovations because they fail the local-first / non-paid bar as currently licensed:

- `https://github.com/treeverse/lakeFS` — source-available **BUSL-1.1** ("free production use of the unmodified software for your organization's internal business purposes"), and its README explicitly objects to AI-agent use of its source. Git-like zero-copy branches and write-audit-publish are interesting mechanisms, but the licence and the stated restriction disqualify them here. No source was reproduced.
- `https://github.com/snowplow/snowplow` — README announces the **Snowplow Limited Use License Agreement** and commercial licensing for current versions; its schema-registry ideas are relevant but the current core is not an unrestricted local-first tool.
- Repo-adjacent hosted components named inside fetched READMEs (Dexie Cloud, rrweb cloud, Matomo Cloud, PhotoPrism membership, Hocuspocus/Liveblocks/Velt and other Yjs providers) are **not** used as evidence for any innovation; only the self-hostable/offline cores are cited.

Also excluded as evidence: `astoilkov/use-local-storage-state` (README fetch returned HTTP 404).

---

## 5. Limit of this evidence

- These are **mechanism readings from public documentation**, not source audits, benchmarks, interoperability tests, or security reviews. No repository code was installed, executed, imported or copied; no claim is made that the proposed integrations are compatible with any upstream API.
- Every "concrete integration task" is a **proposal with an exact target path and code shape**, written for a later implementation agent. Nothing was implemented, so no test result, gate result, build result, `just verify` result, deploy, or certification is claimed.
- Confidence labels follow the canon closed enum (`HIGH`/`MEDIUM`/`LOW`) and describe confidence in the *observed mechanism and its fit*, not a validated outcome. `MEDIUM`/`LOW` rows are explicitly marked where the fetched text was thin or the repo has moved/archived.
- Vision clauses use only the seven ratified schema tokens from `canon/VOCABULARY.md` §1.1; no new token was invented and no `Vn` string is used as a schema value.
- **NOT PROVEN — advisory, not a validated outcome. No gate claim.**
