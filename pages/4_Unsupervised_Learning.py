
import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

st.set_page_config(
    page_title="IPL Unsupervised Learning",
    page_icon="🔬",
    layout="wide"
)

from style import apply_style
apply_style()

# ---------------- CUSTOM DESIGN ----------------

st.markdown("""
<style>
.ml-hero {
    background: linear-gradient(120deg,#101858,#34218C,#0878B9);
    padding: 30px;
    border-radius: 18px;
    color: white;
    margin-bottom: 25px;
}
.ml-hero h1 {
    color: white !important;
    font-size: 35px;
}
.ml-hero p {
    color: #E8E8FF;
    font-size: 16px;
}
.ml-card {
    padding: 20px;
    border-radius: 16px;
    text-align: center;
    border: 1px solid #D5CCFA;
    background: linear-gradient(135deg,#FFFFFF,#E9E5FF);
    box-shadow: 0 4px 12px rgba(40,30,100,.07);
    margin-bottom: 12px;
}
.ml-card h2 {
    color: #29216F;
    font-size: 29px;
}
.ml-card p {
    color: #625B91;
}
</style>
""", unsafe_allow_html=True)


# ---------------- HEADER ----------------

st.markdown("""
<div class="ml-hero">
    <div style="font-size:42px">🔬 📊 🏏</div>
    <h1>IPL UNSUPERVISED LEARNING</h1>
    <p>Discover hidden patterns in IPL matches using K-Means and PCA.</p>
</div>
""", unsafe_allow_html=True)


# ---------------- FILE PATHS ----------------

BASE = Path("data/processed")
GRAPH = Path("graphs")

CLUSTER_FILE = BASE / "ipl_clusters.csv"
ANALYSIS_FILE = BASE / "cluster_analysis.csv"
WINNER_FILE = BASE / "cluster_winner_analysis.csv"

PCA_FILE = GRAPH / "kmeans_clusters_pca.png"
ELBOW_FILE = GRAPH / "elbow_method.png"
SILHOUETTE_FILE = GRAPH / "silhouette_scores.png"


# ---------------- LOAD DATA ----------------

@st.cache_data
def load_data():
    clusters = pd.read_csv(CLUSTER_FILE)
    analysis = pd.read_csv(ANALYSIS_FILE)
    winners = pd.read_csv(WINNER_FILE)
    return clusters, analysis, winners

try:
    clusters, analysis, winners = load_data()

except FileNotFoundError as error:
    st.error(f"Required file not found: {error.filename}")
    st.info("Check your data/processed and graphs folders.")
    st.stop()


# ---------------- OVERVIEW ----------------

st.subheader("📊 Clustering Overview")

c1, c2, c3, c4 = st.columns(4)

metrics = [
    ("🏏 Total Matches", f"{len(clusters):,}"),
    ("🔍 Clusters", str(clusters["cluster"].nunique())),
    ("📈 Silhouette Score", "0.1831"),
    ("🎯 PCA Variance", "52.06%")
]

for column, (label, value) in zip([c1,c2,c3,c4], metrics):
    column.markdown(f"""
    <div class="ml-card">
        <p>{label}</p>
        <h2>{value}</h2>
    </div>
    """, unsafe_allow_html=True)


st.divider()


# ---------------- CLUSTER DISTRIBUTION ----------------

st.subheader("🎯 K-Means Cluster Distribution")

cluster_counts = (
    clusters["cluster"]
    .value_counts()
    .sort_index()
    .reset_index()
)

cluster_counts.columns = ["Cluster", "Matches"]

fig1 = px.pie(
    cluster_counts,
    names="Cluster",
    values="Matches",
    hole=0.5,
    color="Cluster",
    color_discrete_sequence=["#5145CD","#18A875","#F4A340"],
    title="Distribution of Matches Across Clusters"
)

fig1.update_traces(textinfo="label+percent+value")

st.plotly_chart(fig1, use_container_width=True)


# ---------------- CLUSTER BAR CHART ----------------

st.subheader("📊 Number of Matches in Each Cluster")

fig2 = px.bar(
    cluster_counts,
    x="Cluster",
    y="Matches",
    color="Cluster",
    text="Matches",
    color_discrete_sequence=["#5145CD","#18A875","#F4A340"],
    title="K-Means Cluster Comparison"
)

fig2.update_traces(textposition="outside")

st.plotly_chart(fig2, use_container_width=True)


# ---------------- CLUSTER CHARACTERISTICS ----------------

st.divider()
st.subheader("🔍 Cluster Characteristics")

st.dataframe(
    analysis,
    use_container_width=True,
    hide_index=True
)


# ---------------- PCA VISUALIZATION ----------------

st.divider()
st.subheader("🎨 PCA Cluster Visualisation")

if PCA_FILE.exists():
    st.image(
        str(PCA_FILE),
        caption="K-Means Clusters Visualised Using PCA",
        use_container_width=True
    )
else:
    st.warning("PCA graph was not found in the graphs folder.")


# ---------------- ELBOW METHOD ----------------

st.divider()
st.subheader("📉 Elbow Method")

if ELBOW_FILE.exists():
    st.image(
        str(ELBOW_FILE),
        caption="Elbow Method for Selecting Number of Clusters",
        use_container_width=True
    )
else:
    st.warning("Elbow method graph was not found.")


# ---------------- SILHOUETTE ANALYSIS ----------------

st.divider()
st.subheader("📈 Silhouette Score Analysis")

if SILHOUETTE_FILE.exists():
    st.image(
        str(SILHOUETTE_FILE),
        caption="Silhouette Scores for Different K Values",
        use_container_width=True
    )
else:
    st.warning("Silhouette graph was not found.")


# ---------------- WINNER DISTRIBUTION ----------------

st.divider()
st.subheader("🏆 Winner Distribution Across Clusters")

st.dataframe(
    winners.round(2),
    use_container_width=True,
    hide_index=True
)

st.info(
    "Winner distribution is analysed after clustering. "
    "The match winner is not used as a K-Means input feature."
)

st.caption(
    "The silhouette score of 0.1831 indicates relatively weak "
    "separation between the clusters. PCA explains approximately "
    "52.06% of the variance using its first two components."
)

st.success("Unsupervised Learning Dashboard loaded successfully! 🏏")
