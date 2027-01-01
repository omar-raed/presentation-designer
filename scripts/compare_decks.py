#!/usr/bin/env python3
"""Prove a restyle kept the content: compare_decks.py original.pptx restyled.pptx

Per slide: visible text, table/chart/SmartArt content, speaker notes, and
original pictures (same file, same crop, same proportions). Exit 1 on changes.
Text drawn by a layout or master is not compared; look at the rendered slides.
"""
import argparse
import hashlib
import re
import sys
from collections import Counter

from pptx import Presentation
from pptx.oxml.ns import qn

C_V = "{http://schemas.openxmlformats.org/drawingml/2006/chart}v"


def clean(text):
    return " ".join(text.split())


def hidden(element):
    for node in [element, *element.iterancestors()]:
        for child in node:
            props = child.find(qn("p:cNvPr"))
            if props is not None and props.get("hidden") in ("1", "true"):
                return True
    return False


def paragraphs(root):
    for p in root.iter(qn("a:p")):
        if hidden(p):
            continue
        parts = []
        for node in p.iter(qn("a:t"), qn("a:br")):
            if node.getparent().tag != qn("a:fld"):  # slide numbers, dates
                parts.append(node.text or " ")
        text = clean("".join(parts))
        if text:
            yield text


def content(slide):
    text = Counter(paragraphs(slide._element))
    for rel in slide.part.rels.values():
        if rel.is_external:
            continue
        kind = rel.reltype.rsplit("/", 1)[-1]
        if kind in ("chart", "diagramData"):
            part = rel.target_part
            root = getattr(part, "_element", None)
            if root is None:
                from lxml import etree
                root = etree.fromstring(part.blob)
            text.update(paragraphs(root))
            text.update(f"chart value: {clean(v.text or '')}" for v in root.iter(C_V))
    notes = []
    if slide.has_notes_slide and slide.notes_slide.notes_text_frame:
        notes = [clean(x) for x in slide.notes_slide.notes_text_frame.text.split("\n") if clean(x)]
    return text, notes


def pictures(slide, prs):
    """Count pictures by (file hash, crop, proportions), including layout and master art."""
    found = Counter()
    for source in (slide, slide.slide_layout, slide.slide_layout.slide_master):
        for blip in source._element.iter(qn("a:blip")):
            rid = blip.get(qn("r:embed"))
            if not rid or hidden(blip):
                continue
            digest = hashlib.sha256(source.part.related_part(rid).blob).hexdigest()[:10]
            fill = blip.getparent()
            crop = fill.find(qn("a:srcRect"))
            crop = tuple(int(crop.get(k, 0)) // 1000 for k in "ltrb") if crop is not None else (0, 0, 0, 0)
            ext = fill.getparent().find(f"{qn('p:spPr')}/{qn('a:xfrm')}/{qn('a:ext')}")
            shape = round(int(ext.get("cx")) / max(int(ext.get("cy")), 1), 1) if ext is not None else None
            found[(digest, crop, shape)] += 1
    return found


def compare(before, after, allow_numbers=False):
    a, b = Presentation(before), Presentation(after)
    problems = []
    if len(a.slides) != len(b.slides):
        problems.append(f"slide count changed: {len(a.slides)} -> {len(b.slides)}")
    for n, (old, new) in enumerate(zip(a.slides, b.slides), 1):
        (old_text, old_notes), (new_text, new_notes) = content(old), content(new)
        for t in (old_text - new_text):
            problems.append(f"slide {n}: text missing or changed: {t!r}")
        for t in (new_text - old_text):
            if not (allow_numbers and re.fullmatch(r"\d{1,2}", t)):
                problems.append(f"slide {n}: text added: {t!r}")
        if old_notes != new_notes:
            problems.append(f"slide {n}: speaker notes changed")
        old_pics, new_pics = pictures(old, a), pictures(new, b)
        available = Counter(new_pics)
        for (digest, crop, shape), count in old_pics.items():
            for _ in range(count):
                match = next((k for k, v in available.items() if v and k[0] == digest and k[1] == crop
                              and (shape is None or k[2] is None or abs(k[2] - shape) <= 0.1)), None)
                if match:
                    available[match] -= 1
                else:
                    problems.append(f"slide {n}: a picture is missing, replaced, re-cropped or stretched ({digest})")
    return problems


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("original")
    ap.add_argument("restyled")
    ap.add_argument("--allow-numbers", action="store_true", help="permit added 1-2 digit step numbers")
    args = ap.parse_args()
    found = compare(args.original, args.restyled, args.allow_numbers)
    print("\n".join(found) if found else "Content preserved: text, data, notes and original pictures match.")
    sys.exit(1 if found else 0)
