# report.py
import streamlit as st
from fpdf import FPDF
import pandas as pd

def generate_pdf(df, filename="report.pdf"):
    if df is None:
        st.warning("No data loaded to create report")
        return

    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Arial", size=12)
    pdf.cell(200, 10, txt="AI Data Visualizer Report", ln=True, align='C')
    pdf.ln(10)

    # Add table header
    for col in df.columns:
        pdf.cell(40, 10, col, border=1)
    pdf.ln()

    # Add table rows
    for _, row in df.iterrows():
        for item in row:
            pdf.cell(40, 10, str(item), border=1)
        pdf.ln()

    pdf.output(filename)
    st.success(f"PDF generated: {filename}")
    st.download_button("Download Report", data=open(filename, "rb"), file_name=filename)