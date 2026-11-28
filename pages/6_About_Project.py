
import streamlit as st
import pandas as pd

# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="About IPL Smart Analytics",
    page_icon="🏏",
    layout="wide"
)

from style import apply_style
apply_style()


# --------------------------------------------------
# CUSTOM DESIGN
# --------------------------------------------------

st.markdown("""
<style>
.stApp {
    background: #F3F5FF;
}

.about-hero {
    background: linear-gradient(120deg,#111747,#35218C,#0878B9);
    padding: 35px;
    border-radius: 20px;
    color: white;
    margin-bottom: 28px;
}

.about-hero h1 {
    color: white !important;
    font-size: 38px;
    font-weight: 800;
}

.about-hero p {
    color: #E6E9FF;
    font-size: 16px;
}

.about-card {
    background: linear-gradient(135deg,#FFFFFF,#EAE7FF);
    border: 1px solid #D7D0FA;
    border-radius: 16px;
    padding: 20px;
    text-align: center;
    min-height: 135px;
    margin-bottom: 12px;
    box-shadow: 0 4px 12px rgba(35,25,100,.06);
}

.about-card h2 {
    color: #29216F;
    font-size: 27px;
}

.about-card p {
    color: #625B91;
}

.section-heading {
    color: #20245F;
    font-size: 25px;
    font-weight: 750;
    margin-top: 15px;
    margin-bottom: 15px;
}

</style>
""", unsafe_allow_html=True)


# --------------------------------------------------
# HERO SECTION
# --------------------------------------------------

st.markdown("""
<div class="about-hero">
    <div style="font-size:48px">🏏 🏆 📊</div>
    <h1>ABOUT IPL SMART ANALYTICS</h1>
    <p>Machine Learning Based IPL Match Analysis and Prediction System</p>
    <p>📈 Data Analysis • 🤖 Machine Learning • 🔍 Cricket Insights</p>
</div>
""", unsafe_allow_html=True)


# --------------------------------------------------
# PROJECT OVERVIEW
# --------------------------------------------------

st.markdown(
    '<div class="section-heading">🌟 Project Overview</div>',
    unsafe_allow_html=True
)

st.write("""
IPL Smart Analytics is an interactive cricket analytics
platform that uses historical IPL data to study teams,
players, match patterns and experimental match predictions.
""")

c1, c2, c3, c4 = st.columns(4)

cards = [
    (c1, "🏏 Matches", "1,234"),
    (c2, "📦 Deliveries", "295,732"),
    (c3, "👕 Team Names", "15"),
    (c4, "🔍 Clusters", "3")
]

for column, label, value in cards:
    column.markdown(f"""
    <div class="about-card">
        <p>{label}</p>
        <h2>{value}</h2>
    </div>
    """, unsafe_allow_html=True)


st.divider()


# --------------------------------------------------
# PROJECT OBJECTIVES
# --------------------------------------------------

st.markdown(
    '<div class="section-heading">🎯 Project Objectives</div>',
    unsafe_allow_html=True
)

col1, col2 = st.columns(2)

with col1:
    st.info("🏆 Analyse historical IPL team performance")
    st.info("🌟 Explore individual player statistics")
    st.info("🤖 Build experimental match prediction models")
    st.info("📊 Compare machine learning algorithms")

with col2:
    st.info("🔍 Discover patterns using K-Means")
    st.info("🎨 Visualise clusters using PCA")
    st.info("📈 Create interactive data visualisations")
    st.info("🌐 Develop a Streamlit web application")


st.divider()


# --------------------------------------------------
# TECHNOLOGIES
# --------------------------------------------------

st.markdown(
    '<div class="section-heading">⚙️ Technologies Used</div>',
    unsafe_allow_html=True
)

technologies = [
    ("🐍 Python", "Core programming language"),
    ("🐼 Pandas", "Data cleaning and analysis"),
    ("🔢 NumPy", "Numerical calculations"),
    ("🤖 Scikit-learn", "Machine learning"),
    ("🌐 Streamlit", "Web application"),
    ("📊 Plotly", "Interactive charts"),
    ("📈 Matplotlib", "Data visualisation"),
    ("💾 Joblib", "Model saving and loading")
]

tech_columns = st.columns(4)

for i, (name, purpose) in enumerate(technologies):
    with tech_columns[i % 4]:
        st.markdown(f"""
        <div class="about-card">
            <h3>{name}</h3>
            <p>{purpose}</p>
        </div>
        """, unsafe_allow_html=True)


