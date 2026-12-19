"""Build the two workshop CSVs from the raw Baseball Savant downloads (run download.sh first)."""
import pandas as pd, glob
d = pd.concat([pd.read_csv(f) for f in sorted(glob.glob('raw/sea_*.csv'))], ignore_index=True).copy()
d = d[~d.pitch_type.isin(['PO', 'IN'])].dropna(subset=['pitch_type', 'release_speed', 'pfx_x', 'pfx_z', 'release_spin_rate'])
# Sideways break: Statcast's pfx_x is from the catcher's view; flip it so + = toward the pitcher's arm side
sign = d.p_throws.map({'R': -1, 'L': 1})
d['h_break'] = (d.pfx_x * 12 * sign).round(1)
d['v_break'] = (d.pfx_z * 12).round(1)
d['speed'] = d.release_speed.round(1)
d['spin'] = d.release_spin_rate.round(0).astype(int)
k = d[d.player_name == 'Kirby, George'].sort_values(['game_date', 'at_bat_number', 'pitch_number'])
k = k[['game_date', 'inning', 'pitch_name', 'pitch_type', 'speed', 'spin', 'h_break', 'v_break']]
k.to_csv('data/kirby_2026_pitches.csv', index=False)
print('Kirby:', len(k), 'pitches', k.pitch_name.value_counts().to_dict())
# Pitch mix for every Mariners pitcher with 500+ pitches
groups = {'FF': 'four_seam', 'SI': 'sinker', 'FC': 'cutter', 'SL': 'slider', 'ST': 'sweeper', 'SV': 'curveball', 'CU': 'curveball',
          'KC': 'curveball', 'CS': 'curveball', 'CH': 'changeup', 'FS': 'splitter', 'FO': 'splitter', 'KN': 'other', 'EP': 'other', 'SC': 'other'}
d['group'] = d.pitch_type.map(groups).fillna('other')
n = d.groupby('player_name').size()
keep = n[n >= 500].index
m = d[d.player_name.isin(keep)]
mix = pd.crosstab(m.player_name, m.group, normalize='index').mul(100).round(1)
cols = ['four_seam', 'sinker', 'cutter', 'slider', 'sweeper', 'curveball', 'changeup', 'splitter']
mix = mix.reindex(columns=cols, fill_value=0)
mix['fastball_speed'] = m[m.pitch_type.isin(['FF', 'SI'])].groupby('player_name').speed.mean().round(1)
mix['pitches'] = n[keep]
mix['hand'] = m.groupby('player_name').p_throws.first()
mix['role'] = m.groupby('player_name').apply(lambda x: 'starter' if x.groupby('game_pk').size().mean() >= 50 else 'reliever')
mix = mix.reset_index().rename(columns={'player_name': 'pitcher'})
mix['pitcher'] = mix.pitcher.str.split(', ').apply(lambda x: x[1] + ' ' + x[0])
mix = mix.sort_values('pitches', ascending=False)
mix.to_csv('data/mariners_2026_pitch_mix.csv', index=False)
print(len(mix), 'Mariners pitchers')
