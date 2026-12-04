# IPL Match Analyzer

A menu-driven Python project that analyses IPL match history and investigates whether the toss winner also wins the match. It also reports team performance, venue results, Player of the Match awards, head-to-head records, and visualisations.

## Dataset

Download **matches.csv** from [IPL Complete Dataset (2008–2020) on Kaggle](https://www.kaggle.com/datasets/patrickb1912/ipl-complete-dataset-20082020) and place it at `data/matches.csv`.

The program prints the exact column names, data types, missing values, row/column counts, and seasons in your downloaded file. The commonly distributed `matches.csv` contains fields such as `id`, `season`, `city`, `date`, `team1`, `team2`, `toss_winner`, `toss_decision`, `winner`, `result`, `dl_applied`, `player_of_match`, `venue`, `umpire1`, `umpire2`, `umpire3`, `win_by_runs`, and `win_by_wickets`. Kaggle copies can differ, so the program inspects the actual file instead of assuming every optional column exists.

## Installation

```bash
python -m venv .venv
# Windows:
.venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate
pip install -r requirements.txt
```

## Run

```bash
python main.py
```

Choose an option from the menu. Use option 8 to save a text summary or a team-performance CSV. Option 7 creates PNG charts in `charts/`.

## Charts and interpretation

### 1. Bar chart — `charts/team_wins.png`
Compares the total number of matches won by each team. Taller bars indicate more wins in the dataset. This is a count, not a win rate, so teams that played more matches may naturally have larger totals.

### 2. Pie chart — `charts/toss_analysis.png`
Shows the share of matches in which the toss winner subsequently won or lost. Matches without a recorded match winner are excluded. The chart helps assess whether the toss winner's match-win share is above or below 50%; it does not establish causation.

### 3. Line chart — `charts/season_matches.png`
Shows the number of recorded matches in each season. It helps identify changes in season size and dataset coverage over time.

## Analysis notes

- No-result matches are excluded from team win percentages and toss-win percentages.
- Team aliases are standardised for commonly renamed franchises (for example, Delhi Daredevils to Delhi Capitals and Kings XI Punjab to Punjab Kings). Historical franchise identity can be more complicated; interpret cross-era totals with this caveat.
- Venue analysis uses `win_by_runs > 0` as a batting-first win and `win_by_wickets > 0` as a fielding-first/chasing win. Tied or no-result games are excluded.
- Player awards are counted from `player_of_match`.
- The report conclusion is descriptive: a toss-win association does not prove that the toss causes a match win.

## Project structure

```text
IPL-Match-Analyzer/
├── data/matches.csv
├── output/
├── charts/
├── main.py
├── analyzer.py
├── data_cleaning.py
├── visualizations.py
├── requirements.txt
└── README.md
```

## Limitations

The project analyses the columns present in `matches.csv`. Optional delivery-level player statistics require `deliveries.csv` and are not included. The venue split relies on the standard run/wicket victory margin columns.
