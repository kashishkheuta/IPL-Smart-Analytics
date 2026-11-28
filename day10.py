
import pandas as pd
from pathlib import Path

# STEP 1: LOAD PRE-MATCH FEATURES

df = pd.read_csv(
    "data/processed/pre_match_features.csv"
)

df["date"] = pd.to_datetime(df["date"])

print("PRE-MATCH DATASET LOADED!")
print("Dataset shape:", df.shape)


# STEP 2: SORT CHRONOLOGICALLY

df = df.sort_values(
    ["date", "match_id"]
).reset_index(drop=True)


# STEP 3: SELECT INPUT FEATURES


feature_columns = [
    "team1_matches_before",
    "team2_matches_before",
    "team1_win_rate_before",
    "team2_win_rate_before",
    "team1_h2h_win_rate_before",
    "team1_win_rate_advantage",
    "team1_recent_form_5",
    "team2_recent_form_5"
]


X = df[feature_columns]

# Target variable
y = df["target"]

# STEP 4: CHRONOLOGICAL SPLIT WITHOUT SHARING DATES

split_index = int(len(df) * 0.80)

# Select the date at the 80% boundary
cutoff_date = df.iloc[split_index]["date"]

# All matches before cutoff go to training
train_mask = df["date"] < cutoff_date

# Matches on or after cutoff go to testing
test_mask = df["date"] >= cutoff_date

X_train = X.loc[train_mask]
X_test = X.loc[test_mask]

y_train = y.loc[train_mask]
y_test = y.loc[test_mask]




# STEP 5: DISPLAY RESULTS

print("\nTRAINING DATA SHAPE:")
print(X_train.shape)

print("\nTESTING DATA SHAPE:")
print(X_test.shape)

print("\nTRAINING TARGET SHAPE:")
print(y_train.shape)

print("\nTESTING TARGET SHAPE:")
print(y_test.shape)


print("\nTRAINING DATE RANGE:")
print(df.loc[train_mask, "date"].min())
print("to")
print(df.loc[train_mask, "date"].max())

print("\nTESTING DATE RANGE:")
print(df.loc[test_mask, "date"].min())
print("to")
print(df.loc[test_mask, "date"].max())

print("\nCOMMON DATES:")
common_dates = set(df.loc[train_mask, "date"]) & set(df.loc[test_mask, "date"])
print(common_dates)

print("\nTOTAL MATCHES:")
print(len(X_train) + len(X_test))



# STEP 6: SAVE TRAINING AND TESTING DATA

output_folder = Path("data/processed")
output_folder.mkdir(parents=True, exist_ok=True)

train_df = X_train.copy()
train_df["target"] = y_train

test_df = X_test.copy()
test_df["target"] = y_test

train_df.to_csv(
    output_folder / "train_data.csv",
    index=False
)

test_df.to_csv(
    output_folder / "test_data.csv",
    index=False
)

print("\nTRAINING AND TESTING DATA SAVED SUCCESSFULLY!")
