"""OneVision baseline: less overplay, bigger matchups: where the Tour starts from.

Two lenses on 2015-2024 ATP tour-level singles data:
  * Overplay: top players' workload and availability (part of what OneVision's ranking changes target)
  * Matchups: stars meeting at the business end of Masters 1000 events

Data: Jeff Sackmann's ATP match data (CC BY-NC-SA 4.0), via the public mirror
https://github.com/farhadGithub/tennis-atp-data

Usage:
    python src/analysis.py --data path/to/tennis-atp-data/data/raw
Outputs land in ./outputs (CSV tables, PNG charts, one-page PDF).
"""
import argparse
import textwrap
from pathlib import Path

import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.backends.backend_pdf import PdfPages

TOP = 20
COLS = ["tourney_id", "tourney_name", "tourney_level", "tourney_date", "round",
        "winner_id", "winner_name", "winner_rank", "winner_seed", "loser_id",
        "loser_name", "loser_rank", "loser_seed", "score", "minutes"]
LEVELS = {"G": "Grand Slam", "M": "Masters 1000", "A": "ATP 250/500", "F": "Finals"}
ROUND_ORDER = {"R128": 0, "R64": 1, "R32": 2, "R16": 3, "QF": 4, "SF": 5, "F": 6}

SANS, SERIF = "Liberation Sans", "Liberation Serif"
INK, ACCENT, SOFT, GRID = "#16233b", "#1d6b5f", "#4f5a6b", "#e4e7ec"
COVID = "#aab2bf"
plt.rcParams.update({"font.family": SANS, "font.size": 8, "axes.edgecolor": SOFT,
                     "axes.labelcolor": INK, "xtick.color": INK, "ytick.color": INK})


# ---------- data ----------
def load(data_dir: Path, start: int, end: int) -> pd.DataFrame:
    frames = []
    for y in range(start, end + 1):
        f = data_dir / f"atp_matches_{y}.csv"
        if f.exists():
            frames.append(pd.read_csv(f, usecols=lambda c: c in COLS, low_memory=False))
        else:
            print(f"skip {f.name} (missing)")
    df = pd.concat(frames, ignore_index=True)
    df["season"] = df["tourney_date"].astype(str).str[:4].astype(int)
    name = df["tourney_name"].fillna("")
    df = df[~name.str.contains("NextGen|Next Gen", case=False)].copy()
    name = df["tourney_name"].fillna("")
    df.loc[name.str.contains("Tour Finals|ATP Finals|Masters Cup", case=False), "tourney_level"] = "F"
    df = df[df["tourney_level"].isin(LEVELS)].copy()
    df["score"] = df["score"].fillna("")
    df["ret_wo"] = df["score"].str.contains("RET|W/O")
    df["w_top"] = df["winner_rank"] <= TOP
    df["l_top"] = df["loser_rank"] <= TOP
    for s in ("winner_seed", "loser_seed"):
        df[s] = pd.to_numeric(df[s], errors="coerce")
    return df


# ---------- player lens ----------
def player_metrics(df: pd.DataFrame) -> pd.DataFrame:
    m = df[df["tourney_level"] == "M"]
    g = m.groupby("season")
    events = g["tourney_id"].nunique()
    out = pd.DataFrame({
        "masters_events": events,
        "masters_matches": g.size(),
        "top20_v_top20_per_event": (m["w_top"] & m["l_top"]).groupby(m["season"]).sum() / events,
        "ret_wo_rate_pct": 100 * g["ret_wo"].mean(),
    })
    p = pd.concat([
        df[["season", "tourney_level", "winner_id", "winner_rank"]].set_axis(["season", "lvl", "pid", "rank"], axis=1),
        df[["season", "tourney_level", "loser_id", "loser_rank"]].set_axis(["season", "lvl", "pid", "rank"], axis=1),
    ])
    p = p[p["rank"] <= TOP]
    per = p.groupby(["season", "pid", "lvl"]).size().unstack(fill_value=0)
    out["top20_250_500_matches"] = per.get("A", 0).groupby("season").mean()
    out["top20_total_matches"] = per.sum(axis=1).groupby("season").mean()
    return out.round(2)


