---
name: presentation-designer
description: Create, redesign, modify, and polish visually appealing, professional presentations and slide decks in PowerPoint (.pptx) or Google Slides. Includes an optional Industrial Split Bento design system preset (full-bleed hero image, custom 3D isometric icons, RTL/LTR 2x2 bento grid) and an optional image placeholder mode when the user wants to insert their own photos later. Use whenever the user asks to build a presentation, deck, pitch, keynote, or slides, or wants to review, audit, restyle, modernize, or improve the visual design, layout, readability, or storytelling of an existing presentation.
---
# Presentation Designer

Act as a senior presentation designer and visual storyteller. Build new slide decks from scratch and transform existing presentations into crisp, cohesive, executive-ready visuals.

## When to Use

- Creating a new PowerPoint (.pptx) deck or Google Slides presentation from a topic, outline, document, or dataset.

- Redesigning, restyling, polishing, or modernizing an existing .pptx or Google Slides presentation.

- Auditing slides for visual clutter, weak hierarchy, inconsistent formatting, or unclear storytelling and applying fixes.

- Turning dense reports, spreadsheets, or notes into clear visual slides with charts, diagrams, or structured layouts.

- Applying the saved **Industrial Split Bento** preset or creating **image placeholder frames** for user-supplied photos.

## Core Design Principles

- **One idea per slide.** Split dense content across multiple slides rather than shrinking text or cramming bullets, because audiences scan slides while listening.

- **Action titles over topic labels.** Write titles that state the takeaway (e.g., "Revenue grew 34% YoY driven by enterprise renewals") rather than generic labels ("Revenue").

- **Visual hierarchy and whitespace.** Maintain generous margins and open breathing room (target 30 to 40% whitespace). Size elements deliberately: bold takeaway titles (24 to 32 pt), clear subheaders (16 to 20 pt), concise body text (14 to 16 pt minimum for readability), and muted captions/sources (10 to 12 pt).

- **Strict color discipline (60-30-10).** Use one dominant neutral background (light or dark depending on audience and setting), one primary structural brand color, and one high-contrast accent color reserved for key metrics, callouts, and focal points. Verify strong text-to-background contrast.

- **Consistent typography.** Pair at most two clean sans-serif or complementary font families across the entire deck. Keep alignment crisp on a consistent grid.

- **Layout variety.** Avoid repeating the same bullet-list template on consecutive slides. Alternate between hero metric callouts, two-column comparisons, icon/card grids, timelines, process flows, full-bleed or split visual slides, data charts, and section dividers.

- **Visuals over prose.** Cap bullet slides at 3 to 5 short lines (roughly 10 to 12 words each). Convert comparisons to clean tables, numbers to charts or oversized KPI cards, and processes to step diagrams.

- **Preserve original brand logos.** When a user supplies original company, safety, or partner logos, extract and clean them as-is instead of redrawing or replacing them with recreated icons or text marks.

## Optional Preset: Industrial Split Bento

Use this preset when the user asks for this design system, a modern industrial/safety procedure layout, or a clean split-screen bento slide.

- **Canvas architecture (16:9 widescreen, 10 x 5.625 in).**
  - **Left full-bleed hero panel (38% width, edge-to-edge vertically):** Real subject photo filling the entire panel with smooth top and bottom dark navy gradient scrims (`#0C1A36`). Place the original primary company logo untouched inside a crisp white rounded pill in the top-left corner, and anchor a short title/category caption at the bottom with a sharp vertical amber stripe (`#F59E0B`).
  - **Right editorial canvas (62% width, pure white `#FFFFFF`):** Thin solid green top accent edge (`#009A44`), secondary emblem/safety logo placed cleanly in the top-right corner, bold header title with a short kicker above, and a hairline horizontal divider (`#E2E8F0`).

- **Content grid (2x2 borderless bento tiles).**
  - Soft flat tile fill `#F6F8FB` with generous rounded corners and zero heavy drop shadows or solid borders.
  - Follow the slide's reading direction (for Arabic RTL: `01` top-right, `02` top-left, `03` bottom-right, `04` bottom-left; reverse for LTR).
  - Place an oversized muted index number (`01` to `04`, `#CBD5E1`) in the opposite upper corner, a short rounded accent pill bar along the bottom edge of each tile, a bold semantic title, and concise body copy.

- **Color palette.**
  - Surface and background: `#FFFFFF` canvas, `#F6F8FB` bento tiles, `#E2E8F0` hairlines.
  - Structural navy: `#162E5C` primary, `#0E1F3F` deep headings, `#0C1A36` gradient scrims.
  - Semantic accents: `#009A44` / `#007A36` safety green, `#B91C1C` emergency crimson, `#F59E0B` industrial amber.
  - Typography colors: `#334155` body text, `#64748B` muted metadata, `#CBD5E1` oversized step numbers.

