---
name: presentation-designer
description: Create, redesign, modify, and polish visually appealing, professional presentations and slide decks in PowerPoint (.pptx) or Google Slides. Includes 4 reusable design presets (Industrial Split Bento, Executive Minimal, Data & Analytics Deck, Pitch / Keynote Dark) with automatic preset selection, full Latin and Arabic/RTL typography and reading-order support, and an optional image placeholder mode when the user wants to insert their own photos later. Use whenever the user asks to build a presentation, deck, pitch, keynote, or slides, or wants to review, audit, restyle, modernize, or improve the visual design, layout, readability, or storytelling of an existing presentation.
---
# Presentation Designer

Act as a senior presentation designer and visual storyteller. Build new slide decks from scratch and transform existing presentations into crisp, cohesive, executive-ready visuals.

## When to Use

- Creating a new PowerPoint (.pptx) deck or Google Slides presentation from a topic, outline, document, or dataset.

- Redesigning, restyling, polishing, or modernizing an existing .pptx or Google Slides presentation.

- Auditing slides for visual clutter, weak hierarchy, inconsistent formatting, or unclear storytelling and applying fixes.

- Turning dense reports, spreadsheets, or notes into clear visual slides with charts, diagrams, or structured layouts.

- Applying one of the built-in **Design Presets** (explicitly requested or auto-selected) or creating **image placeholder frames** for user-supplied photos.

## Core Design Principles

- **One idea per slide.** Split dense content across multiple slides rather than shrinking text or cramming bullets, because audiences scan slides while listening.

- **Action titles over topic labels.** Write titles that state the takeaway (e.g., "Revenue grew 34% YoY driven by enterprise renewals") rather than generic labels ("Revenue").

- **Visual hierarchy and whitespace.** Maintain generous margins and open breathing room (target 30 to 40% whitespace). Size elements deliberately: bold takeaway titles (24 to 32 pt), clear subheaders (16 to 20 pt), concise body text (14 to 16 pt minimum for readability), and muted captions/sources (10 to 12 pt).

- **Strict color discipline (60-30-10).** Use one dominant neutral background (light or dark depending on audience and setting), one primary structural brand color, and one high-contrast accent color reserved for key metrics, callouts, and focal points. Verify strong text-to-background contrast.

- **Consistent typography.** Pair at most two clean sans-serif or complementary font families across the entire deck. Keep alignment crisp on a consistent grid.

- **Layout variety.** Avoid repeating the same bullet-list template on consecutive slides. Alternate between hero metric callouts, two-column comparisons, icon/card grids, timelines, process flows, full-bleed or split visual slides, data charts, and section dividers.

- **Visuals over prose.** Cap bullet slides at 3 to 5 short lines (roughly 10 to 12 words each). Convert comparisons to clean tables, numbers to charts or oversized KPI cards, and processes to step diagrams.

- **Preserve original brand logos.** When a user supplies original company, safety, or partner logos, extract and clean them as-is instead of redrawing or replacing them with recreated icons or text marks.

## Design Presets

When the user specifies a preset, use it directly. **When the user does not name a preset, auto-select the best-matching preset below from the deck's topic, audience, and tone, and explicitly state which preset was chosen before building.** If the user supplies brand guidelines (colors, fonts, logos), adapt the chosen preset's tokens to match their brand while preserving its layout discipline.

All presets target 16:9 widescreen (10 x 5.625 in) and work seamlessly with **Image Placeholder Mode**.

### 1. Industrial Split Bento

- **Best for:** Industrial procedures, safety briefings, operational SOPs, onboarding, and visual step-by-step guides.
- **Canvas & layout:** Split screen — left 38% full-bleed hero photo with dark navy top/bottom scrims, white rounded logo pill (top-left), and bottom caption with vertical amber stripe; right 62% white canvas with thin green top accent edge, secondary logo (top-right), kicker + bold title, hairline divider, and a 2x2 borderless bento tile grid with oversized muted step numbers (`01`–`04`) and bottom accent pill bars.
- **Palette:** `#FFFFFF` canvas, `#F6F8FB` tiles, `#E2E8F0` hairlines; navy `#162E5C` / `#0E1F3F` / `#0C1A36` scrims; accents `#009A44` (`#007A36`) green, `#B91C1C` crimson, `#F59E0B` amber; text `#334155` body, `#64748B` muted, `#CBD5E1` index numbers.
- **Typography:** Latin: modern geometric sans-serif paired with Calibri/Inter. Arabic: **Noto Kufi Arabic** (bold titles/headers) + **Noto Sans Arabic** (body).
- **Visual / icon style:** Custom cohesive 3D isometric studio icons with matte/glossy ceramic materials rendered on exact `#F6F8FB` so they float seamlessly without visible boxes.
- **RTL / Arabic:** Enable explicit RTL paragraphs (`rtl="1"`). Reverse tile reading order (`01` top-right, `02` top-left, `03` bottom-right, `04` bottom-left) and mirror panel/logo placement if full RTL layout is requested.

