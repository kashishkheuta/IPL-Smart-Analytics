
import pandas as pd
from collections import defaultdict, deque
from pathlib import Path

# STEP 1: LOAD DATASET

df = pd.read_csv(
    "data/processed/cleaned_match_dataset.csv"
)

print("IPL DATASET LOADED!")
print("Original shape:", df.shape)


# STEP 2: CONVERT DATE AND SORT

df["date"] = pd.to_datetime(df["date"], errors="coerce")
df = df.dropna(subset=["date"])

df = df.sort_values(
    ["date", "match_id"]
).reset_index(drop=True)


# STEP 3: INITIALIZE HISTORICAL RECORDS

matches_played = defaultdict(int)
matches_won = defaultdict(int)

head_to_head_played = defaultdict(int)
head_to_head_won = defaultdict(int)

# Store the last 5 match results for every team
recent_results = defaultdict(lambda: deque(maxlen=5))

feature_rows = []


# STEP 4: PROCESS MATCHES DATE BY DATE

for date, daily_matches in df.groupby("date", sort=True):

    daily_records = []

    # Calculate features before updating today's results

    for _, match in daily_matches.iterrows():

        team1 = match["team1"]
        team2 = match["team2"]
        winner = match["winner"]

        pair = (team1, team2)

        # Previous matches
        team1_count = matches_played[team1]
        team2_count = matches_played[team2]

        # Historical win rates
        team1_rate = (
            matches_won[team1] / team1_count
            if team1_count > 0 else 0.5
        )

        team2_rate = (
            matches_won[team2] / team2_count
            if team2_count > 0 else 0.5
        )

        # Win rate advantage
        win_rate_advantage = team1_rate - team2_rate

        # Head-to-head history
        h2h_count = head_to_head_played[pair]

        h2h_rate = (
            head_to_head_won[pair] / h2h_count
            if h2h_count > 0 else 0.5
        )

        # Recent form: last 5 matches
        team1_recent = (
            sum(recent_results[team1]) /
            len(recent_results[team1])
            if len(recent_results[team1]) > 0 else 0.5
        )

        team2_recent = (
            sum(recent_results[team2]) /
            len(recent_results[team2])
            if len(recent_results[team2]) > 0 else 0.5
        )

        # Target
        target = 1 if winner == team1 else 0

        daily_records.append({

            "match_id": match["match_id"],
            "date": date,

            "team1": team1,
            "team2": team2,

            "team1_matches_before": team1_count,
            "team2_matches_before": team2_count,

            "team1_win_rate_before": team1_rate,
            "team2_win_rate_before": team2_rate,

            "team1_win_rate_advantage": win_rate_advantage,

            "team1_h2h_win_rate_before": h2h_rate,

            "team1_recent_form_5": team1_recent,
            "team2_recent_form_5": team2_recent,

            "target": target
        })

    # Save today's features
    feature_rows.extend(daily_records)

    # STEP 5: UPDATE HISTORICAL RECORDS
    # Only after all matches of the date are processed

    for _, match in daily_matches.iterrows():

        team1 = match["team1"]
        team2 = match["team2"]
        winner = match["winner"]

        matches_played[team1] += 1
        matches_played[team2] += 1

        head_to_head_played[(team1, team2)] += 1
        head_to_head_played[(team2, team1)] += 1

        if winner == team1:

            matches_won[team1] += 1
            head_to_head_won[(team1, team2)] += 1

        elif winner == team2:

            matches_won[team2] += 1
            head_to_head_won[(team2, team1)] += 1

        # Store results for future recent-form calculations
        recent_results[team1].append(
            1 if winner == team1 else 0
        )

        recent_results[team2].append(
            1 if winner == team2 else 0
        )


# STEP 6: CREATE FINAL DATASET

feature_df = pd.DataFrame(feature_rows)

print("\nPRE-MATCH FEATURE DATASET:")
print(feature_df.head())

print("\nDATASET SHAPE:")
print(feature_df.shape)

print("\nFEATURE SUMMARY:")
print(
    feature_df[
        [
            "team1_win_rate_advantage",
            "team1_recent_form_5",
            "team2_recent_form_5",
            "team1_h2h_win_rate_before"
        ]
    ].describe()
)

print("\nUNIQUE RECENT FORM VALUES:")
print("Team 1:", feature_df["team1_recent_form_5"].nunique())
print("Team 2:", feature_df["team2_recent_form_5"].nunique())


# STEP 7: SAVE DATASET

output_folder = Path("data/processed")
output_folder.mkdir(parents=True, exist_ok=True)

feature_df.to_csv(
    output_folder / "pre_match_features.csv",
    index=False
)

print("\nPRE-MATCH FEATURES SAVED SUCCESSFULLY!")
