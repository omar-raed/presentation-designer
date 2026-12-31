#!/usr/bin/env python3
"""Check a .pptx for common design defects. Exit 1 if problems are found.

Heuristic: overflow is estimated, and contrast is checked only for colors set
directly on the text and its shape or slide background.
"""
import argparse
import math
import re
import sys

from pptx import Presentation
from pptx.enum.dml import MSO_COLOR_TYPE, MSO_FILL
from pptx.enum.shapes import MSO_SHAPE_TYPE

from contrast import ratio

ARABIC = re.compile(r"[\u0600-\u06FF\u0750-\u077F]")


def solid_rgb(fill):
    try:
        if fill.type == MSO_FILL.SOLID and fill.fore_color.type == MSO_COLOR_TYPE.RGB:
            return str(fill.fore_color.rgb)
    except (TypeError, AttributeError):
        pass
    return None


def walk(shapes):
    for shape in shapes:
        if shape.shape_type == MSO_SHAPE_TYPE.GROUP:
            yield from walk(shape.shapes)
        else:
            yield shape


def overflows(shape):
    tf = shape.text_frame
    width = (shape.width - tf.margin_left - tf.margin_right) / 12700
    height = (shape.height - tf.margin_top - tf.margin_bottom) / 12700
    if width <= 0:
        return False
    used = 0
    for p in tf.paragraphs:
        sizes = [r.font.size.pt for r in p.runs if r.font.size]
        size = max(sizes) if sizes else 18
        lines = 1
        if tf.word_wrap is not False:
            lines = max(1, math.ceil(len(p.text) * size * 0.5 / width))
        used += lines * size * 1.2
    return used > height * 1.1


def check(path, min_size):
    prs = Presentation(path)
    issues, titles = [], {}
    for n, slide in enumerate(prs.slides, 1):
        def add(msg):
            issues.append(f"slide {n}: {msg}")

        try:
            background = solid_rgb(slide.background.fill) if not slide.follow_master_background else None
        except (TypeError, AttributeError):
            background = None
        title = slide.shapes.title
        if title is not None and title.has_text_frame and title.text_frame.text.strip():
            key = title.text_frame.text.strip().lower()
            if key in titles:
                add(f"same title as slide {titles[key]}")
            titles.setdefault(key, n)
        boxes = []
        for shape in slide.shapes:
            if (shape.left is not None and
                    (shape.left < 0 or shape.top < 0 or
                     shape.left + shape.width > prs.slide_width + 12700 or
                     shape.top + shape.height > prs.slide_height + 12700)):
                add(f"'{shape.name}' extends past the slide edge")
        for shape in walk(slide.shapes):
            if shape.is_placeholder and shape.has_text_frame and not shape.text_frame.text.strip():
                add(f"empty placeholder '{shape.name}'")
            if not shape.has_text_frame or not shape.text_frame.text.strip():
                continue
            if shape.left is not None:
                boxes.append(shape)
                if overflows(shape):
                    add(f"'{shape.name}' text may overflow its box")
            fill = solid_rgb(shape.fill) if hasattr(shape, "fill") else None
            bg = fill or background
            for p in shape.text_frame.paragraphs:
                if ARABIC.search(p.text) and (p._p.pPr is None or p._p.pPr.get("rtl") != "1"):
                    add(f"'{shape.name}' Arabic paragraph is not set right-to-left")
                for run in p.runs:
                    size = run.font.size.pt if run.font.size else None
                    if size and size < min_size:
                        add(f"'{shape.name}' font {size:g} pt is below {min_size:g} pt")
                    color = run.font.color
                    if bg and color.type == MSO_COLOR_TYPE.RGB:
                        need = 3 if size and (size >= 18 or (size >= 14 and run.font.bold)) else 4.5
                        r = ratio(str(color.rgb), bg)
                        if r < need:
                            add(f"'{shape.name}' contrast {r:.2f}:1, needs {need}:1")
        for i, a in enumerate(boxes):
            for b in boxes[i + 1:]:
                w = min(a.left + a.width, b.left + b.width) - max(a.left, b.left)
                h = min(a.top + a.height, b.top + b.height) - max(a.top, b.top)
                if w > 45720 and h > 45720:
                    add(f"text boxes '{a.name}' and '{b.name}' overlap")
    return list(dict.fromkeys(issues))


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("deck")
    ap.add_argument("--min-size", type=float, default=10, help="smallest allowed font, pt")
    args = ap.parse_args()
    found = check(args.deck, args.min_size)
    print("\n".join(found) if found else "No problems found by automated checks.")
    sys.exit(1 if found else 0)
