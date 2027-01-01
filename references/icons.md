# Icons (optional)

Add icons when the user asks for them, or offer them for steps, features, categories, and agendas. Skip them where they would only decorate, such as dense charts and tables.

## Choose

1. Pick one idea per icon from the slide's content (a deadline is a clock, not a generic star).
2. Pick **one style for the whole deck**: `line` (minimal), `duotone` (line with soft accent fill, the default), `badge` (white on an accent circle), `tile` (white on an accent rounded square), or `glow` (accent on a soft halo). Each preset in styles.json names its default.
3. Use the theme colors.

## Make

- Starter set: `python scripts/make_icons.py target team --style duotone --color 0F172A --accent 2563EB`
- Anything else: draw a new SVG for the subject, following the rules below, or add it to `ICONS` in the script.
- 3D or illustrated icons: only if image generation is available. Keep one lighting angle, material, and background across the set.

## Drawing rules

- 24x24 grid with about 2 units of padding.
- 1.75 stroke, round caps and joins, same corner feel.
- Simple shapes that still read at small size; no text inside icons.
- Same visual weight and size across a set.

## Place

- Insert the PNG (512 px, transparent) in .pptx; keep the SVG for editing.
- About 0.45 to 0.7 in, aligned to the same point on every card, with a text label.
- Add alt text to meaningful icons.
- Do not recreate company logos or trademarks as icons.
- Render and look at them before delivering. Redraw any that are unclear.
- In RTL decks, mirror only directional icons such as arrows.
