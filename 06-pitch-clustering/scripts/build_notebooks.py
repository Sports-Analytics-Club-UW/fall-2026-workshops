"""Builds the workshop notebooks.  Usage: python build_notebooks.py starter|key OUT.ipynb"""
import sys, nbformat as nbf
MODE, OUT = sys.argv[1], sys.argv[2]
KEY = MODE == 'key'
nb = nbf.v4.new_notebook(); C = []
def md(s): C.append(nbf.v4.new_markdown_cell(s))
def code(s): C.append(nbf.v4.new_code_cell(s))
def yt(starter, key): code(key if KEY else starter)

md("""# Pitch clustering: can a computer learn George Kirby's pitches?
**UW Sports Analytics Club · Wednesday, Dec. 2, 2026**

George Kirby threw 2,758 pitches for the Mariners in the 2026 regular season. Statcast labels every one: four-seam fastball, sinker, sweeper, and so on.

**Tonight's question:** if we hide those labels, can a computer sort Kirby's pitches into the right types using only speed, spin and movement? And **which pitches can't it decide on?**

Last time we used k-means. Tonight we compare it with a new unsupervised method, the **Gaussian mixture model (GMM)**, which also tells you how *sure* it is.

**How to use this notebook:** click a gray code cell and press **Shift + Enter**. Run cells in order, top to bottom. In a **YOUR TURN** cell, replace `___` with your answer, **inside the quotes**.

**Files you need:** drag `kirby_2026_pitches.csv` and `mariners_2026_pitch_mix.csv` into the folder panel on the left.""")

md("## Setup")
code("""# Cell 1: load the tools
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans
from sklearn.mixture import GaussianMixture
from scipy.cluster.hierarchy import linkage, dendrogram, fcluster
pd.set_option('display.max_columns', None)
pd.set_option('display.precision', 2)
print('Tools loaded')""")

md("""## Mission 1: Meet Kirby's pitches
Each row is **one pitch**. The columns:
- `pitch_name`: Statcast's label (the "answer" we'll hide from the computer)
- `speed`: miles per hour when it leaves his hand
- `spin`: spin rate, revolutions per minute
- `h_break`: sideways movement in inches. **+ = toward his arm side** (sinkers and changeups run this way), **− = toward his glove side** (sweepers sweep this way)
- `v_break`: up-and-down movement in inches compared with a pitch with no spin. **+ = "rides"** (stays up, like a four-seamer), **− = drops** (like a curveball)""")
code("""# Cell 2: load the data
pitches = pd.read_csv('kirby_2026_pitches.csv')
print(f'Loaded {len(pitches)} pitches')""")
code("""# Cell 3: the first 5 pitches
pitches.head()""")
code("""# Cell 4: how often he throws each pitch (Statcast's labels)
pitches['pitch_name'].value_counts()""")
md("### YOUR TURN (Cell 5)\nWhich pitch is his **fastest** on average? Replace `___` with `speed` (keep the quotes), then run it.")
yt("""# Cell 5: YOUR TURN
pitches.groupby('pitch_name')[['speed', 'spin', 'h_break', 'v_break']].mean().sort_values('___', ascending=False)""",
"""# Cell 5: YOUR TURN
pitches.groupby('pitch_name')[['speed', 'spin', 'h_break', 'v_break']].mean().sort_values('speed', ascending=False)""")
code("""# Cell 6: the answer key, every pitch colored by Statcast's label
colors = {'4-Seam Fastball': 'tab:blue', 'Sinker': 'tab:purple', 'Cutter': 'tab:green', 'Changeup': 'tab:orange',
          'Split-Finger': 'tab:brown', 'Sweeper': 'tab:pink', 'Knuckle Curve': 'tab:red'}
plt.figure(figsize=(9, 7))
for name, group in pitches.groupby('pitch_name'):
    plt.scatter(group['h_break'], group['v_break'], s=8, alpha=0.6, label=name, color=colors[name])
plt.axhline(0, color='gray', linewidth=0.5); plt.axvline(0, color='gray', linewidth=0.5)
plt.xlabel('Sideways break, inches (+ = arm side)')
plt.ylabel('Vertical break, inches (+ = rides)')
plt.title("George Kirby's 2026 pitches, labeled by Statcast")
plt.legend(markerscale=3)
plt.show()""")

md("""## Mission 2: Hide the labels, try k-means
We give the computer only four numbers per pitch. First we put them on the same scale with **z-scores** (same idea as the soccer workshop): spin is in the thousands, break is in inches, so without this spin would drown out everything else.""")
code("""# Cell 7: four features, on the same scale
features = ['speed', 'spin', 'h_break', 'v_break']
z = StandardScaler().fit_transform(pitches[features])
print(f'{len(z)} pitches, {len(features)} features each')""")
code("""# Cell 8: k-means with 7 groups (he throws 7 pitch types), then compare with Statcast
km = KMeans(n_clusters=7, n_init=10, random_state=42)
pitches['kmeans'] = km.fit_predict(z)
pd.crosstab(pitches['pitch_name'], pitches['kmeans'])""")

