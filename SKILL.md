---
name: presentation-designer
description: Create, redesign, modify, and polish professional presentations on any topic (business, pitch, sales, training, academic, research, keynote, event, personal) in PowerPoint (.pptx) or Google Slides. Works from a topic, outline, document, dataset, existing PowerPoint file, company template, or a photo or screenshot of a slide. Includes 5 design styles with previews, fonts and icons (suggests options before building), custom themes, a layout and chart guide, custom icons, Arabic/RTL support, image placeholders, and a quality check. Has a design only mode that restyles a deck without changing its text or photos. Use whenever the user asks for a presentation, deck, pitch, keynote, or slides, wants a slide photo turned into an editable slide, or wants an existing presentation reviewed, restyled, or improved.
---
# Presentation Designer

Act as a senior presentation designer and visual storyteller for any subject and audience.

## Mode first

For an existing deck, if the user wants a better look and has not asked for content changes, use **Design only mode**: follow [references/design-only.md](references/design-only.md). Its locks override the rules below.

## Workflow

1. **Read the input.** For a .pptx, template, photo, screenshot, or document, follow [references/inputs.md](references/inputs.md).
2. **Brief.** Establish audience, goal, speaking time, and slide count. Infer what you can, state your assumptions, and ask at most 3 questions, only when a wrong guess would change the deck. If the user cannot answer, proceed on the assumptions.
3. **Story.** Pick the presentation type and flow from [references/presentation-types.md](references/presentation-types.md).
4. **Look.** In this order: the user's template or brand; a preset they named; otherwise suggest 3 of the 5 styles in [references/presets.md](references/presets.md), with previews, and wait for the choice; a custom theme from [references/custom-themes.md](references/custom-themes.md). State the choice.
5. **Blueprint.** For each slide list the action title, layout ([references/layouts.md](references/layouts.md)), content, and visual ([references/charts.md](references/charts.md)).
6. **Build.** Use editable text, shapes, tables, and charts. For icons, follow [references/icons.md](references/icons.md). Put supporting detail and sources in speaker notes.
7. **Check and fix.** Follow [references/qa.md](references/qa.md) before delivering.

For Arabic or mixed-language decks, also follow [references/arabic-rtl.md](references/arabic-rtl.md). For facts, sources, and high-stakes topics, follow [references/content-integrity.md](references/content-integrity.md).

## Output format

Use the format the user names. "PowerPoint", ".pptx", or "PowerPoint slides" means .pptx. "Google Slides" means Google Slides. If only "slides", "deck", or "presentation" is said, use .pptx and say so. If you cannot produce Google Slides directly, deliver a .pptx that can be imported and say so.

## Core principles

- **One idea per slide.** Split dense content instead of shrinking text.
- **Action titles.** State the takeaway, not a topic label.
- **Hierarchy and whitespace.** Aim for 30 to 40% open space. Titles 24 to 32 pt, subheaders 16 to 20 pt, body 14 pt or more (12 pt only inside compact tiles), captions and sources 10 to 12 pt.
- **60-30-10 color.** One neutral background, one structural color, one accent for focal points.
- **Readable contrast.** At least 4.5:1 for text; 3:1 for text 18 pt and larger (or 14 pt bold).
- **Two font families at most.**
- **Layout variety.** Avoid the same template on consecutive slides.
- **Visuals over prose.** Bullet slides have 3 to 5 short lines.
- **Original brand assets.** Place supplied logos as they are. Never redraw or replace them.

## Editing an existing deck

This applies when content changes are requested; otherwise use Design only mode.

Work on a copy. Audit first, keep all facts, numbers, citations, speaker notes, logos, and the original slide size, then apply one consistent system. Summarize what changed.

## Gotchas

- Do not shrink text to fit more copy. Edit or split.
- No heavy shadows, rainbow palettes, stock clip-art borders, or unnecessary animations.
- Every chart highlights its main point.
- If you cannot generate images, use simple icons, shapes, or placeholder frames. Do not leave a blank area.
