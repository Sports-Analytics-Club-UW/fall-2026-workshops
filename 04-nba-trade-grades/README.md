# Grade the NBA's biggest offseason trades: intro to Jupyter and pandas

**Workshop 4 · Wednesday, Oct. 28, 2026 · Sport: basketball (NBA) · Tool: Python in Google Colab**

Two of the 2026 offseason's biggest trades:

- **Giannis to Miami:** the Heat got Giannis Antetokounmpo and Bobby Portis. The Bucks got Tyler Herro, Kel'el Ware, Jaime Jaquez Jr., Kasparas Jakučionis, the No. 13 pick (Nate Ament) and future picks.
- **Brown for George:** the 76ers got Jaylen Brown. The Celtics got Paul George and draft picks.

**Who won each trade?** Members grade both using last season's stats, then see why one week of the new season can't change the grade much. This was the club's first Python workshop.

## What you'll learn

| Concept | Where |
| --- | --- |
| Notebooks, DataFrames, `head` and `shape` | Mission 1 |
| Filtering and sorting | Mission 2 |
| Fair stats: points per 36 minutes and true shooting % | Mission 3 |
| Merging tables and `groupby` | Mission 4 |
| Sample size: why 3 or 4 games is mostly noise | Mission 5 |

## Run it

1. Open [Google Colab](https://colab.research.google.com) › **File** › **Upload notebook** › `notebooks/NBA_Trade_Grades_STARTER.ipynb`.
2. Click the folder icon on the left and drag in the three files from `data/`.
3. Run cells top to bottom with **Shift + Enter**. Fill the `___` blanks in Cells 7, 11, 14 and 18.

`notebooks/NBA_Trade_Grades_KEY.ipynb` has every blank filled in.

## The data

| File | One row = |
| --- | --- |
| `data/nba_2025_26.csv` | A player's full 2025–26 season totals, plus win shares |
| `data/nba_2026_27_week1.csv` | A player's totals for the first week of 2026–27 (Oct. 20–25) |
| `data/trades.csv` | A player in one of the two trades, his new team and 2026–27 salary |

**Source:** Basketball-Reference season totals, advanced stats and contracts.

## Discussion questions

- Which team got the most production per 36 minutes? The most efficient scorer (TS%)?
- Who got the most wins per $10 million of salary?
- What can't these stats see? Draft picks, fit, injuries, age curves.
- In Mission 5, who looks like the league's best shooter after one week, and why should we ignore that?
