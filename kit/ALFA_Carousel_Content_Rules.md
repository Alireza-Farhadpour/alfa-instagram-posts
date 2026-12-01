# ALFA Instagram Carousel — Brand & Content Production Rules

Version 1.2 · 2026-11-30 (v1.1: caption + hashtags mandatory · v1.2: English ×2.5 / figures ×2, stronger watermark, preview-before-save, left-pointing swipe arrow) · Owner: alfa.pmi
Derived from: `14#CCM Instagram Carousel` (approved master style, 9 slides) and `13#CognitiveBias Instagram Carousel` (earlier article style, 8 slides), plus the build scripts `claude_instagram-style_ccm_post_template.py`, `cover_v5.py`, `render_v4.py` and `README.md`.

Exact values below come from the build scripts. Values marked "≈" were measured from the published PNGs.

---

## 0. User rules added 2026-11-30 (v1.2). These override older values below

| # | Rule | How to apply |
|---|---|---|
| R1 | **English text size ×2.5** in slide content (chips, EN subtitles, EN tags, inline terms, formulas, footer, cover EN box/keywords) | New size = old size × 2.5, then **fit-to-space** (approved option): (a) shrink to the largest size that fits the element's box (width and designed height); (b) inline English inside a Persian sentence ≤ **1.3 × the Persian size** of that sentence (Myriad looks smaller than B Titr at the same px); (c) English subtitle ≤ Persian title size; (d) English tag next to a Persian card title ≤ that title size. If an element doesn't fit, enlarge its box (taller chip/pill/bar) before shrinking the text. |
| R2 | **English in figures/charts/illustrations ×2** | New size = old × 2, with the same fit-to-space rule. Make bars/pills taller and drop secondary labels or move them into the bars when needed. |
| R3 | **Background emblem watermark more visible on every slide** (cover included) | Use `assets/content_bg_v2.png` (emblem ≈ **10% opacity**, light lavender tint `#8C96D7`; v1 was ≈ 3.5%). If the original "Other Back Story.png" is used, add the emblem on top at ≈ 8–10%. |
| R4 | **Preview first, save after approval** | Render to the working/outputs folder, show all slides + caption in the chat (present the files), and wait for Alfa's explicit OK. Only then copy them into `POST\Content\NN#Topic Instagram Carousel`. Edits after review → new preview round. |
| R5 | **Swipe-bar arrow points LEFT** (←) | The orange circle on the left end of the swipe bar contains a navy left arrow (RTL reading direction: next slide is to the left). Segoe MDL2 `U+E72B` / Lucide `arrow-left`. |
| R6 | **v1.3 (2026-12-01): English must look as big as the Persian content** — Alfa: "users should not need to zoom" | Figures/charts: main English labels **44** (min 40), secondary **40** (min 38), thresholds/numbers up to 48 — no figure label below 38. Redesign the chart (stack rows, wider bars, shorter words like PROCURE/BUILD) instead of shrinking. Card English tag goes on **its own line under the Persian title at 42px** (not beside it), description 34px. Cover illustration labels ≥ 40. Inline English in Persian sentences stays 44–48. Chips: EN chip 38, English inside a Persian chip 32. |
| R7 | **v1.4 (2026-12-01): English captions/explanations under figures ×3** (Alfa: still too small at 40) | Caption lines under or beside a chart/illustration (e.g. "% of contract value", "GO? = fund next phase", labels under cover icons, "VALUE DELIVERY") at **66–72px** in charts and **56–58px** on the cover illustration. Keep them to 1–4 words so they fit; rewrite long English captions into short ones rather than shrinking. Labels inside bars/boxes stay 40–44. |

### Resulting reference sizes (v1.2, from the PV/EV post)
| Element | v1.1 | v1.2 |
|---|---|---|
| Cover EN keywords (e.g. PV / EV) | 124 | 150 (title-box cap) |
| Cover EN box text | 40 | 52 (box cap) |
| EN chip (pill 58px tall) | 26 | 38 |
| EN subtitle under title | 44 | 58 (= title size) |
| EN tag beside card title | 26–30 | 46 (= card title) |
| Formula line (strip / def card) | 32–34 | 44–50 |
| Inline EN in Persian 34–37px sentence | 34–37 | 44–48 (1.3×) |
| Footer `@alfa.pmi | www.alfapmi.com` | 32 | 52 |
| Chart main labels | 20–32 | 40–56 |
| Chart secondary labels/ticks | 18–22 | 36–44 (or fit) |
| Stamp "PMBOK" | 34–36 | 44 (stamp cap) |