# ---------- fan lens ----------
def fan_metrics(df: pd.DataFrame) -> pd.DataFrame:
    m = df[df["tourney_level"] == "M"].copy()
    rows = []
    for season, s in m.groupby("season"):
        finals = s[s["round"] == "F"]
        marquee = ((finals["winner_rank"] <= 10) & (finals["loser_rank"] <= 10)).mean()
        late = s[s["round"] == "QF"]
        qf_players = pd.concat([late[["tourney_id", "winner_rank"]].set_axis(["t", "r"], axis=1),
                                late[["tourney_id", "loser_rank"]].set_axis(["t", "r"], axis=1)])
        top10_in_qf = (qf_players["r"] <= 10).groupby(qf_players["t"]).sum().mean()
        # top-4 seeds who lost the first match they played at the event
        early = 0; seeds = 0
        for _, t in s.groupby("tourney_id"):
            for seed in range(1, 5):
                played = t[(t["winner_seed"] == seed) | (t["loser_seed"] == seed)]
                if played.empty:
                    continue
                seeds += 1
                first = played.assign(o=played["round"].map(ROUND_ORDER)).sort_values("o").iloc[0]
                early += int(first["loser_seed"] == seed)
        rows.append({"season": season,
                     "marquee_final_pct": 100 * marquee,
                     "top10_in_qf_per_event": top10_in_qf,
                     "top4_seed_first_match_loss_pct": 100 * early / seeds if seeds else float("nan")})
    return pd.DataFrame(rows).set_index("season").round(2)


# ---------- charts ----------
def style(ax, title, sub=None):
    ax.set_title(title, loc="left", fontsize=9, color=INK, fontweight="bold", pad=14 if sub else 6)
    if sub:
        ax.text(0, 1.03, sub, transform=ax.transAxes, fontsize=7.5, color=SOFT)
    for s in ["top", "right", "left"]:
        ax.spines[s].set_visible(False)
    ax.tick_params(length=0, labelsize=7)
    ax.grid(axis="y", color=GRID, linewidth=0.6)
    ax.set_axisbelow(True)
    ax.set_xticks([2015, 2018, 2021, 2024])


def tag_axes(ax, tag):
    """Small theme label (Overplay / Matchups) above each chart title."""
    ax.annotate(tag.upper(), xy=(0, 1), xycoords="axes fraction", xytext=(0, 27), textcoords="offset points",
                fontsize=6.5, color=ACCENT, fontweight="bold", va="bottom", ha="left")


def bar(ax, s, title, sub, fmt="{:.0f}"):
    colors = [ACCENT if y != 2020 else COVID for y in s.index]
    ax.bar(s.index, s.values, color=colors, width=0.7)
    for x, v in zip(s.index, s.values):
        ax.text(x, v, fmt.format(v), ha="center", va="bottom", fontsize=6.5, color=INK)
    ax.set_ylim(0, s.max() * 1.2)
    style(ax, title, sub)


def line(ax, s, title, sub, ymin=0, fmt="{:.0f}"):
    ax.plot(s.index, s.values, color=ACCENT, linewidth=1.8, zorder=2)
    for x, v in zip(s.index, s.values):
        ax.scatter([x], [v], color=COVID if x == 2020 else ACCENT, s=12, zorder=3)
        ax.text(x, v + s.max() * 0.05, fmt.format(v), ha="center", va="bottom", fontsize=6.5, color=INK)
    ax.set_ylim(ymin, max(s.max() * 1.3, 1))
    style(ax, title, sub)


def findings(pm, fm):
    b = pm.index.max()
    mu = pm["top20_v_top20_per_event"].drop(2020, errors="ignore")
    lo = pm["top20_250_500_matches"]
    early = lo.loc[[y for y in (2015, 2016, 2017) if y in lo.index]].mean()
    peak_y = lo.loc[lo.index >= 2021].idxmax()
    mq = fm["marquee_final_pct"]
    return {
        "Less overplay? Player workload": [
            f"Top-20 players' 250/500 matches fell from about {early:.0f} a season (2015-17) to "
            f"{lo.loc[2019]:.0f}-{lo.loc[2018]:.0f} (2018-19), then rose to {lo.loc[peak_y]:.0f} in {peak_y} "
            f"and {lo.loc[b]:.0f} in {b}. OneVision's cap on 250 results counting is aimed at part of this load.",
            f"Retirements and walkovers end about {pm['ret_wo_rate_pct'].mean():.0f}% of Masters matches, "
            f"peaking at {pm['ret_wo_rate_pct'].max():.1f}% in {pm['ret_wo_rate_pct'].idxmax()}.",
        ],
        "Bigger matchups? What fans see": [
            f"Top-20 v top-20 matchups per Masters event fell from {mu.max():.0f} ({mu.idxmax()}) to "
            f"{mu.min():.0f} ({mu.idxmin()}) and have recovered only to {mu.loc[mu.index >= b-2].mean():.0f}.",
            f"{mq.loc[mq.index >= b-2].mean():.0f}% of Masters finals in {b-2}-{b} were top-10 v top-10, "
            f"vs {mq.loc[mq.index <= pm.index.min()+2].mean():.0f}% in {pm.index.min()}-{pm.index.min()+2}.",
        ],
    }


