"""Editable Word version of the two-page report. Run after analysis.py.
Usage: python src/build_docx.py --out outputs
"""
import argparse, sys
from pathlib import Path
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.oxml.ns import qn

sys.path.insert(0, str(Path(__file__).parent))
import pandas as pd
from analysis import findings, TRACK, METHOD, FOOT, CONTEXT
from docx.enum.text import WD_BREAK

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
    et = pd.read_csv(a.out / "expansion_test.csv", index_col=0)
    doc = Document()
    sec = doc.sections[0]
    sec.page_width, sec.page_height = Cm(21), Cm(29.7)
    sec.left_margin = sec.right_margin = Cm(1.6); sec.top_margin = sec.bottom_margin = Cm(1.3)

    a_, b_ = pm.index.min(), pm.index.max()
    run(para(doc, 2), "Less overplay, bigger matchups: where the Tour starts from", 17, True, font="Georgia")
    run(para(doc, 1), f"A pre-2028 baseline for OneVision's two aims and the trade-off between them, from "
        f"{a_}-{b_} match data", 10)
    run(para(doc, 8), "Gana Cariappa  |  Independent analysis of public data", 8, color=SOFT)
    for head, lines in findings(pm, fm, et).items():
        run(para(doc, 2), head.upper(), 8, True, ACCENT)
        for ln in lines:
            run(para(doc, 3), ln, 9)

    def chart_table(first):
        t = doc.add_table(rows=2, cols=2)
        for i in range(4):
            cell = t.cell(i // 2, i % 2)
            cell.paragraphs[0].add_run().add_picture(str(a.out / "charts" / f"chart_{first + i}.png"), width=Cm(8.6))

    chart_table(1)
    run(para(doc, 0), FOOT, 6.5, color=SOFT)
    para(doc, 0).add_run().add_break(WD_BREAK.PAGE)

    run(para(doc, 2), "Supporting detail", 17, True, font="Georgia")
    run(para(doc, 8), "Workload, availability and how often the top seeds go deep", 10)
    chart_table(5)
    run(para(doc, 2), "REAL-WORLD CONTEXT BEHIND THE NUMBERS", 8, True, ACCENT)
    for ln in CONTEXT:
        run(para(doc, 1), "–  " + ln, 8.5)
    run(para(doc, 2), "HOW I WOULD TRACK BOTH AIMS FROM 2028", 8, True, ACCENT)
    for ln in TRACK:
        run(para(doc, 1), "–  " + ln, 8.5)
    run(para(doc, 0), FOOT, 6.5, color=SOFT)
    para(doc, 0).add_run().add_break(WD_BREAK.PAGE)

    run(para(doc, 2), "Method and limits", 17, True, font="Georgia")
    run(para(doc, 8), "What the numbers can and cannot say", 10)
    run(para(doc, 2), "LIMITS, FROM FIRST PRINCIPLES", 8, True, ACCENT)
    for ln in METHOD:
        run(para(doc, 1), "–  " + ln, 8.5)
    run(para(doc, 2), "PLAYERS RANKED TOP 5 AT ANY POINT IN THE SEASON WHO MISSED 3+ MASTERS EVENTS", 8, True, ACCENT)
    ab = pd.read_csv(a.out / "top5_masters_absences.csv")
    ab = ab[ab["missed"] >= 3]
    t = doc.add_table(rows=1, cols=5)
    for c, h in zip(t.rows[0].cells, ["Season", "Player", "Best rank", "Missed", "Events missed"]):
        run(c.paragraphs[0], h, 8, True, SOFT)
    for _, r in ab.iterrows():
        cells = t.add_row().cells
        vals = [r["season"], r["player"], r["best_rank"], f"{r['missed']} of {r['events_held']}",
                "All of them" if r["missed"] == r["events_held"] else r["missed_events"]]
        for c, v in zip(cells, vals):
            run(c.paragraphs[0], str(v), 7.5)
    t.autofit = False
    for row in t.rows:
        for c, w in zip(row.cells, (1.3, 3.6, 1.5, 1.5, 10.0)):
            c.width = Cm(w)
            pf = c.paragraphs[0].paragraph_format
            pf.space_after = Pt(0); pf.space_before = Pt(0)
    run(para(doc, 0), "Missed = no main-draw match at that event. Best rank = highest ranking at any match that season. Reasons (injury, travel rules, choice) are not in the data.", 7, color=SOFT)
    run(para(doc, 0), FOOT, 6.5, color=SOFT)
    doc.save(a.out / "onevision_one_pager.docx")


if __name__ == "__main__":
    main()
