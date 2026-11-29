# SPDX-License-Identifier: Apache-2.0 OR MIT
# SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors
#
# Evidence gate for tools/mcp/server.py (N-14): four read-only tools, a hard
# read-only invariant, refusal of unknown tools, and the advisory stamp on
# every response. Offline, deterministic, stdlib unittest only.

from __future__ import annotations

import ast
import importlib.util
import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
PY_ROOT = ROOT / "engine" / "python"
if str(PY_ROOT) not in sys.path:
    sys.path.insert(0, str(PY_ROOT))

import hux_engine as h  # noqa: E402  (path set up above)
from hux_engine.canon import LABEL  # noqa: E402

SERVER_PATH = ROOT / "tools" / "mcp" / "server.py"
_spec = importlib.util.spec_from_file_location("hux_mcp_server", SERVER_PATH)
server = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(server)


def _call(name: str, arguments: dict | None = None, rid: int = 1) -> dict:
    # Go through the stdin/stdout boundary so refusals become stamped responses.
    return server.handle_line(
        json.dumps(
            {
                "jsonrpc": "2.0",
                "id": rid,
                "method": "tools/call",
                "params": {"name": name, "arguments": arguments or {}},
            }
        )
    )


def _payload(response: dict) -> dict:
    return response["result"]["structuredContent"]


