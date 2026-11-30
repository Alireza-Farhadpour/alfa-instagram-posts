"""alfa.pmi scheduler — runs every 30 min on GitHub Actions (cloud; the PC can be off).

Each post lives in posts/<YYYY-MM-DD>/ : 01.jpg … NN.jpg (2–10), caption.txt, post.json
post.json  : {"time": "19:00", "mode": "auto" | "approval"}
state.json : written by this script (notified / published / cancelled / missed / error)

Flow for today's post (Tehran time):
  * ~3.5 h before  -> Telegram preview (slides + caption + instructions)
  * at post time   -> read Telegram replies since the preview:
        auto     : publish unless the last decision is «توقف»
        approval : publish only if the last decision is «تأیید»
  * publish via Composio (Instagram carousel) and send the permalink to Telegram.
Logs are public: never print secrets.
"""
import json
import os
import sys
import time
from datetime import datetime, timedelta
from zoneinfo import ZoneInfo

sys.path.insert(0, os.path.dirname(__file__))
from alfa_api import Composio, Telegram, http  # noqa: E402

try:
    TZ = ZoneInfo("Asia/Tehran")
except Exception:  # noqa: BLE001  (Windows without tzdata; Iran has had no DST since 2022)
    from datetime import timezone
    TZ = timezone(timedelta(hours=3, minutes=30), "Tehran")
REPO = os.environ.get("GITHUB_REPOSITORY", "Alireza-Farhadpour/alfa-instagram-posts")
RAW = f"https://raw.githubusercontent.com/{REPO}/main/posts"
ROOT = os.path.join(os.path.dirname(__file__), "..", "posts")
IG_USER_ID = os.environ.get("IG_USER_ID", "39892526913695793")
NOTIFY_BEFORE = timedelta(hours=3, minutes=30)
PUBLISH_EARLY = timedelta(minutes=25)   # start waiting this long before post time
PUBLISH_LATE = timedelta(minutes=90)    # after this, report "missed" instead of posting
STOP_WORDS = ("توقف", "stop", "/stop", "نه", "لغو")
GO_WORDS = ("تأیید", "تایید", "انتشار", "منتشر کن", "ok", "/ok", "go")
RLM = "‏"
FA = str.maketrans("0123456789", "۰۱۲۳۴۵۶۷۸۹")


def fa(s):
    return str(s).translate(FA)


def load(path, default):
    try:
        with open(path, encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        return default


def save(path, data):
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)


def slides(day):
    d = os.path.join(ROOT, day)
    names = sorted(n for n in os.listdir(d) if n.lower().endswith(".jpg"))
    return [f"{RAW}/{day}/{n}" for n in names]


def caption(day):
    with open(os.path.join(ROOT, day, "caption.txt"), encoding="utf-8-sig") as f:
        return f.read().strip()


def decision(tg, chat_id, since_ts):
    """Last explicit decision written in Telegram after the preview: 'stop', 'go' or None."""
    last = None
    for u in tg.call("getUpdates", {"timeout": 0}):
        m = u.get("message") or {}
        if str((m.get("chat") or {}).get("id")) != str(chat_id) or m.get("date", 0) < since_ts:
            continue
        text = (m.get("text") or "").strip().lower().replace(RLM, "")
        if text in STOP_WORDS:
            last = "stop"
        elif text in GO_WORDS:
            last = "go"
    return last