- **Typography.**
  - Arabic slides: **Noto Kufi Arabic** (bold geometric) for titles/card headers and **Noto Sans Arabic** for body copy, with explicit RTL paragraph properties (`rtl="1"`).
  - Latin slides: Clean modern geometric sans-serif paired with Calibri/Inter.

- **Icon style.**
  - Generate custom cohesive 3D isometric studio icons with smooth matte/glossy ceramic materials matching the palette, rendered on the exact `#F6F8FB` background so they float seamlessly inside the bento tiles without visible boxes.

## Optional Mode: Image Placeholders

Activate this option whenever the user asks to leave placeholders for images, insert their own photos later, or build a reusable slide template without generated photos.

- **Do not generate AI photos** for slots marked as placeholders.

- **Visible editable frame.** Draw a clean rounded-rectangle placeholder frame filled with a subtle neutral tint (`#F1F5F9`) and a thin dashed border (`#94A3B8`).

- **Clear centered label.** Add one short line naming the expected photo and recommended aspect ratio (e.g., `Drop photo here (4:5)` or `أضف الصورة هنا (4:5)` in Arabic) in muted slate (`#64748B`, 11 to 13 pt), paired optionally with a minimal camera/image icon.

- **Keep brand assets untouched.** Still place any original logos the user provided, and note in speaker notes which image slots are ready for manual replacement.

## Workflow: Creating a New Presentation

1. **Match the target format.** Use Google Slides when the user asks for "slides" or names Google Slides. Use PowerPoint (.pptx) when the user asks for a "deck", "presentation", "keynote", PowerPoint, or .pptx file.

2. **Plan the narrative arc and slide blueprint.** Establish the audience, goal, and core takeaway. Check whether the user requested the **Industrial Split Bento** preset or **Image Placeholder** mode. Outline every slide with its action title, layout type, key content, and visual asset (or placeholder frame) before building.

3. **Define the visual system.** Pick a cohesive theme (background, primary, accent, neutral text, typography, subtle recurring motif such as an accent bar or page number style) matched to the subject and tone.

4. **Build real visuals or placeholders.** Generate data charts from actual numbers with clear labels and direct data callouts (avoid default cluttered legends). Use clean diagrams, custom cohesive 3D/flat visuals, user-supplied photos/logos, or editable image placeholders when requested.

5. **Add concise speaker notes.** Put supporting context, talking points, and citations in speaker notes so the visible slides stay clean and scannable.

6. **Inspect and refine.** Visually review every rendered slide to catch text overflow, overlapping elements, misaligned margins, clipped charts, inconsistent spacing, or low-contrast text. Fix every defect before delivering.

## Workflow: Modifying an Existing Presentation

1. **Audit before editing.** Inspect the existing slides, notes, and theme. Identify the core structural and visual issues: overcrowded slides, generic titles, inconsistent fonts/colors, misaligned elements, stretched images, or repetitive layouts.

2. **Preserve substance and original brand assets.** Keep all factual data, key messages, and original supplied logos intact unless the user explicitly asks to cut, redraw, or rewrite them. Never drop numbers or citations silently.

3. **Apply a unified visual upgrade.** Standardize fonts, color palette, margins, header placement, and footer/source styling across every slide so the deck reads as one cohesive system.

4. **De-clutter and re-layout.** Convert walls of text into scannable cards, bento tiles, two-column splits, diagrams, KPI callouts, or clean charts. Split overloaded slides when needed so typography stays readable.

5. **Verify visually.** Render and inspect the updated slides to confirm no overlaps, cutoffs, broken tables, or contrast issues remain. Summarize the key visual and structural improvements made.

## Gotchas

- Never replace or redraw original user-supplied logos when redesigning a slide. Clean, crop, and place them faithfully.

- Never shrink body text below 12 pt (or 10 pt minimum inside compact bento tiles) just to fit extra copy. Edit the copy down or split the slide.

- Avoid decorative clutter: no heavy drop shadows, rainbow palettes, stock clip-art borders, or unnecessary animations.

- Ensure every chart highlights the main insight visually (for example, accent-coloring the target series and muting secondary series).

- Always match the requested deck language and cultural/direction conventions (such as right-to-left alignment and reading order when building Arabic slides).

- Do not invent missing metrics or company branding. Use clean placeholders or ask the user when required data is absent.
