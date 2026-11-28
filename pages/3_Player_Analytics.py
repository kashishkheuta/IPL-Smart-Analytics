
import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

st.set_page_config(
    page_title="IPL Player Analytics",
    page_icon="🏏",
    layout="wide"
)

from style import apply_style
apply_style()

# ---------------- CUSTOM DESIGN ----------------

st.markdown("""
<style>
.player-hero {
    background: linear-gradient(120deg,#101858,#34218C,#0878B9);
    padding: 30px;
    border-radius: 18px;
    color: white;
    margin-bottom: 25px;
}
.player-hero h1 {
    color: white !important;
    font-size: 36px;
}
.player-hero p {
    color: #E8E8FF;
    font-size: 16px;
}
.profile-card {
    background: linear-gradient(135deg,#E7E8FF,#D5E8FF);
    border: 1px solid #C6C9F5;
    border-radius: 18px;
    padding: 22px;
    text-align: center;
    margin-bottom: 20px;
}
.profile-card h2 {
    color: #25216D;
}
</style>
""", unsafe_allow_html=True)


# ---------------- HEADER ----------------

st.markdown("""
<div class="player-hero">
    <div style="font-size:42px">🏏 🌟 🏆</div>
    <h1>IPL PLAYER ANALYTICS</h1>
    <p>Explore player performance, batting records and historical statistics.</p>
</div>
""", unsafe_allow_html=True)


# ---------------- LOAD DATA ----------------

DATA_PATH = Path("data/processed/cleaned_ipl_deliveries.csv")

@st.cache_data
def load_data():
    data = pd.read_csv(DATA_PATH, low_memory=False)

    data["runs_off_bat"] = pd.to_numeric(
        data["runs_off_bat"], errors="coerce"
    ).fillna(0)

    data["wides"] = pd.to_numeric(
        data["wides"], errors="coerce"
    ).fillna(0)

    return data

try:
    df = load_data()
except FileNotFoundError:
    st.error("Delivery dataset not found. Check data/processed.")
    st.stop()

st.success("IPL player dataset loaded successfully!")


# ---------------- BATTING STATISTICS ----------------

batting_data = df.copy()

# Wide deliveries are excluded from balls faced
batting_data["balls_faced"] = (
    batting_data["wides"] == 0
).astype(int)

batting_data["fours"] = (
    batting_data["runs_off_bat"] == 4
).astype(int)

batting_data["sixes"] = (
    batting_data["runs_off_bat"] == 6
).astype(int)

player_stats = batting_data.groupby("striker").agg(
    total_runs=("runs_off_bat", "sum"),
    balls_faced=("balls_faced", "sum"),
    fours=("fours", "sum"),
    sixes=("sixes", "sum"),
    matches_played=("match_id", "nunique")
).reset_index()

player_stats = player_stats.rename(
    columns={"striker": "Player"}
)

player_stats["strike_rate"] = (
    player_stats["total_runs"] /
    player_stats["balls_faced"].replace(0, pd.NA)
) * 100

player_stats["strike_rate"] = (
    player_stats["strike_rate"].fillna(0)
)

player_stats = player_stats.sort_values(
    "total_runs", ascending=False
).reset_index(drop=True)


# ---------------- OVERVIEW ----------------

st.subheader("📊 Player Analytics Overview")

c1, c2, c3, c4 = st.columns(4)

c1.metric("🏏 Delivery Records", f"{len(df):,}")
c2.metric("👤 Players Analysed", len(player_stats))
c3.metric("🔥 Highest Runs", int(player_stats["total_runs"].max()))
c4.metric("⭐ Highest Strike Rate", f"{player_stats['strike_rate'].max():.2f}")


st.divider()


# ---------------- PLAYER SELECTION ----------------

st.subheader("🔍 Explore Individual Player")

players = sorted(player_stats["Player"].dropna().unique())

selected_player = st.selectbox(
    "Choose an IPL Player",
    players
)

player_data = player_stats[
    player_stats["Player"] == selected_player
].iloc[0]



# ---------------- PLAYER PHOTO PROFILE ----------------

player_photos = {
    "V Kohli": "https://documents.bcci.tv/resizedimageskirti/164_compress.png",

    "Virat Kohli": "https://documents.bcci.tv/resizedimageskirti/164_compress.png",

    "MS Dhoni": "https://images.icc-cricket.com/image/upload/t_ratio1_1-size20/prd/o33b4tnyy8lagfdb0wpq",

    "RG Sharma": "https://images.icc-cricket.com/image/upload/t_player-headshot-portrait-lg/prd/assets/players/6122/3852.png",

    "Rohit Sharma": "https://images.icc-cricket.com/image/upload/t_player-headshot-portrait-lg/prd/assets/players/6122/3852.png",

    "AB de Villiers": "https://img1.hscicdn.com/image/upload/f_auto%2Ct_ds_square_w_640%2Cq_50/lsci/db/PICTURES/CMS/316500/316555.png"
}