def notify(tg, chat_id, day, cfg, imgs, cap):
    t = fa(cfg["time"])
    for i in range(0, len(imgs), 10):
        tg.call("sendMediaGroup", {"chat_id": chat_id,
                                   "media": [{"type": "photo", "media": u} for u in imgs[i:i + 10]]})
    tg.send(chat_id, cap[:4000])
    if cfg.get("mode", "auto") == "approval":
        msg = (f"{RLM}پست امروز ({fa(day)}) آماده است و ساعت {t} به وقت تهران منتشر می‌شود، "
               f"فقط اگر تا قبل از آن همین‌جا بنویسید «تأیید».\n"
               f"{RLM}اگر چیزی ننویسید، پست منتشر نمی‌شود.")
    else:
        msg = (f"{RLM}پست امروز ({fa(day)}) آماده است و ساعت {t} به وقت تهران خودکار منتشر می‌شود.\n"
               f"{RLM}اگر نمی‌خواهید منتشر شود، تا قبل از ساعت {t} همین‌جا بنویسید «توقف».\n"
               f"{RLM}اگر بعد از «توقف» نظرتان عوض شد، بنویسید «انتشار».")
    tg.send(chat_id, msg)


def _first_id(obj):
    if isinstance(obj, dict):
        for k in ("id", "creation_id", "media_id"):
            if isinstance(obj.get(k), (str, int)) and str(obj[k]).isdigit():
                return str(obj[k])
        for v in obj.values():
            r = _first_id(v)
            if r:
                return r
    if isinstance(obj, list):
        for v in obj:
            r = _first_id(v)
            if r:
                return r
    return None


def run_tool(c, slug, args):
    """Execute one Composio tool; return its inner `data` or raise with the provider error."""
    res = c.call("COMPOSIO_MULTI_EXECUTE_TOOL", {
        "tools": [{"tool_slug": slug, "arguments": args}],
        "thought": f"alfa.pmi scheduled post: {slug}", "sync_response_to_workbench": False})
    text = "".join(p.get("text", "") for p in (res or {}).get("content", []) if p.get("type") == "text")
    try:
        outer = json.loads(text)
    except ValueError:
        raise RuntimeError(f"{slug}: unreadable response: {text[:300]}")
    results = ((outer.get("data") or {}).get("results") or [])
    resp = (results[0] if results else {}).get("response") or {}
    if not outer.get("successful", True) or not resp.get("successful"):
        raise RuntimeError(f"{slug} failed: {resp.get('error') or outer.get('error') or text[:300]}")
    data = resp.get("data")
    if isinstance(data, str):
        try:
            data = json.loads(data)
        except ValueError:
            pass
    return data


def publish(day, imgs, cap):
    for u in imgs:  # Instagram must be able to fetch every slide
        st, hd, _ = http(u, method="HEAD")
        if st != 200 or "image/jpeg" not in hd.get("content-type", ""):
            raise RuntimeError(f"slide not reachable as JPEG: {u} (HTTP {st})")
    if not 2 <= len(imgs) <= 10:
        raise RuntimeError(f"carousel needs 2–10 slides, found {len(imgs)}")
    c = Composio().connect()
    box = run_tool(c, "INSTAGRAM_CREATE_CAROUSEL_CONTAINER",
                   {"ig_user_id": IG_USER_ID, "caption": cap, "child_image_urls": imgs})
    creation_id = _first_id(box)
    if not creation_id:
        raise RuntimeError(f"no creation_id in: {json.dumps(box)[:300]}")
    pub = run_tool(c, "INSTAGRAM_POST_IG_USER_MEDIA_PUBLISH",
                   {"ig_user_id": IG_USER_ID, "creation_id": creation_id})
    media_id = _first_id(pub)
    link = None
    if media_id:
        try:
            info = run_tool(c, "INSTAGRAM_GET_IG_MEDIA", {"ig_media_id": media_id, "fields": "permalink"})
            link = (info or {}).get("permalink") if isinstance(info, dict) else None
        except Exception as e:  # noqa: BLE001  (post is live; link is a nice-to-have)
            print("permalink lookup failed:", e)
    return media_id, link


