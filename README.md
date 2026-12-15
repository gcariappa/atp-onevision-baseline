# Less overplay, bigger matchups: where the Tour starts from

An independent baseline for the ATP's OneVision reforms (approved November 2026, live from 2028), built from
public 2015-2024 tour-level match data. It measures where the Tour starts on OneVision's two aims:

- **Less overplay:** top players' workload and availability, which OneVision's ranking changes aim to protect.
- **Bigger matchups:** whether the stars meet at the business end of Masters 1000 events, which OneVision says drives fan interest.

## Headline findings (2015-2024)
**Less overplay? Player workload**
- Top-20 players' 250/500 matches fell from about 17 a season (2015-17) to 13-14 (2018-19), then rose to 19 in 2023 and 16 in 2024. OneVision's cap on 250 results counting is aimed at part of this load.
- Retirements and walkovers end about 3% of Masters matches, peaking at 4.0% in 2023.

**Bigger matchups? What fans see**
- Top-20 v top-20 matchups per Masters event fell from 11 (2015) to 4 (2021) and have recovered only to 8 (2022-24).
- 31% of Masters finals in 2022-24 were top-10 v top-10, vs 63% in 2015-17.

## Output
- `outputs/onevision_one_pager.pdf`: one-page summary with findings and charts
- `outputs/onevision_one_pager.png`: the same page as an image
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
- Masters events moved to 12 days and 96-player draws at more tournaments from 2023, which adds early-round matches.
- 2020 was shortened by COVID and should be read with care.
- This is a baseline, not a causal test. The 2028 reforms can only be judged once that season's data exists.

## What I would add next
- Top-20 players' entries at 250 events in the weeks after an early Masters loss (the behaviour the ranking change targets).
- Match minutes per player as a better load measure than match counts.
- Off-season length per player.

## Data and credit
Match data: Jeff Sackmann's ATP match data, licensed CC BY-NC-SA 4.0, via the [tennis-atp-data](https://github.com/farhadGithub/tennis-atp-data) mirror (the original `JeffSackmann/tennis_atp` repository is no longer available). Latest full season in public data: 2024 (I found no complete, trustworthy public 2025 file).
This project is non-commercial and independent; it is not ATP data or analysis.

Author: Gana Cariappa
