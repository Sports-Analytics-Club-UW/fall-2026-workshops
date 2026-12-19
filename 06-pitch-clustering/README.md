# Pitch clustering: can a computer learn George Kirby's pitches?

**Workshop 6 · Wednesday, Dec. 2, 2026 · Sport: baseball (Seattle Mariners, 2026 season)**

George Kirby threw 2,758 tracked pitches for the Mariners in 2026, and Statcast labels every one: four-seam fastball, sinker, sweeper and four more. **If we hide the labels, can a computer sort his pitches into the right types using only speed, spin and movement? And which pitches can't it decide on?**

## What you'll learn

| Concept | Where |
| --- | --- |
| How speed, spin and movement define a pitch | Cells 3–6 |
| Z-scores, and k-means as a baseline | Cells 7–8 |
| **Gaussian mixture models**: groups of any size and shape, with a probability for every pitch | Cells 9–11 |
| Reading a crosstab to see where a model and the labels disagree | Cells 8, 9, 12 |
| **Hierarchical clustering**: a family tree of pitchers for player comps | Cells 14–16 |

## Run it

1. Open [Google Colab](https://colab.research.google.com) › **File** › **Upload notebook** › `notebooks/Pitch_Clustering_STARTER.ipynb`.
2. Click the folder icon on the left and drag in both files from `data/`.
3. Run cells top to bottom with **Shift + Enter**. Fill the `___` blanks in Cells 5 and 12, inside the quotes.

`notebooks/Pitch_Clustering_KEY.ipynb` has every blank filled and every output showing. Results were made with scikit-learn 1.9; another version can land a tenth of a percent off.

## The data

**`data/kirby_2026_pitches.csv`**: one row per pitch.

| Column | Meaning |
| --- | --- |
| `game_date`, `inning` | When he threw it |
| `pitch_name`, `pitch_type` | Statcast's label (the answer the model never sees) |
| `speed` | mph out of his hand |
| `spin` | Spin rate, rpm |
| `h_break` | Sideways movement, inches. + = toward his throwing-arm side |
| `v_break` | Up-down movement vs. a pitch with no spin, inches. + = "rides", − = drops |

**`data/mariners_2026_pitch_mix.csv`**: one row per Mariners pitcher with 500+ pitches: % of pitches of each type, average fastball speed, total pitches, hand and role.

**Source:** [Baseball Savant](https://baseballsavant.mlb.com) (MLB Statcast), 2026 regular season. To rebuild: in `scripts/`, run `./download.sh`, then `python build_data.py`. Six of Kirby's pitches with missing tracking numbers are dropped.

## What we found

| | Matches Statcast's labels |
| --- | --- |
| K-means | 92.9% |
| Gaussian mixture model | **95.5%** |

- **K-means missed the cutter entirely.** 110 of Kirby's 116 cutters landed in the four-seamer group, because k-means assumes groups are round and about the same size.
- **The Gaussian mixture model found the cutter** (115 of 116) and is under 90% sure about only 70 pitches, almost all on the curveball/sweeper and four-seamer/sinker borders.
- **Its biggest miss:** all 80 splitters were called changeups. It split the sweeper into two groups instead. The difference between a splitter and a changeup is mostly the grip, which isn't in the data.
- **Kirby's closest Mariners comp by pitch mix:** Emerson Hancock.

## Files

| Path | What it is |
| --- | --- |
| `notebooks/Pitch_Clustering_STARTER.ipynb` | Notebook with blanks, for members |
| `notebooks/Pitch_Clustering_KEY.ipynb` | Answer key with all outputs |
| `data/` | The two CSVs |
| `scripts/download.sh` | Downloads the raw Statcast data from Baseball Savant |
| `scripts/build_data.py` | Builds both CSVs from the raw download |
| `scripts/build_notebooks.py` | Builds both notebooks: `python build_notebooks.py starter|key OUT.ipynb` |