## 1. Brand identity

| Item | Value |
|---|---|
| Brand | **ALFA** · tagline "THE STRONGEST AND MOST EXPERIENCED" |
| Instagram | `@alfa.pmi` |
| Website | `www.alfapmi.com` |
| Telegram | `t.me/ALFAPMI` (caption/Telegram only, not on slides) |
| Positioning | Practical project planning & control trainer: PMBOK 8, Primavera P6, MS Project, agile planning |
| Personality | Precise, practical, encouraging, never arrogant; premium "dark navy + gold" look with tech-style glowing accents |
| Reference badge | Red rotated stamp «مرجع: PMBOK ویرایش ۸» on every cover |

---

## 2. Two approved layouts

| | **Style A: Infographic (DEFAULT)** | **Style B: Article** |
|---|---|---|
| Source | CCM post (approved 2026-11-09) | Cognitive-Bias post |
| Use for | Most posts: methods, comparisons, step-by-step, mistakes | Concept explainers that need longer definitions, formulas, history |
| Cover | Illustrated: title box + EN box + illustration + small horizontal logo + small stamp | Title box + EN box + white lines + large central logo + large stamp |
| Content slides | Chip → gold title → EN sub → accent line → chart "hero" panel → def card → answer chip → swipe bar | Gold title → thin blue divider → justified paragraphs (≈38px) + small chart on top |
| Words/slide | ≤ ~30 | ≤ ~70 (max) |
| Last slide | Engagement slide (options + orange CTA pill) | Summary bullets + gold CTA line + handle/website |

If the user doesn't specify a style, use **Style A**. Style B is allowed only for text-heavy topics or when the user asks for it.

---

## 3. Canvas & grid

- Size **1080 × 1080 px**, PNG, RGB, 1:1. Render at 1× from HTML (Playwright + Chrome).
- Direction **RTL** (`direction:rtl`, `lang='fa'`). English runs are isolated LTR spans.
- Side margins: **60 px** for content blocks (cards, hero, def card); **50 px** for the title; **64 px** for the cover title box.
- Vertical rhythm (Style A content slide):

| Zone | Top (px) | Height |
|---|---|---|
| Chip | 52 | ~46 |
| Title (+ EN sub) | 108 | ~150 |
| Accent line | 222 (no sub) / 262 (with sub) | 6 |
| Hero chart panel | 252–296 | 320–330 |
| Definition card | 640–652 | 170–250 |
| Answer chip | 838 | ~80 |
| Swipe bar | 956 | 84 |

- Keep 1 idea per slide. Nothing important in the outer 40 px. Instagram's grid preview crops 1:1 covers to 3:4, so keep the cover title and number inside the central 810 px width.

---

## 4. Color system

### 4.1 Core tokens

| Token | HEX | Role |
|---|---|---|
| `NAVY` | `#1B1D3A` | Text on gold/orange/cyan fills, deep panels |
| `NAVY_DEEP` | `#14162E` | Swipe bar fill |
| `PANEL` | `rgba(13,16,38,.92)` / `rgba(16,19,44,.94)` | Hero/illustration panels |
| `GOLD` | `#AE9471` | **Brand color**: titles, logo, key words, number bullets |
| `GOLD_LIGHT` | `#D9BC8C` / `#C9AD86` | Gold gradient highlight |
| `GOLD_DARK` | `#8F7655` | Gold gradient shadow |
| `CYAN` | `#00B0F0` | English subtitles, secondary highlight, chips, arrows, glow |
| `ORANGE` | `#FF9A3C` | Accent line, number tabs, CTA pill, swipe arrow |
| `ORANGE_DEEP` | `#FF7A1A` / `#E0782A` | Orange gradient end |
| `ORANGE_LIGHT` | `#FFC15E` / `#FFD27A` / `#FFB347` | Orange gradient start / glows |
| `RED` | `#FF3D5A` | Problems, "thieves", deadlines, negative deltas |
| `RED_SOFT` | `#FF8A9A` / `#FFB0BB` | Red icon strokes & labels on dark |
| `STAMP_RED` | `#FF2A2A` (Style A) / `#FF0000` (Style B) | PMBOK reference stamp only |
| `LAVENDER` | `#B4C7E7` | Secondary body text, card descriptions, footer, axes |
| `LEAD_BLUE` | `#9DC3E6` | Lead-in keywords in Style B paragraphs |
| `BLUE` | `#4C71B7` (→ `#5AA8FF`) | Planned bars, feeding chains, Style B title divider |
| `GREEN` | `#2ECC71` | Good/on-track |
| `YELLOW` | `#FFC93C` | Warning/attention |
| `WHITE` | `#FFFFFF` | Main body text, title box borders |

