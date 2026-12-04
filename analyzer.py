from pathlib import Path
import pandas as pd
from data_cleaning import clean_matches, missing_value_report
from visualizations import make_charts

class IPLAnalyzer:
    def __init__(self, filepath):
        self.filepath = Path(filepath)
        if not self.filepath.exists():
            raise FileNotFoundError(self.filepath)
        raw = pd.read_csv(self.filepath)
        self.raw = raw
        self.df = clean_matches(raw)

    def dataset_overview(self):
        print("\n--- Dataset shape ---")
        print(f"Rows: {self.raw.shape[0]} | Columns: {self.raw.shape[1]}")
        print("\n--- Column names ---")
        print(list(self.raw.columns))
        print("\n--- Data types ---")
        print(self.raw.dtypes.to_string())
        print("\n--- Missing values (before cleaning) ---")
        print(missing_value_report(self.raw).to_string())
        print("\n--- Seasons covered ---")
        print(", ".join(sorted(self.df["season"].dropna().unique(), key=str)))
        print("\n--- First five rows ---")
        print(self.raw.head().to_string(index=False))

    def team_performance(self):
        teams = sorted(set(self.df["team1"].dropna()) | set(self.df["team2"].dropna()))
        valid = self.df[self.df["winner"].ne("No Result")]
        rows = []
        for team in teams:
            played = int(((self.df["team1"] == team) | (self.df["team2"] == team)).sum())
            won = int((valid["winner"] == team).sum())
            rows.append({"Team": team, "Played": played, "Won": won,
                         "Win %": round((won / played * 100) if played else 0, 2)})
        return pd.DataFrame(rows).sort_values(["Won", "Team"], ascending=[False, True])

    def toss_analysis(self):
        valid = self.df[
            self.df["winner"].ne("No Result") &
            self.df["toss_winner"].notna()
        ]
        won = int((valid["toss_winner"] == valid["winner"]).sum())
        lost = int(len(valid) - won)
        pct = won / len(valid) * 100 if len(valid) else 0
        print(f"\nMatches with a winner and toss winner: {len(valid)}")
        print(f"Toss winner won the match          : {won}")
        print(f"Toss winner lost the match         : {lost}")
        print(f"Toss winner win percentage         : {pct:.2f}%")
        print("Note: tied/no-result matches are excluded.")

    def venue_analysis(self, venue):
        matches = self.df[self.df["venue"].str.casefold() == venue.casefold()]
        if matches.empty:
            available = sorted(self.df["venue"].dropna().unique())
            raise ValueError("Venue not found. Available venues include: " + ", ".join(available[:12]))
        valid = matches[matches["winner"].ne("No Result")]
        if "result" in valid.columns and "win_by_runs" in valid.columns and "win_by_wickets" in valid.columns:
            runs = pd.to_numeric(valid["win_by_runs"], errors="coerce").fillna(0)
            wickets = pd.to_numeric(valid["win_by_wickets"], errors="coerce").fillna(0)
            batting_first = int((runs > 0).sum())
            fielding_first = int((wickets > 0).sum())
        else:
            # Dataset convention: win_by_runs > 0 means batting-first win;
            # win_by_wickets > 0 means chasing/fielding-first win.
            batting_first = fielding_first = 0
            print("This dataset does not contain win_by_runs/win_by_wickets; innings-order split unavailable.")
        total = batting_first + fielding_first
        print(f"\nVenue: {venue}")
        print(f"Matches with a winner : {len(valid)}")
        print(f"Won batting first     : {batting_first} ({batting_first / total * 100 if total else 0:.2f}%)")
        print(f"Won fielding first    : {fielding_first} ({fielding_first / total * 100 if total else 0:.2f}%)")

    def top_player_awards(self):
        if "player_of_match" not in self.df.columns:
            raise ValueError("The dataset has no player_of_match column.")
        return (self.df["player_of_match"].dropna()
                .value_counts().head(10).rename_axis("Player")
                .reset_index(name="Awards"))

    def head_to_head(self, team1, team2):
        known = set(self.df["team1"].dropna()) | set(self.df["team2"].dropna())
        lookup = {str(t).casefold(): t for t in known}
        if team1.casefold() not in lookup or team2.casefold() not in lookup:
            raise ValueError("Team not found. Please check the spelling and try again.")
        a, b = lookup[team1.casefold()], lookup[team2.casefold()]
        matches = self.df[
            ((self.df["team1"] == a) & (self.df["team2"] == b)) |
            ((self.df["team1"] == b) & (self.df["team2"] == a))
        ]
        a_wins = int((matches["winner"] == a).sum())
        b_wins = int((matches["winner"] == b).sum())
        no_result = int(matches["winner"].eq("No Result").sum())
        print(f"\n{a} vs {b}")
        print(f"Matches played : {len(matches)}")
        print(f"{a} won : {a_wins}")
        print(f"{b} won : {b_wins}")
        print(f"No result : {no_result}")

    def create_charts(self):
        teams = self.team_performance()
        valid = self.df[self.df["winner"].ne("No Result") & self.df["toss_winner"].notna()]
        toss_won = int((valid["toss_winner"] == valid["winner"]).sum())
        toss_lost = int(len(valid) - toss_won)
        seasons = self.df.groupby("season").size()
        make_charts(teams, {"won": toss_won, "lost": toss_lost}, seasons)

    def build_report(self):
        valid = self.df[self.df["winner"].ne("No Result") & self.df["toss_winner"].notna()]
        toss_won = int((valid["toss_winner"] == valid["winner"]).sum())
        toss_pct = toss_won / len(valid) * 100 if len(valid) else 0
        lines = [
            "IPL MATCH ANALYZER REPORT",
            "=" * 60,
            f"Dataset: {self.filepath}",
            f"Rows: {len(self.df)}",
            f"Columns: {len(self.raw.columns)}",
            f"Seasons: {', '.join(sorted(self.df['season'].unique(), key=str))}",
            "",
            "TEAM PERFORMANCE",
            self.team_performance().to_string(index=False),
            "",
            "TOSS ANALYSIS",
            f"Matches considered: {len(valid)}",
            f"Toss winner won: {toss_won}",
            f"Toss winner lost: {len(valid) - toss_won}",
            f"Toss winner win percentage: {toss_pct:.2f}%",
            "",
            "TOP 10 PLAYER OF THE MATCH AWARDS",
            self.top_player_awards().to_string(index=False),
            "",
            "CONCLUSION",
            f"In this dataset, the toss winner won {toss_pct:.2f}% of matches with a recorded winner and toss winner. "
            "This is a descriptive association, not proof that winning the toss causes a team to win."
        ]
        return "\n".join(lines)

    def save_report(self, filename):
        path = Path(filename)
        if path.suffix.lower() not in {".txt", ".csv"}:
            path = path.with_suffix(".txt")
        path.parent.mkdir(parents=True, exist_ok=True)
        if path.suffix.lower() == ".csv":
            self.team_performance().to_csv(path, index=False)
        else:
            path.write_text(self.build_report(), encoding="utf-8")
        return f"Report saved to {path}"
