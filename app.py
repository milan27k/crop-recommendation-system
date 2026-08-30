import streamlit as st
import pandas as pd
import joblib

# Load model
model = joblib.load("crop_recommendation_model.pkl")

# Page settings
st.set_page_config(
    page_title="Krishi",
    page_icon="🌱",
    layout="wide"
)

# Sidebar
st.sidebar.title("🌱 Krishi")
st.sidebar.write("Your Smart Crop Recommendation Assistant")

st.sidebar.divider()

st.sidebar.subheader("Features")
st.sidebar.write("🌱 Crop Recommendation")

st.sidebar.divider()

st.sidebar.subheader("How to Use")
st.sidebar.write("""
1. Enter soil values
2. Enter weather conditions
3. Click Recommend Crop
4. Get your recommended crop
""")
st.sidebar.divider()

st.sidebar.write("📌 Version 1.0.0")

# Main title
st.title("🌱 Krishi: AI-Powered Crop Recommendation System")

st.divider()
# Input section
# Input section
st.subheader("🌱 Enter Soil & Weather Details")

# Two columns
col1, col2 = st.columns(2)

with col1:

    N = st.number_input(
        "Nitrogen (N)",
        min_value=0.0,
        value=50.0,
        step=1.0,
        key="nitrogen"
    )

    P = st.number_input(
        "Phosphorus (P)",
        min_value=0.0,
        value=40.0,
        step=1.0,
        key="phosphorus"
    )

    K = st.number_input(
        "Potassium (K)",
        min_value=0.0,
        value=40.0,
        step=1.0,
        key="potassium"
    )

    ph = st.number_input(
        "Soil pH",
        min_value=0.0,
        max_value=14.0,
        value=6.5,
        step=0.1,
        key="soil_ph"
    )

with col2:

    temperature = st.number_input(
        "Temperature (°C)",
        min_value=-10.0,
        max_value=60.0,
        value=25.0,
        step=0.1,
        key="temperature"
    )

    humidity = st.number_input(
        "Humidity (%)",
        min_value=0.0,
        max_value=100.0,
        value=70.0,
        step=1.0,
        key="humidity"
    )

    rainfall = st.number_input(
        "Rainfall (mm)",
        min_value=0.0,
        value=200.0,
        step=1.0,
        key="rainfall"
    )
# Recommendation button
if st.button("🌱 Recommend Crop"):

    input_data = pd.DataFrame(
        [[
            N,
            P,
            K,
            temperature,
            humidity,
            ph,
            rainfall
        ]],
        columns=[
            "N",
            "P",
            "K",
            "temperature",
            "humidity",
            "ph",
            "rainfall"
        ]
    )

    # Get probabilities
    probabilities = model.predict_proba(input_data)[0]

    # Get crop names
    crop_names = model.classes_

    # Create dataframe
    results = pd.DataFrame({
        "Crop": crop_names,
        "Probability": probabilities
    })

    # Sort highest probability first
    results = results.sort_values(
        by="Probability",
        ascending=False
    )

    # Get top 3
    top_3 = results.head(3)

    # -----------------------------
    # OUTPUT BOX
    # -----------------------------

    with st.container(border=True):

        st.subheader("🌾 Top 3 Crop Recommendations")

        for i, row in top_3.reset_index(drop=True).iterrows():

            st.write(
                f"**{i + 1}. {row['Crop'].title()}** — "
                f"{row['Probability']:.2%}"
            )