### 4.2 Gradients (left → right unless noted)

| Name | Stops | Use |
|---|---|---|
| `gGold` | `#8F7655 → #D9BC8C` | Activity bars, gold blocks |
| `gOrange` | `#FFC15E → #FF7A1A` | Buffers, CTA pill, swipe arrow, highlight blocks |
| `gCyan` | `#0090D0 → #5FF3FF` | Cyan blocks |
| `gBlue` | `#4C71B7 → #5AA8FF` | Planned/feeding bars |
| `gRed` | `#FF7A1A → #FF3D5A` | Overrun bars |
| `gFever` | `#2ECC71 → #FFC93C → #FF3D5A` | Status scales |
| Big cover number | vertical `#FFD27A → #FF9A3C (55%) → #E0782A` + glow `rgba(255,154,60,.6)` | Number on the cover |
| Number tab | vertical `#FFC15E → #FF9A3C (55%) → #E0782A` | Card badges |

### 4.3 Usage ratio (approx.)
Navy background 70% · white/lavender text 15% · gold 8% · cyan 4% · orange/red/green/yellow accents ≤ 3%. **Never more than 2 highlight colors in one sentence.**

### 4.4 In-text highlighting
- `<b>` → **gold** (`#AE9471`): the key Persian concept.
- `<i>` (non-italic) → **cyan** (`#00B0F0`): the mechanism/tool/English term.
- Title emphasis: gold title with one word in **white** (`.w`) or **cyan** (`.c`).
- Style B: lead-in labels (e.g. «در پروژه:», «چرا رخ می‌دهد؟») in **lavender/light blue** `#9DC3E6`, Persian concept names in **gold**, English in **cyan**.

---

## 5. Typography

### 5.1 Fonts
| Role | Brand font | Rendering stand-in (open source) | Weight |
|---|---|---|---|
| Persian (all) | **B Titr** | **Vazirmatn** (`@fontsource/vazirmatn`) | 800 body, 900 titles/numbers |
| English (all) | **Myriad Pro Bold** | **Source Sans 3** (`@fontsource/source-sans-3`) | 700 |

CSS: `@font-face { font-family:'VZ'; src: local('B Titr'), url(vazirmatn-arabic-900...) }` and `'MP'` = `local('Myriad Pro Bold'), url(source-sans-3-latin-700...)`. English words in Persian lines always use `<span class="en">` (MP 700, `direction:ltr; unicode-bidi:isolate; white-space:nowrap`).

### 5.2 Type scale (px at 1080 canvas)

| Element | Size | Weight | Color | Line-height |
|---|---|---|---|---|
| Cover Persian title | 66 (CCM) – 74 (v5) | 900 | white + one keyword cyan with glow | 1.0 |
| Cover big number | 132–142 | 900 | orange gradient text | 1.0 |
| Cover EN box text | 40 | MP 700 | gold | — |
| Cover title (Style B, no illustration) | ≈64 | 900 | white | — |
| Chip (top label) | 26 | 800 | cyan (problem chip: `#FF8A9A`) | — |
| Slide title | **58** | 900 | gold, shadow `0 3px 14px rgba(0,0,0,.5)` | 1.25 |
| EN subtitle under title | **44** (40 in Style B) | MP 700 | cyan | — |
| Card title | 46 | 800 | white | 1.25 |
| Card EN tag | 26 | MP 700 | cyan | — |
| Card description | 36 | 800 | lavender | 1.45 |
| Card number tab | 64 | 900 | navy on orange | — |
| Definition card text | 37 (38 in v4) | 800 | white; `<b>` gold; `<i>` cyan | 1.5 |
| Answer chip tag / text | 30 / 36 | 800 | navy on cyan / white | 1.45 |
| Legend row title / EN / desc | 36 / 24 / 30 | 800 | white / lavender / lavender | — |
| Swipe bar text | 34 | 800 | white, `<b>` orange | — |
| Engagement question | 58 | 900 | gold + cyan + white | 1.25 |
| Engagement option | 38 (number 42) | 800/900 | white (number navy on gold) | — |
| CTA pill | 42 | 900 | navy on orange gradient | — |
| Save/Send actions | 34 | 800 | white with gold icons | — |
| Footer handle/web | 32 | MP 700 | lavender | — |
| Style B body paragraph | ≈38 | 800 | white | 1.55, justified |
| Chart labels (SVG) | 14–26 | MP 700 | white / lavender / accent | — |