st.divider()


# --------------------------------------------------
# MACHINE LEARNING METHODS
# --------------------------------------------------

st.markdown(
    '<div class="section-heading">🤖 Machine Learning Methods</div>',
    unsafe_allow_html=True
)

col1, col2 = st.columns(2)

with col1:
    st.markdown("### 🔵 Supervised Learning")

    st.markdown("""
    **1. Logistic Regression**

    Classification algorithm for match outcome prediction.

    **2. Decision Tree**

    Predicts outcomes using decision rules.

    **3. Random Forest**

    Combines multiple decision trees.
    """)

with col2:
    st.markdown("### 🟣 Unsupervised Learning")

    st.markdown("""
    **1. K-Means Clustering**

    Groups matches based on similar historical features.

    **2. Principal Component Analysis (PCA)**

    Reduces dimensions to visualise match clusters.
    """)

st.caption(
    "PCA is a dimensionality reduction technique, not a clustering algorithm."
)


st.divider()


# --------------------------------------------------
# PROJECT WORKFLOW
# --------------------------------------------------

st.markdown(
    '<div class="section-heading">🔄 Project Workflow</div>',
    unsafe_allow_html=True
)

workflow = [
    "📥 Data Collection",
    "🧹 Data Cleaning",
    "📊 Feature Engineering",
    "✂️ Training and Testing Split",
    "🤖 Model Training",
    "📈 Model Evaluation",
    "🔍 K-Means and PCA",
    "🌐 Streamlit Dashboard"
]

for i in range(0, len(workflow), 2):
    col1, col2 = st.columns(2)

    with col1:
        st.success(f"**Step {i+1}**  {workflow[i]}")

    if i + 1 < len(workflow):
        with col2:
            st.success(f"**Step {i+2}**  {workflow[i+1]}")


st.divider()


# --------------------------------------------------
# MODEL RESULTS
# --------------------------------------------------

st.markdown(
    '<div class="section-heading">📈 Model Results</div>',
    unsafe_allow_html=True
)

results = pd.DataFrame({
    "Algorithm": [
        "Majority-Class Baseline",
        "Logistic Regression",
        "Random Forest",
        "Decision Tree"
    ],
    "Accuracy (%)": [
        54.44,
        47.58,
        46.77,
        45.56
    ]
})

fig_data = results.sort_values(
    "Accuracy (%)",
    ascending=True
)

import plotly.express as px

fig = px.bar(
    fig_data,
    x="Accuracy (%)",
    y="Algorithm",
    orientation="h",
    color="Algorithm",
    text="Accuracy (%)",
    color_discrete_sequence=[
        "#5145CD",
        "#18A875",
        "#F4A340",
        "#1686C9"
    ],
    title="Model Accuracy Comparison"
)

fig.update_traces(
    texttemplate="%{text:.2f}%",
    textposition="outside"
)

fig.update_layout(
    template="plotly_white",
    title_x=0.5,
    showlegend=False,
    xaxis_range=[0, 70]
)

st.plotly_chart(fig, use_container_width=True)

st.warning(
    "The best trained model was Logistic Regression at 47.58%. "
    "The majority-class baseline was 54.44%, so the trained "
    "models have not outperformed the baseline."
)


st.divider()


# --------------------------------------------------
# LIMITATIONS AND FUTURE SCOPE
# --------------------------------------------------

col1, col2 = st.columns(2)

with col1:
    st.markdown("### ⚠️ Project Limitations")

    st.markdown("""
    - Limited historical features.
    - No live player availability.
    - No injury information.
    - Models have not beaten the baseline.
    - Probabilities are not confirmed as calibrated.
    """)

with col2:
    st.markdown("### 🚀 Future Scope")

    st.markdown("""
    - Add venue and toss information.
    - Include player form and availability.
    - Improve feature engineering.
    - Explore model tuning.
    - Add verified live data integration.
    """)


st.divider()


# --------------------------------------------------
# DATA SOURCE
# --------------------------------------------------

st.markdown(
    '<div class="section-heading">📂 Dataset Source</div>',
    unsafe_allow_html=True
)

st.write(
    "Historical IPL match and delivery data were obtained "
    "from Cricsheet."
)

st.markdown(
    "[🌐 Visit Cricsheet Dataset Downloads](https://cricsheet.org/downloads/)"
)

st.caption(
    "Cricsheet data is provided under its applicable "
    "Open Data Commons Attribution licence. Please retain "
    "the required source attribution."
)



