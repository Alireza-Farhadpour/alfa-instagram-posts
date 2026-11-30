"""Read-only connection test (publishes nothing). Logs are public: no secrets, masked chat id."""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from alfa_api import Composio, Telegram, mask  # noqa: E402

ok = True

print("== Telegram ==")
try:
    tg = Telegram()
    me = tg.call("getMe")
    print("bot username:", "@" + me["username"])
    chats = tg.private_chat_ids()
    print("private chats found:", len(chats))
    if chats:
        cid = chats[0]
        tg.send(cid, "‏سلام آلفا! ربات اطلاع‌رسانی پست‌های alfa.pmi وصل شد.\n"
                     f"‏شناسه گفتگوی شما (Chat ID): {cid}")
        print("test message sent to chat", mask(cid))
    else:
        ok = False
        print("NO CHAT: open the bot in Telegram and press Start, then re-run.")
except Exception as e:  # noqa: BLE001
    ok = False
    print("Telegram FAILED:", e)

print("== Composio ==")
try:
    c = Composio().connect()
    tools = c.tools()
    names = [t["name"] for t in tools]
    print("tools:", ", ".join(names))
    for t in tools:
        if t["name"] in ("COMPOSIO_MULTI_EXECUTE_TOOL", "COMPOSIO_SEARCH_TOOLS"):
            print(f"-- schema {t['name']}:", json.dumps(t.get("inputSchema"))[:1500])
    if "COMPOSIO_MULTI_EXECUTE_TOOL" in names:
        r = c.call("COMPOSIO_MULTI_EXECUTE_TOOL", {
            "tools": [{"tool_slug": "INSTAGRAM_GET_USER_INFO", "arguments": {}}],
            "thought": "read-only connection test", "sync_response_to_workbench": False})
        print("instagram read-only check:", json.dumps(r, ensure_ascii=False)[:800])
except Exception as e:  # noqa: BLE001
    ok = False
    print("Composio FAILED:", e)

sys.exit(0 if ok else 1)