Rules: minimum font size on slide **26px** for HTML text and **14px** only inside charts. **v1.2: English sizes in this table are superseded by section 0 (×2.5 text, ×2 figures, fit-to-space).** Never use more than 4 sizes on one content slide. Titles are never longer than 2 lines.

---

## 6. Background

- **Content background:** `content_bg.png` (original file "Other Back Story.png") = dark navy diagonal gradient, lighter top-right `#2D2E55` → darker bottom-left `#1C1C2E` (≈ `#24253C` mid-left), a very faint giant ALFA emblem watermark (~3–4% opacity) in the center, and halftone dot texture in the top-right and bottom-left corners.
- If the original is missing, use **`assets/content_bg_v2.png`** (v1.2, stronger watermark ≈10%) — `content_bg_synthetic.png` is the old v1 (≈3.5%). Tell the user it's a stand-in.
- **v1.2:** the emblem watermark must be clearly visible on every slide, including the cover.
- **Style A overlays** (CSS radial glows on top of the bg image):
  - Content slide: gold halo `radial-gradient(560px 300px at 50% 12%, rgba(174,148,113,.20), transparent)` + orange `at 92% 92%, .12` + cyan `at 6% 70%, .10`.
  - Cover: orange `600×380 at 85% 78%, rgba(255,122,26,.20)` + red `520×420 at 10% 60%, rgba(255,61,90,.16)`.
- **Style B:** plain bg, no overlays. Cover adds concentric ripple rings behind the logo.
- Never use photos, light backgrounds, or busy textures. Every slide in a post uses the same background.

---

## 7. Logo

Files in `assets/` (gold `#AE9471` on transparent, extracted from the original cover):
- `logo_gold.png`: full vertical lockup (emblem + ALFA + tagline)
- `logo_emblem.png`: emblem only
- `logo_word.png`: "ALFA" + tagline

| Context | Lockup | Size / position |
|---|---|---|
| Style A cover | Horizontal: emblem (h 96px) + wordmark (h 66px), gap 22px | Centered, top 950px |
| Style B cover | Vertical full logo, large | Centered, ≈ y 540–1040, ~500px wide |
| Content slides | **No logo** (the watermark in the bg carries the brand) | — |
| Last slide | Text footer `@alfa.pmi | www.alfapmi.com` instead of the logo | top ≈972px |

Rules: the logo is always gold. Don't recolor it, stretch it, add effects to it, or place it on light areas. Clear space ≥ the height of the "A" in ALFA.

---

## 8. PMBOK reference stamp (covers only)

- Text: «مرجع:» / `PMBOK` / «ویرایش ۸» (3 lines; PMBOK in MP font).
- Style A: `#FF2A2A`, border 5px, 212×128px, `rotate(-12deg)`, bottom-right (left 812, top 922). Sizes 20/34/32px. Fill `rgba(20,22,46,.35)`.
- Style B: `#FF0000`, border 7px, 300×190px, `rotate(24deg)`, right-middle (left 715, top 440). Sizes 28/46/46px.
- Only use the stamp when the content is based on PMBOK 8. For P6/MS Project-only posts, swap the text (e.g. «مرجع: تجربه پروژه») or omit the stamp. **Never imply PMI endorsement.**

---

## 9. Components (Style A)

