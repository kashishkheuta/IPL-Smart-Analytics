
import pandas as pd
import joblib
from pathlib import Path

# Project folder
BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data" / "processed"

print("=" * 55)
print("       IPL SMART ANALYTICS - PROJECT VALIDATION")
print("=" * 55)

# Files to check
files = {
    "Match Dataset": DATA_DIR / "cleaned_match_dataset.csv",
    "Delivery Dataset": DATA_DIR / "cleaned_ipl_deliveries.csv",
    "Pre-Match Features": DATA_DIR / "pre_match_features.csv",
    "Cluster Dataset": DATA_DIR / "ipl_clusters.csv",
    "Model File": DATA_DIR / "logistic_model.pkl"
}

# ------------------------------------------------
# 1. CHECK FILE EXISTENCE
# ------------------------------------------------

print("\n1. CHECKING PROJECT FILES")

for name, path in files.items():
    if path.exists():
        print(f"PASS: {name} exists")
    else:
        print(f"FAIL: {name} is missing")

# ------------------------------------------------
# 2. CHECK MATCH DATASET
# ------------------------------------------------

print("\n2. CHECKING MATCH DATASET")

match_path = files["Match Dataset"]

if match_path.exists():
    matches = pd.read_csv(match_path)

    print("Shape:", matches.shape)
    print("Missing values:", matches.isnull().sum().sum())
    print("Duplicate rows:", matches.duplicated().sum())
    print("Duplicate match IDs:", matches["match_id"].duplicated().sum())

    required = [
        "match_id", "team1", "team2", "winner"
    ]

    missing_columns = [
        col for col in required if col not in matches.columns
    ]

    if not missing_columns:
        print("PASS: Required match columns exist")
    else:
        print("FAIL: Missing columns:", missing_columns)


# ------------------------------------------------
# 3. CHECK DELIVERY DATASET
# ------------------------------------------------

print("\n3. CHECKING DELIVERY DATASET")

delivery_path = files["Delivery Dataset"]

if delivery_path.exists():
    deliveries = pd.read_csv(
        delivery_path,
        low_memory=False
    )

    print("Shape:", deliveries.shape)
    print("Total missing cells:", deliveries.isnull().sum().sum())

    print("\nColumns with most missing values:")
    print(
        deliveries.isnull().sum()
        .sort_values(ascending=False)
        .head(10)
    )

    print("Duplicate rows:", deliveries.duplicated().sum())

# ------------------------------------------------
# 4. CHECK PRE-MATCH FEATURES
# ------------------------------------------------

print("\n4. CHECKING PRE-MATCH FEATURES")

feature_path = files["Pre-Match Features"]

if feature_path.exists():
    features = pd.read_csv(feature_path)

    print("Shape:", features.shape)
    print("Missing values:", features.isnull().sum().sum())

    model_columns = [
        "team1_matches_before",
        "team2_matches_before",
        "team1_win_rate_before",
        "team2_win_rate_before",
        "team1_h2h_win_rate_before",
        "team1_win_rate_advantage",
        "team1_recent_form_5",
        "team2_recent_form_5"
    ]

    missing_features = [
        col for col in model_columns
        if col not in features.columns
    ]

    if not missing_features:
        print("PASS: All eight model features exist")
    else:
        print("FAIL: Missing features:", missing_features)

    if "target" in features.columns:
        print("\nTarget distribution:")
        print(features["target"].value_counts())

# ------------------------------------------------
# 5. CHECK CLUSTER DATASET
# ------------------------------------------------

print("\n5. CHECKING CLUSTER DATASET")

cluster_path = files["Cluster Dataset"]

if cluster_path.exists():
    clusters = pd.read_csv(cluster_path)

    print("Shape:", clusters.shape)

    if "cluster" in clusters.columns:
        print("Number of clusters:", clusters["cluster"].nunique())
        print("Cluster distribution:")
        print(clusters["cluster"].value_counts().sort_index())
    else:
        print("WARNING: Cluster column not found")

# ------------------------------------------------
# 6. CHECK TRAINED MODEL
# ------------------------------------------------

print("\n6. CHECKING TRAINED MODEL")

model_path = files["Model File"]

if model_path.exists() and feature_path.exists():
    try:
        model = joblib.load(model_path)
        print("PASS: Model loaded successfully")

        if hasattr(model, "feature_names_in_"):
            model_features = list(model.feature_names_in_)
            print("Model feature names:", model_features)

            if model_features == model_columns:
                print("PASS: Model feature order matches")
            else:
                print("WARNING: Check model feature order")

        if all(col in features.columns for col in model_columns):
            sample = features[model_columns].head(1)

            prediction = model.predict(sample)
            probability = model.predict_proba(sample)

            print("Sample prediction:", prediction[0])
            print("Sample probabilities:", probability[0])
            print("PASS: Model prediction test successful")

    except Exception as error:
        print("FAIL: Model testing error:", error)

# ------------------------------------------------
# FINAL MESSAGE
# ------------------------------------------------

print("\n" + "=" * 55)
print("             VALIDATION FINISHED")
print("=" * 55)
print("Review all PASS, FAIL and WARNING messages above.")
