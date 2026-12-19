#!/bin/bash
# Downloads every 2026 regular-season pitch thrown by Seattle Mariners pitchers from Baseball Savant (MLB Statcast).
# Savant caps one download at ~25,000 rows, so it is split by month.
mkdir -p raw  # run from this scripts/ folder; then python build_data.py (writes to data/)
for r in "2026-03-01 2026-04-30" "2026-05-01 2026-05-31" "2026-06-01 2026-06-30" "2026-07-01 2026-07-31" "2026-08-01 2026-08-31" "2026-09-01 2026-10-31"; do
  set -- $r
  curl -sS -m 180 -o "raw/sea_$1.csv" "https://baseballsavant.mlb.com/statcast_search/csv?all=true&hfSea=2026%7C&hfGT=R%7C&player_type=pitcher&team=SEA&game_date_gt=$1&game_date_lt=$2&type=details"
  echo "$1: $(wc -l < raw/sea_$1.csv) rows"
done
