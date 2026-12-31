# presentation-designer

A reusable, agent-agnostic AI agent skill for creating, redesigning, modifying, and polishing professional PowerPoint (`.pptx`) and Google Slides presentations.

## Features

- **Core Presentation Design Workflow:** Action titles, visual hierarchy, whitespace discipline, 60-30-10 color balance, layout variety, and visual QA.
- **4 Built-In Design Presets (with Auto-Selection):** When you don't name a preset, the agent automatically chooses the best fit for your topic and audience and states its choice:
  - **Industrial Split Bento:** Full-bleed hero panel, dark navy scrims, `#F6F8FB` 2x2 borderless bento tiles, and 3D isometric icons for SOPs and safety decks.
  - **Executive Minimal:** Clean editorial light canvas with restrained slate/navy hierarchy for board and leadership reviews.
  - **Data & Analytics Deck:** KPI hero cards, chart-first grids, muted gridlines, and clean comparison tables for metrics and financial readouts.
  - **Pitch / Keynote Dark:** High-contrast dark canvas with oversized typography and bold focal points for investor pitches and launches.
- **Full Latin & Arabic/RTL Support:** Every preset includes tailored Latin and Arabic font pairings (`Noto Kufi Arabic`, `Noto Sans Arabic`, `IBM Plex Sans Arabic`, `Cairo`) and explicit RTL reading-order rules.
- **Original Brand Asset Preservation:** Keeps supplied company and safety logos intact rather than redrawing or replacing them.
- **Image Placeholder Mode:** Inserts clean, editable dashed placeholder frames (light- and dark-theme aware) labeled with expected subject and aspect ratio so you can drop in your own photos later.

## Usage

Import `SKILL.md` into any compatible skill system, or reference it as an agent prompt.

### Example Prompts

- `@presentation-designer build a safety slide for forklift operation using the Industrial Split Bento preset.`
- `@presentation-designer create a Q3 KPI readout deck using the Data & Analytics preset with clean comparison tables.`
- `@presentation-designer build a 10-slide investor pitch deck in Pitch / Keynote Dark style.`
- `@presentation-designer create a 5-slide onboarding deck in Arabic with placeholders for images.`
- `@presentation-designer redesign this presentation to be visually appealing, less cluttered, and consistent in branding.`
