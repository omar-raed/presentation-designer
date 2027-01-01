# presentation-designer

A reusable, agent-agnostic AI skill that creates, redesigns, and polishes PowerPoint (`.pptx`) and Google Slides presentations **on any topic**.

## What it does

- **Any type:** pitch, sales, report, data readout, proposal, training, academic, keynote, project update, event.
- **Many inputs:** topic, outline, document, dataset, `.pptx` file, company template, or a photo/screenshot of a slide (needs an image-capable model).
- **Design:** 5 styles (with previews) or a custom theme, layout library, chart guide.
- **Design only mode:** restyle a deck while a script verifies that text and photos did not change.
- **Icons:** optional matching icons in three styles and your deck colors.
- **Arabic/RTL** and Latin typography.
- **Quality:** contrast rules, automated deck check, rendering, and a scorecard.
- **Honesty:** no invented facts; extra care for safety, medical, legal, and financial content.

## Latest Update (January 1, 2027)

Commit [`0918ec5`](https://github.com/omar-raed/presentation-designer/commit/0918ec5b1949d693d951fa42c04200af6b56ad41) introduced:

- **Design only mode** (`references/design-only.md`): restyles existing decks while locking every word, number, photo, logo, chart value, table value, speaker note, and slide order/size.
- **Deck comparison verifier** (`scripts/compare_decks.py`): checks that text and media stayed unchanged after a design-only restyle (supports `--allow-numbers` for approved step numbers).
- **5th preset & style catalog** (`references/styles.json`, updated `references/presets.md`): added **Consulting** alongside Executive Minimal, Bento Grid, Data & Analytics, and Dark Keynote, with Latin/Arabic font pairings and icon styles.
- **Style previews & icon updates** (`scripts/style_preview.py`, updated `scripts/make_icons.py`, `references/icons.md`): generates previews for the 5 styles and expands icon rendering options.
- **Explicit Python dependencies** (`requirements.txt`).
- **Updated workflow docs** (`SKILL.md`, `README.md`): routes look-only edits to Design only mode and suggests 3 of the 5 styles with previews before building.

## Presets

Style sketches with placeholder content; real decks will vary.

| Split Bento | Executive Minimal |
|---|---|
| ![Split Bento](examples/split-bento.svg) | ![Executive Minimal](examples/executive-minimal.svg) |
| **Data & Analytics** | **Pitch / Keynote Dark** |
| ![Data and Analytics](examples/data-analytics.svg) | ![Pitch / Keynote Dark](examples/keynote-dark.svg) |

## Icons

Starter set in line, duotone, and badge styles:

![Icon styles](examples/icons.svg)

## Install

Copy the **whole folder** (not only `SKILL.md`) into your tool's skills directory, or import it as a skill package. The scripts need Python with `python-pptx`; rendering also needs LibreOffice and poppler.

## Example prompts

- `Build a 10-slide investor pitch for a meal-planning app.`
- `Make a lesson on photosynthesis for 12-year-olds.`
- `Turn this photo of a slide into an editable PowerPoint slide.`
- `Redesign this .pptx and keep our company template.`
- `Create a 5-slide onboarding deck in Arabic with image placeholders.`

## Layout

```
SKILL.md       workflow and core rules
references/    presets, types, themes, layouts, charts, inputs, Arabic, integrity, QA
scripts/       compare_decks.py, style_preview.py, make_icons.py, contrast.py, check_deck.py, extract_pptx.py, render.sh
examples/      preset sketches
```
