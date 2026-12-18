"""Days on site at Masters events for top-20 players (follow-up to the match-count baseline).

Match counts miss time at a tournament: since 2023, 7 of 9 Masters events run about 12 days instead of
about 7-8. The source data has no match dates, only the event start and the round, so this script
estimates the day of each round from a typical schedule and counts days from the event's first day to
the player's last match.

Assumptions (stated so they can be challenged):
- 96-player events run 12 days: R128 days 1-2, R64 days 3-4, R32 days 5-6, R16 day 7, QF days 8-9,
  SF day 10-11, F day 12.
- 48/56-player events run 8 days: R64 days 1-2, R32 days 3-4, R16 day 5, QF day 6, SF day 7, F day 8.
- Days before the event (arrival, practice) are not counted, so these are lower bounds. Players who
  lose leave; deep runs stay longest.

Usage: python3 src/days_on_site.py --data <path to Sackmann-format CSVs>
"""
import argparse
import sys
from pathlib import Path

import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

sys.path.insert(0, str(Path(__file__).parent))
import analysis as a  # noqa: E402

DAY96 = {"R128": 1.5, "R64": 3.5, "R32": 5.5, "R16": 7, "QF": 8.5, "SF": 10.5, "F": 12}
DAY56 = {"R64": 1.5, "R32": 3.5, "R16": 5, "QF": 6, "SF": 7, "F": 8}
ORDER = {"R128": 0, "R64": 1, "R32": 2, "R16": 3, "QF": 4, "SF": 5, "F": 6}
PRE, POST = (2015, 2019), (2023, 2024)


def days_table(df: pd.DataFrame) -> pd.DataFrame:
    m = df[df["tourney_level"] == "M"].copy()
    big = m.groupby("tourney_id").size() > 90          # 96-player draw
    m["big"] = m["tourney_id"].map(big)
    rows = pd.concat([
        m[["season", "tourney_id", "big", "round", "winner_id", "winner_rank", "minutes"]].set_axis(
            ["season", "t", "big", "round", "pid", "rank", "minutes"], axis=1).assign(won=True),
        m[["season", "tourney_id", "big", "round", "loser_id", "loser_rank", "minutes"]].set_axis(
            ["season", "t", "big", "round", "pid", "rank", "minutes"], axis=1).assign(won=False),
    ])
    rows["o"] = rows["round"].map(ORDER)
    last = rows.sort_values("o").groupby(["season", "t", "pid"]).agg(
        big=("big", "first"), rnd=("round", "last"), won_last=("won", "last"),
        n=("round", "size"), rank=("rank", "min"), minutes=("minutes", "sum"))
    last = last[last["rank"] <= a.TOP].reset_index()
    last["days"] = [(DAY96 if b else DAY56).get(r) for b, r in zip(last["big"], last["rnd"])]
    last["event_days"] = last["big"].map({True: 12, False: 8})
    per = last.groupby(["season", "pid"]).agg(days=("days", "sum"), matches=("n", "sum"),
                                              event_days=("event_days", "sum"), entries=("t", "size"))
    # same player base as the main analysis: anyone ranked top 20 in at least one match that season,
    # at any level (players who skipped every Masters count as zero)
    base = pd.concat([df[["season", "winner_id", "winner_rank"]].set_axis(["season", "pid", "rank"], axis=1),
                      df[["season", "loser_id", "loser_rank"]].set_axis(["season", "pid", "rank"], axis=1)])
    base = base[base["rank"] <= a.TOP][["season", "pid"]].drop_duplicates()
    players = base.groupby("season").size()
    out = per.groupby("season").sum().div(players, axis=0)
    out["days_per_match"] = per.groupby("season")["days"].sum() / per.groupby("season")["matches"].sum()
    # Tom's "days off but not really days off": days at the event without a match
    out["days_without_match"] = out["days"] - out["matches"]
    return out.round(2)


def chart(t: pd.DataFrame, out: Path):
    fig, ax = plt.subplots(figsize=(5.2, 3.0), dpi=200)
    covid = [y == 2020 for y in t.index]
    ax.bar(t.index, t["matches"], width=0.7, color=["#d3d8df" if c else a.LIGHT for c in covid],
           label="Match days")
    ax.bar(t.index, t["days_without_match"], bottom=t["matches"], width=0.7,
           color=[a.COVID if c else a.ACCENT for c in covid], label="Days on site without a match")
    ax.text(2020, -2.2, "2020: COVID", ha="center", va="top", fontsize=5.5, color=a.SOFT)
    for x, mt, off in zip(t.index, t["matches"], t["days_without_match"]):
        ax.text(x, mt + off / 2, f"{off:.0f}", ha="center", va="center", fontsize=6.5, color="white")
        ax.text(x, mt / 2, f"{mt:.0f}", ha="center", va="center", fontsize=6.5, color="black")
    ax.set_ylim(0, t["days"].max() * 1.3)
    a.style(ax, "Masters days on site without a match, per top-20 player",
            "Per season; estimated from the round reached")
    a.mark_expansion(ax)
    ax.legend(frameon=False, fontsize=6.5, loc="upper left", bbox_to_anchor=(0, 0.98))
    fig.tight_layout()
    fig.savefig(out)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--data", type=Path, required=True)
    args = ap.parse_args()
    df = a.load(args.data, 2015, 2024)
    t = days_table(df)
    root = Path(__file__).resolve().parent.parent
    t.to_csv(root / "outputs" / "days_on_site.csv")
    chart(t, root / "outputs" / "charts" / "chart_days_on_site.png")
    pre, post = t.loc[PRE[0]:PRE[1]].mean(), t.loc[POST[0]:POST[1]].mean()
    print(t.to_string())
    print("2015-19:", pre.round(2).to_dict())
    print("2023-24:", post.round(2).to_dict())


if __name__ == "__main__":
    main()
