from pathlib import Path
import matplotlib.pyplot as plt

def make_charts(team_table, toss_counts, season_counts, output_dir="charts"):
    out = Path(output_dir)
    out.mkdir(parents=True, exist_ok=True)

    # Chart 1: wins by team
    if not team_table.empty:
        ordered = team_table.sort_values("Won", ascending=False)
        plt.figure(figsize=(12, 6))
        plt.bar(ordered["Team"], ordered["Won"])
        plt.title("IPL Matches Won by Each Team")
        plt.xlabel("Team")
        plt.ylabel("Matches won")
        plt.xticks(rotation=45, ha="right")
        plt.tight_layout()
        plt.savefig(out / "team_wins.png", dpi=150)
        plt.close()

    # Chart 2: toss winner match result
    labels = ["Toss winner won", "Toss winner lost"]
    values = [toss_counts.get("won", 0), toss_counts.get("lost", 0)]
    if sum(values):
        plt.figure(figsize=(7, 7))
        plt.pie(values, labels=labels, autopct="%1.1f%%", startangle=90)
        plt.title("Did the Toss Winner Win the Match?")
        plt.tight_layout()
        plt.savefig(out / "toss_analysis.png", dpi=150)
        plt.close()

    # Chart 3: matches per season
    if not season_counts.empty:
        plt.figure(figsize=(11, 6))
        plt.plot(season_counts.index.astype(str), season_counts.values, marker="o")
        plt.title("IPL Matches Played in Each Season")
        plt.xlabel("Season")
        plt.ylabel("Number of matches")
        plt.xticks(rotation=45, ha="right")
        plt.tight_layout()
        plt.savefig(out / "season_matches.png", dpi=150)
        plt.close()

    print(f"Charts saved in: {out.resolve()}")
