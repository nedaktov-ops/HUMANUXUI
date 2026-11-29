# SPDX-License-Identifier: Apache-2.0 OR MIT
# SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors
"""Read-only, stdio MCP-style agent interface to the HUMANUXUI canon.

CUSTOM RECIPE: read-only agent-interface builder. One direction only — a line
of JSON in, a stamped line of JSON out. This process exposes no write tool,
opens no network path, touches no credential and starts no other process.
The canon is read through ``hux_engine.query`` (stdlib, fail-closed, verbatim);
practice paths are read from ``research/00-master-plan.md`` in text read mode.

Protocol note: JSON-RPC 2.0-shaped, stateless, spec revision 2026-07-28. There
is no handshake: every request carries its own method and an optional ``_meta``
which is ignored here. This is a deliberately small MCP-style surface
(``server/discover``, ``tools/list``, ``tools/call``), not a full official-SDK
server: no Resources, Prompts, OAuth, remote HTTP or background work.

Every response line carries the exact stamp below, including refusals. An
unknown tool or method is an explicit error, never a silent success.

NOT PROVEN — advisory evidence, not a gate.
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

# The engine is a stdlib-only, read-only package; import it without installing
# anything. Path arithmetic is derived from this file, never from the CWD.
DEFAULT_ROOT = Path(__file__).resolve().parents[2]
_ENGINE_PY = DEFAULT_ROOT / "engine" / "python"
if str(_ENGINE_PY) not in sys.path:
    sys.path.insert(0, str(_ENGINE_PY))

from hux_engine import query as q  # noqa: E402  (path set up above)
from hux_engine.canon import CanonError, LABEL  # noqa: E402

PROTOCOL_VERSION = "2026-07-28"
SERVER_NAME = "humanuxui-canon-readonly"
SERVER_VERSION = "0.1.0"

# Mirror of hux_engine/cli.py::_PATH_HEADING and _path_number. Kept local so
# this interface depends on no private CLI helper and no argparse surface.
_PATH_HEADING = re.compile(r"^###\s+PATH\s+(\d{2})\s+—\s*(.*?)\s*$")
_PATH_ARG = re.compile(r"(?:PATH[\s-]*)?(\d{1,2})\Z", re.IGNORECASE)
_MASTER_PLAN = "research/00-master-plan.md"


class ProtocolError(Exception):
    """A request-level refusal: always mapped to a JSON-RPC error, never a result."""

    def __init__(self, code: int, message: str) -> None:
        super().__init__(message)
        self.code = code
        self.message = message


# ---------------------------------------------------------------------------
# Agent-facing interface: names say what they do; descriptions say when.
# ---------------------------------------------------------------------------
TOOLS = [
    {
        "name": "search_findings",
        "description": (
            "Read-only. Search the 627 verbatim HUMANUXUI findings by "
            "case-insensitive text and/or exact verb, domain and confidence "
            "filters; returns whole canon rows sorted by id, never a synthesis. "
            "Use when you need evidence for a design claim, then cite the "
            "returned id and source file. " + LABEL
        ),
        "inputSchema": {
            "type": "object",
            "properties": {
                "query": {
                    "type": "string",
                    "default": "",
                    "description": (
                        "Case-insensitive substring over id, domain, title, claim "
                        "and design_implication; empty matches every row."
                    ),
                },
                "verb": {
                    "type": ["string", "array"],
                    "description": (
                        "Optional ratified verb tag(s): think, feel, act, react, "
                        "interact, behave."
                    ),
                },
                "domain": {
                    "type": "string",
                    "description": "Optional exact canonical domain token, e.g. P19-waiting-time-perception.",
                },
                "confidence": {
                    "type": "string",
                    "enum": ["HIGH", "MEDIUM", "LOW"],
                    "description": "Optional exact confidence level (case-insensitive).",
                },
                "limit": {
                    "type": "integer",
                    "minimum": 1,
                    "maximum": 100,
                    "default": 25,
                    "description": "Maximum rows to return, 1-100.",
                },
            },
            "additionalProperties": False,
        },
    },
    {
        "name": "get_finding_by_id",
        "description": (
            "Read-only. Return the single verbatim finding row for an exact canon "
            "id (e.g. P18-F01). Use after search_findings to retrieve the full "
            "evidence for one id. Refuses an absent id; never invents a row. " + LABEL
        ),
        "inputSchema": {
            "type": "object",
            "properties": {
                "id": {
                    "type": "string",
                    "description": "Exact canon finding id, e.g. P18-F01.",
                }
            },
            "required": ["id"],
            "additionalProperties": False,
        },
    },
    {
        "name": "get_path",
        "description": (
            "Read-only. Return the verbatim practice-path block from "
            "research/00-master-plan.md for a path number 01-50 (e.g. '19' or "
            "'PATH-19'). Use when you need the project's own practice guidance "
            "for a named path. Refuses an out-of-range or absent path. " + LABEL
        ),
        "inputSchema": {
            "type": "object",
            "properties": {
                "path_id": {
                    "type": "string",
                    "description": "Path number 01-50, e.g. '19', 'PATH 19' or 'PATH-19'.",
                }
            },
            "required": ["path_id"],
            "additionalProperties": False,
        },
    },
    {
        "name": "stats",
        "description": (
            "Read-only. Return deterministic corpus counts and the verbatim "
            "confidence / replication / audit / verb distributions. Use to "
            "understand corpus shape before searching; counts carry no gate "
            "claim. " + LABEL
        ),
        "inputSchema": {
            "type": "object",
            "properties": {},
            "additionalProperties": False,
        },
    },
]

TOOL_NAMES = tuple(tool["name"] for tool in TOOLS)
_TOOL_BY_NAME = {tool["name"]: tool for tool in TOOLS}


# ---------------------------------------------------------------------------
# Response builders — the stamp is attached by _ok and _error, so no code path
# can emit an unstamped line.
# ---------------------------------------------------------------------------
def _ok(rid: object, result: dict) -> dict:
    return {"jsonrpc": "2.0", "id": rid, "label": LABEL, "result": result}


def _error(rid: object, code: int, message: str) -> dict:
    return {
        "jsonrpc": "2.0",
        "id": rid,
        "label": LABEL,
        "isError": True,
        "error": {"code": code, "message": str(message)},
    }


def _discover() -> dict:
    return {
        "name": SERVER_NAME,
        "version": SERVER_VERSION,
        "protocolVersion": PROTOCOL_VERSION,
        "label": LABEL,
        "capabilities": {"tools": {"listChanged": False}},
        "instructions": (
            "Read-only canonical HUMANUXUI evidence. Call tools/list for the "
            "four read-only tools, then tools/call. No handshake, no session, "
            "no write tool. Every result is " + LABEL + ". Cite the returned "
            "finding id and source file; never promote a result to a gate claim."
        ),
    }


# ---------------------------------------------------------------------------
# Argument validation at the boundary: no agent-supplied value reaches the
# query layer until it is typed and range-checked.
# ---------------------------------------------------------------------------
def _filter_arg(args: dict, name: str):
    value = args.get(name)
    if value is None:
        return None
    if isinstance(value, str):
        return value
    if isinstance(value, list) and all(isinstance(item, str) for item in value):
        return value
    raise ProtocolError(-32602, "%s must be a string or an array of strings" % name)


def _limit_arg(args: dict) -> int:
    value = args.get("limit", 25)
    if isinstance(value, bool) or not isinstance(value, int):
        raise ProtocolError(-32602, "limit must be an integer between 1 and 100")
    if not 1 <= value <= 100:
        raise ProtocolError(-32602, "limit must be between 1 and 100")
    return value


def _path_number(raw: object) -> str:
    if not isinstance(raw, str):
        raise ProtocolError(-32602, "path_id must be a string like '19' or 'PATH-19'")
    match = _PATH_ARG.match(raw.strip())
    if match is None:
        raise ProtocolError(-32602, "invalid path id: %r" % raw)
    number = int(match.group(1))
    if not 1 <= number <= 50:
        raise ProtocolError(-32602, "path id out of range 01-50: %r" % raw)
    return "%02d" % number


def _path_block(text: str, number: str):
    paths: dict[str, tuple[str, list[str]]] = {}
    current: str | None = None
    title = ""
    block: list[str] = []

    def store() -> None:
        nonlocal current, title, block
        if current is not None:
            while block and not block[-1].strip():
                block.pop()
            paths[current] = (title, list(block))

    for raw in text.splitlines():
        match = _PATH_HEADING.match(raw)
        if match is not None:
            store()
            current = match.group(1)
            title = match.group(2)
            block = [raw]
            continue
        if current is None:
            continue
        if raw.startswith("### "):
            store()
            current = None
            title = ""
            block = []
            continue
        block.append(raw)
    store()
    return paths.get(number)


# ---------------------------------------------------------------------------
# The four read-only tools. Each returns a stamped payload.
# ---------------------------------------------------------------------------
def _tool_search_findings(args: dict, root: Path) -> dict:
    query = args.get("query", "")
    if not isinstance(query, str):
        raise ProtocolError(-32602, "query must be a string")
    verb = _filter_arg(args, "verb")
    domain = _filter_arg(args, "domain")
    confidence = _filter_arg(args, "confidence")
    limit = _limit_arg(args)
    try:
        rows = q.search_findings(
            query=query, verb=verb, domain=domain, confidence=confidence, root=root
        )
    except (CanonError, TypeError, ValueError) as exc:
        raise ProtocolError(-32602, "invalid search filter: %s" % exc) from None
    rows = rows[:limit]
    return {"label": LABEL, "tool": "search_findings", "count": len(rows), "rows": rows}


def _tool_get_finding_by_id(args: dict, root: Path) -> dict:
    finding_id = args.get("id", args.get("finding_id"))
    if not isinstance(finding_id, str) or not finding_id.strip():
        raise ProtocolError(-32602, "id must be a non-empty string")
    try:
        row = q.get_finding(finding_id, root)
    except (CanonError, TypeError) as exc:
        raise ProtocolError(-32603, "canon lookup failed: %s" % exc) from None
    if row is None:
        raise ProtocolError(-32602, "finding not found: %s" % finding_id)
    return {"label": LABEL, "tool": "get_finding_by_id", "finding": row}


def _tool_get_path(args: dict, root: Path) -> dict:
    raw = args.get("path_id", args.get("path"))
    number = _path_number(raw)
    plan = root / _MASTER_PLAN
    try:
        text = plan.read_text(encoding="utf-8")
    except (OSError, UnicodeError) as exc:
        raise ProtocolError(-32603, "cannot read master plan: %s" % exc) from None
    found = _path_block(text, number)
    if found is None:
        raise ProtocolError(-32602, "path not found in master plan: %s" % raw)
    title, block = found
    return {
        "label": LABEL,
        "tool": "get_path",
        "path_id": number,
        "title": title,
        "source": _MASTER_PLAN,
        "lines": block,
        "text": "\n".join(block),
    }


def _tool_stats(args: dict, root: Path) -> dict:
    try:
        result = q.stats(root)
    except CanonError as exc:
        raise ProtocolError(-32603, "canon stats failed: %s" % exc) from None
    payload = dict(result)
    payload["tool"] = "stats"
    payload["label"] = LABEL
    return payload


_TOOL_FUNCS = {
    "search_findings": _tool_search_findings,
    "get_finding_by_id": _tool_get_finding_by_id,
    "get_path": _tool_get_path,
    "stats": _tool_stats,
}


# ---------------------------------------------------------------------------
# Stateless dispatch. No handshake, no session state, no call-order reliance.
# ---------------------------------------------------------------------------
def handle_request(request: object, root: Path | None = None) -> dict:
    if not isinstance(request, dict):
        raise ProtocolError(-32600, "request must be a JSON object")
    if "jsonrpc" in request and request["jsonrpc"] != "2.0":
        raise ProtocolError(-32600, "jsonrpc must be '2.0' when present")
    method = request.get("method")
    if not isinstance(method, str):
        raise ProtocolError(-32600, "method must be a string")
    rid = request.get("id")
    params = request.get("params", {})
    base = DEFAULT_ROOT if root is None else root

    if method == "server/discover":
        return _ok(rid, _discover())
    if method == "tools/list":
        return _ok(rid, {"tools": TOOLS})
    if method == "tools/call":
        if not isinstance(params, dict):
            raise ProtocolError(-32602, "params must be a JSON object")
        name = params.get("name")
        if not isinstance(name, str):
            raise ProtocolError(-32602, "tool name must be a string")
        if name not in _TOOL_FUNCS:
            raise ProtocolError(
                -32602,
                "unknown tool %r; available: %s" % (name, ", ".join(TOOL_NAMES)),
            )
        args = params.get("arguments", {})
        if args is None:
            args = {}
        if not isinstance(args, dict):
            raise ProtocolError(-32602, "arguments must be a JSON object")
        payload = _TOOL_FUNCS[name](args, base)
        if not isinstance(payload, dict) or payload.get("label") != LABEL:
            payload = dict(payload)
            payload["label"] = LABEL
        return _ok(
            rid,
            {
                "content": [
                    {
                        "type": "text",
                        "text": json.dumps(
                            payload, sort_keys=True, ensure_ascii=False, indent=2
                        ),
                    }
                ],
                "structuredContent": payload,
                "isError": False,
            },
        )
    raise ProtocolError(-32601, "method not found: %s" % method)


def handle_line(line: str, root: Path | None = None) -> dict:
    """Parse one input line and return one stamped response line, never silence."""
    try:
        request = json.loads(line)
    except json.JSONDecodeError as exc:
        return _error(None, -32700, "parse error: %s" % exc.msg)
    rid = request.get("id") if isinstance(request, dict) else None
    try:
        return handle_request(request, root)
    except ProtocolError as exc:
        return _error(rid, exc.code, exc.message)
    except (CanonError, TypeError, ValueError, OSError) as exc:
        return _error(rid, -32603, "%s: %s" % (type(exc).__name__, exc))
    except Exception as exc:  # boundary guard: a bad request never kills the loop
        return _error(rid, -32603, "internal error: %s" % exc)


def main() -> int:
    for raw in sys.stdin:
        if not raw.strip():
            continue
        print(
            json.dumps(handle_line(raw), sort_keys=True, ensure_ascii=False),
            flush=True,
        )
    return 0


if __name__ == "__main__":
    sys.exit(main())
