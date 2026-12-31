# Custom Themes

Use when no preset suits the topic, audience, or mood.

1. **Name the mood** in three words (for example: warm, calm, elegant).
2. **Choose colors:** one background, one text color, one structural color, one accent. Draw them from the brand or subject, not from habit.
3. **Check contrast** for every text and background pair: `python scripts/contrast.py 334155 FFFFFF`.
4. **Choose fonts:** one for headings and one for body, both available where the deck will be opened. Calibri, Aptos, Arial, and Georgia are safer in PowerPoint than web fonts.
5. **Choose one motif** (an accent edge, a number style, or a shape) and repeat it.
6. **Show a title slide and one content slide** first when the user is available.

## Company templates

A supplied template overrides presets. Run `python scripts/extract_pptx.py template.pptx` to list theme colors, fonts, and layouts. Build on the template's own layouts and placeholders, and keep its logos, footers, and slide size. If a template color fails contrast, use it for shapes and tell the user.
