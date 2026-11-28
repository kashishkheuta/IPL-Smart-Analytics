
import pandas as pd

# STEP 1: Load clustered dataset

df = pd.read_csv(
    "data/processed/ipl_clusters.csv"
)

print("CLUSTERED IPL DATASET LOADED!")
print("Dataset shape:", df.shape)

# STEP 2: Select features

features = [
    "team1_matches_before",
    "team2_matches_before",
    "team1_win_rate_before",
    "team2_win_rate_before",
    "team1_h2h_win_rate_before",
    "team1_win_rate_advantage",
    "team1_recent_form_5",
    "team2_recent_form_5"
]

# STEP 3: Calculate cluster averages

cluster_analysis = df.groupby("cluster")[features].mean()

print("\nCLUSTER PERFORMANCE ANALYSIS:")
print(cluster_analysis.round(3))

# STEP 4: Count matches in each cluster

print("\nMATCHES IN EACH CLUSTER:")
print(df["cluster"].value_counts().sort_index())

# STEP 5: Calculate actual winner distribution
# Used only for post-hoc analysis, not for clustering.

print("\nWINNER DISTRIBUTION BY CLUSTER:")

winner_analysis = pd.crosstab(
    df["cluster"],
    df["target"],
    normalize="index"
) * 100

winner_analysis.columns = [
    "Team 2 Win %",
    "Team 1 Win %"
]

print(winner_analysis.round(2))

# STEP 6: Save cluster analysis

cluster_analysis.to_csv(
    "data/processed/cluster_analysis.csv"
)

winner_analysis.to_csv(
    "data/processed/cluster_winner_analysis.csv"
)

print("\nCLUSTER ANALYSIS SAVED SUCCESSFULLY!")
