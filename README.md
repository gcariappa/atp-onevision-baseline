# Less overplay, bigger matchups: where the Tour starts from

An independent baseline for the ATP's OneVision reforms (approved November 2026, live from 2028), built from
public 2015-2024 tour-level match data. It measures where the Tour starts on OneVision's two aims, and the trade-off between them:

- **Less overplay:** top players' workload and availability, which OneVision's ranking changes aim to protect.
- **Bigger matchups:** whether the stars meet at the business end of Masters 1000 events. In the ATP's own words from its "What is OneVision?" video, "fans want to see the best players playing in the best venues in the best events."
- **The trade-off:** the 2023 Masters expansion (12-day events, 96-player draws) added matches at the top, but opened main-draw places to players ranked 51-100. The ATP's video makes both points; this project measures them.

## Headline findings (2015-2024)
**Less overplay? Player workload**
- Top-20 players' tour-level matches rose from 39 a season in 2022 to 44 in 2023 and 42 in 2024. Most of the rise came from Masters matches (12 to 15), as three more events moved to 96-player draws, back to 2015-16 levels.
- Top-20 players' 250/500 matches fell from about 17 a season (2015-17) to 13-14 (2018-19), then rose to 19 in 2023 and 16 in 2024. OneVision's cap on 250 results counting is aimed at part of this load.
- Retirements and walkovers end about 3% of Masters matches, peaking at 4.0% in 2023.

**Bigger matchups? What fans see**
- Top-20 v top-20 matchups per Masters event fell from 11 (2015) to 4 (2021) and have recovered only to 8 (2022-24).
- 31% of Masters finals in 2022-24 were top-10 v top-10, vs 63% in 2015-17.

**The trade-off: who gains from the expansion**
- Players ranked 51-100 took 236 Masters main-draw places in 2023 and 213 in 2024, about 46% more than the 2015-22 average of 154. The same change that added load at the top opened doors below it.
- The question for OneVision: can the 2028 ranking changes ease the top players' load without giving back that access?

## Output
- `outputs/onevision_one_pager.pdf`: two pages. Page 1 = findings and the four key charts; page 2 = supporting charts, what I would track from 2028, method and limits
- `outputs/onevision_one_pager.png`, `outputs/onevision_page2.png`: the pages as images
- `outputs/onevision_one_pager.docx`: editable Word version (text editable, charts as images in `outputs/charts/`)
- `outputs/player_metrics.csv`, `outputs/fan_metrics.csv`: season tables

## Run it
```bash
git clone https://github.com/farhadGithub/tennis-atp-data.git
pip install -r requirements.txt
python src/analysis.py --data tennis-atp-data/data/raw
python src/build_docx.py --out outputs   # optional: editable Word version
```

## Method and limits
- "Top-20" means ranked 1-20 going into the match (ranking at match time).
- Retirements and walkovers are read from the score text (`RET`, `W/O`). A walkover means a player withdrew before the match.
- Workload counts tour-level main-draw matches only (Grand Slams, Masters 1000, ATP 250/500, Finals). It excludes Davis Cup, Challengers and exhibitions.
- The season finale is coded inconsistently in the source (e.g. 2023 Tour Finals as `A`), so it is reclassified by name; NextGen Finals (under-21) are excluded.
- "Top-4 seeds out in first match" uses tournament seeding and each seed's first match played (after any bye).
- Player workload counts only the matches a player played while ranked top 20, so it is a per-player average across everyone who was top 20 at some point in the season.
- Masters events moved to 12 days and 96-player draws at more tournaments from 2023 (Madrid, Rome and Shanghai join Indian Wells and Miami in this data), which adds early-round matches.
- "Masters main-draw places" count each player once per event, by ranking at their first match (qualifiers included).
- 2020 was shortened by COVID and should be read with care.
- This is a baseline, not a causal test. The 2028 reforms can only be judged once that season's data exists.

## What I would add next
- Top-20 players' entries at 250 events in the weeks after an early Masters loss (the behaviour the ranking change targets).
- Prize money for players ranked 51-100, the financial side of the access trade-off.
- Match minutes per player as a better load measure than match counts.
- Off-season length per player.

## Data and credit
Match data: Jeff Sackmann's ATP match data, licensed CC BY-NC-SA 4.0, via the [tennis-atp-data](https://github.com/farhadGithub/tennis-atp-data) mirror (the original `JeffSackmann/tennis_atp` repository is no longer available). Latest full season in public data: 2024 (I found no complete, trustworthy public 2025 file).
This project is non-commercial and independent; it is not ATP data or analysis.

Author: Gana Cariappa