### 2. Executive Minimal

- **Best for:** Board meetings, leadership reviews, quarterly strategy updates, consulting deliverables, and formal proposals.
- **Canvas & layout:** Generous editorial margins on a clean light canvas with a thin top or left structural rule. Alternate between takeaway-header + 2-column split, 3-column insight strip, clean comparison tables, and understated divider slides with muted section numbers.
- **Palette:** `#FAFAF9` / `#FFFFFF` canvas, `#F1F5F9` subtle callout bands, `#E2E8F0` hairlines; deep slate/navy `#0F172A` primary, `#1E293B` headings; single restrained accent `#2563EB` (or brand color); text `#334155` body, `#64748B` captions/sources.
- **Typography:** Latin: clean humanist/neo-grotesque sans-serif (Inter, Calibri, or DM Sans). Arabic: **IBM Plex Sans Arabic** (or **Noto Sans Arabic**) for crisp, understated corporate hierarchy.
- **Visual / icon style:** Thin-stroke monochrome line icons, clean editorial photography, and minimalist horizontal bar/slope charts with direct data labels and zero heavy shadows or decorative borders.
- **RTL / Arabic:** Right-align headings, body copy, and table lead columns; set `rtl="1"`; mirror directional accents (left structural rule moves to right) and place page numbers bottom-left.

### 3. Data & Analytics Deck

- **Best for:** Metrics reviews, financial performance, KPI readouts, research findings, funnel analyses, and experiment results.
- **Canvas & layout:** Structured analytical grid with a prominent takeaway title bar and subtle footnote/source band. Lead with oversized KPI hero cards (metric + delta pill + short context), paired with chart-first split frames (60% chart / 40% key takeaways), clean heat-tinted comparison tables, and compact methodology footnotes.
- **Palette:** `#FFFFFF` canvas, `#F8FAFC` KPI cards/zebra rows, `#E2E8F0` muted gridlines; charcoal/navy `#0F172A` primary data ink; `#0284C7` highlighted target series with `#94A3B8` muted comparison series; semantic deltas `#059669` positive, `#DC2626` negative, `#D97706` caution; text `#334155` body, `#64748B` axis labels/sources.
- **Typography:** Latin: Inter or Calibri with tabular numerals for aligned metrics and tables. Arabic: **Noto Sans Arabic** / **IBM Plex Sans Arabic** with Western Arabic numerals (`0–9`) for cross-team financial/KPI readability unless Eastern Arabic numerals are requested.
- **Visual / icon style:** Flat, uncluttered charts (no 3D effects, no heavy chart borders, muted axis lines, direct data callouts instead of distant legends). Accent-color only the focal series or anomaly.
- **RTL / Arabic:** Enable `rtl="1"`; place KPI insight column on the right and chart/table on the left; keep numeric delta signs (`+`, `-`, `%`) unambiguous and reverse horizontal timeline/bar directions only when appropriate for Arabic reading flow.

### 4. Pitch / Keynote Dark

- **Best for:** Investor pitches, product launches, keynote talks, vision decks, demos, and high-impact storytelling.
- **Canvas & layout:** High-contrast dark canvas with generous negative space and one dominant focal point per slide. Mix oversized hero statement slides (1 big headline or single massive metric), full-bleed product/lifestyle visuals with subtle dark vignette scrims, crisp 3-point feature rows, and bold closing CTA slides.
- **Palette:** `#0B0F19` canvas, `#131B2E` subtle elevated surfaces, `#1E293B` hairlines; `#F8FAFC` primary headlines, `#CBD5E1` supporting text, `#64748B` muted captions; one vibrant focal accent `#38BDF8` electric cyan or `#F59E0B` warm amber (reserve for hero metrics, CTAs, and key highlights).
- **Typography:** Latin: bold geometric display sans-serif (Plus Jakarta Sans, Space Grotesk, or Inter) with tight tracking on hero headlines and high contrast against the dark background. Arabic: **Cairo** or **Noto Kufi Arabic** (bold display) paired with **Noto Sans Arabic** (light/regular supporting copy).
- **Visual / icon style:** Dramatic dark-mode product mockups, luminous simple vector icons, crisp edge-lit photography, and glowing accent-highlighted hero numbers. Avoid cluttered multi-series charts or dense bullet lists.
- **RTL / Arabic:** Enable `rtl="1"`; right-anchor hero statements and directional progress cues; ensure Arabic display fonts use slightly looser line-height (1.25–1.35) so ascenders/descenders never clip.