md("""## Mission 3: A new method, the Gaussian mixture model
K-means assumes every group is a round blob of about the same size. Pitch groups aren't: some are stretched ovals, some are small. A **Gaussian mixture model** lets each group have its own size and oval shape, and gives every pitch a **probability** of belonging to each group.

In Cell 11 we name each group after the Statcast label most of its pitches have. If two groups get the same name, we add their probabilities together.""")
code("""# Cell 9: Gaussian mixture model with 7 groups
gmm = GaussianMixture(n_components=7, n_init=10, random_state=42)
pitches['gmm'] = gmm.fit_predict(z)
pd.crosstab(pitches['pitch_name'], pitches['gmm'])""")
code("""# Cell 10: score each method: what % of pitches land in a group that matches their Statcast label?
def match_rate(col):
    table = pd.crosstab(pitches[col], pitches['pitch_name'])
    return table.max(axis=1).sum() / len(pitches) * 100

print(f"k-means matches Statcast on {match_rate('kmeans'):.1f}% of pitches")
print(f"GMM matches Statcast on {match_rate('gmm'):.1f}% of pitches")""")
code("""# Cell 11: how sure is the GMM? Name each group, then find the pitches it can't decide on
names = pd.crosstab(pitches['gmm'], pitches['pitch_name']).idxmax(axis=1)
probs = pd.DataFrame(gmm.predict_proba(z), columns=names)
type_probs = probs.T.groupby(level=0).sum().T
pitches['model_call'] = type_probs.idxmax(axis=1)
pitches['sure'] = type_probs.max(axis=1).round(2)
print(f"Pitches the model is under 90% sure about: {(pitches['sure'] < 0.9).sum()}")
pitches.sort_values('sure').head(8)[['game_date', 'pitch_name', 'model_call', 'speed', 'spin', 'h_break', 'v_break', 'sure']]""")

md("""## Mission 4: Where the computer and Statcast disagree""")
md("### YOUR TURN (Cell 12)\nFind every pitch where the model's call is different from Statcast's label. Replace `___` with `pitch_name` (keep the quotes).")
yt("""# Cell 12: YOUR TURN
disagree = pitches[pitches['model_call'] != pitches['___']]
print(f'The model and Statcast disagree on {len(disagree)} pitches')
disagree.groupby(['pitch_name', 'model_call']).size()""",
"""# Cell 12: YOUR TURN
disagree = pitches[pitches['model_call'] != pitches['pitch_name']]
print(f'The model and Statcast disagree on {len(disagree)} pitches')
disagree.groupby(['pitch_name', 'model_call']).size()""")
code("""# Cell 13: the model's version of the chart. Black x = pitches it's under 90% sure about
plt.figure(figsize=(9, 7))
for name, group in pitches.groupby('model_call'):
    plt.scatter(group['h_break'], group['v_break'], s=8, alpha=0.6, label=name, color=colors[name])
unsure = pitches[pitches['sure'] < 0.9]
plt.scatter(unsure['h_break'], unsure['v_break'], s=40, color='black', marker='x', label='under 90% sure')
plt.axhline(0, color='gray', linewidth=0.5); plt.axvline(0, color='gray', linewidth=0.5)
plt.xlabel('Sideways break, inches (+ = arm side)')
plt.ylabel('Vertical break, inches (+ = rides)')
plt.title("Kirby's pitches, labeled by the Gaussian mixture model")
plt.legend(markerscale=2)
plt.show()""")

md("""## Mission 5: Which Mariners pitcher throws most like Kirby?
Now each row is a **pitcher**: what % of the time he throws each pitch type, plus his average fastball speed. 13 Mariners pitchers threw 500+ pitches in 2026.

A third unsupervised method: **hierarchical clustering** builds a family tree. Pitchers who join the tree lower down are more alike.""")
code("""# Cell 14: every Mariners pitcher's pitch mix (% of pitches)
mix = pd.read_csv('mariners_2026_pitch_mix.csv')
mix""")
code("""# Cell 15: build the family tree
mix_features = ['four_seam', 'sinker', 'cutter', 'slider', 'sweeper', 'curveball', 'changeup', 'splitter', 'fastball_speed']
mz = StandardScaler().fit_transform(mix[mix_features])
tree = linkage(mz, method='ward')
plt.figure(figsize=(9, 6))
dendrogram(tree, labels=mix['pitcher'].tolist(), orientation='right')
plt.xlabel('How different (longer = more different)')
plt.title('Mariners pitchers, grouped by pitch mix')
plt.show()""")
code("""# Cell 16: TRY IT: cut the tree into groups. Change 4 to 3 or 6 and run it again
groups = 4
mix['group'] = fcluster(tree, t=groups, criterion='maxclust')
for g, members in mix.groupby('group'):
    print(g, members['pitcher'].tolist())""")

md("""## Your scouting report
Double-click this cell and answer in two sentences:

1. **Could the computer learn Kirby's pitches without labels?** Use a number from Cell 10.
2. **Pick one pitch the model wasn't sure about (Cell 11).** Why might even a human scout argue about it?""")

nb['cells'] = C
nb['metadata'] = {"kernelspec": {"name": "python3", "display_name": "Python 3"}, "language_info": {"name": "python"}, "colab": {"provenance": []}}
nbf.write(nb, OUT); print('wrote', OUT)
