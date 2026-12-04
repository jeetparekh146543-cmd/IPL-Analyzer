import pandas as pd

TEAM_ALIASES = {
    "Delhi Daredevils": "Delhi Capitals",
    "Kings XI Punjab": "Punjab Kings",
    "Deccan Chargers": "Sunrisers Hyderabad",  # Historical franchise naming is normalised for consistency.
    "Rising Pune Supergiant": "Rising Pune Supergiants",
}

def clean_matches(df):
    """Standardise common IPL fields while retaining the original dataset columns."""
    df = df.copy()
    df.columns = [str(c).strip() for c in df.columns]

    required = ["team1", "team2", "toss_winner", "winner", "venue", "season"]
    missing = [c for c in required if c not in df.columns]
    if missing:
        raise ValueError(
            "The matches.csv file is missing required columns: "
            + ", ".join(missing)
            + ". Check that you downloaded the IPL matches.csv file."
        )

    text_columns = [
        "team1", "team2", "toss_winner", "winner", "venue",
        "season", "toss_decision", "player_of_match", "result"
    ]
    for col in text_columns:
        if col in df.columns:
            df[col] = df[col].astype("string").str.strip()
            df[col] = df[col].replace({"": pd.NA, "nan": pd.NA, "None": pd.NA})

    for col in ["team1", "team2", "toss_winner", "winner"]:
        if col in df.columns:
            df[col] = df[col].replace(TEAM_ALIASES)

    # Treat missing winner values as no-result/tied matches; do not count them as wins.
    df["winner"] = df["winner"].fillna("No Result")
    df["venue"] = df["venue"].fillna("Unknown Venue")
    df["season"] = df["season"].fillna("Unknown Season").astype(str).str.strip()
    return df

def missing_value_report(df):
    return df.isna().sum().rename("Missing values").to_frame()
