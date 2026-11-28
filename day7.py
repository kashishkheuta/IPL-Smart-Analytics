
import pandas as pd
import csv
from pathlib import Path

# --------------------------------
# STEP 1: LOAD INNINGS DATASET
# --------------------------------

df = pd.read_csv("data/processed/innings_features.csv")

raw_folder = Path("data/raw/ipl_csv2")

print("Innings dataset loaded:", df.shape)


# --------------------------------
# STEP 2: READ MATCH INFORMATION
# --------------------------------

def get_match_info(match_id):

    info_file = raw_folder / f"{match_id}_info.csv"
    match_info = {}

    if not info_file.exists():
        return match_info

    with open(
        info_file,
        "r",
        encoding="utf-8-sig",
        newline=""
    ) as file:

        reader = csv.reader(file)

        for row in reader:

            if len(row) >= 3 and row[0] == "info":
                key = row[1]
                value = row[2]

                match_info[key] = value

    return match_info


# --------------------------------
# STEP 3: CREATE MATCH-LEVEL DATA
# --------------------------------

match_rows = []

skipped_innings = 0
skipped_results = 0
invalid_winners = 0

for match_id, match_data in df.groupby("match_id"):

    # Select only the first two regular innings
    first_innings = match_data[
        match_data["innings"] == 1
    ]

    second_innings = match_data[
        match_data["innings"] == 2
    ]

    # Both innings must exist exactly once
    if len(first_innings) != 1 or len(second_innings) != 1:
        skipped_innings += 1
        continue

    first = first_innings.iloc[0]
    second = second_innings.iloc[0]

    # Read actual match result
    info = get_match_info(match_id)

    winner = info.get("winner")
    outcome = info.get("outcome")
    eliminator = info.get("eliminator")

    # A Super Over decides tied matches
    if not winner and outcome == "tie":
        winner = eliminator

    # Exclude matches without a confirmed winner
    if not winner or outcome == "no result":
        skipped_results += 1
        continue

    # Check that winner is one of the two teams
    teams = [
        first["batting_team"],
        second["batting_team"]
    ]

    if winner not in teams:
        invalid_winners += 1
        continue

    # Store match information
    match_rows.append({

        "match_id": match_id,

        "season": info.get("season"),
        "date": info.get("date"),
        "venue": info.get("venue"),

        "team1": first["batting_team"],
        "team2": second["batting_team"],

        "team1_runs": first["total_runs"],
        "team2_runs": second["total_runs"],

        "team1_wickets": first["wickets"],
        "team2_wickets": second["wickets"],

        "team1_run_rate": first["run_rate"],
        "team2_run_rate": second["run_rate"],

        "toss_winner": info.get("toss_winner"),
        "toss_decision": info.get("toss_decision"),

        "winner": winner

    })


# --------------------------------
# STEP 4: CREATE FINAL DATAFRAME
# --------------------------------

match_df = pd.DataFrame(match_rows)

print("\nMATCH-LEVEL DATASET CREATED!")

print("\nDATASET SHAPE:")
print(match_df.shape)

print("\nFIRST FIVE MATCHES:")
print(match_df.head())

print("\nSKIPPED - MISSING/UNUSUAL INNINGS:", skipped_innings)
print("SKIPPED - NO CONFIRMED RESULT:", skipped_results)
print("SKIPPED - INVALID WINNER:", invalid_winners)

print("\nWINNER DISTRIBUTION:")
print(match_df["winner"].value_counts())


# --------------------------------
# STEP 5: SAVE DATASET
# --------------------------------

output_folder = Path("data/processed")
output_folder.mkdir(parents=True, exist_ok=True)

output_file = output_folder / "match_level_dataset.csv"

match_df.to_csv(output_file, index=False)

print("\nMATCH-LEVEL DATASET SAVED!")
print("File:", output_file)
