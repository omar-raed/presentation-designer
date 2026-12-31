# Arabic and RTL

- Set paragraph direction (`rtl="1"` on `a:pPr`) and right alignment. Direction alone is not enough.
- Set the complex-script font (`a:cs typeface`) as well as `a:latin`; python-pptx's `font.name` sets only the Latin one.
- Set the run language (`lang="ar-EG"` or the right locale).
- Set table direction (`rtl="1"` on `a:tblPr`) so the lead column is on the right.
- Mirror layouts: reading order, steps, side rules, and arrows run right to left. Do not mirror logos, photos, or numerals.
- Check chart axis order and legend position after rendering.
- Keep line spacing around 1.25 to 1.35 so marks are not clipped.
- Do not letter-space Arabic text.
- Confirm the fonts exist where the deck will be opened; otherwise embed them in PowerPoint or use a system font such as Arial or Tahoma.
