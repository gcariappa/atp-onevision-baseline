"""OneVision baseline: less overplay, bigger matchups: where the Tour starts from.

Three lenses on 2015-2024 ATP tour-level singles data:
  * Overplay: top players' workload and availability (part of what OneVision's ranking changes target)
  * Matchups: stars meeting at the business end of Masters 1000 events
  * Trade-off: the 2023 Masters expansion added load at the top and main-draw places for players ranked 51-100

Data: Jeff Sackmann's ATP match data (CC BY-NC-SA 4.0), via the public mirror
https://github.com/farhadGithub/tennis-atp-data

Usage:
    python src/analysis.py --data path/to/tennis-atp-data/data/raw
Outputs land in ./outputs (CSV tables, PNG charts, two-page PDF).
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
# ATP 500 events in 2015-2024 (names as in the source data); Astana was a 500 in 2022 only
FIVE_HUNDREDS = {"Rotterdam", "Rio De Janeiro", "Dubai", "Acapulco", "Barcelona", "Queen's Club", "Halle",
                 "Hamburg", "Washington", "Beijing", "Tokyo", "Vienna", "Basel"}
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
    # split the source's single "A" level into 500s, 250s and team events (team cups are not 250/500 events)
    name = df["tourney_name"].fillna("")
    team = name.str.contains("Laver Cup|ATP Cup|United Cup", case=False)
    is500 = name.isin(FIVE_HUNDREDS) | ((name == "Astana") & (df["season"] == 2022))
    df["cat"] = df["tourney_level"]
    df.loc[df["tourney_level"].eq("A") & team, "cat"] = "T"
    df.loc[df["tourney_level"].eq("A") & ~team & is500, "cat"] = "500"
    df.loc[df["tourney_level"].eq("A") & ~team & ~is500, "cat"] = "250"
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
        df[["season", "cat", "winner_id", "winner_rank"]].set_axis(["season", "lvl", "pid", "rank"], axis=1),
        df[["season", "cat", "loser_id", "loser_rank"]].set_axis(["season", "lvl", "pid", "rank"], axis=1),
    ])
    p = p[p["rank"] <= TOP]
    per = p.groupby(["season", "pid", "lvl"]).size().unstack(fill_value=0)
    out["top20_250_500_matches"] = (per.get("500", 0) + per.get("250", 0)).groupby("season").mean()
    out["top20_250_matches"] = per.get("250", 0).groupby("season").mean()
    out["top20_team_matches"] = per.get("T", 0).groupby("season").mean()
    out["top20_masters_matches"] = per.get("M", 0).groupby("season").mean()
    out["top20_slam_matches"] = per.get("G", 0).groupby("season").mean()
    out["top20_finals_matches"] = per.get("F", 0).groupby("season").mean()
    out["top20_total_matches"] = per.sum(axis=1).groupby("season").mean()
    # the other side of the Masters expansion: main-draw places for players ranked 51-100
    e = pd.concat([
        m[["season", "tourney_id", "winner_id", "winner_rank"]].set_axis(["season", "t", "pid", "rank"], axis=1),
        m[["season", "tourney_id", "loser_id", "loser_rank"]].set_axis(["season", "t", "pid", "rank"], axis=1),
    ]).sort_values("rank").drop_duplicates(["t", "pid"])
    mid = e[(e["rank"] > 50) & (e["rank"] <= 100)]
    out["masters_entries_rank51_100"] = mid.groupby("season").size()
    out["masters_places_rank51_100_per_event"] = out["masters_entries_rank51_100"] / events
    out["draw96_events"] = (m.groupby(["season", "tourney_id"]).size() > 90).groupby("season").sum()
    # decompose top-20 Masters load: events entered x matches per event
    t20 = entries_top20(m)
    out["top20_masters_entries_per_player"] = t20.groupby(["season", "pid"]).size().groupby("season").mean()
    out["top20_matches_per_masters_entry"] = t20.groupby("season")["n"].mean()
    return out.round(2)


EXPANDED = ("Madrid Masters", "Rome Masters", "Shanghai Masters")  # moved to 96-player draws in 2023
ALWAYS96 = ("Indian Wells Masters", "Miami Masters")


def entries_top20(m: pd.DataFrame) -> pd.DataFrame:
    """One row per top-20 player per Masters event: matches played there (n)."""
    e = pd.concat([
        m[["season", "tourney_name", "tourney_id", "winner_id", "winner_rank"]].set_axis(
            ["season", "event", "t", "pid", "rank"], axis=1),
        m[["season", "tourney_name", "tourney_id", "loser_id", "loser_rank"]].set_axis(
            ["season", "event", "t", "pid", "rank"], axis=1),
    ])
    n = e.groupby(["season", "event", "t", "pid"]).agg(n=("rank", "size"), rank=("rank", "min")).reset_index()
    return n[n["rank"] <= TOP]


def absences(df: pd.DataFrame, top: int = 5) -> pd.DataFrame:
    """Masters events missed by players ranked top 5 at any point in the season (context for the averages).
    'Missed' = no main-draw match at that event (qualifying and pre-event withdrawals look the same)."""
    m = df[df["tourney_level"] == "M"]
    a = pd.concat([df[["season", "winner_name", "winner_rank"]].set_axis(["season", "player", "rank"], axis=1),
                   df[["season", "loser_name", "loser_rank"]].set_axis(["season", "player", "rank"], axis=1)])
    best = a.groupby(["season", "player"])["rank"].min()
    played = pd.concat([m[["season", "tourney_name", "winner_name"]].set_axis(["season", "event", "player"], axis=1),
                        m[["season", "tourney_name", "loser_name"]].set_axis(["season", "event", "player"], axis=1)])
    rows = []
    for season, events in m.groupby("season")["tourney_name"].unique().items():
        for player in best.loc[season][best.loc[season] <= top].index:
            got = set(played[(played["season"] == season) & (played["player"] == player)]["event"])
            missed = sorted(e.replace(" Masters", "") for e in set(events) - got)
            rows.append({"season": season, "player": player, "best_rank": int(best.loc[(season, player)]),
                         "events_held": len(events),
                         "missed": len(missed), "missed_events": ", ".join(missed)})
    return pd.DataFrame(rows).sort_values(["season", "missed", "best_rank"], ascending=[True, False, True])


def cap_test(df: pd.DataFrame, caps=(2, 3, 4)) -> pd.DataFrame:
    """Replay a cap on counting 250 results. For each top-20 player-season, the 250 events beyond the cap are the
    ones with the fewest matches (a proxy for the lowest-scoring results, which a 'best N' cap would drop).
    Returns, per season and cap: share of top-20 players over the cap, and matches that would earn no points."""
    a = df[df["cat"] == "250"]
    e = pd.concat([
        a[["season", "tourney_id", "winner_id", "winner_rank"]].set_axis(["season", "t", "pid", "rank"], axis=1),
        a[["season", "tourney_id", "loser_id", "loser_rank"]].set_axis(["season", "t", "pid", "rank"], axis=1),
    ])
    ev = e.groupby(["season", "pid", "t"]).agg(n=("rank", "size"), rank=("rank", "min")).reset_index()
    ev = ev[ev["rank"] <= TOP]
    players = pd.concat([df[["season", "winner_id", "winner_rank"]].set_axis(["season", "pid", "rank"], axis=1),
                         df[["season", "loser_id", "loser_rank"]].set_axis(["season", "pid", "rank"], axis=1)])
    n_players = players[players["rank"] <= TOP].groupby("season")["pid"].nunique()
    rows = []
    for (season, pid), g in ev.groupby(["season", "pid"]):
        n = g["n"].sort_values(ascending=False).tolist()
        for cap in caps:
            rows.append({"season": season, "pid": pid, "cap": cap, "events": len(n),
                         "over": int(len(n) > cap), "lost_matches": sum(n[cap:])})
    r = pd.DataFrame(rows)
    out = r.groupby(["season", "cap"]).agg(players_over=("over", "sum"), lost_matches=("lost_matches", "sum"),
                                           events_250=("events", "sum")).reset_index()
    out["top20_players"] = out["season"].map(n_players)
    out["pct_players_over"] = (100 * out["players_over"] / out["top20_players"]).round(0)
    out["lost_matches_per_player"] = (out["lost_matches"] / out["top20_players"]).round(1)
    return out


def expansion_test(df: pd.DataFrame) -> pd.DataFrame:
    """Expansion or a generation that wins more? Compare top-20 matches per event at the events that
    expanded in 2023 with events whose draw did not change, before and after (difference-in-differences)."""
    m = df[(df["tourney_level"] == "M") & (df["season"].between(*PRE) | df["season"].between(*POST))]
    t = entries_top20(m)
    t = t[~t["event"].isin(ALWAYS96)]
    t["group"] = t["event"].isin(EXPANDED).map({True: "expanded", False: "unchanged"})
    t["period"] = (t["season"] >= 2023).map({True: "after", False: "before"})  # 2015-19 v 2023-24
    out = t.pivot_table(index="group", columns="period", values="n", aggfunc="mean")[["before", "after"]]
    out["change"] = out["after"] - out["before"]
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


LIGHT = "#8fbcb3"
EXPANSION = 2022.5  # Madrid, Rome and Shanghai moved to 96-player draws in 2023


def mark_expansion(ax, label=True):
    ax.axvline(EXPANSION, color=SOFT, linestyle="--", linewidth=0.8, zorder=1)
    if label:
        ax.text(EXPANSION - 0.15, ax.get_ylim()[1] * 0.97, "Masters\nexpansion", ha="right", va="top",
                fontsize=6, color=SOFT)


def stacked(ax, pm, title, sub):
    parts = [("Masters 1000", pm["top20_masters_matches"], ACCENT),
             ("Grand Slams", pm["top20_slam_matches"], INK),
             ("Other tour events", pm["top20_250_500_matches"] + pm["top20_finals_matches"]
              + pm["top20_team_matches"], LIGHT)]
    bottom = pd.Series(0.0, index=pm.index)
    for name, vals, c in parts:
        bars = ax.bar(pm.index, vals, bottom=bottom, color=c, width=0.7, label=name, zorder=2)
        for x, b in zip(pm.index, bars):
            if x == 2020:
                b.set_alpha(0.4)
        for x, v, b0 in zip(pm.index, vals, bottom):
            if v >= 3:  # label every segment big enough to hold a number
                ax.text(x, b0 + v / 2, f"{v:.0f}", ha="center", va="center", fontsize=6,
                        color=INK if c == LIGHT else "white", zorder=3)
        bottom = bottom + vals
    for x, v in zip(pm.index, bottom):
        ax.text(x, v, f"{v:.0f}", ha="center", va="bottom", fontsize=6.5, color=INK)
    ax.set_ylim(0, bottom.max() * 1.38)
    ax.legend(loc="upper left", ncol=3, fontsize=6, frameon=False, handlelength=1, columnspacing=1,
              borderaxespad=0.1)
    style(ax, title, sub)
    mark_expansion(ax, label=False)


PRE, POST = (2015, 2019), (2023, 2024)  # pre-COVID with all nine Masters held v after the 2023 expansion


def findings(pm, fm, et):
    """Every before/after comparison uses the same windows: 2015-19 v 2023-24."""
    pre = lambda s: s.loc[PRE[0]:PRE[1]].mean()
    post = lambda s: s.loc[POST[0]:POST[1]].mean()
    tot, ent = pm["top20_total_matches"], pm["top20_masters_entries_per_player"]
    per, lo = pm["top20_matches_per_masters_entry"], pm["top20_250_500_matches"]
    rw, mu = pm["ret_wo_rate_pct"], pm["top20_v_top20_per_event"]
    mq, acc = fm["marquee_final_pct"], pm["masters_places_rank51_100_per_event"]
    did = et.loc["expanded", "change"] - et.loc["unchanged", "change"]
    w = "2015-19 v 2023-24"
    return {
        "Less overplay? Player workload": [
            f"Comparing {w}: top-20 players' tour-level matches went from about {pre(tot):.0f} to {post(tot):.0f} "
            f"a season. They entered more Masters events ({pre(ent):.1f} to {post(ent):.1f} a season) and played "
            f"about the same number of matches at each ({pre(per):.1f} to {post(per):.1f}).",
            f"The bigger draws didn't add matches for them: top seeds get a first-round bye in a 96-player draw. "
            f"At Madrid, Rome and Shanghai, top-20 players played about {et.loc['expanded', 'before']:.1f} matches "
            f"per event before 2023 and {et.loc['expanded', 'after']:.1f} after, much as at unchanged events.",
            f"Their 250/500 matches were about {pre(lo):.0f} a season in both periods, and retirements and walkovers "
            f"ended about {pre(rw):.0f}% of Masters matches in both.",
        ],
        "Bigger matchups? What fans see": [
            f"Top-20 v top-20 matches per Masters event were about {pre(mu):.0f} in both periods, after dipping "
            f"to about {mu.loc[[2021, 2022]].mean():.0f} in 2021-22.",
            f"{post(mq):.0f}% of Masters finals in 2023-24 were between two top-10 players, against {pre(mq):.0f}% in "
            f"2015-19. Some of this is likely the end of the Big Four era (see page 2).",
        ],
        "The trade-off: who gains from the expansion": [
            f"Players ranked 51-100 took {acc.loc[2023]:.0f} main-draw places per Masters event in 2023 and "
            f"{acc.loc[2024]:.0f} in 2024 ({post(acc):.0f} on average), against {pre(acc):.0f} a year in 2015-19, "
            f"about {100 * (post(acc) / pre(acc) - 1):.0f}% more. Most of the extra places went to players outside "
            f"the top 20.",
            "A test that can be run now: replaying 2023-24 with a cap of 2-4 counting 250 results, 18-51% of top-20 "
            "players played more 250s than the cap, but the excess was 0.5-2 matches a player a season, out of about "
            "43. On these numbers the cap alone would affect a small share of their matches: Masters events and "
            "Grand Slams make up about 25 of the 43, and 250s about 7. This assumes schedules stay the same. How "
            "players respond, and whether players ranked 51-100 keep their places, can only be seen from 2028.",
        ],
    }

TRACK = [
    "Overplay: top-20 entries at 250s in the weeks after an early Masters loss (what the 250 cap targets)",
    "Overplay: minutes on court per top-20 player, a better load measure than match counts",
    "Matchups: top-20 v top-20 matchups and marquee finals per Masters event",
    "Trade-off: Masters main-draw places for players ranked 51-100, set against top-20 load",
]
METHOD = [
    "Match counts are a proxy for load. Minutes on court and recovery days between matches are closer to it, "
    "but public minutes data is patchy.",
    "Every before/after comparison is 2015-19 v 2023-24, so no comparison depends on an unusually high or low "
    "year.",
    "Expansion or generation? Tested by comparing matches per event at the three expanded events with "
    "unchanged events, before and after 2023. Two seasons after is a short window.",
    "Shanghai was not played in 2020-22, so any 2022-23 comparison mixes the expansion with its return.",
    "Retirements and walkovers mix injury with withdrawals, so they are not a clean fatigue signal.",
    "Marquee finals rest on 8-9 finals a season, so single seasons swing widely.",
    "'Top-20' is ranking at match time; players move in and out within a season. Masters places count each "
    "player once per event (qualifiers included).",
    "The 250 cap test uses caps of 2-4 because the exact number hasn't been confirmed; it treats the 250s with the "
    "fewest matches as the results that would stop counting.",
    "Team events (Laver Cup, ATP Cup, United Cup) are counted in total load but not as 250/500 matches.",
    "Monte Carlo is not mandatory under the rules (it counts toward the 500 commitment) but is included here "
    "as a Masters event.",
    "The data ends in 2024. This is a baseline, not a test of the 2028 reforms.",
]
CONTEXT = [
    "I compare 2015-19, when all nine Masters events were held, with 2023-24, so Shanghai's 2020-22 absence doesn't "
    "affect the comparison. 2020-22 is shown in the charts but not used as a baseline.",
    "2022: Novak Djokovic missed Indian Wells and Miami because, unvaccinated, he couldn't enter the US; he also "
    "missed Canada and Cincinnati. Shanghai wasn't held in 2020-22. Both lower 2022's load figures.",
    "2023: Rafael Nadal played no Masters events because of a hip injury. 2024: Djokovic missed five, including "
    "after knee surgery in June.",
    "Under the 2026 rulebook, top-30 players have to play every Masters event they're accepted into except Monte "
    "Carlo, plus four ATP 500s. Each one they miss can cut their share of a $21.5m bonus pool by 25%.",
    "Reduced Masters commitments for veterans (600+ matches, 12+ years on tour, age 31+) now apply only to players "
    "who earned them by the end of 2022.",
    "Some of the drop in top-10 finals is likely the end of the Big Four era: Djokovic reached 8 of 9 finals in "
    "2015, and some later finalists were still climbing the rankings (Alcaraz won Miami 2022 ranked 16). Finalists "
    "ranked outside the top 10 rose from 23% to 33%, so ranking at the time may understate how big some finals were.",
]
FOOT = ("Data: Jeff Sackmann ATP match data (CC BY-NC-SA 4.0). Retirements and walkovers from score text. "
        "2020 (grey) shortened by COVID. Dashed line: Masters expansion (2023). Not ATP data.")


def charts(pm, fm):
    """(tag, draw) pairs. First four go on page 1, the rest on page 2."""
    def access(ax):
        bar(ax, pm["masters_places_rank51_100_per_event"], "Masters places for players ranked 51-100",
            "Main-draw places per event")
        mark_expansion(ax)

    def entries(ax):
        bar(ax, pm["top20_masters_entries_per_player"], "Masters events entered per top-20 player",
            "Per season, while ranked top 20", "{:.1f}")
        mark_expansion(ax)

    def top20(ax):
        bar(ax, pm["top20_v_top20_per_event"], "Top-20 v top-20 matchups", "Per Masters 1000 event")
        mark_expansion(ax, label=False)

    return [
        ("Overplay", lambda ax: stacked(ax, pm, "Tour-level matches per top-20 player", "Per season, while ranked top 20; total on top")),
        ("Trade-off", access),
        ("Matchups", top20),
        ("Matchups", lambda ax: bar(ax, fm["marquee_final_pct"], "Marquee Masters finals",
                                   "Top-10 v top-10, % of finals")),
        ("Overplay", lambda ax: bar(ax, pm["top20_250_500_matches"], "250/500 matches per top-20 player",
                                   "Per season, while ranked top 20")),
        ("Overplay", lambda ax: line(ax, pm["ret_wo_rate_pct"], "Masters matches ending early",
                                    "Retirement or walkover, % of matches", fmt="{:.1f}")),
        ("Overplay", entries),
        ("Matchups", lambda ax: line(ax, fm["top4_seed_first_match_loss_pct"], "Top-4 seeds out in first match",
                                    "% of top-4 seeds at Masters events")),
    ]


def header(fig, L, title, sub):
    fig.text(L, 0.952, title, fontsize=19, family=SERIF, fontweight="bold", color=INK)
    fig.text(L, 0.93, sub, fontsize=9.5, color=INK)
    fig.text(L, 0.913, "Gana Cariappa  |  Independent analysis of public data", fontsize=7.5, color=SOFT)
    fig.add_artist(plt.Line2D([L, 1 - L], [0.903, 0.903], color=INK, linewidth=0.8))


def wrap_to_width(fig, text, size, width_in):
    """Wrap text so each line fits width_in inches at this font size (measured, not guessed)."""
    r = fig.canvas.get_renderer()
    probe = fig.text(0, 0, "", fontsize=size)
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        probe.set_text(trial)
        if cur and probe.get_window_extent(r).width / fig.dpi > width_in:
            lines.append(cur); cur = word
        else:
            cur = trial
    probe.remove()
    return lines + ([cur] if cur else [])


HEAD = 9  # green section headings


def section(fig, L, y, head, lines, size=8.5, step=0.0145, bullet=""):
    fig.text(L, y, head.upper(), fontsize=HEAD, color=ACCENT, fontweight="bold")
    y -= 0.006
    indent = 0.022 if bullet else 0.0
    width_in = (1 - 2 * L - indent) * fig.get_figwidth()
    for ln in lines:
        for k, part in enumerate(wrap_to_width(fig, ln, size, width_in)):
            y -= step
            if bullet and k == 0:
                fig.text(L, y, "–", fontsize=size, color=INK)
            fig.text(L + indent, y, part, fontsize=size, color=INK)
        y -= 0.005
    return y - 0.016


def place(fig, grid, L, top, w=0.39, h=0.165, gap=0.09):
    for i, (tag, draw) in enumerate(grid):
        r, c = divmod(i, 2)
        ax = fig.add_axes([L + c * (w + 0.06), top - h - r * (h + gap), w, h])
        draw(ax)
        tag_axes(ax, tag)


def report(pm, fm, et, absences_table, out: Path):
    L = 0.08
    a, b = pm.index.min(), pm.index.max()
    grid = charts(pm, fm)

    p1 = plt.figure(figsize=(8.27, 11.69))
    header(p1, L, "Less overplay, bigger matchups: where the Tour starts from",
           f"A pre-2028 baseline for OneVision's two aims and the trade-off between them, from {a}-{b} match data")
    y = 0.885
    for head, lines in findings(pm, fm, et).items():
        y = section(p1, L, y, head, lines)
    place(p1, grid[:4], L, top=y - 0.06)
    p1.text(L, 0.025, FOOT, fontsize=6, color=SOFT)

    p2 = plt.figure(figsize=(8.27, 11.69))
    header(p2, L, "Supporting detail", "Workload, availability and how often the top seeds go deep")
    place(p2, grid[4:], L, top=0.84, h=0.145, gap=0.085)
    y = section(p2, L, 0.37, "Real-world context behind the numbers", CONTEXT, size=8, step=0.0135, bullet="–")
    section(p2, L, y - 0.008, "How I would track both aims from 2028", TRACK, size=8, step=0.0135, bullet="–")
    p2.text(L, 0.025, FOOT, fontsize=6, color=SOFT)

    p3 = plt.figure(figsize=(8.27, 11.69))
    header(p3, L, "Method and limits", "What the numbers can and cannot say")
    y = section(p3, L, 0.885, "Limits", METHOD, size=8.5, step=0.0145, bullet="–")
    ab = absences_table
    p3.text(L, y - 0.004, "PLAYERS RANKED TOP 5 AT ANY POINT IN THE SEASON WHO MISSED 3+ MASTERS EVENTS",
            fontsize=HEAD, color=ACCENT, fontweight="bold")
    y -= 0.03
    for col, x in (("Season", 0), ("Player", 0.07), ("Best rank", 0.25), ("Missed", 0.32), ("Events missed", 0.39)):
        p3.text(L + x, y, col, fontsize=8, color=SOFT, fontweight="bold")
    for _, r in ab[ab["missed"] >= 3].iterrows():
        y -= 0.0158
        for val, x in ((r["season"], 0), (r["player"], 0.07), (r["best_rank"], 0.25),
                       (f"{r['missed']} of {r['events_held']}", 0.32),
                       ("All of them" if r["missed"] == r["events_held"] else r["missed_events"], 0.39)):
            p3.text(L + x, y, str(val), fontsize=8, color=INK)
    p3.text(L, y - 0.016, "Missed = no main-draw match at that event. Best rank = highest ranking at any match that season.\n"
            "Reasons (injury, travel rules, choice) are not in the data. Full list: outputs/top5_masters_absences.csv.",
            va="top", linespacing=1.6, fontsize=7, color=SOFT)
    p3.text(L, 0.025, FOOT, fontsize=6, color=SOFT)

    with PdfPages(out / "onevision_one_pager.pdf") as pdf:
        for f in (p1, p2, p3):
            pdf.savefig(f)
    p1.savefig(out / "onevision_one_pager.png", dpi=150)
    p2.savefig(out / "onevision_page2.png", dpi=150)
    p3.savefig(out / "onevision_page3.png", dpi=150)
    plt.close(p1); plt.close(p2); plt.close(p3)

    charts_dir = out / "charts"; charts_dir.mkdir(exist_ok=True)
    for old in charts_dir.glob("chart_*.png"):
        old.unlink()
    for i, (tag, draw) in enumerate(grid):
        f, ax = plt.subplots(figsize=(3.6, 2.15))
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
    pm, fm, et = player_metrics(df), fan_metrics(df), expansion_test(df)
    et.to_csv(a.out / "expansion_test.csv")
    cap_test(df).to_csv(a.out / "cap_test_250.csv", index=False)
    ab = absences(df)
    ab.to_csv(a.out / "top5_masters_absences.csv", index=False)
    pm.to_csv(a.out / "player_metrics.csv")
    fm.to_csv(a.out / "fan_metrics.csv")
    report(pm, fm, et, ab, a.out)
    for k, v in findings(pm, fm, et).items():
        for ln in v:
            print(f"[{k}] {ln}")


if __name__ == "__main__":
    main()
