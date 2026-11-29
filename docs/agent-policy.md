<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->
<!-- SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors -->

> **SCAFFOLD — OWNER DECISION EMPTY — NOT A CLAIM**
>
> This file records the standards/proposals ledger and a **proposed** posture derived from the founding vision. It does **not** record the initiator's AI-training decision. That decision slot is empty and may only be filled verbatim by the owner.

**Status:** policy scaffold; no site deployed, no host claimed, no crawl log, no measurement, no conformance or ethics certification. No gate was run or greened by this document.

# Agent discovery and crawler-access policy

## 1. What is recorded here, and what is only proposed

- **Recorded (in the tree):** `robots.txt`, `llms.txt`, `sitemap.xml`, `atom.xml`, `docs/llms.md`, `AGENTS.md`, and a local structural checker `tools/fixtures/discovery/check_discovery.py`.
- **Proposed (in §3–§5):** the default posture "allow search/citation retrieval; treat training as a separate, owner-owned decision." This is a proposal derived from the founding vision, **not** a human decision and **not** published as an enforced policy.
- **Not claimed:** that any crawler has visited, that robots.txt is enforced, that llms.txt changes citation, that a training preference has been chosen, or that the site is deployed.

## 2. Standards vs proposals ledger (do not promote a proposal)

| Thing | Status on 29 Nov 2026 | Treatment here |
| --- | --- | --- |
| robots.txt / Robots Exclusion Protocol | IETF **RFC 9309**, Proposed Standard (Sept 2022) | Real standard; grammar basis for `robots.txt` |
| HTTP `Link:` header / link relations | IETF **RFC 8288**, Proposed Standard (Oct 2017) | Real mechanism; `.md` alternates only if actually declared |
| Atom 1.0 | IETF **RFC 4287**, Proposed Standard (Dec 2005) | Real standard; `atom.xml` uses its namespace |
| Well-known URI prefix | IETF **RFC 8615**, Proposed Standard (May 2019) | Standard, not deployed here |
| Sitemap protocol 0.9 | De-facto sitemaps.org convention; **not** IETF/W3C | Used for human discovery, not a standards claim |
| **llms.txt v2.1** | **Informal proposal, modified 28 Nov 2026 — NOT a standard** | Hand-written index only; no ranking factor claimed |
| llms-full.txt | Unofficial companion, undefined in v2.1 | Not published; do not invent a format |
| IETF AI Preferences (`aipref`) | Internet-Drafts only; **not RFCs**; individual training-signal draft has "no formal standing in the IETF" | Watch only, never cited as an RFC |
| WebMCP | Proposed web standard, explicitly **not** on the W3C Standards Track | Watch only, no production dependency |
| MCP | Open protocol / de-facto industry standard under AAIF; **not** IETF/W3C | Watch only; `AGENTS.md` is for coding agents, not public discovery |
| AGENTS.md | Open community format for coding agents; no required fields | Repository contributor instructions; **not** a crawler-discovery file |

Google Search Central states that no new machine-readable files, AI text files or special schema are needed for AI Overviews/AI Mode. Publishing `llms.txt` is **not** asserted to cause citation.

## 3. robots.txt posture — RFC 9309, request not enforcement

The repository `robots.txt` uses RFC 9309 grammar with a `User-agent: *` group, `Allow: /`, three `Disallow:` lines (`/HUMANUXUI%20Vault/`, `/scripts/`, `/mkdocs.yml`) and a `Sitemap:` line. The host in that line is the explicit placeholder `example.invalid`; no host has been claimed and no site is deployed. **No named AI crawler groups are published today** — the corpus is open to every crawler. robots.txt is a *request*: crawlers may ignore it, user-triggered fetchers generally do not honour it, and a claimed User-Agent string is not identity. Any named training opt-out group requires the owner decision in §6 first; an agent must not add one by default.

## 4. llms.txt posture — v2.1 informal proposal, not a standard

`llms.txt` is a curated, hand-written map: H1 title, blockquote summary, `##` sections of one-line Markdown links. It labels itself an **informal proposal v2.1, not a standard**, and its targets are project-relative paths, not published URLs. Every link resolves to a human-readable document in the tree. `.md` alternates, if present, are alternate representations of human-visible content and must carry the same author/date/licence information — never a hidden "agent summary" that rewrites the human position. `Link: rel="alternate"; type="text/markdown"` and `rel="describedby"` use RFC 8288 as the discovery mechanism, but those relation names are part of the llms.txt proposal convention, not an RFC-defined meaning. No `llms-full.txt` is published; token budgets are not measured here; no claim is made about any model ingesting this content.

## 5. No data harvesting — standing non-goals

These are design constraints, not optional polish. They hold regardless of the §6 decision:

