
import streamlit as st
import pandas as pd
import joblib
from pathlib import Path

st.set_page_config(
    page_title="IPL Match Prediction",
    page_icon="🏆",
    layout="wide"
)

from style import apply_style
apply_style()

# ---------------- CUSTOM DESIGN ----------------

st.markdown("""
<style>
.match-hero {
    background: linear-gradient(120deg,#101858,#34218C,#0878B9);
    padding: 30px;
    border-radius: 18px;
    color: white;
    margin-bottom: 25px;
}
.match-hero h1 {
    color: white !important;
    font-size: 36px;
}
.match-hero p {
    color: #E8E8FF;
    font-size: 16px;
}
.team-card {
    padding: 23px;
    border-radius: 17px;
    text-align: center;
    min-height: 150px;
    box-shadow: 0 4px 12px rgba(20,30,90,.08);
    margin-bottom: 15px;
}
.team-one {
    background: linear-gradient(135deg,#E1F0FF,#C5E1FF);
    border: 1px solid #9CCBFF;
}
.team-two {
    background: linear-gradient(135deg,#FFF0DE,#FFE0B8);
    border: 1px solid #FFD09A;
}
.team-card h2 {
    color: #18265E;
    font-size: 22px;
}
.result-card {
    background: linear-gradient(120deg,#DDF8EB,#B8F0D1);
    border: 1px solid #8CDDB0;
    padding: 25px;
    border-radius: 17px;
    text-align: center;
    margin: 15px 0;
}
.result-card h2 {
    color: #075C37;
}
.section-heading {
    color: #25216D;
    font-size: 25px;
    font-weight: 800;
    margin-top: 22px;
}
</style>
""", unsafe_allow_html=True)


# ---------------- HEADER ----------------

st.markdown("""
<div class="match-hero">
    <div style="font-size:42px">🏏 🏆 🎯</div>
    <h1>IPL MATCH PREDICTION</h1>
    <p>Compare teams. Explore historical performance. Discover the model's prediction.</p>
</div>
""", unsafe_allow_html=True)


# ---------------- LOAD FILES ----------------

MODEL_PATH = Path("data/processed/logistic_model.pkl")
DATA_PATH = Path("data/processed/pre_match_features.csv")

@st.cache_resource
def load_model():
    return joblib.load(MODEL_PATH)

@st.cache_data
def load_data():
    data = pd.read_csv(DATA_PATH)
    data["date"] = pd.to_datetime(data["date"], errors="coerce")
    return data.sort_values(["date", "match_id"]).reset_index(drop=True)

try:
    model = load_model()
    df = load_data()
except FileNotFoundError as error:
    st.error(f"Required project file not found: {error.filename}")
    st.stop()


# ---------------- TEAM SELECTION ----------------

teams = sorted(
    set(df["team1"].dropna()) |
    set(df["team2"].dropna())
)

st.markdown(
    '<div class="section-heading">⚔️ Choose Your Teams</div>',
    unsafe_allow_html=True
)

col1, col2 = st.columns(2)

with col1:
    team1 = st.selectbox("🔵 Team 1", teams)

with col2:
    available_teams = [team for team in teams if team != team1]
    team2 = st.selectbox("🟠 Team 2", available_teams)

st.caption(
    "Historical statistics use the available project dataset. "
    "The prediction is experimental, not a guaranteed match result."
)


# ---------------- HELPER FUNCTIONS ----------------

def get_team_matches(team):
    return df[
        (df["team1"] == team) |
        (df["team2"] == team)
    ].sort_values(["date", "match_id"])

def get_team_wins(matches, team):
    return (
        (
            (matches["team1"] == team) &
            (matches["target"] == 1)
        ) |
        (
            (matches["team2"] == team) &
            (matches["target"] == 0)
        )
    ).sum()


# ---------------- TEAM COMPARISON ----------------

