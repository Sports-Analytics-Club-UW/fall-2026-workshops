# Who replaces Van Dijk? Soccer player archetypes with clustering

**Workshop 5 · Wednesday, Nov. 18, 2026 · Led by Utkarsh Rai · Sport: soccer (Premier League 2025–26)**

Virgil van Dijk played every one of Liverpool's 3,420 league minutes in 2025–26, and he turned 35 in July. **If Liverpool had to replace him, who in the Premier League plays most like him, and who's young enough to be the long-term answer?**

We let a clustering algorithm sort 315 players into archetypes using only their stats, without ever telling it anyone's position, then measured which players are closest to Van Dijk.

## What you'll learn

| Concept | Where |
| --- | --- |
| Filtering a table and per-90 rates (the soccer version of per-36 minutes) | Cells 6–8 |
| Z-scores: putting stats in different units on one scale | Cell 9 |
| K-means clustering, your first unsupervised machine learning model | Cells 10–14 |
| Distance between players across five stats at once | Cells 15–17 |

## Run it

1. Open [Google Colab](https://colab.research.google.com) › **File** › **Upload notebook** › `notebooks/Soccer_Archetypes_STARTER.ipynb`.
2. Click the folder icon on the left and drag in `data/epl_2025_26_players.csv`.
3. Run cells top to bottom with **Shift + Enter**. Fill the `___` blanks in the YOUR TURN cells (8, 13, 16, 17), inside the quotes.

`notebooks/Soccer_Archetypes_KEY.ipynb` has every blank filled and every output showing.

## The data

`data/epl_2025_26_players.csv`: 537 players who played at least one Premier League minute in 2025–26, one row per player.

| Column | Meaning |
| --- | --- |
| `player`, `team`, `position`, `age` | Position is GK/DEF/MID/FWD; age at the end of the season (May 24, 2026) |
| `minutes` | League minutes (a full season is 3,420) |
| `goals`, `assists` | Season totals |
| `xg`, `xa` | Expected goals and expected assists |
| `tackles`, `cbi`, `recoveries` | Tackles; clearances, blocks and interceptions; ball recoveries |

**Source:** official Fantasy Premier League data (stats by Opta), from the public [vaastav/Fantasy-Premier-League](https://github.com/vaastav/Fantasy-Premier-League) repository. To rebuild it, download `players_raw.csv` and `teams.csv` from `data/2025-26/` in that repo into a `raw/` folder and run `python scripts/build_data.py`.

## What we found

- **K-means found five archetypes** without seeing positions: Finisher (39 players), Creator (66), Ball-winner (75), Cover defender (75) and Box defender (60). All 60 Box defenders are defenders, and Van Dijk is one of them.
- **Van Dijk's fingerprint** in z-scores: +2.09 on clearances, blocks and interceptions per 90, and below average on everything else.
- **Closest match overall:** Maximilian Kilman (West Ham, distance 0.77), but he's 29 and played only 1,559 minutes.
- **Closest match aged 24 or under:** **Sepp van den Berg** (Brentford, distance 1.18, 2,761 minutes). Liverpool sold him to Brentford in 2024.
- **What five stats can't see:** heading, passing, speed, leadership. Stats build the shortlist; scouting makes the decision.

## Files

| Path | What it is |
| --- | --- |
| `notebooks/Soccer_Archetypes_STARTER.ipynb` | Notebook with blanks, for members |
| `notebooks/Soccer_Archetypes_KEY.ipynb` | Answer key with all outputs |
| `data/epl_2025_26_players.csv` | Player data |
| `scripts/build_data.py` | Builds the CSV from the raw FPL files |
| `scripts/build_notebooks.py` | Builds both notebooks: `python build_notebooks.py starter|key OUT.ipynb` |
