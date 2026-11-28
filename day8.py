
import pandas as pd

# Load match-level dataset
df = pd.read_csv(
    "data/processed/match_level_dataset.csv"
)

print("IPL MATCH DATASET LOADED SUCCESSFULLY!")

print("\nDATASET SHAPE:")
print(df.shape)

print("\nFIRST FIVE ROWS:")
print(df.head())

print("\nCOLUMN NAMES:")
print(df.columns.tolist())

print("\nDATA TYPES:")
print(df.dtypes)

# STEP 4: CHECK MISSING VALUES

print("\nMISSING VALUES IN EACH COLUMN:")

print(df.isnull().sum())

print("\nTOTAL MISSING VALUES:")
print(df.isnull().sum().sum())


# STEP 5: CHECK DUPLICATE MATCHES

print("\nDUPLICATE ROWS:")
print(df.duplicated().sum())

print("\nDUPLICATE MATCH IDs:")
print(df["match_id"].duplicated().sum())


# STEP 6: CHECK UNIQUE TEAMS

all_teams = pd.concat([
    df["team1"],
    df["team2"]
])

print("\nTOTAL UNIQUE TEAM NAMES:")
print(all_teams.nunique())

print("\nTEAM NAMES:")
print(sorted(all_teams.unique()))

# STEP 6: STANDARDISE TEAM NAMES

clean_df = df.copy()

team_mapping = {
    "Delhi Daredevils": "Delhi Capitals",
    "Kings XI Punjab": "Punjab Kings",
    "Royal Challengers Bangalore": "Royal Challengers Bengaluru",
    "Rising Pune Supergiant": "Rising Pune Supergiants"
}

# Apply mapping to all team-related columns
team_columns = [
    "team1",
    "team2",
    "winner",
    "toss_winner"
]

for column in team_columns:
    clean_df[column] = clean_df[column].replace(team_mapping)


# Check updated team names
all_teams = pd.concat([
    clean_df["team1"],
    clean_df["team2"]
])

print("\nTEAM NAMES AFTER STANDARDISATION:")
print(sorted(all_teams.unique()))

print("\nTOTAL UNIQUE TEAMS AFTER CLEANING:")
print(all_teams.nunique())


# STEP 7: SAVE CLEANED DATASET

clean_df.to_csv(
    "data/processed/cleaned_match_dataset.csv",
    index=False
)

print("\nCLEANED MATCH DATASET SAVED SUCCESSFULLY!")

import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

# Load cleaned dataset
clean_df = pd.read_csv(
    "data/processed/cleaned_match_dataset.csv"
)

# Create graphs folder
graph_folder = Path("graphs")
graph_folder.mkdir(exist_ok=True)

sns.set_theme(style="whitegrid")


# GRAPH 1: MOST MATCHES WON

plt.figure(figsize=(12, 6))

wins = clean_df["winner"].value_counts()

sns.barplot(
    x=wins.values,
    y=wins.index
)

plt.title("IPL Teams - Total Matches Won")
plt.xlabel("Matches Won")
plt.ylabel("Teams")
plt.tight_layout()

plt.savefig(graph_folder / "team_wins.png")
plt.show()


# GRAPH 2: MOST MATCHES PLAYED

plt.figure(figsize=(12, 6))

matches_played = pd.concat([
    clean_df["team1"],
    clean_df["team2"]
]).value_counts()

sns.barplot(
    x=matches_played.values,
    y=matches_played.index
)

plt.title("IPL Teams - Total Matches Played")
plt.xlabel("Matches Played")
plt.ylabel("Teams")
plt.tight_layout()

plt.savefig(graph_folder / "matches_played.png")
plt.show()


# GRAPH 3: WIN DISTRIBUTION

plt.figure(figsize=(9, 9))

plt.pie(
    wins.values,
    labels=wins.index,
    autopct="%1.1f%%",
    startangle=90
)

plt.title("IPL Match Win Distribution")
plt.tight_layout()

plt.savefig(graph_folder / "win_distribution.png")
plt.show()


print("\nALL THREE GRAPHS SAVED SUCCESSFULLY!")
