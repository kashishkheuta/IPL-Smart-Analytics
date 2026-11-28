import pandas as pd
from pathlib import Path

# Load cleaned IPL dataset
df = pd.read_csv(
    "data/processed/cleaned_ipl_deliveries.csv",
    low_memory=False
)

print("IPL DATASET LOADED SUCCESSFULLY!")

print("\nDATASET SHAPE:")
print(df.shape)

print("\nFIRST FIVE ROWS:")
print(df.head())
# Calculate total runs

df["total_runs"] = (
    df["runs_off_bat"] + df["extras"]
)

print("\nTOTAL RUNS:")
print(df["total_runs"].sum())

print("\nSAMPLE RUNS:")
print(df[[
    "runs_off_bat",
    "extras",
    "total_runs"
]].head(10))
# Identify wicket events

df["is_wicket"] = df["wicket_type"].notna().astype(int)

print("\nTOTAL WICKET EVENTS:")
print(df["is_wicket"].sum())
# Convert missing extras to zero for this calculation

df["wides"] = pd.to_numeric(
    df["wides"], errors="coerce"
).fillna(0)

df["noballs"] = pd.to_numeric(
    df["noballs"], errors="coerce"
).fillna(0)

# Calculate legal deliveries

df["legal_ball"] = (
    (df["wides"] == 0) &
    (df["noballs"] == 0)
).astype(int)

print("\nTOTAL LEGAL BALLS:")
print(df["legal_ball"].sum())
# Create innings-level dataset

innings_features = df.groupby(
    ["match_id", "season", "innings",
     "batting_team", "bowling_team"],
    as_index=False
).agg(
    total_runs=("total_runs", "sum"),
    wickets=("is_wicket", "sum"),
    legal_balls=("legal_ball", "sum")
)

# Calculate run rate

innings_features["run_rate"] = (
    innings_features["total_runs"] /
    innings_features["legal_balls"].replace(0, pd.NA)
) * 6

print("\nINNINGS FEATURES:")
print(innings_features.head(10))

print("\nINNINGS DATASET SHAPE:")
print(innings_features.shape)
# Save feature dataset

Path("data/processed").mkdir(
    parents=True, exist_ok=True
)

innings_features.to_csv(
    "data/processed/innings_features.csv",
    index=False
)

print("\nINNINGS FEATURES SAVED SUCCESSFULLY!")