# Design Only Mode

Change how the deck looks, never what it says or which photos it shows.

## When

The user asks to improve design, look, layout, or style of an existing deck without asking for content changes. This is the default for "make it look better". Switch to rewriting only if the user asks for it. Say which mode you are using.

## Locked

- Every word, number, and punctuation mark, in the original language, on the same slide.
- Photos, logos, charts' data, tables' values, and speaker notes. No re-cropping, stretching, recoloring, or replacing.
- Slide count, slide order, and slide size.

## Allowed

Layout, spacing, alignment, colors, fonts, font sizes, shapes, cards, icons, table and chart styling, and regrouping existing lines into boxes in the same reading order.

These override the core principles about splitting slides, action titles, and short bullets. Do not add titles, labels, captions, or sources. Step numbers are allowed only with the user's agreement.

## If it does not fit

Try in order: a wider layout, less decoration, columns or cards, smaller margins, smaller text down to 14 pt (12 pt inside tiles). If it still does not fit, ask before splitting a slide. Report spelling or factual problems separately; do not fix them in the deck.

## Steps

1. Keep the original untouched; edit a copy of it so pictures, notes, and animations survive.
2. Restyle 2 representative slides, render, and get approval.
3. Apply to the rest.
4. Run `python scripts/compare_decks.py original.pptx restyled.pptx` (add `--allow-numbers` only if step numbers were approved). Fix every reported difference.
5. Run the [quality check](qa.md), skipping the Message and Story items, which depend on wording.

If you cannot run scripts, compare slide by slide and say the automated check was not run. Design only mode cannot be done faithfully from a photo of a slide, so say that and offer a close rebuild.
