#!/usr/bin/env python3
"""Make matching icons as SVG and transparent PNG in the deck's colors.

Example: make_icons.py target team --style duotone --color 0F172A --accent 2563EB
PNG output needs rsvg-convert.
"""
import argparse
import pathlib
import re
import shutil
import subprocess

# 24x24 grid. "base" is the main shape (tinted in duotone); "detail" sits on top.
ICONS = {
    "target": ('<circle cx="12" cy="12" r="9"/>',
               '<circle cx="12" cy="12" r="5"/><circle cx="12" cy="12" r="1"/>'),
    "growth": ('<rect x="3" y="3" width="18" height="18" rx="3"/>',
               '<path d="M7 15l3.5-3.5 2.5 2.5 4-5M14 9h3v3"/>'),
    "team": ('<circle cx="9" cy="8" r="3.5"/><path d="M3 20c0-3.5 2.5-6 6-6s6 2.5 6 6z"/>',
             '<path d="M15.5 5a3.3 3.3 0 0 1 0 6.200M17.5 14.500c2.2.800 3.5 2.8 3.5 5.5"/>'),
    "idea": ('<path d="M12 3a6 6 0 0 0-3.5 10.900c.7.6 1 1.3 1 2.100h5c0-.8.3-1.5 1-2.100A6 6 0 0 0 12 3z"/>',
             '<path d="M9.5 18.500h5M10.5 21h3"/>'),
    "calendar": ('<rect x="3.5" y="5" width="17" height="16" rx="2.5"/>',
                 '<path d="M3.5 10h17M8 3v4M16 3v4M8 14h2M14 14h2M8 17.500h2"/>'),
    "shield": ('<path d="M12 3l8 3v5c0 5-3.3 8.5-8 10-4.7-1.5-8-5-8-10V6z"/>',
               '<path d="M8.5 12l2.5 2.5 4.5-5"/>'),
    "clock": ('<circle cx="12" cy="12" r="9"/>', '<path d="M12 7v5l3.5 2"/>'),
    "document": ('<path d="M6 3h8l5 5v12a1 1 0 0 1-1 1H6a1 1 0 0 1-1-1V4a1 1 0 0 1 1-1z"/>',
                 '<path d="M14 3v5h5M8.5 13h7M8.5 17h5"/>'),
}
STYLES = ("line", "duotone", "badge", "tile", "glow")


def hex_color(value):
    value = value.lstrip("#")
    if not re.fullmatch(r"[0-9A-Fa-f]{6}", value):
        raise argparse.ArgumentTypeError(f"expected 6 hex digits, got {value!r}")
    return "#" + value


def svg(name, style, color, accent):
    base, detail = ICONS[name]
    pen = 'fill="none" stroke="{}" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round"'
    if style == "badge":
        body = (f'<circle cx="12" cy="12" r="12" fill="{accent}"/>'
                f'<g transform="translate(4.8 4.8) scale(.6)" {pen.format("#FFFFFF")}>{base}{detail}</g>')
    elif style in ("tile", "glow"):
        if style == "tile":
            back, stroke = f'<rect width="24" height="24" rx="6" fill="{accent}"/>', "#FFFFFF"
        else:
            back = (f'<circle cx="12" cy="12" r="12" fill="{accent}" fill-opacity=".10"/>'
                    f'<circle cx="12" cy="12" r="9" fill="{accent}" fill-opacity=".14"/>')
            stroke = accent
        body = f'{back}<g transform="translate(4.8 4.8) scale(.6)" {pen.format(stroke)}>{base}{detail}</g>'
    else:
        tint = f'<g fill="{accent}" fill-opacity=".18">{base}</g>' if style == "duotone" else ""
        body = f'{tint}<g {pen.format(color)}>{base}{detail}</g>'
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="512" height="512" viewBox="0 0 24 24">{body}</svg>\n'


def to_png(path):
    out = path.with_suffix(".png")
    if shutil.which("rsvg-convert"):
        subprocess.run(["rsvg-convert", str(path), "-o", str(out)], check=True)
        return True
    try:
        import cairosvg
    except (ImportError, OSError):
        return False
    cairosvg.svg2png(url=str(path), write_to=str(out))
    return True


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("names", nargs="*", help="icons to make (default: all)")
    ap.add_argument("--style", choices=STYLES, default="duotone")
    ap.add_argument("--color", type=hex_color, default="#0F172A")
    ap.add_argument("--accent", type=hex_color, default="#2563EB",
                    help="tint or badge color; badges need a dark enough accent for white lines")
    ap.add_argument("--out", type=pathlib.Path, default=pathlib.Path("icons"))
    args = ap.parse_args()
    unknown = [n for n in args.names if n not in ICONS]
    if unknown:
        ap.error(f"unknown icon(s): {', '.join(unknown)}. Available: {', '.join(ICONS)}")
    args.out.mkdir(parents=True, exist_ok=True)
    missing_png = False
    for name in args.names or ICONS:
        path = args.out / f"{name}.svg"
        path.write_text(svg(name, args.style, args.color, args.accent), encoding="utf-8")
        if not to_png(path):
            missing_png = True
    print(f"Icons written to {args.out}/" + (" (SVG only: install cairosvg or rsvg-convert)" if missing_png else ""))


if __name__ == "__main__":
    main()
