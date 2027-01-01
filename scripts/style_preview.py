#!/usr/bin/env python3
"""Make one sample slide per style so the user can choose.

style_preview.py --title "..." --points "A|B|C" [--lang ar] [--styles minimal,data] [--out preview.pptx]
Body text is the user's points; numbers on the data slide are marked samples.
"""
import argparse
import json
import pathlib
import tempfile

from pptx import Presentation
from pptx.chart.data import CategoryChartData
from pptx.dml.color import RGBColor
from pptx.enum.chart import XL_CHART_TYPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.oxml.ns import qn
from pptx.util import Inches, Pt

import make_icons

STYLES = json.loads((pathlib.Path(__file__).parent.parent / "references" / "styles.json").read_text(encoding="utf-8"))
ICON_NAMES = ("target", "shield", "growth")
W, H = 10, 5.625


def rgb(value):
    return RGBColor.from_string(value)


class Slide:
    def __init__(self, prs, style, rtl, tmp):
        self.s, self.st, self.rtl, self.tmp = prs.slides.add_slide(prs.slide_layouts[6]), style, rtl, tmp
        fill = self.s.background.fill
        fill.solid()
        fill.fore_color.rgb = rgb(style["bg"])

    def x(self, x, w):
        return Inches(W - x - w if self.rtl else x)

    def box(self, x, y, w, h, color, shape=1):
        b = self.s.shapes.add_shape(shape, self.x(x, w), Inches(y), Inches(w), Inches(h))
        b.fill.solid()
        b.fill.fore_color.rgb = rgb(color)
        b.line.fill.background()
        b.shadow.inherit = False
        style_ref = b._element.find(qn("p:style"))  # theme style adds shadows in some renderers
        if style_ref is not None:
            b._element.remove(style_ref)
        return b

    def text(self, value, x, y, w, h, size, color=None, bold=False, heading=False, anchor=MSO_ANCHOR.TOP):
        tf = self.s.shapes.add_textbox(self.x(x, w), Inches(y), Inches(w), Inches(h)).text_frame
        tf.word_wrap = True
        tf.vertical_anchor = anchor
        p = tf.paragraphs[0]
        p.alignment = PP_ALIGN.RIGHT if self.rtl else PP_ALIGN.LEFT
        if self.rtl:
            p._p.get_or_add_pPr().set("rtl", "1")
        run = p.add_run()
        run.text = value
        f = run.font
        f.size, f.bold, f.color.rgb = Pt(size), bold, rgb(color or self.st["text"])
        f.name = self.st["font"] if heading else self.st.get("font_body", self.st["font"])
        if self.rtl:
            rpr = run._r.get_or_add_rPr()
            rpr.set("lang", "ar-EG")
            cs = rpr.makeelement(qn("a:cs"), {"typeface": self.st["font_ar"]})
            rpr.find(qn("a:latin")).addnext(cs)

    def icon(self, i, x, y, size=0.55):
        name = ICON_NAMES[i % len(ICON_NAMES)]
        path = self.tmp / f"{name}-{self.st['icons']}-{self.st['accent']}.svg"
        path.write_text(make_icons.svg(name, self.st["icons"], "#" + self.st["title"], "#" + self.st["accent"]), encoding="utf-8")
        if make_icons.to_png(path):
            self.s.shapes.add_picture(str(path.with_suffix(".png")), self.x(x, size), Inches(y), Inches(size), Inches(size))


def title_bar(s, title, y=0.4, size=28):
    s.text(title, 0.6, y, 8.8, 0.8, size, s.st["title"], bold=True, heading=True)


def minimal(s, title, points):
    s.box(0.25, 0.5, 0.06, 0.65, s.st["accent"])
    title_bar(s, title)
    for i, point in enumerate(points):
        x = 0.6 + i * 3.0
        s.box(x, 2.0, 2.7, 0.015, s.st["line"])
        s.icon(i, x, 2.3)
        s.text(point, x, 3.1, 2.7, 1.4, 16)


def consulting(s, title, points):
    title_bar(s, title, size=26)
    s.box(0.6, 1.3, 8.8, 0.02, s.st["title"])
    for i, point in enumerate(points):
        y = 1.65 + i * 1.1
        s.box(0.6, y, 8.8, 0.9, s.st["card"])
        s.text(f"0{i + 1}", 0.8, y, 0.8, 0.9, 24, s.st["accent"], True, True, MSO_ANCHOR.MIDDLE)
        s.icon(i, 1.75, y + 0.2, 0.5)
        s.text(point, 2.5, y, 6.7, 0.9, 16, anchor=MSO_ANCHOR.MIDDLE)


