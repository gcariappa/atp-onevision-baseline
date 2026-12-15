"""Editable Word version of the one-pager. Run after analysis.py.
Usage: python src/build_docx.py --out outputs
"""
import argparse, sys
from pathlib import Path
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.oxml.ns import qn

sys.path.insert(0, str(Path(__file__).parent))
import pandas as pd
from analysis import findings

INK, ACCENT, SOFT = RGBColor(0x16, 0x23, 0x3b), RGBColor(0x1d, 0x6b, 0x5f), RGBColor(0x4f, 0x5a, 0x6b)


def run(p, text, size=9, bold=False, color=INK, font="Arial"):
    r = p.add_run(text); r.bold = bold; r.font.size = Pt(size); r.font.color.rgb = color
    r.font.name = font; r._element.rPr.rFonts.set(qn("w:eastAsia"), font)
    return r


def para(doc, after=2):
    p = doc.add_paragraph(); p.paragraph_format.space_after = Pt(after); p.paragraph_format.space_before = Pt(0)
    return p


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--out", type=Path, default=Path("outputs")); a = ap.parse_args()
    pm = pd.read_csv(a.out / "player_metrics.csv", index_col=0)
    fm = pd.read_csv(a.out / "fan_metrics.csv", index_col=0)
    doc = Document()
    sec = doc.sections[0]
    sec.page_width, sec.page_height = Cm(21), Cm(29.7)
    sec.left_margin = sec.right_margin = Cm(1.6); sec.top_margin = sec.bottom_margin = Cm(1.3)

    run(para(doc, 2), "Less overplay, bigger matchups: where the Tour starts from", 17, True, font="Georgia")
    run(para(doc, 1), f"A pre-2028 baseline for OneVision's two aims, player welfare and fan engagement, from "
        f"{pm.index.min()}-{pm.index.max()} tour-level match data", 10)
    run(para(doc, 8), "Gana Cariappa  |  Independent analysis of public data", 8, color=SOFT)
    for head, lines in findings(pm, fm).items():
        run(para(doc, 2), head.upper(), 8, True, ACCENT)
        for ln in lines:
            run(para(doc, 3), ln, 9)
    t = doc.add_table(rows=3, cols=2)
    for i in range(6):
        cell = t.cell(i // 2, i % 2)
        cell.paragraphs[0].add_run().add_picture(str(a.out / "charts" / f"chart_{i+1}.png"), width=Cm(8.6))
    run(para(doc, 2), "HOW I WOULD TRACK BOTH AIMS FROM 2028", 8, True, ACCENT)
    for ln in ["Overplay: top-20 entries at 250s in the weeks after an early Masters loss (what the 250 cap targets)",
               "Overplay: minutes on court per top-20 player, a better load measure than match counts",
               "Matchups: top-20 v top-20 matchups and marquee finals per Masters event"]:
        run(para(doc, 1), "–  " + ln, 8.5)
    run(para(doc, 0), "Data: Jeff Sackmann ATP match data (CC BY-NC-SA 4.0). Rankings and seeds at match time; "
        "retirements and walkovers from score text. 2020 (grey) shortened by COVID. Not ATP data.", 6.5, color=SOFT)
    doc.save(a.out / "onevision_one_pager.docx")


if __name__ == "__main__":
    main()