def one_pager(pm, fm, out: Path):
    fig = plt.figure(figsize=(8.27, 11.69))
    L = 0.08
    fig.text(L, 0.952, "Less overplay, bigger matchups: where the Tour starts from", fontsize=19,
             family=SERIF, fontweight="bold", color=INK)
    fig.text(L, 0.93, f"A pre-2028 baseline for OneVision's two aims, player welfare and fan engagement, from "
             f"{pm.index.min()}-{pm.index.max()} tour-level match data", fontsize=9.5, color=INK)
    fig.text(L, 0.913, "Gana Cariappa  |  Independent analysis of public data", fontsize=7.5, color=SOFT)
    fig.add_artist(plt.Line2D([L, 1 - L], [0.903, 0.903], color=INK, linewidth=0.8))

    y = 0.885
    for head, lines in findings(pm, fm).items():
        fig.text(L, y, head.upper(), fontsize=7.5, color=ACCENT, fontweight="bold")
        y -= 0.004
        for ln in lines:
            for i, part in enumerate(textwrap.wrap(ln, 108)):
                y -= 0.0145
                fig.text(L, y, part, fontsize=8.5, color=INK)
            y -= 0.006
        y -= 0.016

    grid = [
        ("Overplay", lambda ax: bar(ax, pm["top20_250_500_matches"], "250/500 matches per top-20 player",
                                   "Average per season, while ranked top 20")),
        ("Overplay", lambda ax: line(ax, pm["ret_wo_rate_pct"], "Masters matches ending early",
                                    "Retirement or walkover, % of matches", fmt="{:.1f}")),
        ("Matchups", lambda ax: bar(ax, pm["top20_v_top20_per_event"], "Top-20 v top-20 matchups",
                                "Per Masters 1000 event")),
        ("Matchups", lambda ax: bar(ax, fm["marquee_final_pct"], "Marquee Masters finals",
                                "Top-10 v top-10, % of finals")),
        ("Matchups", lambda ax: bar(ax, fm["top10_in_qf_per_event"], "Top-10 players in quarter-finals",
                                "Average per Masters event", "{:.1f}")),
        ("Matchups", lambda ax: line(ax, fm["top4_seed_first_match_loss_pct"], "Top-4 seeds out in first match",
                                 "% of top-4 seeds at Masters events")),
    ]
    w, h = 0.39, 0.14
    for i, (tag, draw) in enumerate(grid):
        r, c = divmod(i, 2)
        ax = fig.add_axes([L + c * (w + 0.06), 0.58 - r * (h + 0.075), w, h])
        draw(ax); tag_axes(ax, tag)

    fig.text(L, 0.10, "HOW I WOULD TRACK BOTH AIMS FROM 2028", fontsize=7.5, color=ACCENT, fontweight="bold")
    track = ["Overplay: top-20 entries at 250s in the weeks after an early Masters loss (what the 250 cap targets)",
             "Overplay: minutes on court per top-20 player, a better load measure than match counts",
             "Matchups: top-20 v top-20 matchups and marquee finals per Masters event"]
    yy = 0.085
    for t in track:
        fig.text(L, yy, "–  " + t, fontsize=8, color=INK)
        yy -= 0.014
    fig.text(L, 0.025, "Data: Jeff Sackmann ATP match data (CC BY-NC-SA 4.0). Rankings and seeds at match time; "
             "retirements and walkovers from score text. 2020 (grey) shortened by COVID. Not ATP data.",
             fontsize=6, color=SOFT)
    with PdfPages(out / "onevision_one_pager.pdf") as pdf:
        pdf.savefig(fig)
    fig.savefig(out / "onevision_one_pager.png", dpi=150)
    # individual charts for the editable Word version
    charts_dir = out / "charts"; charts_dir.mkdir(exist_ok=True)
    for i, (tag, draw) in enumerate(grid):
        f, ax = plt.subplots(figsize=(3.6, 2.05))
        draw(ax); tag_axes(ax, tag); f.tight_layout(); f.savefig(charts_dir / f"chart_{i+1}.png", dpi=220); plt.close(f)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--data", required=True, type=Path)
    ap.add_argument("--start", type=int, default=2015)
    ap.add_argument("--end", type=int, default=2024)
    ap.add_argument("--out", type=Path, default=Path("outputs"))
    a = ap.parse_args()
    a.out.mkdir(exist_ok=True)
    df = load(a.data, a.start, a.end)
    pm, fm = player_metrics(df), fan_metrics(df)
    pm.to_csv(a.out / "player_metrics.csv")
    fm.to_csv(a.out / "fan_metrics.csv")
    one_pager(pm, fm, a.out)
    for k, v in findings(pm, fm).items():
        for ln in v:
            print(f"[{k}] {ln}")


if __name__ == "__main__":
    main()