1. **Discoverable ≠ harvestable.** Markdown is an alternate representation of human-visible content, never a machine-only payload.
2. **No extraction UX.** No agent-only pagination, agent-only search API, structured "buy/booking" flow whose primary beneficiary is a machine, or rate-limit tier that favours bots over people.
3. **No bulk corpus endpoint.** No concatenated `llms-full.txt`, no whole-corpus dump in `sitemap.xml`, no route whose purpose is machine extraction.
4. **No dossiers.** Prefer aggregate crawl statistics over per-agent behavioural tracking. No recording of reader or agent activity, no analytics, no cookies, no session replay, no third-party transfer of corpus text.
5. **No adversarial traps.** No honeypots or "AI Labyrinth" resource-wasting schemes — transparent policy and reversible config lines instead.
6. **Attribution survives.** Author, date and licence travel with any reproduction; structured data, if added, must mirror visible text.
7. **Reversibility.** Every access decision is a config line revertible in one commit; no CDN-only, unexportable policy as the single source of truth.
8. **Citation is separate from training.** Search/retrieval visibility may be allowed while training remains undecided; blanket-blocking every AI crawler conflates the two and is not done here.

## 6. Owner decision — AI training — VERBATIM — EMPTY

**The slot below is intentionally EMPTY.** No verbatim decision has been supplied by the initiator. No agent may fill it, paraphrase it, choose a default, or treat the proposed posture in §3–§5 as the owner's decision. Until it is filled, no training opt-in or opt-out group is published and no training stance is claimed.

```text
```

| Field | Value |
| --- | --- |
| Decision slot | **EMPTY / NOT SUPPLIED** |
| Owner-supplied verbatim text | none |
| Date of owner decision | none |
| Filled by | owner only — never an agent |

## 7. Local verification and its limits

`tools/fixtures/discovery/check_discovery.py` performs offline, standard-library structural checks only: `robots.txt` presence and RFC 9309 group/`Sitemap:` lines; `sitemap.xml` XML parse, namespace, URL count and size limits; `atom.xml` RFC 4287 namespace and entry structure; `llms.txt` v2.1 structural markers and its "informal proposal, not a standard" self-label; `.md` alternates and `Link:` header declarations **if present** (absence is a skip, not a failure). It uses **no network**, writes nothing and returns 0 = all applicable checks pass, 1 = drift, 2 = input error. A pass is a structural observation, not proof of deployment, crawl behaviour, citation effect, policy enforcement or ethical compliance.

## 8. Sources

- `future-stack/research/fs-16.md` §1.1, §3, §4, §6 — verified standards/proposals ledger, ethical line, and the note that the default posture is proposed, not the initiator's decision.
- `robots.txt`, `llms.txt`, `sitemap.xml`, `atom.xml`, `AGENTS.md`, `docs/llms.md` — as-built artifacts described above.
- https://www.rfc-editor.org/rfc/rfc9309 · https://www.rfc-editor.org/rfc/rfc8288 · https://www.rfc-editor.org/rfc/rfc4287 · https://llmstxt.org/

---

## 9. Owner decision 2026-11-29 — "allow all" (project documentation)

> **Recorder:** ARCHITECT A-1 (*honest rule-change recorder*). Recorded under explicit owner authority; no human signature is forged and no person is invented. Source: `HUMANUXUI Vault/40-OPERATIONS/OWNER-DECISIONS-2026-11-29.md` §1 row 9.

- **Owner decision (verbatim substance, 2026-11-29):** decision 9 — **"Allow all."**
- **What it records:** the owner's choice, **for this project's documentation**, to allow all agents/crawlers (an `User-agent: *` / `Allow: /` posture — no named crawler groups are published). This is a documented access-policy choice only; no host is claimed by this record and no deployment or crawl is asserted by it.
- **Explicit note — limits of this decision (binding):**
  - This is **the owner's choice for project documentation**, not a **licence grant**, not a **copyright assignment**, and not a change to any SPDX identifier or the terms in `LICENSE` / `CITATION.cff`.
  - It is **not permission to collect user data**. The §5 "no data harvesting" standing non-goals (no extraction UX, no bulk corpus endpoint, no dossiers, no analytics/cookies/session replay, no third-party transfer, no adversarial traps) remain fully in force.
  - It does **not** fill, alter or stand in for the §6 owner-only verbatim AI-training slot, which remains **EMPTY / NOT SUPPLIED**. No agent may treat "allow all" as a training opt-in or as the owner's AI-training decision.
  - It does not make any "validated", "accessible", conformance or green-gate claim; no gate was run or greened by this record.
- **Status:** decision recorded in project documentation; structural checks in §7 remain advisory observations, not proof of deployment, crawl behaviour, citation effect, policy enforcement or ethical compliance.