**Cover**
1. Chevrons `>>>` at top (orange, gold, cyan; stroke 9, glow) with orange fading lines left/right (top 22px).
2. Title box: left/right 64px, top 92px, height 196px, **4px white border, radius 4px**, fill `linear-gradient(#1B1D3A→#14162E, .82)`, soft cyan glow. Content: big orange number + Persian title + one keyword in glowing cyan.
3. EN box centered on the title box's bottom border: 720×72px at top 252px, 4px white border, fill `#252640`, gold MP 40px text.
4. Orange glowing arc under the EN box (top 330px).
5. Topic illustration 1080×560 at top 372px: "app window" panel (rounded 24px, cyan 2.5px border, traffic-light dots, cyan caps label at top-right), glowing icon circles, perspective floor lines, glowing sparks.
6. Logo lockup at the bottom center + stamp at the bottom right.
7. **Connector-word rule:** a connector between two title keywords (e.g. «یا» in «ریسک یا مسئله؟») is never plain inline text. Put it in a **gold circle badge** ~92px, gradient `#D9BC8C→#AE9471`, navy text ~46px, soft gold glow, centered in a flex row (`align-items:center; gap:28px`).

**Chip:** a centered pill at top 52px. Padding 8×26px, 2px border, radius 40px. Cyan variant: border `rgba(0,176,240,.55)`, bg `.08`. Problem variant (`.o`): red border `rgba(255,61,90,.6)`, text `#FF8A9A`. Text: series position («دزد زمان ۱ از ۳»), context («PMBOK 8 · Develop Schedule») or the question.

**Title + accent:** gold 58px title, optional cyan EN sub 44px, then a 200×6px orange accent line, centered, that fades at both ends.

**Hero chart panel:** left/right 60px, radius 30px, fill `linear-gradient(rgba(16,19,44,.94), rgba(27,29,58,.88))`, border 2px `rgba(0,176,240,.55)`, shadow + cyan glow. Contains an LTR SVG chart with English labels.

**Definition card:** radius 30px, glassy fill `rgba(255,255,255,.10→.04)`, border 2px `rgba(174,148,113,.38)`. 84px icon circle (fill gold, orange or cyan; navy Lucide icon) + 2–3 lines of 37px text.

**Answer chip:** a cyan-tinted bar with a solid cyan tag (e.g. «پاسخ CCM») + one line of white 36px text. This is the "fix" for the problem on the slide.

**Numbered card** (list slides, max 3 per slide, 180px tall, 204px pitch): orange number tab (96px wide, full height) → 108px icon circle (red-tinted for problems, cyan for solutions) → 2px separator → white title 46px + cyan EN 26px → lavender description 36px (one line).

**Legend row** (to explain parts of a chart): 96px tall, glowing colored dot + title 36px + EN 24px + description 30px.

**Swipe bar:** at the bottom of every slide except the cover and last. Left/right 110px, top 956px, height 84px, radius 42px, fill `#14162E`, gold border `rgba(174,148,113,.55)`. White text 34px with one orange `<b>` word + a 64px orange circle with a navy arrow **pointing LEFT (←)** (v1.2). The text teases the next slide («ورق بزنید و …», «دزد بعدی را ببینید»).

**Engagement slide (last):** 136px orange speech-bubble icon (top 52px) → gold question 58px (top 196px) → 3 option pills (90px tall, 110px pitch, gold number circle 66px) → orange CTA pill «شماره‌اش را کامنت کنید» (top 740px, 98px) → «ذخیره کنید» + «برای تیمتان بفرستید» with gold bookmark/send icons → footer `@alfa.pmi | www.alfapmi.com`.

**Icons:** Lucide (`lucide-static`), stroke 1.8–2.6, round caps. In circles: navy on solid fills, or a colored stroke on a tinted fill. Typical: `hourglass`, `alarm-clock`, `shuffle`, `link`, `shield-check`, `flag`, `bell-ring`, `thermometer`, `message-circle`, `bookmark`, `send`, `arrow-right`, `zap`.

**Charts (SVG):** English labels (MP 700), Latin digits, the same gradients as section 4.2. Hatched pattern = waste/hidden safety. Dashed vertical lines = milestones (green = could finish, red = deadline/reported finish). Glow filter `stdDeviation 3.5` on key lines and points. **Gotcha:** never put a blur/glow filter on a perfectly horizontal or vertical SVG line, because it disappears (zero-size bbox).

---

## 10. Components (Style B: Article)

