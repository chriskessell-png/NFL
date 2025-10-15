
import streamlit as st
import pandas as pd
import numpy as np

st.set_page_config(page_title="NFL Predictor", layout="wide", page_icon="🏈", initial_sidebar_state="expanded")

st.markdown("<h1 style='color:white;'>NFL Predictive Dashboard</h1>", unsafe_allow_html=True)

# Sidebar
st.sidebar.header("Select options")
team = st.sidebar.selectbox("Team", ["Team_A","Team_B","Team_C"])
opponent = st.sidebar.selectbox("Opponent", ["Team_X","Team_Y","Team_Z"])
model_choice = st.sidebar.selectbox("Model", ["Logistic Regression","XGBoost","LightGBM","Ensemble"])

# Sample metrics
st.subheader(f"Predicted outcomes for {team} vs {opponent} using {model_choice}")
st.metric("Win Probability", "72%")
st.metric("Score > 20 pts", "65%")

# Dark background style
st.markdown(
'''<style>
.stApp {
    background-color: #0e1117;
    color: white;
}
</style>''',
unsafe_allow_html=True
)
