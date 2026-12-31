#!/usr/bin/env python3
"""Print a .pptx file's theme, layouts, text, tables, chart data and notes."""
import argparse
import pathlib
import re
import zipfile

from pptx import Presentation
from pptx.enum.shapes import MSO_SHAPE_TYPE


def theme(path):
    with zipfile.ZipFile(path) as z:
        names = sorted(n for n in z.namelist() if re.match(r"ppt/theme/theme\d+\.xml$", n))
        if not names:
            return
        xml = z.read(names[0]).decode("utf-8", "replace")
    colors = re.findall(r"<a:(dk1|lt1|dk2|lt2|accent\d)>.*?(?:val|lastClr)=\"([0-9A-F]{6})\"", xml, re.S)
    fonts = re.findall(r"<a:(major|minor)Font>\s*<a:latin typeface=\"([^\"]*)\"", xml)
    print("Theme colors:", ", ".join(f"{k}={v}" for k, v in colors))
    print("Theme fonts:", ", ".join(f"{k}={v}" for k, v in fonts))


def dump(shapes, images, slide_no):
    for shape in shapes:
        if shape.shape_type == MSO_SHAPE_TYPE.GROUP:
            dump(shape.shapes, images, slide_no)
        elif shape.has_text_frame and shape.text_frame.text.strip():
            print(f"- [{shape.name}] {shape.text_frame.text}")
        elif getattr(shape, "has_table", False):
            print(f"- [table {shape.name}]")
            for row in shape.table.rows:
                print("  | " + " | ".join(c.text for c in row.cells))
        elif getattr(shape, "has_chart", False):
            print(f"- [chart {shape.name}]")
            try:
                plot = shape.chart.plots[0]
                print("  categories:", list(plot.categories))
                for p in shape.chart.plots:
                    for s in p.series:
                        print(f"  {s.name}: {list(s.values)}")
            except (ValueError, KeyError, IndexError, NotImplementedError):
                print("  (data not readable; check the rendered slide)")
        elif shape.shape_type == MSO_SHAPE_TYPE.PICTURE:
            print(f"- [picture {shape.name}]")
            if images:
                try:
                    img = shape.image
                except (ValueError, KeyError, AttributeError):
                    continue
                (images / f"slide{slide_no}-{shape.shape_id}.{img.ext}").write_bytes(img.blob)
        else:
            print(f"- [other {shape.name}]")


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("deck")
    ap.add_argument("--images", type=pathlib.Path, help="folder to save pictures into")
    args = ap.parse_args()
    if args.images:
        args.images.mkdir(parents=True, exist_ok=True)
    prs = Presentation(args.deck)
    print(f"Slide size: {prs.slide_width / 914400:.3f} x {prs.slide_height / 914400:.3f} in")
    theme(args.deck)
    print("Layouts:", ", ".join(layout.name for layout in prs.slide_layouts))
    for n, slide in enumerate(prs.slides, 1):
        print(f"\n## Slide {n} ({slide.slide_layout.name})")
        dump(slide.shapes, args.images, n)
        if slide.has_notes_slide and slide.notes_slide.notes_text_frame:
            note = slide.notes_slide.notes_text_frame.text.strip()
            if note:
                print("Notes:", note)
