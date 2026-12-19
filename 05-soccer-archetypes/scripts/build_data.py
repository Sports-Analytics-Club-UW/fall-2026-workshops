"""Build epl_2025_26_players.csv from the public Fantasy Premier League data
(vaastav/Fantasy-Premier-League on GitHub, season 2025-26).
Usage: python build_data.py   (expects raw/players_raw.csv and raw/teams.csv)"""
import pandas as pd
p = pd.read_csv('raw/players_raw.csv')
t = pd.read_csv('raw/teams.csv')
p = p[p['minutes'] > 0].copy()
p['player'] = p['known_name'].where(p['known_name'].notna() & (p['known_name'].astype(str).str.strip() != ''),
                                    p['first_name'] + ' ' + p['second_name'])
p['team'] = p['team'].map(t.set_index('id')['short_name'])
p['position'] = p['element_type'].map({1: 'GK', 2: 'DEF', 3: 'MID', 4: 'FWD'})
season_end = pd.Timestamp('2026-05-24')
bd = pd.to_datetime(p['birth_date'], errors='coerce')
p['age'] = ((season_end - bd).dt.days // 365.25).astype('Int64')
out = p.rename(columns={'goals_scored': 'goals', 'expected_goals': 'xg', 'expected_assists': 'xa',
                        'clearances_blocks_interceptions': 'cbi'})
cols = ['player', 'team', 'position', 'age', 'minutes', 'goals', 'assists', 'xg', 'xa', 'tackles', 'cbi', 'recoveries']
out = out[cols].sort_values('minutes', ascending=False)
out.to_csv('data/epl_2025_26_players.csv', index=False)
print(len(out), 'players')