- Title: gold ≈58px, centered (or numbered, e.g. «۱. خطای برنامه‌ریزی» + cyan EN title on the opposite side), followed by a **thin 2px blue divider** (`#4C71B7`, ~780px).
- Body: white ≈38px, line-height 1.55, justified, max ~9 lines per block. Lead-in labels in light blue; key terms in gold/cyan.
- Lists: cyan bullets «•» or numbers; English term in parentheses after the Persian term.
- Optional small chart panel on top (≈640×230, navy panel with a thin lavender border).
- Formula box: navy fill, 2px white border, centered MP text, result highlighted in gold (e.g. `27.3 ≈ 27 days`).
- Last slide: «جمع‌بندی» + bullet recap + a gold divider + gold CTA «ذخیره کنید و برای تیم برنامه‌ریزی‌تان بفرستید» + white `@alfa.pmi | www.alfapmi.com`.

---

## 11. Slide sequence blueprints

**Style A (8–10 slides). CCM pattern:**
1. Cover: number + promise + illustration.
2. "What is X?": chip with PMBOK 8 context, hero comparison chart, definition card, swipe.
3. Overview list: 3 numbered cards (the problems/steps/types).
4–6. One slide per item: chip «۱ از ۳», title + EN, hero chart, def card, answer chip, swipe.
7. Solution/framework slide: hero diagram + legend rows.
8. Control/measurement or numeric example slide.
9. Engagement slide (question + numbered options + CTA).

**Style B (7–9 slides). Cognitive-Bias pattern:**
Cover → definition + PMBOK 8 anchor + list → one slide per item (chart + definition + "در پروژه:" example) → "how to reduce it" bullets with PMBOK techniques → numeric example with a formula → summary + CTA.

Every post must have: a PMBOK 8 anchor (domain/process/technique) on slide 2, at least one **numeric or project example** (EPC, metro, telecom, software, construction), and a "how to apply/fix" element.

---

## 12. Writing rules for slides

- **One idea per slide.** Style A ≤ ~30 words, Style B ≤ ~70 words.
- Persian first, English term in an `.en` span on first use (title EN sub, card EN tag, or in parentheses).
- **Persian digits** (۰–۹) in Persian text. **Latin digits** in English charts/formulas.
- Use the half-space (نیم‌فاصله) correctly: «می‌شود»، «تخمین‌ها»، «برنامه‌ریزی».
- Use «؛» and «،» Persian punctuation. Card descriptions have no ending period, or one short sentence.
- Titles: question («… چیست؟») or number + noun («۳ دزد زمانِ پروژه»). The cover hook must be ≤ 6 Persian words + a number when possible.
- Keep PMBOK process names in English (e.g. `Develop Schedule`), never translated.
- Paraphrase PMBOK; no verbatim passages. Use "based on PMBOK 8" wording only.
- No invented statistics. Example numbers must be labeled as an example («مثال»), and they must be internally consistent (check the math).

---

## 13. Caption rules (`caption.txt`)

> **MANDATORY (user rule, 2026-11-29):** every deliverable, without exception, ships **together with its caption and relevant hashtags**. This covers a full carousel, a single slide, a cover only, a redesign/fix of existing slides, a Reel script, a story, or just a content idea/outline. A post is **not complete** without `caption.txt` (or, for outlines/ideas, a draft caption + hashtags in the reply). If slides are revised, re-check the caption and update it to match. Hashtags must fit the topic of that specific post (topic tag chosen per post, never a generic placeholder).

Structure (Persian, UTF-8):
1. **Hook question** + one emoji (⏳). Example: «چرا پروژه‌ها حتی با ذخیره زمانی هم دیر تمام می‌شوند؟ ⏳»
2. One line framing the problem.
3. A PMBOK 8 anchor sentence (process/technique).
4. Items as short paragraphs: «اولی، … (English): …», «دومی، …», «سومی، …».
5. The solution / where to look in the slides («در اسلاید ۶ …»).
6. Engagement question that asks for a number in the comments + 💬.
7. Save/share line + 📌.
8. Fixed promo lines:
   «آموزش جزءبه‌جزء و کاربردی برنامه‌ریزی و کنترل پروژه، Primavera P6 و MS Project در سایت آلفا:»
   «سایت: www.alfapmi.com»
