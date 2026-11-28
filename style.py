
import streamlit as st

def apply_style():

    st.markdown("""
    <style>

    /* MAIN BACKGROUND */
    .stApp {
        background: linear-gradient(135deg, #F4F3FF, #EEF5FF);
        color: #172554;
    }

    /* CONTENT WIDTH */
    .block-container {
        max-width: 1300px;
        padding-top: 2rem;
        padding-bottom: 3rem;
    }

    /* SIDEBAR */
    section[data-testid="stSidebar"] {
        background: linear-gradient(180deg, #111B55, #29206D);
    }

    section[data-testid="stSidebar"] * {
        color: white !important;
    }

    /* HEADINGS */
    h1 {
        color: #18245E;
        font-weight: 850;
    }

    h2, h3 {
        color: #35318B;
        font-weight: 750;
    }

    /* METRIC CARDS */
    div[data-testid="stMetric"] {
        background: linear-gradient(135deg, #FFFFFF, #F0EDFF);
        border: 1px solid #DDD6FE;
        border-radius: 16px;
        padding: 20px;
        box-shadow: 0 5px 15px rgba(60, 50, 130, 0.08);
    }

    div[data-testid="stMetricLabel"] {
        color: #514A9A;
        font-weight: 650;
    }

    div[data-testid="stMetricValue"] {
        color: #25216D;
        font-weight: 800;
    }

    /* BUTTONS */
    .stButton button {
        background: linear-gradient(90deg, #5145CD, #8B45D9);
        color: white;
        border: none;
        border-radius: 10px;
        padding: 10px 22px;
        font-weight: 700;
    }

    .stButton button:hover {
        background: linear-gradient(90deg, #392FA6, #7132B8);
        color: white;
        border: none;
    }

    /* SELECT BOXES */
    div[data-baseweb="select"] > div {
        border-radius: 10px;
        border-color: #C4B5FD;
    }

    /* DATA TABLES */
    div[data-testid="stDataFrame"] {
        border: 1px solid #DDD6FE;
        border-radius: 12px;
        overflow: hidden;
    }

    /* ALERTS */
    div[data-testid="stAlert"] {
        border-radius: 12px;
    }

    /* DIVIDERS */
    hr {
        border-color: #D8D5F5;
    }

    /* FOOTER */
    .footer {
        text-align: center;
        color: #7773A7;
        padding: 25px;
        font-size: 14px;
    }

    </style>
    """, unsafe_allow_html=True)