def bento(s, title, points):
    title_bar(s, title)
    for i, (x, y, w, h) in enumerate([(0.6, 1.45, 4.3, 3.65), (5.1, 1.45, 4.3, 1.75), (5.1, 3.35, 4.3, 1.75)]):
        s.box(x, y, w, h, s.st["card"], shape=5).adjustments[0] = 0.08
        s.icon(i, x + 0.25, y + 0.25)
        s.text(points[i], x + 0.2, y + h - 0.85, w - 0.4, 0.7, 16, bold=True)


def data(s, title, points):
    title_bar(s, title, size=26)
    for i, point in enumerate(points):
        x = 0.6 + i * 3.0
        s.box(x, 1.35, 2.8, 1.45, s.st["card"])
        s.icon(i, x + 2.15, 1.5, 0.45)
        s.text("00%", x + 0.15, 1.45, 1.8, 0.6, 30, s.st["accent"], True, True)
        s.text(point, x + 0.15, 2.1, 2.5, 0.65, 13)
    chart = CategoryChartData()
    chart.categories = ["Q1", "Q2", "Q3", "Q4"]
    chart.add_series("Sample", (3, 4, 5, 6))
    gf = s.s.shapes.add_chart(XL_CHART_TYPE.COLUMN_CLUSTERED, s.x(0.6, 8.8), Inches(3.0), Inches(8.8), Inches(2.0), chart)
    c = gf.chart
    c.has_legend = c.has_title = False
    c.value_axis.visible = False
    c.value_axis.has_major_gridlines = False
    c.value_axis.minimum_scale = 0
    c.category_axis.tick_labels.font.color.rgb = rgb(s.st["text"])
    c.category_axis.tick_labels.font.size = Pt(11)
    c.category_axis.reverse_order = s.rtl
    fill = c.plots[0].series[0].format.fill
    fill.solid()
    fill.fore_color.rgb = rgb(s.st["accent"])
    s.text("بيانات توضيحية فقط" if s.rtl else "Sample data only", 0.6, 5.1, 4, 0.35, 10)


def keynote(s, title, points):
    s.text(title, 0.6, 0.6, 8.8, 1.6, 40, s.st["title"], True, True, MSO_ANCHOR.BOTTOM)
    s.box(0.6, 2.45, 1.2, 0.07, s.st["accent"])
    for i, point in enumerate(points):
        x = 0.6 + i * 3.0
        s.box(x, 3.0, 2.8, 2.1, s.st["card"])
        s.icon(i, x + 0.2, 3.2, 0.65)
        s.text(point, x + 0.15, 4.05, 2.5, 0.95, 15)


LAYOUTS = {"minimal": minimal, "consulting": consulting, "bento": bento, "data": data, "keynote": keynote}


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--title", required=True)
    ap.add_argument("--points", required=True, help="exactly 3 short points separated by |")
    ap.add_argument("--lang", choices=("en", "ar"), default="en")
    ap.add_argument("--styles", default=",".join(LAYOUTS))
    ap.add_argument("--out", default="preview.pptx")
    args = ap.parse_args()
    points = [p.strip() for p in args.points.split("|")]
    keys = [k.strip() for k in args.styles.split(",")]
    if len(points) != 3:
        ap.error("--points needs exactly 3 items")
    if set(keys) - set(LAYOUTS):
        ap.error(f"styles must be from: {', '.join(LAYOUTS)}")
    prs = Presentation()
    prs.slide_width, prs.slide_height = Inches(W), Inches(H)
    with tempfile.TemporaryDirectory() as tmp:
        for key in keys:
            LAYOUTS[key](Slide(prs, STYLES[key], args.lang == "ar", pathlib.Path(tmp)), args.title, points)
        prs.save(args.out)
    for n, key in enumerate(keys, 1):
        st = STYLES[key]
        print(f"{n}. {st['name']}: {st['best_ar' if args.lang == 'ar' else 'best']} | "
              f"{st['font_ar' if args.lang == 'ar' else 'font']} | {st['icons']} icons")


if __name__ == "__main__":
    main()
