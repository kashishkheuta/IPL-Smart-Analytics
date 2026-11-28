
import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="IPL Model Performance",
    page_icon="📈",
    layout="wide"
)

from style import apply_style
apply_style()


# --------------------------------------------------
# PROFESSIONAL DESIGN
# --------------------------------------------------

st.markdown("""
<style>
.stApp {
    background: #F3F5FF;
}

.performance-hero {
    background: linear-gradient(120deg, #111747, #35218C, #0878B9);
    padding: 32px;
    border-radius: 20px;
    color: white;
    margin-bottom: 28px;
}

.performance-hero h1 {
    color: white !important;
    font-size: 36px;
    font-weight: 800;
}

.performance-hero p {
    color: #E6E9FF;
    font-size: 16px;
}

.metric-card {
    background: linear-gradient(135deg, #FFFFFF, #E9E7FF);
    border: 1px solid #D6D0FA;
    border-radius: 16px;
    padding: 20px;
    text-align: center;
    box-shadow: 0 4px 12px rgba(35, 25, 100, 0.06);
    margin-bottom: 12px;
}

.metric-card h2 {
    color: #29216F;
    font-size: 29px;
    margin: 8px 0;
}

.metric-card p {
    color: #625B91;
    font-size: 14px;
}

.section-heading {
    color: #20245F;
    font-size: 25px;
    font-weight: 750;
    margin-top: 15px;
    margin-bottom: 15px;
}

.result-note {
    background: #E9F7F0;
    border-left: 5px solid #16A36A;
    padding: 18px;
    border-radius: 10px;
    color: #174D38;
    margin: 12px 0;
}

</style>
""", unsafe_allow_html=True)


# --------------------------------------------------
# HEADER
# --------------------------------------------------

st.markdown("""
<div class="performance-hero">
    <div style="font-size:45px">📈 🤖 🏏</div>
    <h1>IPL MODEL PERFORMANCE</h1>
    <p>Evaluate, compare and understand machine learning results.</p>
    <p>🎯 Accuracy • 📊 Evaluation • 🔍 Model Analysis</p>
</div>
""", unsafe_allow_html=True)


# --------------------------------------------------
# ACTUAL MODEL RESULTS
# --------------------------------------------------

results = pd.DataFrame({
    "Algorithm": [
        "Majority-Class Baseline",
        "Logistic Regression",
        "Random Forest",
        "Decision Tree"
    ],
    "Accuracy": [
        54.44,
        47.58,
        46.77,
        45.56
    ]
})


# --------------------------------------------------
# OVERVIEW CARDS
# --------------------------------------------------

st.markdown(
    '<div class="section-heading">🏆 Model Performance Overview</div>',
    unsafe_allow_html=True
)

c1, c2, c3, c4 = st.columns(4)

cards = [
    (c1, "🎯 Baseline", "54.44%"),
    (c2, "📊 Logistic Regression", "47.58%"),
    (c3, "🌳 Random Forest", "46.77%"),
    (c4, "🌲 Decision Tree", "45.56%")
]

for column, label, value in cards:
    column.markdown(f"""
    <div class="metric-card">
        <p>{label}</p>
        <h2>{value}</h2>
    </div>
    """, unsafe_allow_html=True)


st.divider()


# --------------------------------------------------
# ACCURACY COMPARISON
# --------------------------------------------------

st.markdown(
    '<div class="section-heading">📊 Accuracy Comparison</div>',
    unsafe_allow_html=True
)

fig1 = px.bar(
    results,
    x="Algorithm",
    y="Accuracy",
    color="Algorithm",
    text="Accuracy",
    color_discrete_sequence=[
        "#F4A340",
        "#5145CD",
        "#18A875",
        "#1686C9"
    ],
    title="Accuracy of IPL Prediction Models"
)

fig1.update_traces(
    texttemplate="%{text:.2f}%",
    textposition="outside"
)

fig1.update_layout(
    template="plotly_white",
    yaxis_title="Accuracy (%)",
    xaxis_title="Machine Learning Algorithm",
    yaxis_range=[0, 70],
    showlegend=False,
    title_x=0.5,
    plot_bgcolor="white",
    paper_bgcolor="white"
)

st.plotly_chart(fig1, use_container_width=True)


# --------------------------------------------------
# MODEL COMPARISON TABLE
# --------------------------------------------------

st.markdown(
    '<div class="section-heading">📋 Complete Model Comparison</div>',
    unsafe_allow_html=True
)

st.dataframe(
    results.sort_values(
        "Accuracy",
        ascending=False
    ).reset_index(drop=True),
    use_container_width=True,
    hide_index=True
)


st.divider()


