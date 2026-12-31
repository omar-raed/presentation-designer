# Quality Check

1. **Automated:** `python scripts/check_deck.py deck.pptx`
2. **Visual:** `scripts/render.sh deck.pptx` and look at every slide image.
3. **Score** each item 0 to 2 (0 fails, 1 minor issues, 2 clean):

| Item | Question |
|---|---|
| Message | Does each title state the takeaway? |
| Story | Do the titles alone tell the story? |
| Fit | No overflow, overlap, or clipping? |
| Readability | Font sizes and contrast meet the minimums? |
| Consistency | Same grid, colors, fonts, and footer? |
| Variety | Layouts suit the content and vary? |
| Visuals | Charts and images accurate and useful? |
| Integrity | Facts sourced, gaps marked? |

Fix anything scoring 0 or 1, then check again (up to 3 rounds). Report what remains.

The script estimates text overflow and checks contrast only where colors are set directly, so it does not replace looking at the slides. If you cannot run scripts or render, check by inspection and tell the user the deck was not rendered.

Requirements: Python with `python-pptx`; LibreOffice and poppler (`pdftoppm`) for rendering.