class McpServerTest(unittest.TestCase):
    def test_discover_and_tools_list_are_deterministic(self) -> None:
        discovered = server.handle_request({"method": "server/discover"})
        self.assertEqual(discovered["label"], LABEL)
        self.assertEqual(discovered["result"]["protocolVersion"], "2026-07-28")
        self.assertIn(LABEL, discovered["result"]["instructions"])

        listed = server.handle_request({"method": "tools/list"})
        tools = listed["result"]["tools"]
        self.assertEqual(listed["label"], LABEL)
        self.assertEqual(
            [tool["name"] for tool in tools],
            ["search_findings", "get_finding_by_id", "get_path", "stats"],
        )
        for tool in tools:
            self.assertTrue(tool["description"].startswith("Read-only."))
            self.assertIn(LABEL, tool["description"])
            self.assertEqual(tool["inputSchema"]["type"], "object")
            self.assertIs(tool["inputSchema"]["additionalProperties"], False)

    def test_search_findings_returns_verbatim_sorted_rows(self) -> None:
        response = _call(
            "search_findings",
            {"query": "Miller", "confidence": "HIGH", "limit": 5},
        )
        self.assertIs(response["result"]["isError"], False)
        payload = _payload(response)
        self.assertEqual(payload["tool"], "search_findings")
        self.assertGreaterEqual(payload["count"], 1)
        ids = [row["id"] for row in payload["rows"]]
        self.assertEqual(ids, sorted(ids))
        self.assertIn("P01-F01", ids)
        self.assertEqual(
            payload["rows"][ids.index("P01-F01")], h.get_finding("P01-F01")
        )
        text = response["result"]["content"][0]
        self.assertEqual(text["type"], "text")
        self.assertIn('"label"', text["text"])

    def test_get_finding_by_id_is_verbatim_and_refuses_unknown_id(self) -> None:
        response = _call("get_finding_by_id", {"id": "P18-F01"})
        payload = _payload(response)
        self.assertEqual(payload["finding"], h.get_finding("P18-F01"))
        self.assertEqual(payload["label"], LABEL)

        refusal = _call("get_finding_by_id", {"id": "not-a-canon-id"})
        self.assertTrue(refusal["isError"])
        self.assertNotIn("result", refusal)
        self.assertIn("finding not found", refusal["error"]["message"])

    def test_get_path_returns_master_plan_block(self) -> None:
        response = _call("get_path", {"path_id": "19"})
        payload = _payload(response)
        self.assertEqual(payload["path_id"], "19")
        self.assertEqual(payload["source"], "research/00-master-plan.md")
        self.assertTrue(payload["text"].startswith("### PATH 19"))
        self.assertIn("Dark-Pattern Avoidance", payload["text"])
        self.assertEqual(payload["label"], LABEL)

        alias = _call("get_path", {"path_id": "PATH-19"})
        self.assertEqual(_payload(alias)["text"], payload["text"])

        refusal = _call("get_path", {"path_id": "99"})
        self.assertTrue(refusal["isError"])
        self.assertIn("out of range", refusal["error"]["message"])

    def test_stats_carries_frozen_counts_and_stamp(self) -> None:
        payload = _payload(_call("stats"))
        self.assertEqual(payload["findings"], 627)
        self.assertEqual(payload["repos"], 1566)
        self.assertEqual(payload["tool"], "stats")
        self.assertEqual(payload["label"], LABEL)
        self.assertTrue(payload["label"].startswith("NOT PROVEN"))

    def test_unknown_tool_and_method_are_refusals_not_successes(self) -> None:
        response = server.handle_line(
            json.dumps(
                {
                    "jsonrpc": "2.0",
                    "id": 9,
                    "method": "tools/call",
                    "params": {"name": "write_findings", "arguments": {}},
                }
            )
        )
        self.assertTrue(response["isError"])
        self.assertIn("error", response)
        self.assertNotIn("result", response)
        self.assertEqual(response["error"]["code"], -32602)
        self.assertIn("unknown tool", response["error"]["message"])
        self.assertEqual(response["label"], LABEL)

        method = server.handle_line(json.dumps({"id": 10, "method": "tools/execute"}))
        self.assertTrue(method["isError"])
        self.assertEqual(method["error"]["code"], -32601)

        malformed = server.handle_line("{ not json")
        self.assertEqual(malformed["error"]["code"], -32700)
        self.assertEqual(malformed["label"], LABEL)

    def test_every_response_carries_the_advisory_stamp(self) -> None:
        requests = [
            {"method": "server/discover"},
            {"method": "tools/list"},
            {"method": "tools/call", "params": {"name": "search_findings"}},
            {
                "method": "tools/call",
                "params": {"name": "get_finding_by_id", "arguments": {"id": "P01-F01"}},
            },
            {
                "method": "tools/call",
                "params": {"name": "get_path", "arguments": {"path_id": "19"}},
            },
            {"method": "tools/call", "params": {"name": "stats"}},
            {"method": "tools/call", "params": {"name": "no_such_tool"}},
            {"method": "no_such_method"},
        ]
        for request in requests:
            with self.subTest(method=request["method"]):
                response = server.handle_line(json.dumps(request))
                self.assertEqual(response["jsonrpc"], "2.0")
                self.assertEqual(response["label"], LABEL)
        self.assertEqual(server.LABEL, "NOT PROVEN — advisory evidence, not a gate")

    def test_read_only_source_scan_no_write_or_network_imports(self) -> None:
        tree = ast.parse(SERVER_PATH.read_text(encoding="utf-8"))
        imports: set[str] = set()
        name_calls: set[str] = set()
        attr_calls: set[str] = set()
        attributes: set[str] = set()
        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                imports.update(alias.name.split(".")[0] for alias in node.names)
            elif isinstance(node, ast.ImportFrom) and node.module:
                imports.add(node.module.split(".")[0])
            elif isinstance(node, ast.Call):
                func = node.func
                if isinstance(func, ast.Name):
                    name_calls.add(func.id)
                elif isinstance(func, ast.Attribute):
                    attr_calls.add(func.attr)
            elif isinstance(node, ast.Attribute):
                attributes.add(node.attr)

        forbidden_imports = {
            "os",
            "shutil",
            "tempfile",
            "socket",
            "ssl",
            "urllib",
            "http",
            "requests",
            "httpx",
            "aiohttp",
            "subprocess",
            "ftplib",
            "smtplib",
            "telnetlib",
            "xmlrpc",
            "webbrowser",
            "paramiko",
        }
        # Builtins that can execute code or open a stream; re.compile is an
        # attribute call and is deliberately not treated as a builtin here.
        forbidden_name_calls = {
            "open",
            "exec",
            "eval",
            "compile",
            "__import__",
            "system",
            "Popen",
            "run",
            "call",
            "check_call",
            "check_output",
            "urlopen",
        }
        # Methods that mutate disk, connect out or emit on a stream.
        forbidden_attr_calls = {
            "write",
            "writelines",
            "write_text",
            "write_bytes",
            "unlink",
            "rmdir",
            "mkdir",
            "makedirs",
            "remove",
            "rename",
            "replace",
            "rmtree",
            "truncate",
            "chmod",
            "chown",
            "touch",
            "connect",
            "urlopen",
            "sendall",
            "system",
            "popen",
            "Popen",
            "run",
            "call",
            "check_call",
            "check_output",
        }
        forbidden_attributes = {
            "environ",
            "getenv",
            "putenv",
            "write",
            "writelines",
            "write_text",
            "write_bytes",
            "unlink",
            "rmdir",
            "mkdir",
            "remove",
            "rename",
            "connect",
            "send",
            "sendall",
        }
        self.assertEqual(imports & forbidden_imports, set())
        self.assertEqual(name_calls & forbidden_name_calls, set())
        self.assertEqual(attr_calls & forbidden_attr_calls, set())
        self.assertEqual(attributes & forbidden_attributes, set())
        # Interface output is print-based: no stream write call exists to egress.
        self.assertIn("print", name_calls)
        self.assertNotIn("write", attr_calls)


if __name__ == "__main__":
    unittest.main()