# --------------------------------------------------
# CONFUSION MATRICES
# --------------------------------------------------

st.markdown(
    '<div class="section-heading">🔍 Confusion Matrix Analysis</div>',
    unsafe_allow_html=True
)

st.write(
    "Confusion matrices compare actual match outcomes "
    "with the predictions made by each trained model."
)

labels = ["Team 2 Wins", "Team 1 Wins"]

confusion_matrices = {
    "Logistic Regression": [
        [75, 60],
        [70, 43]
    ],
    "Decision Tree": [
        [36, 99],
        [36, 77]
    ],
    "Random Forest": [
        [39, 96],
        [36, 77]
    ]
}

tabs = st.tabs([
    "🟣 Logistic Regression",
    "🌳 Decision Tree",
    "🌲 Random Forest"
])

for tab, (model_name, matrix) in zip(
    tabs, confusion_matrices.items()
):

    with tab:

        fig = px.imshow(
            matrix,
            x=labels,
            y=labels,
            text_auto=True,
            color_continuous_scale=[
                "#F0EDFF",
                "#8276D9",
                "#29216F"
            ],
            aspect="auto",
            labels={
                "x": "Predicted Class",
                "y": "Actual Class",
                "color": "Matches"
            },
            title=f"{model_name} Confusion Matrix"
        )

        fig.update_layout(
            template="plotly_white",
            title_x=0.5
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )


st.divider()


# --------------------------------------------------
# CLASSIFICATION REPORT
# --------------------------------------------------

st.markdown(
    '<div class="section-heading">📈 Classification Report</div>',
    unsafe_allow_html=True
)

report_data = pd.DataFrame({
    "Algorithm": [
        "Logistic Regression",
        "Decision Tree",
        "Random Forest"
    ],
    "Macro Precision": [
        0.49, 0.47, 0.48
    ],
    "Macro Recall": [
        0.49, 0.47, 0.49
    ],
    "Macro F1-Score": [
        0.47, 0.44, 0.45
    ]
})

st.dataframe(
    report_data,
    use_container_width=True,
    hide_index=True
)

# Visual comparison of macro metrics

report_chart = report_data.melt(
    id_vars="Algorithm",
    var_name="Metric",
    value_name="Score"
)

fig2 = px.bar(
    report_chart,
    x="Algorithm",
    y="Score",
    color="Metric",
    barmode="group",
    text_auto=".2f",
    color_discrete_sequence=[
        "#5145CD",
        "#18A875",
        "#F4A340"
    ],
    title="Precision, Recall and F1-Score"
)

fig2.update_layout(
    template="plotly_white",
    title_x=0.5,
    yaxis_range=[0, 0.65]
)

st.plotly_chart(
    fig2,
    use_container_width=True
)


st.divider()


# --------------------------------------------------
# PROJECT FINDINGS
# --------------------------------------------------

st.markdown(
    '<div class="section-heading">💡 Important Findings</div>',
    unsafe_allow_html=True
)

col1, col2 = st.columns(2)

with col1:
    st.success("""
    **Best trained model**

    Logistic Regression achieved 47.58% accuracy,
    the highest among the three trained models.
    """)

with col2:
    st.warning("""
    **Baseline comparison**

    The majority-class baseline achieved 54.44%.
    All three trained models performed below it.
    """)


st.markdown("""
<div class="result-note">
<b>Key Observation</b><br>
The current historical features have not produced
an improvement over the majority-class baseline.
Further feature engineering and model improvements
are needed.
</div>
""", unsafe_allow_html=True)


# --------------------------------------------------
# EVALUATION METHOD
# --------------------------------------------------

st.markdown(
    '<div class="section-heading">⚙️ Evaluation Method</div>',
    unsafe_allow_html=True
)

e1, e2, e3 = st.columns(3)

e1.metric("Total Matches", "1,234")
e2.metric("Training Matches", "986")
e3.metric("Testing Matches", "248")

st.info("""
**Evaluation details**

- Dataset: 1,234 IPL matches.
- Training data: 986 matches.
- Testing data: 248 matches.
- Split: Chronological 80:20 split.
- Target: Team 1 win or Team 2 win.
- Metrics: Accuracy, precision, recall, F1-score and confusion matrix.
""")


# --------------------------------------------------
# FOOTER
# --------------------------------------------------

st.divider()

st.markdown("""
<center>
    🏏 <b>IPL SMART ANALYTICS</b><br>
    Model Performance Dashboard<br>
    <small>Developed as a B.Tech Artificial Intelligence Project</small>
</center>
""", unsafe_allow_html=True)

st.success("Model Performance Dashboard loaded successfully! 🏏")
