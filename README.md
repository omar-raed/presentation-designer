# presentation-designer

A reusable AI agent skill for creating, redesigning, modifying, and polishing professional PowerPoint (`.pptx`) and Google Slides presentations.

## Features

- **Core Presentation Design Workflow:** Action titles, visual hierarchy, whitespace discipline, 60-30-10 color balance, layout variety, and visual QA.
- **Original Brand Asset Preservation:** Keeps supplied company and safety logos intact rather than redrawing or replacing them.
- **Industrial Split Bento Preset:** Optional 16:9 widescreen split layout with a full-bleed left hero panel, dark navy gradient scrims, seamless 3D isometric studio icons on `#F6F8FB` 2x2 bento tiles, and full RTL/LTR support (`Noto Kufi Arabic` + `Noto Sans Arabic` for Arabic decks).
- **Image Placeholder Mode:** Inserts clean, editable dashed placeholder frames labeled with expected subject and aspect ratio so you can drop in your own photos later.

## Usage

Import `SKILL.md` into any compatible skill system, or reference it as an agent prompt.

### Example Prompts

- `@presentation-designer build a safety slide for forklift operation using the Industrial Split Bento preset.`
- `@presentation-designer create a 5-slide onboarding deck in Industrial Split Bento style with placeholders for images.`
- `@presentation-designer redesign this presentation to be visually appealing, less cluttered, and consistent in branding.`
