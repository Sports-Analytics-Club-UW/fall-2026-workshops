# UW Sports Analytics Club: Fall 2026 workshops

Everything from the [UW Sports Analytics Club](https://github.com/Sports-Analytics-Club-UW)'s weekly workshops in fall quarter 2026. Each folder is one meeting: the question we asked, the files to run it yourself, and what we found. No experience needed: the workshops go from spreadsheets to machine learning in order.

| # | Workshop | Sport | You'll learn | Tool |
| --- | --- | --- | --- | --- |
| 1 | [Welcome to SAC](01-welcome) | All | What sports analytics is | Slides |
| 2 | [49ers 32, Seahawks 29](02-49ers-seahawks-stats) | Football | Rates vs. totals, mean vs. median, correlation, standard deviation | Excel / Sheets |
| 3 | [Fantasy football start/sit helper](03-fantasy-football-excel) | Football | Lookups, conditional formatting, weighted scores, expected value vs. variance | Excel / Sheets |
| 4 | [NBA trade grades](04-nba-trade-grades) | Basketball | Jupyter notebooks, pandas, per-36 stats, true shooting %, sample size | Python |
| 5 | [Who replaces Van Dijk?](05-soccer-archetypes) | Soccer | Per-90 stats, z-scores, k-means clustering, player similarity | Python |
| 6 | [Pitch clustering: George Kirby](06-pitch-clustering) | Baseball | Gaussian mixture models, hierarchical clustering | Python |

## How to use this repo

- **Excel workshops (2–3):** download the files from the folder and open them in Excel or Google Sheets.
- **Python workshops (4–6):** no installs needed. Open [Google Colab](https://colab.research.google.com), choose **File › Upload notebook**, pick the `STARTER` notebook, then drag the folder's CSV files into Colab's file panel.
- Every Python workshop has a **STARTER** notebook with blanks (`___`) to fill in and a **KEY** notebook with the answers and every output.
- Workshops 3, 5 and 6 include a `scripts/` folder that rebuilds the data from its public source, so you can rerun the analysis on a new player, team or season.

## Data sources

All data is public: [nflverse](https://github.com/nflverse), [Pro-Football-Reference](https://www.pro-football-reference.com), [Basketball-Reference](https://www.basketball-reference.com), [Fantasy Premier League via vaastav/Fantasy-Premier-League](https://github.com/vaastav/Fantasy-Premier-League) and [Baseball Savant](https://baseballsavant.mlb.com). Each folder's README says exactly what it uses.

## Get involved

Weekly meetings are Wednesdays, 6:30–7:30 PM. Follow [@uwsportsanalytics](https://www.instagram.com/uwsportsanalytics) on Instagram or email sportsanalytics@uw.edu.
