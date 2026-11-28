import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# Step 1: Locate IPL dataset
folder = Path("data/raw/ipl_csv2")

# Step 2: Find all match CSV files
match_files = sorted([
    file for file in folder.glob("*.csv")
    if not file.stem.endswith("_info")
    and file.name.lower() != "all_matches.csv"
])

print("Total match files:", len(match_files))

# Step 3: Read all match files
dataframes = []

for file in match_files:
    temp = pd.read_csv(file)
    dataframes.append(temp)

# Step 4: Combine all matches
df = pd.concat(dataframes, ignore_index=True)

print("\nCOMBINED DATASET")
print(df.head())

print("\nDataset Shape:", df.shape)

# Step 5: Calculate total runs
df["runs_off_bat"] = pd.to_numeric(
    df["runs_off_bat"], errors="coerce"
).fillna(0)

df["extras"] = pd.to_numeric(
    df["extras"], errors="coerce"
).fillna(0)

df["total_runs"] = df["runs_off_bat"] + df["extras"]

# Save combined dataset
Path("data/processed").mkdir(parents=True, exist_ok=True)

df.to_csv(
    "data/processed/all_ipl_deliveries.csv",
    index=False
)

print("\nAll IPL match files combined successfully!")

# Create graphs folder
Path("graphs").mkdir(parents=True, exist_ok=True)

# GRAPH 1: Matches per season
season_matches = df.groupby("season")["match_id"].nunique()

print("\nMATCHES PER SEASON")
print(season_matches)

plt.figure(figsize=(12, 6))
season_matches.plot(kind="bar")

plt.title("Number of IPL Matches Per Season")
plt.xlabel("Season")
plt.ylabel("Number of Matches")
plt.xticks(rotation=45)

plt.tight_layout()
plt.savefig("graphs/matches_per_season.png")
plt.show()
# GRAPH 2: Total runs scored by each team

team_runs = (
    df.groupby("batting_team")["total_runs"]
    .sum()
    .sort_values(ascending=False)
)

print("\nTOTAL RUNS BY EACH TEAM")
print(team_runs)

plt.figure(figsize=(12, 6))
team_runs.plot(kind="bar")

plt.title("Total Runs Scored by IPL Teams")
plt.xlabel("Teams")
plt.ylabel("Total Runs")
plt.xticks(rotation=45)

plt.tight_layout()
plt.savefig("graphs/total_runs_by_team.png")
plt.show()
# GRAPH 3: Top 10 IPL venues

venue_matches = (
    df.groupby("venue")["match_id"]
    .nunique()
    .sort_values(ascending=False)
    .head(10)
)

print("\nTOP 10 IPL VENUES")
print(venue_matches)

plt.figure(figsize=(12, 6))
venue_matches.plot(kind="bar")

plt.title("Top 10 IPL Venues by Number of Matches")
plt.xlabel("Venue")
plt.ylabel("Number of Matches")
plt.xticks(rotation=45, ha="right")

plt.tight_layout()
plt.savefig("graphs/top_10_venues.png")
plt.show()
# GRAPH 4: Matches played by each team

batting = df[["match_id", "batting_team"]].rename(
    columns={"batting_team": "team"}
)

bowling = df[["match_id", "bowling_team"]].rename(
    columns={"bowling_team": "team"}
)

appearances = pd.concat([batting, bowling])

team_matches = (
    appearances.dropna()
    .drop_duplicates()
    .groupby("team")["match_id"]
    .nunique()
    .sort_values(ascending=False)
)

print("\nMATCHES PLAYED BY EACH TEAM")
print(team_matches)

plt.figure(figsize=(12, 6))
team_matches.plot(kind="bar")

plt.title("Total Matches Played by IPL Teams")
plt.xlabel("Teams")
plt.ylabel("Number of Matches")
plt.xticks(rotation=45)

plt.tight_layout()
plt.savefig("graphs/team_matches.png")
plt.show()
