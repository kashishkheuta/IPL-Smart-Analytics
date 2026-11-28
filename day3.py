import pandas as pd
from pathlib import Path

# Dataset folder
folder = Path("data/raw/ipl_csv2")

# Find all CSV files
csv_files = list(folder.glob("*.csv"))

print("Total CSV files:", len(csv_files))

# Separate match files from info files
match_files = [
    file for file in csv_files
    if not file.stem.endswith("_info")
]

print("Total match files:", len(match_files))

# Select first match
first_match = match_files[0]

print("\nSelected Match:", first_match.name)

# Read match data
df = pd.read_csv(first_match)

# Display first five records
print("\nFIRST FIVE RECORDS")
print(df.head())

# Display dataset shape
print("\nDATASET SHAPE")
print(df.shape)

# Display column names
print("\nCOLUMN NAMES")
print(df.columns.tolist())

# Check missing values
print("\nMISSING VALUES")
print(df.isnull().sum())

# Check duplicates
print("\nDUPLICATE ROWS")
print(df.duplicated().sum())

# Read associated match information
info_file = folder / f"{first_match.stem}_info.csv"

import csv

if info_file.exists():

    print("\nMATCH INFORMATION")

    with open(info_file, "r", encoding="utf-8", newline="") as file:

        reader = csv.reader(file)

        for row in reader:
            print(row)

print("Season:", df["season"].iloc[0])

print("Date:", df["start_date"].iloc[0])

print("Venue:", df["venue"].iloc[0])

print("\nBATTING TEAMS")
print(df["batting_team"].unique())

print("\nBOWLING TEAMS")
print(df["bowling_team"].unique())

print("\nTOTAL RUNS IN SELECTED MATCH")

total_runs = (
    df["runs_off_bat"].sum()
    + df["extras"].sum()
)

print("Total Runs:", total_runs)

print("\nINNINGS COUNT")
print(df["innings"].nunique())
print("\nRUNS IN EACH INNINGS")

df["total_runs"] = (
    df["runs_off_bat"] + df["extras"]
)

innings_runs = df.groupby("innings")["total_runs"].sum()

print(innings_runs)