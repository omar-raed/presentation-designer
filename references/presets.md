# Design Presets: 5 Styles

Machine-readable colors, fonts, and icon style live in [styles.json](styles.json); where this file and styles.json differ on fonts or icons, styles.json wins.

## Suggest before building

Unless the user named a style or supplied a template or brand:

1. Recommend the **3 best-fitting** styles (all 5 if asked), one line each: why it fits, fonts, icon style. Mark one as recommended.
2. Show them: `python scripts/style_preview.py --title "..." --points "A|B|C" --styles minimal,consulting,data` (add `--lang ar` for Arabic), then `scripts/render.sh preview.pptx`.
3. Wait for the choice. If the user cannot answer, use the recommended one.

| # | Key | Style | Fonts (Latin / Arabic) | Icons |
|---|---|---|---|---|
| 1 | minimal | Executive Minimal | Inter / IBM Plex Sans Arabic | line |
| 2 | consulting | Consulting | Source Serif 4 + Inter / Tajawal | badge |
| 3 | bento | Bento Grid | Manrope / Noto Kufi Arabic | tile |
| 4 | data | Data & Analytics | IBM Plex Sans / IBM Plex Sans Arabic | duotone |
| 5 | keynote | Dark Keynote | Space Grotesk / Cairo | glow |

These fonts are free Google Fonts. Confirm they are installed where the deck will be opened; otherwise embed them, or use Calibri (Latin) and Arial or Tahoma (Arabic) and say so.

## Style details
All presets target 16:9 widescreen (10 x 5.625 in) for new decks and work seamlessly with **Image Placeholder Mode**.

### 1. Split Bento

- **Best for:** Step-by-step guides, training, onboarding, how-to and process explainers, product walkthroughs, and operational or safety procedures.
- **Canvas & layout:** Split screen — left 38% full-bleed hero photo with dark navy top/bottom scrims, white rounded logo pill (top-left), and bottom caption with vertical amber stripe; right 62% white canvas with thin green top accent edge, secondary logo (top-right), kicker + bold title, hairline divider, and a borderless bento tile grid with oversized muted step numbers and bottom accent pill bars. Fit the grid to the item count: 2 = two stacked tiles; 3 = three stacked rows; 4 = 2x2; 5 = two over three; 6 = 2x3. For 7 or more, split the slide.
- **Palette:** `#FFFFFF` canvas, `#F6F8FB` tiles, `#E2E8F0` hairlines; navy `#162E5C` / `#0E1F3F` / `#0C1A36` scrims; accents `#007A36` green (`#009A44` for shapes and large text only), `#B91C1C` crimson, `#F59E0B` amber (shapes, or text on navy; use `#B45309` for amber text on light); text `#334155` body, `#475569` muted, `#5B6B82` index numbers.
- **Typography:** Latin: modern geometric sans-serif paired with Calibri/Inter. Arabic: **Noto Kufi Arabic** (bold titles/headers) + **Noto Sans Arabic** (body).
- **Visual / icon style:** Custom cohesive 3D isometric studio icons with matte/glossy ceramic materials rendered on exact `#F6F8FB` so they float seamlessly without visible boxes.
- **RTL / Arabic:** Enable explicit RTL paragraphs (`rtl="1"`). Reverse tile reading order (`01` top-right, `02` top-left, `03` bottom-right, `04` bottom-left) and mirror panel/logo placement if full RTL layout is requested.

### 2. Executive Minimal

- **Best for:** Leadership reviews, strategy updates, proposals, consulting work, academic defenses, and lectures.
- **Canvas & layout:** Generous editorial margins on a clean light canvas with a thin top or left structural rule. Alternate between takeaway-header + 2-column split, 3-column insight strip, clean comparison tables, and understated divider slides with muted section numbers.
- **Palette:** `#FAFAF9` / `#FFFFFF` canvas, `#F1F5F9` subtle callout bands, `#E2E8F0` hairlines; deep slate/navy `#0F172A` primary, `#1E293B` headings; single restrained accent `#2563EB` (or brand color); text `#334155` body, `#475569` captions/sources.
- **Typography:** Latin: clean humanist/neo-grotesque sans-serif (Inter, Calibri, or DM Sans). Arabic: **IBM Plex Sans Arabic** (or **Noto Sans Arabic**) for crisp, understated corporate hierarchy.
- **Visual / icon style:** Thin-stroke monochrome line icons, clean editorial photography, and minimalist horizontal bar/slope charts with direct data labels and zero heavy shadows or decorative borders.
- **RTL / Arabic:** Right-align headings, body copy, and table lead columns; set `rtl="1"`; mirror directional accents (left structural rule moves to right) and place page numbers bottom-left.

### 3. Data & Analytics Deck

