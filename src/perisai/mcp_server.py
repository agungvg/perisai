"""Perisai MCP server (JSON-RPC 2.0 over stdio, zero dependencies).

Tools: perisai_check, perisai_permission, perisai_eval.
So any agent can ask "is this message / this permission request safe?"
before it acts — identity and safe hands, as a callable public good.
"""
import json
import sys

from .core import analyze, check_permission, PermissionRequest
from .cli import run_eval

TOOLS = [
    {"name": "perisai_check", "description": "Score a message for scam signals (EN/ID), with cited reasons and advice.",
     "inputSchema": {"type": "object", "properties": {"text": {"type": "string"}}, "required": ["text"]}},
    {"name": "perisai_permission", "description": "Check an agent permission request: identity proof, capped scope, expiry.",
     "inputSchema": {"type": "object", "properties": {
         "agent": {"type": "string"}, "action": {"type": "string"}, "scope": {"type": "string"},
         "expires_minutes": {"type": "integer"}, "identity_proof": {"type": "string"}},
         "required": ["agent", "action", "scope"]}},
    {"name": "perisai_eval", "description": "Re-run the bundled synthetic-dataset eval and return metrics + misses.",
     "inputSchema": {"type": "object", "properties": {}}},
]


def call(name, args):
    if name == "perisai_check":
        return analyze(args["text"]).to_dict()
    if name == "perisai_permission":
        return check_permission(PermissionRequest(
            args["agent"], args["action"], args["scope"],
            int(args.get("expires_minutes", 60)), args.get("identity_proof", ""))).to_dict()
    if name == "perisai_eval":
        r = run_eval(); r.pop("rows", None); return r
    raise ValueError(f"unknown tool {name}")


def main():
    for line in sys.stdin:
        line = line.strip()
        if not line:
            continue
        req = json.loads(line)
        method, rid = req.get("method"), req.get("id")
        try:
            if method == "initialize":
                result = {"protocolVersion": "2024-11-05", "capabilities": {"tools": {}},
                          "serverInfo": {"name": "perisai", "version": "0.1.0"}}
            elif method == "tools/list":
                result = {"tools": TOOLS}
            elif method == "tools/call":
                params = req.get("params", {})
                out = call(params.get("name"), params.get("arguments", {}))
                result = {"content": [{"type": "text", "text": json.dumps(out, ensure_ascii=False)}]}
            elif method == "ping":
                result = {}
            else:
                raise ValueError(f"unknown method {method}")
            print(json.dumps({"jsonrpc": "2.0", "id": rid, "result": result}), flush=True)
        except Exception as exc:  # noqa: BLE001 - report over the wire
            print(json.dumps({"jsonrpc": "2.0", "id": rid,
                              "error": {"code": -32603, "message": str(exc)}}), flush=True)


if __name__ == "__main__":
    main()
