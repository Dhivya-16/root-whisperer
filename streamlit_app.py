import streamlit as st
import time
import pandas as pd
import numpy as np

st.set_page_config(page_title="Root Whisperer", layout="wide")

st.title("🌱 ROOT WHISPERER — Soil Plant Health Dashboard")
st.caption("Listening to the hidden language of roots (IoT + Acoustics + ML-ready)")

# Sidebar settings
st.sidebar.header("Plant Info")
plant = st.sidebar.text_input("Plant", "Tomato")
session = st.sidebar.selectbox("Session", ["Live", "Demo Run"])

soil = st.slider("Soil Moisture %", 0, 100, 45)
temp = st.slider("Soil Temp °C", 10, 40, 24)

# Status indicator
status_placeholder = st.empty()
if soil < 35:
    status_placeholder.warning("Status: Watch — Dry")
elif soil > 85:
    status_placeholder.warning("Status: Watch — Overwatered")
elif temp > 30:
    status_placeholder.error("Status: Alert — Heat Stress")
else:
    status_placeholder.success("Status: OK — Healthy")

# Fake chart demo
st.subheader("Soil Moisture Trend (demo)")
chart_data = pd.DataFrame(np.random.randn(20, 1) * 5 + soil, columns=["Moisture"])
st.line_chart(chart_data)

st.subheader("AI Classification (demo probabilities)")
probs = pd.DataFrame([{"Normal":0.7,"Dry":0.2,"Overwater":0.05,"Heat":0.05}])
st.bar_chart(probs)
