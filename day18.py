
import pandas as pd
import matplotlib.pyplot as plt

from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score

# STEP 1: Load dataset

df = pd.read_csv(
    "data/processed/pre_match_features.csv"
)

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

X = df[features]

# STEP 3: Scale features

scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

# STEP 4: Test different K values

inertia_values = []
silhouette_values = []

k_values = range(2, 9)

for k in k_values:

    model = KMeans(
        n_clusters=k,
        random_state=42,
        n_init=10
    )

    labels = model.fit_predict(X_scaled)

    inertia_values.append(model.inertia_)

    score = silhouette_score(X_scaled, labels)

    silhouette_values.append(score)

    print(
        f"K = {k}, "
        f"Inertia = {model.inertia_:.2f}, "
        f"Silhouette = {score:.4f}"
    )

# STEP 5: Elbow graph

plt.figure(figsize=(8, 5))

plt.plot(
    list(k_values),
    inertia_values,
    marker="o"
)

plt.title("Elbow Method for Optimal K")
plt.xlabel("Number of Clusters (K)")
plt.ylabel("Inertia")

plt.grid(alpha=0.3)
plt.tight_layout()

plt.savefig(
    "graphs/elbow_method.png",
    dpi=300
)

plt.show()

# STEP 6: Silhouette graph

plt.figure(figsize=(8, 5))

plt.plot(
    list(k_values),
    silhouette_values,
    marker="o"
)

plt.title("Silhouette Score for Different K Values")
plt.xlabel("Number of Clusters (K)")
plt.ylabel("Silhouette Score")

plt.grid(alpha=0.3)
plt.tight_layout()

plt.savefig(
    "graphs/silhouette_scores.png",
    dpi=300
)

plt.show()

print("\nGRAPHS SAVED SUCCESSFULLY!")
