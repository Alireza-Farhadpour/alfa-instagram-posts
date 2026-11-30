# Runbook: alfa.pmi Instagram carousels (v2 · 2026-12-01)

Replaces the Nov-2026 runbook (claude.ai cloud runs). Design values here follow the
**ALFA brand rules v1.2** in `kit/ALFA_Carousel_Content_Rules.md`. The HTML master template
`kit/template/ccm_post_template.py` and the renders in `kit/examples/` were upgraded to v1.2 on 2026-12-01
(watermark bg v2, English x2.5 with fit-to-space, figures x2, left swipe arrow, footer 52, stamp 44).
Fonts (B Titr, Myriad) are not in the repo (licensed); put them in `fonts/` next to the template locally.

## 1. How the pipeline works

| Step | Where | When | What |
|---|---|---|---|
| Build | Alfa's PC (Claude + skill `alfa-instagram-carousel`) | Weekly, from the weekly plan | Slides (PNG, 1080×1080) + `caption.txt`, preview in chat, Alfa reviews |
| Queue | This repo | After the weekly review window | Push `posts/<YYYY-MM-DD>/` (JPG + caption + `post.json`) |
| Preview | GitHub Actions → Telegram bot `@alfapmi_post_bot` | 3 h 30 min before post time | Slides + caption + instructions |
| Publish | GitHub Actions → Composio → Instagram | Post time (Tehran) | Carousel published unless stopped; permalink sent to Telegram |
| Archive | Alfa's PC (Windows task, every 30 min + at logon) | First time the PC is on after publishing | Copies slides + caption + link to `POST\Content\NN#Topic Instagram Carousel` |

The PC can be off between Queue and Archive. Workflow: `.github/workflows/scheduler.yml`
(cron `5,35 * * * *`), code: `scripts/scheduler.py`, `scripts/alfa_api.py`.

## 2. Post folder format

```
posts/2026-12-05/
  01.jpg … NN.jpg   2–10 slides, JPEG q90, 1080×1080, RGB
  caption.txt       UTF-8, ≤ 2,200 chars, exactly 5 hashtags
  post.json         {"time": "19:00", "mode": "auto", "topic": "ProjectGovernance"}
  state.json        written by Actions only (notified / published / cancelled / missed / error)
```

- `time`: Tehran time, default `19:00`.
- `mode`: `auto` = publishes unless Alfa writes «توقف» in Telegram (silence = approval);
  `approval` = publishes only if Alfa writes «تأیید». After «توقف», «انتشار» re-enables.
- `topic`: short English name, used for the local archive folder.
- Never edit `state.json` by hand unless re-running a cancelled/missed post on purpose (delete it).

## 3. Safety rules in the scheduler

- One post per folder is published at most once (`state.json`).
- More than 90 min late (GitHub delay) → not published; Alfa is told in Telegram.
- Any publishing error → nothing retried automatically; the error goes to Telegram.
- Slides are checked first: every URL must return `image/jpeg`, 2–10 slides.
- Logs are public: no secrets, chat id masked. Secrets: `COMPOSIO_API_KEY`,
  `TELEGRAM_BOT_TOKEN`, `TELEGRAM_CHAT_ID`.
- Manual test (never publishes): Actions → *alfa.pmi scheduler* → Run workflow →
  `dry_run_day = YYYY-MM-DD` (reports the last Telegram decision; `dry_preview` resends the preview).

## 4. Content rules (summary of brand rules v1.2 — full detail in `kit/ALFA_Carousel_Content_Rules.md`)

- **Audience & language:** Persian-first, for managers/planners/PMO staff. Persian term first, English
  in parentheses on first use. PMBOK process names stay English. Paraphrase PMBOK 8, never copy;
  verify facts in the PMBOK 8 Guide; verify P6/MS Project facts with official docs. No invented
  statistics, no PMI endorsement, no guarantees, no client names.
- **Structure:** Style A Infographic (default), 8–10 slides: cover → what/why (PMBOK anchor) →
  core slides (one idea each, chart as hero) → practical example (EPC, metro, telecom…) →
  engagement slide (numbered options, «شماره‌اش را کامنت کنید», save/send,
  `@alfa.pmi | www.alfapmi.com`). Style B Article only for text-heavy topics.
- **Canvas:** 1080×1080, RTL, margins 60 px (title 50, cover box 64). Min text 26 px outside charts.
- **Colours:** navy #1B1D3A, gold #AE9471 (gradient #8F7655→#D9BC8C), cyan #00B0F0,
  orange #FF9A3C (gradient #FFC15E→#FF7A1A), red #FF3D5A, lavender #B4C7E7, blue #4C71B7→#5AA8FF,
  green #2ECC71, yellow #FFC93C, stamp red #FF2A2A. Palette only.
- **Background:** navy diagonal gradient #2D2E55 → #1C1C2E with a **clearly visible emblem
  watermark ≈10%** (`content_bg_v2.png`) on every slide, cover included.
- **Persian sizes:** slide title 58 gold · chip 26 · card title 46 / desc 36 · def text 37 ·
  answer 36 · swipe 34 · cover title 66–74, number 132–142.
- **English sizes (v1.2):** text ×2.5 then fit-to-space; figures ×2. Reference: cover EN keywords 150,
  cover EN box 52, EN chip 38 (pill 58 tall), EN subtitle 58, card EN tag 46, formulas 44–50,
  inline EN 44–48 (≤1.3× the Persian size), footer 52, chart labels 40–56 (secondary 36–44).
- **Cover:** chevrons → white-bordered Persian title box → shorter EN box centred on its bottom edge →
  orange arc → new topic illustration → small horizontal gold logo → red rotated «مرجع: PMBOK ویرایش ۸»
  stamp fully inside the canvas. A connector word between keywords (e.g. «یا») sits in a ~92 px
  gold circle badge, never as plain inline text.
- **Content slide:** chip → gold title + cyan EN sub → orange 200×6 accent line → hero chart panel
  → definition card → cyan answer chip → swipe bar (top 956, h 84) with a **left-pointing (←)**
  navy arrow in the orange circle. No logo on content slides.
- **Charts:** SVG, English labels, Latin digits; no blur on perfectly straight SVG lines.
- **Caption (mandatory):** hook question + ⏳ → problem → PMBOK 8 anchor → «اولی/دومی/سومی…» →
  slide pointers → engagement question + 💬 → save/share + 📌 → fixed promo lines (site
  www.alfapmi.com) → **exactly 5 hashtags**: #مدیریت_پروژه #برنامه_ریزی_و_کنترل_پروژه
  + one topic tag + #PMBOK8 #alfapmi. 120–200 words, max 3 emojis, no mixed English formulas.
- **QA before queueing:** view every slide at full size and at 390 px (phone); nothing clipped,
  RTL/LTR correct, watermark visible, left arrow, caption matches slides.
