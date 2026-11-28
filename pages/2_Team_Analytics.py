
import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

st.set_page_config(
    page_title="IPL Team Analytics",
    page_icon="📊",
    layout="wide"
)

from style import apply_style
apply_style()

# ---------------- CUSTOM DESIGN ----------------

st.markdown("""
<style>
.team-hero {
    background: linear-gradient(120deg,#101858,#34218C,#0878B9);
    padding: 30px;
    border-radius: 18px;
    color: white;
    margin-bottom: 25px;
}
.team-hero h1 {
    color: white !important;
    font-size: 36px;
}
.team-hero p {
    color: #E8E8FF;
    font-size: 16px;
}
.team-panel {
    background: linear-gradient(135deg,#E8E9FF,#D7E8FF);
    border: 1px solid #C4C8F5;
    padding: 22px;
    border-radius: 16px;
    margin-bottom: 18px;
}
</style>
""", unsafe_allow_html=True)


# ---------------- HEADER ----------------

st.markdown("""
<div class="team-hero">
    <div style="font-size:42px">🏏 🏆 📊</div>
    <h1>IPL TEAM ANALYTICS</h1>
    <p>Explore team performance, historical victories and match statistics.</p>
</div>
""", unsafe_allow_html=True)


# ---------------- LOAD DATA ----------------

DATA_PATH = Path("data/processed/cleaned_match_dataset.csv")

@st.cache_data
def load_data():
    data = pd.read_csv(DATA_PATH)
    data["date"] = pd.to_datetime(data["date"], errors="coerce")
    return data

try:
    df = load_data()
except FileNotFoundError:
    st.error("Match dataset not found. Please check data/processed.")
    st.stop()


# ---------------- TEAM STATISTICS ----------------

teams_played = pd.concat(
    [df["team1"], df["team2"]],
    ignore_index=True
).value_counts()

teams_won = df["winner"].value_counts()

team_stats = pd.DataFrame({
    "Team": teams_played.index,
    "Matches Played": teams_played.values
})

team_stats["Matches Won"] = (
    team_stats["Team"].map(teams_won).fillna(0).astype(int)
)

team_stats["Matches Lost"] = (
    team_stats["Matches Played"] - team_stats["Matches Won"]
)

team_stats["Win Percentage"] = (
    team_stats["Matches Won"] /
    team_stats["Matches Played"] * 100
)

team_stats = team_stats.sort_values(
    "Matches Won",
    ascending=False
).reset_index(drop=True)


# ---------------- OVERVIEW ----------------

st.subheader("📊 IPL Statistics Overview")

c1, c2, c3, c4 = st.columns(4)

c1.metric("🏏 Total Matches", f"{len(df):,}")
c2.metric("👕 Teams Analysed", len(team_stats))
c3.metric("🏆 Highest Wins", int(team_stats["Matches Won"].max()))
c4.metric("📈 Highest Win Rate", f"{team_stats['Win Percentage'].max():.2f}%")


st.divider()


# ---------------- TEAM SELECTOR ----------------

st.subheader("🔍 Explore Individual Team")

selected_team = st.selectbox(
    "Choose an IPL Team",
    sorted(team_stats["Team"].tolist())
)

team_data = team_stats[
    team_stats["Team"] == selected_team
].iloc[0]

st.markdown(f"""
<div class="team-panel">
    <h2>🏆 {selected_team}</h2>
    <p>Historical team performance in the available IPL dataset</p>
</div>
""", unsafe_allow_html=True)


# ---------------- TEAM METRICS ----------------

c1, c2, c3, c4 = st.columns(4)

c1.metric("Matches Played", int(team_data["Matches Played"]))
c2.metric("Matches Won", int(team_data["Matches Won"]))
c3.metric("Matches Lost", int(team_data["Matches Lost"]))
c4.metric("Win Percentage", f"{team_data['Win Percentage']:.2f}%")


# ---------------- SELECTED TEAM GRAPH ----------------

st.divider()
st.subheader("📈 Selected Team Performance")

selected_chart = pd.DataFrame({
    "Statistic": ["Won", "Lost"],
    "Matches": [
        int(team_data["Matches Won"]),
        int(team_data["Matches Lost"])
    ]
})

fig = px.pie(
    selected_chart,
    names="Statistic",
    values="Matches",
    hole=0.55,
    color="Statistic",
    color_discrete_map={
        "Won": "#18A875",
        "Lost": "#E76F51"
    },
    title=f"{selected_team}: Wins vs Losses"
)

fig.update_traces(
    textinfo="label+percent",
    textfont_size=14
)

st.plotly_chart(fig, use_container_width=True)


# ---------------- TEAM-WISE COMPARISON ----------------

st.divider()
st.subheader("🏆 Team-wise Performance Comparison")

metric_choice = st.selectbox(
    "Select comparison",
    ["Matches Played", "Matches Won", "Win Percentage"]
)

sorted_stats = team_stats.sort_values(
    metric_choice,
    ascending=True
)

fig2 = px.bar(
    sorted_stats,
    x=metric_choice,
    y="Team",
    orientation="h",
    color=metric_choice,
    color_continuous_scale="Tealgrn",
    text=metric_choice,
    title=f"IPL Teams - {metric_choice}"
)

fig2.update_layout(
    yaxis_title="Team",
    xaxis_title=metric_choice,
    coloraxis_showscale=False
)

st.plotly_chart(fig2, use_container_width=True)


# ---------------- TEAM MATCH HISTORY ----------------

st.divider()
st.subheader(f"📅 Match History: {selected_team}")

team_matches = df[
    (df["team1"] == selected_team) |
    (df["team2"] == selected_team)
].copy()

team_matches = team_matches.sort_values(
    "date",
    ascending=False
)

display_columns = [
    "date", "team1", "team2", "winner", "venue"
]

st.dataframe(
    team_matches[display_columns],
    use_container_width=True,
    hide_index=True
)


# ---------------- COMPLETE STATISTICS ----------------

st.divider()
st.subheader("📋 Complete IPL Team Statistics")

st.dataframe(
    team_stats.round(2),
    use_container_width=True,
    hide_index=True
)

st.caption(
    "All statistics are calculated from the processed historical "
    "Cricsheet IPL match dataset. They do not represent live IPL standings."
)

st.success("Team Analytics Dashboard loaded successfully! 🏏")
