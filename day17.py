
import pandas as pd
import matplotlib.pyplot as plt

from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans
from sklearn.decomposition import PCA

# STEP 1: Load dataset

df = pd.read_csv(
    "data/processed/pre_match_features.csv"
)

# STEP 2: Select numerical features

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

X = df[features]

# STEP 3: Scale features

scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

# STEP 4: Apply K-Means

kmeans = KMeans(
    n_clusters=3,
    random_state=42,
    n_init=10
)

clusters = kmeans.fit_predict(X_scaled)

# STEP 5: Apply PCA

pca = PCA(n_components=2)

X_pca = pca.fit_transform(X_scaled)

# STEP 6: Create graph

plt.figure(figsize=(10, 6))

scatter = plt.scatter(
    X_pca[:, 0],
    X_pca[:, 1],
    c=clusters,
    alpha=0.7
)

plt.title("IPL Match Clusters Using K-Means and PCA")
plt.xlabel("Principal Component 1")
plt.ylabel("Principal Component 2")

plt.colorbar(scatter, label="Cluster")

plt.grid(alpha=0.3)
plt.tight_layout()

# STEP 7: Save graph

plt.savefig(
    "graphs/kmeans_clusters_pca.png",
    dpi=300
)

plt.show()

print("K-MEANS PCA GRAPH SAVED SUCCESSFULLY!")

print(
    "\nPCA explained variance:",
    pca.explained_variance_ratio_
)

print(
    "Total explained variance:",
    pca.explained_variance_ratio_.sum()
)
