
import pandas as pd

from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score

# STEP 1: Load pre-match dataset

df = pd.read_csv(
    "data/processed/pre_match_features.csv"
)

print("IPL DATASET LOADED!")
print("Dataset shape:", df.shape)

# STEP 2: Select numerical features
# Do not include match_id, date, team names or target.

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

# STEP 3: Scale the features

scaler = StandardScaler()

X_scaled = scaler.fit_transform(X)

print("\nFEATURE SCALING COMPLETED!")
print("Scaled data shape:", X_scaled.shape)

# STEP 4: Create K-Means model

kmeans = KMeans(
    n_clusters=3,
    random_state=42,
    n_init=10
)

# STEP 5: Fit the model

clusters = kmeans.fit_predict(X_scaled)

print("\nK-MEANS CLUSTERING COMPLETED!")

# STEP 6: Add cluster labels

df["cluster"] = clusters

# STEP 7: Display cluster distribution

print("\nCLUSTER DISTRIBUTION:")
print(df["cluster"].value_counts().sort_index())

# STEP 8: Calculate silhouette score

score = silhouette_score(X_scaled, clusters)

print("\nSILHOUETTE SCORE:")
print(score)

# STEP 9: Display cluster feature averages

print("\nCLUSTER CHARACTERISTICS:")

print(
    df.groupby("cluster")[feature_columns].mean().round(3)
)

# STEP 10: Save clustering results

df.to_csv(
    "data/processed/ipl_clusters.csv",
    index=False
)

print("\nCLUSTER DATASET SAVED SUCCESSFULLY!")