9. **Exactly 5 hashtags.** Fixed: `#مدیریت_پروژه #برنامه_ریزی_و_کنترل_پروژه #PMBOK8 #alfapmi` + **1 topic tag** (e.g. `#زنجیره_بحرانی`, `#زمانبندی_پروژه`).

Length: ~120–200 words; under 2,200 characters. Emojis: max 3 (⏳ 💬 📌).

---

## 14. File & folder conventions

- Folder: `NN#TopicName Instagram Carousel`, where NN is the post number in sequence (13, 14, 15…).
- Slides: `TopicName_01.png … TopicName_NN.png` (two-digit index, PascalCase topic, e.g. `CCM`, `CognitiveBias`).
- Caption: `caption.txt` in the same folder.
- Keep the build script/HTML next to the kit, not in the post folder.
- Posting time (per weekly plan): 19:00 Tehran time.

---

## 15. Production pipeline

1. Pick the topic and angle → draft the slide-by-slide outline (title, EN sub, chart idea, def text, answer, swipe text).
2. Verify every PMBOK claim against `PMBOK_Guide_8th_Edition.pdf` (final edition, not the draft). Note the page/section.
3. Copy `claude_instagram-style_ccm_post_template.py` → swap texts, icons and SVG charts. Reuse the `BASE` CSS and helpers (`doc`, `hero`, `defcard`, `answer`, `card`, `swipe`, `svg`).
4. Assets: `alfa-carousel-kit/assets/` (logo files + background). Fonts: `npm i @fontsource/vazirmatn @fontsource/source-sans-3 lucide-static`.
5. Render: Playwright + Chromium, viewport 1080×1080, wait for `document.fonts.ready` + 350ms, screenshot each slide.
6. Write `caption.txt` with relevant hashtags (**mandatory for every output**, see section 13), then run the QA checklist (section 16).
7. **Preview (v1.2):** show slides + caption in the chat from the working folder. **Do not write to the post folder until Alfa approves.**
8. After approval: copy slides + `caption.txt` to `POST\Content\NN#Topic Instagram Carousel`.

Offline fallback (no internet for npm/Playwright): `alfa_pil_lib.py` + `pvev_slides.py` in this kit render with PIL/raqm using the real Windows fonts (`BTitrBd.ttf`, `MyriadArabic-Bold.otf` for Latin, `segmdl2.ttf` icons) from `C:\Windows\Fonts` and `%LOCALAPPDATA%\Microsoft\Windows\Fonts`.

---

## 16. QA checklist (must pass before delivery)

- [ ] 1080×1080 PNG, correct file names, 6–10 slides (or the count Alfa asked for).
- [ ] v1.2: English text ×2.5 / figures ×2 applied with fit-to-space; nothing clipped; inline EN ≤ 1.3× Persian.
- [ ] v1.2: watermark emblem clearly visible (bg v2); swipe arrow points left.
- [ ] v1.2: preview shown in chat and **approved before** saving to the post folder.
- [ ] Cover: hook ≤ 6 words + number, EN box, illustration, logo, stamp (if PMBOK-based); connector word in a gold badge.
- [ ] Every content slide: chip, gold title, accent line, one hero/visual, ≤ ~30 words, swipe bar (except the last).
- [ ] Only palette colors; ≤ 2 highlight colors per sentence; contrast readable on mobile.
- [ ] No text < 26px outside charts; no overflow or clipping; RTL/LTR mixing renders correctly (no flipped parentheses).
- [ ] Persian digits in Persian text; half-spaces correct; English terms spelled correctly.
- [ ] PMBOK facts verified (6 principles, 7 domains, 40 processes, 5 Focus Areas; process names exact). Unverified claims removed or flagged.
- [ ] Example math recalculated.
- [ ] Last slide: question + options + CTA + `@alfa.pmi | www.alfapmi.com`.
- [ ] **Caption + hashtags delivered with the output** (no exceptions): hook first line, CTA, website line, exactly 5 hashtags relevant to this post's topic; caption matches the final slides.
- [ ] No PMI endorsement implied, no guarantees, no client names.

---

## 17. Don'ts

Delivering any slide, cover, outline or idea without a caption and relevant hashtags · Light or photo backgrounds · new colors or fonts · logo on content slides · more than 3 cards per slide · paragraphs on Style A slides · plain inline connector words on covers · blur filters on straight SVG lines · translated process names · unverified "PMBOK says…" claims · more than 5 hashtags.