def handle(tg, chat_id, day, now, dry):
    folder = os.path.join(ROOT, day)
    cfg = load(os.path.join(folder, "post.json"), None)
    if not cfg and dry:
        cfg = {"time": "19:00", "mode": "auto"}  # old folders have no post.json
    if not cfg:
        return False
    cfg.setdefault("time", "19:00")
    st_path = os.path.join(folder, "state.json")
    st = load(st_path, {})
    if st.get("published") or st.get("cancelled") or st.get("missed"):
        return False
    hh, mm = (int(x) for x in cfg["time"].split(":"))
    due = datetime.strptime(day, "%Y-%m-%d").replace(hour=hh, minute=mm, tzinfo=TZ)
    changed = False
    imgs, cap = slides(day), caption(day)

    if dry:  # manual test: report replies of the last 24 h, optionally resend preview; never publish
        d = decision(tg, chat_id, int(time.time()) - 86400)
        label = {"stop": "«توقف»", "go": "«انتشار/تأیید»"}.get(d, "هیچ تصمیمی")
        print(f"{day}: DRY RUN, last decision in 24 h = {d}")
        tg.send(chat_id, f"{RLM}آزمایش زمان‌بند: آخرین تصمیمی که در ۲۴ ساعت گذشته از شما دریافت شد: {label}\n"
                         f"{RLM}این فقط آزمایش بود و چیزی منتشر نشد.")
        if os.environ.get("DRY_PREVIEW") == "true":
            notify(tg, chat_id, day, cfg, imgs, cap)
            print(f"{day}: preview sent ({len(imgs)} slides)")
        return False

    if not st.get("notified") and now >= due - NOTIFY_BEFORE:
        notify(tg, chat_id, day, cfg, imgs, cap)
        st.update(notified=True, notified_at=int(time.time()))
        changed = True
        print(f"{day}: preview sent ({len(imgs)} slides)")

    if now > due + PUBLISH_LATE:
        tg.send(chat_id, f"{RLM}پست {fa(day)} سر وقت اجرا نشد (تأخیر سرور GitHub) و منتشر نشد. "
                         f"{RLM}اگر می‌خواهید منتشر شود، به من (Claude) بگویید.")
        st["missed"] = True
        changed = True
    elif now >= due - PUBLISH_EARLY:
        wait = (due - datetime.now(TZ)).total_seconds()
        if wait > 0:
            print(f"{day}: waiting {int(wait)} s until {cfg['time']} Tehran")
            time.sleep(wait)
        d = decision(tg, chat_id, st.get("notified_at", 0))
        go = d == "go" if cfg.get("mode", "auto") == "approval" else d != "stop"
        if not go:
            tg.send(chat_id, f"{RLM}پست {fa(day)} طبق تصمیم شما منتشر نشد.")
            st["cancelled"] = True
        else:
            try:
                media_id, link = publish(day, imgs, cap)
                st.update(published=True, media_id=media_id, permalink=link,
                          published_at=datetime.now(TZ).isoformat(timespec="minutes"))
                tg.send(chat_id, f"{RLM}پست {fa(day)} منتشر شد ✅\n{link or ''}")
            except Exception as e:  # noqa: BLE001
                st["error"] = str(e)[:500]
                st["cancelled"] = True  # never retry blindly; a human decides
                tg.send(chat_id, f"{RLM}انتشار پست {fa(day)} با خطا متوقف شد و چیزی منتشر نشد.\n"
                                 f"{RLM}خطا: {str(e)[:300]}")
        changed = True
    if changed:
        save(st_path, st)
    return changed


def main():
    tg = Telegram()
    chat_id = os.environ["TELEGRAM_CHAT_ID"]
    now = datetime.now(TZ)
    dry_day = os.environ.get("DRY_RUN_DAY", "").strip()  # manual test: preview only, never publish
    days = [dry_day] if dry_day else [now.strftime("%Y-%m-%d")]
    print("Tehran now:", now.isoformat(timespec="minutes"), "| days:", days)
    for day in days:
        if not os.path.isdir(os.path.join(ROOT, day)):
            print(f"{day}: no post folder")
            continue
        handle(tg, chat_id, day, now, dry=bool(dry_day))


if __name__ == "__main__":
    main()