- **Best for:** Metrics reviews, financial or marketing performance, research findings, funnel analyses, and experiment results.
- **Canvas & layout:** Structured analytical grid with a prominent takeaway title bar and subtle footnote/source band. Lead with oversized KPI hero cards (metric + delta pill + short context), paired with chart-first split frames (60% chart / 40% key takeaways), clean heat-tinted comparison tables, and compact methodology footnotes.
- **Palette:** `#FFFFFF` canvas, `#F8FAFC` KPI cards/zebra rows, `#E2E8F0` muted gridlines; charcoal/navy `#0F172A` primary data ink; `#0369A1` highlighted target series with `#94A3B8` muted comparison series; semantic deltas `#047857` positive, `#B91C1C` negative, `#B45309` caution; text `#334155` body, `#475569` axis labels/sources.
- **Typography:** Latin: Inter or Calibri with tabular numerals for aligned metrics and tables. Arabic: **Noto Sans Arabic** / **IBM Plex Sans Arabic** with Western Arabic numerals (`0–9`) for cross-team financial/KPI readability unless Eastern Arabic numerals are requested.
- **Visual / icon style:** Flat, uncluttered charts (no 3D effects, no heavy chart borders, muted axis lines, direct data callouts instead of distant legends). Accent-color only the focal series or anomaly.
- **RTL / Arabic:** Enable `rtl="1"`; place KPI insight column on the right and chart/table on the left; keep numeric delta signs (`+`, `-`, `%`) unambiguous and reverse horizontal timeline/bar directions only when appropriate for Arabic reading flow.

### 4. Pitch / Keynote Dark

- **Best for:** Investor and sales pitches, product launches, keynotes, events, portfolios, and storytelling.
- **Canvas & layout:** High-contrast dark canvas with generous negative space and one dominant focal point per slide. Mix oversized hero statement slides (1 big headline or single massive metric), full-bleed product/lifestyle visuals with subtle dark vignette scrims, crisp 3-point feature rows, and bold closing CTA slides.
- **Palette:** `#0B0F19` canvas, `#131B2E` subtle elevated surfaces, `#1E293B` hairlines; `#F8FAFC` primary headlines, `#CBD5E1` supporting text, `#94A3B8` muted captions; one vibrant focal accent `#38BDF8` electric cyan or `#F59E0B` warm amber (reserve for hero metrics, CTAs, and key highlights).
- **Typography:** Latin: bold geometric display sans-serif (Plus Jakarta Sans, Space Grotesk, or Inter) with tight tracking on hero headlines and high contrast against the dark background. Arabic: **Cairo** or **Noto Kufi Arabic** (bold display) paired with **Noto Sans Arabic** (light/regular supporting copy).
- **Visual / icon style:** Dramatic dark-mode product mockups, luminous simple vector icons, crisp edge-lit photography, and glowing accent-highlighted hero numbers. Avoid cluttered multi-series charts or dense bullet lists.
- **RTL / Arabic:** Enable `rtl="1"`; right-anchor hero statements and directional progress cues; ensure Arabic display fonts use slightly looser line-height (1.25–1.35) so ascenders/descenders never clip.

### 5. Consulting

- **Best for:** Decisions, business cases, audit findings, management recommendations.
- **Canvas & layout:** Full-sentence action title over a thin navy rule, numbered evidence rows or a clean table, source line at the bottom. Answer first, then proof.
- **Palette:** `#FFFFFF` canvas, `#F3F6F9` rows, `#0B2545` navy titles, `#00695C` teal accent, `#33415C` text.
- **Typography:** Latin: Source Serif 4 titles with Inter body. Arabic: Tajawal.
- **Visual / icon style:** Small solid badge icons, used sparingly; simple charts with direct labels.
- **RTL / Arabic:** Numbers and icons start from the right; tables lead from the right.

# Image Placeholder Mode

Activate this option whenever the user asks to leave placeholders for images, insert their own photos later, or build a reusable slide template without generated photos. Compatible with all five presets.

- **Do not generate AI photos** for slots marked as placeholders.

- **Visible editable frame.** Draw a clean rounded-rectangle placeholder frame filled with a subtle neutral tint (`#F1F5F9` on light presets, `#1E293B` on dark presets) and a thin dashed border (`#94A3B8` on light, `#475569` on dark).

- **Clear centered label.** Add one short line naming the expected photo and recommended aspect ratio (e.g., `Drop photo here (4:5)` or `أضف الصورة هنا (4:5)` in Arabic) in muted slate (`#475569` on light, `#94A3B8` on dark, 11 to 13 pt), paired optionally with a minimal camera/image icon.

- **Keep brand assets untouched.** Still place any original logos the user provided, and note in speaker notes which image slots are ready for manual replacement.
