# app/ai_engine.py
import streamlit as st
import matplotlib.pyplot as plt
import seaborn as sns

def generate_chart(df, chart_type, x_col=None, y_col=None):
    if df is None:
        st.warning("No data loaded yet")
        return

    plt.figure(figsize=(8,5))
    if chart_type == "Line":
        if x_col and y_col:
            sns.lineplot(data=df, x=x_col, y=y_col)
        else:
            st.warning("Select X and Y columns")
            return
    elif chart_type == "Bar":
        if x_col and y_col:
            sns.barplot(data=df, x=x_col, y=y_col)
        else:
            st.warning("Select X and Y columns")
            return
    elif chart_type == "Scatter":
        if x_col and y_col:
            sns.scatterplot(data=df, x=x_col, y=y_col)
        else:
            st.warning("Select X and Y columns")
            return
    else:
        st.warning("Unknown chart type")
        return

    st.pyplot(plt)