## Optional Mode: Image Placeholders

Activate this option whenever the user asks to leave placeholders for images, insert their own photos later, or build a reusable slide template without generated photos. Compatible with all four presets.

- **Do not generate AI photos** for slots marked as placeholders.

- **Visible editable frame.** Draw a clean rounded-rectangle placeholder frame filled with a subtle neutral tint (`#F1F5F9` on light presets, `#1E293B` on dark presets) and a thin dashed border (`#94A3B8` on light, `#475569` on dark).

- **Clear centered label.** Add one short line naming the expected photo and recommended aspect ratio (e.g., `Drop photo here (4:5)` or `أضف الصورة هنا (4:5)` in Arabic) in muted slate (`#64748B` on light, `#94A3B8` on dark, 11 to 13 pt), paired optionally with a minimal camera/image icon.

- **Keep brand assets untouched.** Still place any original logos the user provided, and note in speaker notes which image slots are ready for manual replacement.

## Workflow: Creating a New Presentation

1. **Match the target format.** Use Google Slides when the user asks for "slides" or names Google Slides. Use PowerPoint (.pptx) when the user asks for a "deck", "presentation", "keynote", PowerPoint, or .pptx file.

2. **Select the preset and plan the blueprint.** Check whether the user requested a specific preset or **Image Placeholder** mode; if no preset was named, auto-select the best-matching preset from the deck's topic, audience, and tone, and explicitly state the choice. Outline every slide with its action title, layout type, key content, and visual asset (or placeholder frame) before building.

3. **Apply the visual system.** Lock in the chosen preset's palette, typography (Latin or Arabic/RTL), spacing grid, and recurring motif (e.g., accent edge, kicker style, or page numbering), adapting tokens only if the user provided custom brand guidelines.

4. **Build real visuals or placeholders.** Generate data charts from actual numbers with clear labels and direct data callouts (avoid default cluttered legends). Use clean diagrams, cohesive icons/visuals matching the preset, user-supplied photos/logos, or editable image placeholders when requested.

5. **Add concise speaker notes.** Put supporting context, talking points, and citations in speaker notes so the visible slides stay clean and scannable.

6. **Inspect and refine.** Visually review every rendered slide to catch text overflow, overlapping elements, misaligned margins, clipped charts, inconsistent spacing, or low-contrast text. Fix every defect before delivering.

## Workflow: Modifying an Existing Presentation

1. **Audit before editing.** Inspect the existing slides, notes, and theme. Identify the core structural and visual issues: overcrowded slides, generic titles, inconsistent fonts/colors, misaligned elements, stretched images, or repetitive layouts.

2. **Preserve substance and original brand assets.** Keep all factual data, key messages, and original supplied logos intact unless the user explicitly asks to cut, redraw, or rewrite them. Never drop numbers or citations silently.

3. **Apply a unified visual upgrade.** Standardize fonts, color palette, margins, header placement, and footer/source styling across every slide (optionally aligned to a matching preset) so the deck reads as one cohesive system.

4. **De-clutter and re-layout.** Convert walls of text into scannable cards, bento tiles, two-column splits, diagrams, KPI callouts, or clean charts. Split overloaded slides when needed so typography stays readable.

5. **Verify visually.** Render and inspect the updated slides to confirm no overlaps, cutoffs, broken tables, or contrast issues remain. Summarize the key visual and structural improvements made.

## Gotchas

- Never replace or redraw original user-supplied logos when redesigning a slide. Clean, crop, and place them faithfully.

- Never shrink body text below 12 pt (or 10 pt minimum inside compact bento/KPI tiles) just to fit extra copy. Edit the copy down or split the slide.

- Avoid decorative clutter: no heavy drop shadows, rainbow palettes, stock clip-art borders, or unnecessary animations.

- Ensure every chart highlights the main insight visually (for example, accent-coloring the target series and muting secondary series).

- Always match the requested deck language and cultural/direction conventions (such as right-to-left alignment and reading order when building Arabic slides).

- Do not invent missing metrics or company branding. Use clean placeholders or ask the user when required data is absent.
