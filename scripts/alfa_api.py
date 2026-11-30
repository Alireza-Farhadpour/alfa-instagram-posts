"""Shared helpers: Telegram Bot API + Composio (MCP over HTTP). Stdlib only.
Secrets come from environment variables; never print them."""
import json
import os
import urllib.error
import urllib.request

MCP_URL = "https://connect.composio.dev/mcp"


def http(url, data=None, headers=None, method=None, timeout=90):
    body = json.dumps(data).encode("utf-8") if data is not None else None
    req = urllib.request.Request(url, data=body, headers=headers or {}, method=method)
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return r.status, {k.lower(): v for k, v in r.headers.items()}, r.read().decode("utf-8")
    except urllib.error.HTTPError as e:
        return e.code, {k.lower(): v for k, v in e.headers.items()}, e.read().decode("utf-8", "replace")


def mask(value, keep=3):
    s = str(value)
    return s[:keep] + "…" if len(s) > keep else "…"


# ---------------- Telegram ----------------
class Telegram:
    def __init__(self, token=None):
        self.api = "https://api.telegram.org/bot" + (token or os.environ["TELEGRAM_BOT_TOKEN"])

    def call(self, method, payload=None):
        st, _, txt = http(self.api + "/" + method, payload,
                          {"Content-Type": "application/json"}, "POST")
        j = json.loads(txt)
        if not j.get("ok"):
            raise RuntimeError(f"Telegram {method} failed: {j.get('description')}")
        return j["result"]

    def send(self, chat_id, text):
        return self.call("sendMessage", {"chat_id": chat_id, "text": text})

    def private_chat_ids(self):
        ids = []
        for u in self.call("getUpdates", {"timeout": 0}):
            chat = (u.get("message") or {}).get("chat") or {}
            if chat.get("type") == "private" and chat.get("id") not in ids:
                ids.append(chat["id"])
        return ids


# ---------------- Composio (MCP, Streamable HTTP) ----------------
class Composio:
    def __init__(self, key=None):
        self.key = key or os.environ["COMPOSIO_API_KEY"]
        self.sid = None
        self.n = 0

    def _post(self, body):
        h = {"x-consumer-api-key": self.key, "Content-Type": "application/json",
             "Accept": "application/json, text/event-stream"}
        if self.sid:
            h["Mcp-Session-Id"] = self.sid
        st, hd, txt = http(MCP_URL, body, h, "POST")
        if hd.get("mcp-session-id"):
            self.sid = hd["mcp-session-id"]
        if st >= 400:
            raise RuntimeError(f"Composio HTTP {st}: {txt[:500]}")
        return txt

    def rpc(self, method, params=None):
        self.n += 1
        txt = self._post({"jsonrpc": "2.0", "id": self.n, "method": method, "params": params or {}})
        msgs = []
        if txt.strip().startswith("{"):
            msgs.append(json.loads(txt))
        else:  # SSE stream
            for line in txt.splitlines():
                if line.startswith("data:") and line[5:].strip():
                    try:
                        msgs.append(json.loads(line[5:].strip()))
                    except ValueError:
                        pass
        for m in msgs:
            if m.get("id") == self.n:
                if "error" in m:
                    raise RuntimeError(f"Composio {method} error: {m['error']}")
                return m.get("result")
        raise RuntimeError(f"Composio {method}: no response")

    def connect(self):
        self.rpc("initialize", {"protocolVersion": "2025-06-18", "capabilities": {},
                                "clientInfo": {"name": "alfa-github-actions", "version": "1.0"}})
        self._post({"jsonrpc": "2.0", "method": "notifications/initialized"})
        return self

    def tools(self):
        return self.rpc("tools/list").get("tools", [])

    def call(self, name, arguments):
        return self.rpc("tools/call", {"name": name, "arguments": arguments})
