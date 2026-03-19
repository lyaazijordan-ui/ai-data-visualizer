# app/main.py
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import streamlit as st
from app.auth import login, logout
from app.data_engine import load_data
from app.ai_engine import generate_chart
from app.report import generate_pdf

st.set_page_config(page_title="AI Data Visualizer", page_icon="📊", layout="wide")

# 1️⃣ AUTH
if not login():
    st.stop()

# 2️⃣ LOGOUT
logout()

# 3️⃣ FILE UPLOAD PERSISTENT
if "uploaded_file" not in st.session_state:
    st.session_state.uploaded_file = None

uploaded_file = st.file_uploader("Upload CSV", key="uploader")
if uploaded_file is not None:
    st.session_state.uploaded_file = uploaded_file

df = None
if st.session_state.uploaded_file:
    df = load_data(st.session_state.uploaded_file)
    if df is not None:
        st.dataframe(df.head())

# 4️⃣ CHART GENERATION
if df is not None:
    st.subheader("Generate Chart")
    chart_type = st.selectbox("Chart Type", ["Line", "Bar", "Scatter"])
    x_col = st.selectbox("X-axis", df.columns)
    y_col = st.selectbox("Y-axis", df.columns)
    if st.button("Generate Chart"):
        generate_chart(df, chart_type, x_col, y_col)

# 5️⃣ PDF REPORT
if df is not None:
    st.subheader("Generate PDF Report")
    if st.button("Generate PDF"):
        generate_pdf(df)