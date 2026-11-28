
import streamlit as st
from style import apply_style

st.set_page_config(
    page_title="IPL Smart Analytics",
    page_icon="🏏",
    layout="wide"
)

apply_style()

# HOME PAGE EXTRA DESIGN
st.markdown("""
<style>
.hero-home {
    background: linear-gradient(115deg, #101858, #34218C, #0878B9);
    border-radius: 20px;
    padding: 38px;
    color: white;
    margin-bottom: 28px;
    border: 1px solid #6555CE;
}

.hero-home h1 {
    color: white !important;
    font-size: 43px;
    font-weight: 900;
}

.hero-home p {
    color: #F0EDFF;
    font-size: 17px;
}

.hero-icons {
    font-size: 43px;
    margin-bottom: 12px;
}

.section-heading {
    color: #25216D;
    font-size: 27px;
    font-weight: 850;
    margin: 25px 0 16px 0;
}

.feature {
    padding: 20px;
    border-radius: 17px;
    min-height: 155px;
    margin-bottom: 15px;
    border: 1px solid rgba(100, 80, 180, 0.18);
    box-shadow: 0 5px 13px rgba(40, 35, 100, 0.08);
}

.feature h3 {
    color: #24205F;
    font-size: 19px;
    margin-top: 8px;
}

.feature p {
    color: #4D4B70;
    font-size: 14px;
}

.f1 { background: linear-gradient(135deg,#E4F2FF,#C9E3FF); }
.f2 { background: linear-gradient(135deg,#FFF0DF,#FFE0BD); }
.f3 { background: linear-gradient(135deg,#F0E7FF,#DCD0FF); }
.f4 { background: linear-gradient(135deg,#DFFFF3,#C4F5E4); }
.f5 { background: linear-gradient(135deg,#FFE6F0,#FFD0E4); }
.f6 { background: linear-gradient(135deg,#FFF5D9,#FFE7A9); }

.tech {
    background: white;
    border: 1px solid #DDD6FE;
    border-radius: 13px;
    text-align: center;
    padding: 15px 5px;
    color: #30266F;
    font-weight: 750;
    box-shadow: 0 3px 9px rgba(40,35,100,.06);
}

</style>
""", unsafe_allow_html=True)


# HERO BANNER
st.markdown("""
<div class="hero-home">
    <div class="hero-icons">🏏 🏆 📊</div>
    <h1>IPL SMART ANALYTICS</h1>
    <p>Machine Learning Based IPL Match Analysis & Prediction System</p>
    <p>📈 Analyse &nbsp; • &nbsp; 🎯 Predict &nbsp; • &nbsp; 🔍 Explore</p>
</div>
""", unsafe_allow_html=True)


# PROJECT STATISTICS
st.markdown(
    '<div class="section-heading">📊 Project at a Glance</div>',
    unsafe_allow_html=True
)

c1, c2, c3, c4 = st.columns(4)

c1.metric("🏏 Matches", "1,234")
c2.metric("🏐 Deliveries", "295,732")
c3.metric("👕 Team Names", "15")
c4.metric("🔬 K-Means Clusters", "3")


# DASHBOARD FEATURES
st.markdown(
    '<div class="section-heading">🚀 Explore the Dashboard</div>',
    unsafe_allow_html=True
)

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("""
    <div class="feature f1">
        <div style="font-size:36px">🏆</div>
        <h3>Match Prediction</h3>
        <p>Predict match winners using historical team performance and ML.</p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="feature f2">
        <div style="font-size:36px">📊</div>
        <h3>Team Analytics</h3>
        <p>Explore team wins, losses, matches and win percentages.</p>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="feature f3">
        <div style="font-size:36px">🌟</div>
        <h3>Player Analytics</h3>
        <p>Discover player runs, strike rates, boundaries and records.</p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="feature f4">
        <div style="font-size:36px">🔬</div>
        <h3>Unsupervised Learning</h3>
        <p>Explore K-Means clustering and PCA visualisations.</p>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
    <div class="feature f5">
        <div style="font-size:36px">📈</div>
        <h3>Model Performance</h3>
        <p>Compare machine learning algorithms and evaluation results.</p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="feature f6">
        <div style="font-size:36px">💡</div>
        <h3>About Project</h3>
        <p>Explore project objectives, methodology and technologies.</p>
    </div>
    """, unsafe_allow_html=True)


# TECHNOLOGIES
st.markdown(
    '<div class="section-heading">⚙️ Technologies Used</div>',
    unsafe_allow_html=True
)

techs = st.columns(6)

technology_names = [
    "🐍 Python",
    "🐼 Pandas",
    "🔢 NumPy",
    "🤖 Scikit-learn",
    "🌐 Streamlit",
    "📊 Plotly"
]

for column, name in zip(techs, technology_names):
    column.markdown(
        f'<div class="tech">{name}</div>',
        unsafe_allow_html=True
    )


# PROJECT NOTE
st.info(
    "ℹ️ Academic project using historical Cricsheet IPL data. "
    "Match predictions are experimental."
)