photo_url = player_photos.get(selected_player)

photo_col, details_col = st.columns([1, 2])

with photo_col:
    if photo_url:
        st.image(
            photo_url,
            width=220,
            caption=selected_player
        )
    else:
        st.markdown("""
        <div style="
            background:linear-gradient(135deg,#25216D,#0878B9);
            border-radius:18px;
            padding:45px;
            text-align:center;
            font-size:75px;
        ">
        🏏
        </div>
        """, unsafe_allow_html=True)

with details_col:
    st.markdown(f"""
    <div class="profile-card">
        <h2>{selected_player}</h2>
        <p>⭐ IPL Player Performance Profile</p>
        <p>🏏 Batting Statistics &nbsp; | &nbsp; 📊 Career Analysis</p>
    </div>
    """, unsafe_allow_html=True)



# ---------------- PLAYER METRICS ----------------

st.subheader("🌟 Player Performance")

c1, c2, c3 = st.columns(3)

c1.metric("Total Runs", f"{int(player_data['total_runs']):,}")
c2.metric("Matches Played*", int(player_data["matches_played"]))
c3.metric("Strike Rate", f"{player_data['strike_rate']:.2f}")

c4, c5, c6 = st.columns(3)

c4.metric("Balls Faced*", int(player_data["balls_faced"]))
c5.metric("Fours", int(player_data["fours"]))
c6.metric("Sixes", int(player_data["sixes"]))

st.caption(
    "*Matches played counts matches in which the player appears as a striker. "
    "Balls faced exclude wides; the calculation is an approximation."
)


# ---------------- PLAYER RUNS CHART ----------------

st.divider()
st.subheader("📈 Player Batting Statistics")

selected_chart = pd.DataFrame({
    "Statistic": ["Fours", "Sixes", "Other Runs"],
    "Runs": [
        int(player_data["fours"]) * 4,
        int(player_data["sixes"]) * 6,
        max(
            0,
            int(player_data["total_runs"])
            - int(player_data["fours"]) * 4
            - int(player_data["sixes"]) * 6
        )
    ]
})

fig1 = px.pie(
    selected_chart,
    names="Statistic",
    values="Runs",
    hole=0.55,
    color="Statistic",
    color_discrete_map={
        "Fours": "#2878D0",
        "Sixes": "#8B45D9",
        "Other Runs": "#18A875"
    },
    title=f"Run Distribution - {selected_player}"
)

fig1.update_traces(textinfo="label+percent")

st.plotly_chart(fig1, use_container_width=True)


# ---------------- TOP RUN SCORERS ----------------

st.divider()
st.subheader("🏆 Top 10 IPL Run Scorers")

top_players = player_stats.nlargest(10, "total_runs")

fig2 = px.bar(
    top_players.sort_values("total_runs"),
    x="total_runs",
    y="Player",
    orientation="h",
    color="total_runs",
    color_continuous_scale="Blues",
    text="total_runs",
    title="Top 10 Players by Total Runs"
)

fig2.update_layout(
    xaxis_title="Total Runs",
    yaxis_title="Player",
    coloraxis_showscale=False
)

st.plotly_chart(fig2, use_container_width=True)


# ---------------- TOP STRIKE RATES ----------------

st.divider()
st.subheader("⚡ Top 10 Players by Strike Rate")

qualified_players = player_stats[
    player_stats["balls_faced"] >= 100
]

top_strike_rate = qualified_players.nlargest(
    10, "strike_rate"
)

fig3 = px.bar(
    top_strike_rate.sort_values("strike_rate"),
    x="strike_rate",
    y="Player",
    orientation="h",
    color="strike_rate",
    color_continuous_scale="Purples",
    text="strike_rate",
    title="Top Strike Rates (Minimum 100 Balls)"
)

fig3.update_layout(
    xaxis_title="Strike Rate",
    yaxis_title="Player",
    coloraxis_showscale=False
)

st.plotly_chart(fig3, use_container_width=True)


# ---------------- PLAYER MATCH HISTORY ----------------

st.divider()
st.subheader(f"📅 Match Records: {selected_player}")

player_matches = batting_data[
    batting_data["striker"] == selected_player
].copy()

match_summary = player_matches.groupby(
    ["match_id", "season"]
).agg(
    runs=("runs_off_bat", "sum"),
    balls=("balls_faced", "sum")
).reset_index()

st.dataframe(
    match_summary,
    use_container_width=True,
    hide_index=True
)


# ---------------- COMPLETE PLAYER TABLE ----------------

st.divider()
st.subheader("📋 Complete Player Statistics")

st.dataframe(
    player_stats.round(2),
    use_container_width=True,
    hide_index=True
)

st.caption(
    "Statistics are calculated from the available Cricsheet IPL delivery dataset. "
    "Player appearances only as a bowler or non-striker may not be counted "
    "in the matches played figure."
)

st.success("Player Analytics Dashboard loaded successfully! 🏏")