if st.button("🔍 Compare Teams & Predict Winner", type="primary", use_container_width=True):

    team1_matches = get_team_matches(team1)
    team2_matches = get_team_matches(team2)

    team1_count = len(team1_matches)
    team2_count = len(team2_matches)

    team1_wins = get_team_wins(team1_matches, team1)
    team2_wins = get_team_wins(team2_matches, team2)

    team1_rate = team1_wins / team1_count if team1_count else 0.5
    team2_rate = team2_wins / team2_count if team2_count else 0.5

    team1_recent = team1_matches.tail(5)
    team2_recent = team2_matches.tail(5)

    team1_recent_form = (
        get_team_wins(team1_recent, team1) / len(team1_recent)
        if len(team1_recent) else 0.5
    )

    team2_recent_form = (
        get_team_wins(team2_recent, team2) / len(team2_recent)
        if len(team2_recent) else 0.5
    )

    # Head-to-head records
    h2h = df[
        (
            (df["team1"] == team1) &
            (df["team2"] == team2)
        ) |
        (
            (df["team1"] == team2) &
            (df["team2"] == team1)
        )
    ]

    team1_h2h_wins = get_team_wins(h2h, team1)

    h2h_rate = (
        team1_h2h_wins / len(h2h)
        if len(h2h) else 0.5
    )

    # ---------------- COMPARISON CARDS ----------------

    st.divider()

    st.markdown(
        '<div class="section-heading">📊 Team Performance Comparison</div>',
        unsafe_allow_html=True
    )

    c1, c2 = st.columns(2)

    with c1:
        st.markdown(f"""
        <div class="team-card team-one">
            <div style="font-size:35px">🔵 🏏</div>
            <h2>{team1}</h2>
            <p>Historical Team Statistics</p>
        </div>
        """, unsafe_allow_html=True)

        st.metric("Matches Played", team1_count)
        st.metric("Matches Won", team1_wins)
        st.metric("Historical Win Rate", f"{team1_rate*100:.2f}%")
        st.metric("Recent Form - Last 5", f"{team1_recent_form*100:.1f}%")

    with c2:
        st.markdown(f"""
        <div class="team-card team-two">
            <div style="font-size:35px">🟠 🏏</div>
            <h2>{team2}</h2>
            <p>Historical Team Statistics</p>
        </div>
        """, unsafe_allow_html=True)

        st.metric("Matches Played", team2_count)
        st.metric("Matches Won", team2_wins)
        st.metric("Historical Win Rate", f"{team2_rate*100:.2f}%")
        st.metric("Recent Form - Last 5", f"{team2_recent_form*100:.1f}%")

    # ---------------- WIN RATE CHART ----------------

    st.divider()
    st.subheader("📈 Historical Win Rate")

    chart_data = pd.DataFrame({
        "Team": [team1, team2],
        "Win Rate (%)": [team1_rate*100, team2_rate*100]
    })

    st.bar_chart(
        chart_data.set_index("Team"),
        color="#1769AA"
    )

    # ---------------- HEAD TO HEAD ----------------

    st.subheader("⚔️ Head-to-Head Record")

    h1, h2, h3 = st.columns(3)

    h1.metric("Total Meetings", len(h2h))
    h2.metric(f"{team1} Wins", team1_h2h_wins)
    h3.metric(f"{team2} Wins", len(h2h) - team1_h2h_wins)

    # ---------------- MODEL INPUT ----------------

    input_data = pd.DataFrame([{
        "team1_matches_before": team1_count,
        "team2_matches_before": team2_count,
        "team1_win_rate_before": team1_rate,
        "team2_win_rate_before": team2_rate,
        "team1_h2h_win_rate_before": h2h_rate,
        "team1_win_rate_advantage": team1_rate - team2_rate,
        "team1_recent_form_5": team1_recent_form,
        "team2_recent_form_5": team2_recent_form
    }])

    # ---------------- PREDICTION ----------------

    prediction = model.predict(input_data)[0]
    probabilities = model.predict_proba(input_data)[0]

    class_probabilities = dict(zip(model.classes_, probabilities))

    team1_probability = class_probabilities[1]
    team2_probability = class_probabilities[0]

    predicted_team = team1 if prediction == 1 else team2

    # ---------------- RESULT ----------------

    st.divider()

    st.markdown(
        '<div class="section-heading">🏆 Match Prediction Result</div>',
        unsafe_allow_html=True
    )

    st.markdown(f"""
    <div class="result-card">
        <div style="font-size:42px">🏆</div>
        <h2>Predicted Winner</h2>
        <h1 style="color:#075C37">{predicted_team}</h1>
    </div>
    """, unsafe_allow_html=True)

    p1, p2 = st.columns(2)

    p1.metric(
        f"{team1} Model Probability",
        f"{team1_probability*100:.2f}%"
    )

    p2.metric(
        f"{team2} Model Probability",
        f"{team2_probability*100:.2f}%"
    )

    probability_data = pd.DataFrame({
        "Team": [team1, team2],
        "Model Probability (%)": [
            team1_probability*100,
            team2_probability*100
        ]
    })

    st.subheader("📊 Model Probability Comparison")

    st.bar_chart(
        probability_data.set_index("Team"),
        color="#18A875"
    )

    st.warning(
        "Experimental prediction: the current trained models "
        "did not outperform the 54.44% majority-class baseline "
        "on the test set. Probabilities are not guaranteed "
        "to be calibrated."
    )

    st.caption(
        "The model uses historical features from the available dataset. "
        "It does not use live player availability, toss or venue information."
    )
