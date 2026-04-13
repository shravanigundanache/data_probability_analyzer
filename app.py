import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px

# Page setup
st.set_page_config(page_title="Data Analyzer", layout="wide")

# Title
st.title("📊 Data + Probability Analyzer")

# Always visible message
st.info("👆 Upload a CSV or Excel file to start")

# File uploader
uploaded_file = st.file_uploader("Upload your dataset", type=["csv", "xlsx"])

# Run only after upload
if uploaded_file is not None:

    # Read file
    if uploaded_file.name.endswith(".csv"):
        df = pd.read_csv(uploaded_file)
    else:
        df = pd.read_excel(uploaded_file)

    # Preview
    st.subheader("📂 Data Preview")
    st.dataframe(df.head())

    # Stats
    st.subheader("📊 Statistics")
    st.write(df.describe())

    # Column selection
    numeric_cols = df.select_dtypes(include=np.number).columns

    if len(numeric_cols) > 0:
        col = st.selectbox("Select column", numeric_cols)

        # Histogram
        fig = px.histogram(df, x=col)
        st.plotly_chart(fig)

    # Probability
    st.subheader("🎲 Probability")

    col2 = st.selectbox("Select column for probability", df.columns)

    val = st.text_input("Enter value")

    if val:
        total = len(df)
        count = len(df[df[col2].astype(str) == val])
        st.success(f"Probability = {count}/{total} = {count/total:.2f}")

    # Simulation
    st.subheader("🎯 Simulation")

    sim = st.selectbox("Choose", ["Coin Toss", "Dice"])

    trials = st.slider("Trials", 10, 500, 100)

    if st.button("Run"):
        if sim == "Coin Toss":
            result = np.random.choice(["H", "T"], trials)
        else:
            result = np.random.randint(1, 7, trials)

        sim_df = pd.DataFrame(result, columns=["Result"])

        st.write(sim_df["Result"].value_counts())

        fig2 = px.histogram(sim_df, x="Result")
        st.plotly_chart(fig2)