<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->
<!-- SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors -->

> **NOT PROVEN — advisory evidence, not a gate.** Every response from this
> server carries that exact stamp. Nothing here certifies, validates or
> upgrades a finding, and no tool can change the canon.

# tools/mcp — read-only agent interface to the canon

**Cost: 0.** No package install, no account, no telemetry, no network call, no
credential read, no subprocess. Stdlib Python 3 only. Observed Python during
construction: 3.12.15 (reported, not asserted).

`server.py` is a deliberately small **MCP-style** stdio surface. It reads one
JSON request per line from stdin and writes one JSON response per line to
stdout. It is **not** the official SDK and implements no handshake, session,
Resources, Prompts, OAuth or remote HTTP. It mirrors the stateless direction of
the `2026-07-28` spec revision (`_meta` is accepted and ignored; version is
reported by `server/discover`), isolated behind one file so protocol detail can
change without touching the canon.

## Sources read, not edited

| Source | What is taken |
| --- | --- |
| `future-stack/research/fs-14.md` r1, r3, r5 | stateless stdio transport, small typed read-only tool set, human in the loop; read at `2026-07-28` revision. |
| `evidence/future-stack-analysis/ROW-COVERAGE-C.md` (`fs-14.md` rows 1–5) | MCP rows are `DEFERRED-ADR`; this file is the local, read-only stand-in, not a claim that the official SDK was adopted. |
| `engine/python/hux_engine/query.py` | `search_findings`, `get_finding`, `stats` — verbatim rows, frozen counts, fail-closed canon load. |
| `engine/python/hux_engine/canon.py` | exact `LABEL` string and the read-only, deep-copy canon loaders. |
| `engine/python/hux_engine/cli.py` (`_path_number`, `_parse_paths`) | path-id syntax and verbatim `### PATH NN —` block parsing. |
| `research/00-master-plan.md` | the 50 practice-path blocks served by `get_path`. |

No source above was rewritten. No canon file, corpus file or other agent's file
was touched.

## What an agent sees

Three methods, dispatched statelessly:

- `server/discover` → server name, version, `protocolVersion: 2026-07-28`,
  capabilities and human-first instructions.
- `tools/list` → four tools in deterministic order, each with a when-to-use
  description and a JSON Schema 2020-12-shaped `inputSchema`.
- `tools/call` → `{"name": ..., "arguments": {...}}`. A name outside the four
  below is an explicit JSON-RPC error (`-32602`), never an empty success.

| Tool | Arguments | Result |
| --- | --- | --- |
| `search_findings` | `query` (default `""`), optional `verb`, `domain`, `confidence`, `limit` (1–100, default 25) | whole canon rows sorted by id, with `count`. |
| `get_finding_by_id` | `id` e.g. `P18-F01` | exactly one verbatim row; absent id is an error. |
| `get_path` | `path_id` e.g. `19`, `PATH 19`, `PATH-19` | the verbatim master-plan block for paths 01–50. |
| `stats` | none | frozen counts and verbatim distributions. |

Every tool result has both `content` (a text JSON rendering) and
`structuredContent` (the same object). Both carry `label`. Rows are copied
verbatim from `hux_engine.query`; nothing is synthesised, softened or relabelled.

## Wire shape

Request (one line):

```json
{"jsonrpc":"2.0","id":1,"method":"tools/call","params":{"name":"get_path","arguments":{"path_id":"19"}}}
```

Response (one line, abbreviated):

```json
{"error":null,"id":1,"jsonrpc":"2.0","label":"NOT PROVEN — advisory evidence, not a gate","result":{"content":[{"text":"...","type":"text"}],"isError":false,"structuredContent":{"label":"NOT PROVEN — advisory evidence, not a gate","path_id":"19","text":"### PATH 19 — ...","tool":"get_path"}}}
```

Unknown tool response: `isError: true`, an `error` object with code `-32602`, no
`result` key, and the same stamp. A malformed input line yields `-32700`; an
unknown method yields `-32601`. The process never exits on a bad request.

## Run and verify

```sh
# Four tools discovered
printf '%s\n' '{"jsonrpc":"2.0","id":1,"method":"tools/list"}' \
  | python3 tools/mcp/server.py

# One real read, one refusal
printf '%s\n' \
  '{"jsonrpc":"2.0","id":2,"method":"tools/call","params":{"name":"get_finding_by_id","arguments":{"id":"P18-F01"}}}' \
  '{"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"write_findings","arguments":{}}}' \
  | python3 tools/mcp/server.py

# Evidence gate
python3 -m unittest engine.tests.python.test_mcp_server -v
```

The unittest gate proves the four tools, the verbatim/frozen values, the
unknown-tool and unknown-method refusals, the stamp on every response, and a
source-level read-only invariant (AST scan of `server.py` for write, network,
subprocess and environment imports/calls). Nothing in this directory opens a
socket, starts a process, reads a credential or writes a file.

## Limits / honest gaps

- Advisory only. The stamp is not a validation claim and no verdict is upgraded.
- No official MCP SDK, no `server.json`, no MCP Registry entry, no Resources or
  Prompts, no Streamable HTTP, no human-in-the-loop UI. A host that grants tool
  access must still let a human deny a call; this server cannot enforce that.
- One read-only canon snapshot at a time; no caching invalidator is exposed.
- `get_path` reads the master plan on disk; it does not resolve a path's
  findings. Composing the two is the caller's job.
