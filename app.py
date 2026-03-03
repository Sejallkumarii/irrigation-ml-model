import streamlit as st
import pickle
import numpy as np

st.markdown("""
<style>

/* 🌾 Soft Farm Background */
.stApp {
    background: linear-gradient(135deg, #f1f8e9 0%, #dcedc8 50%, #c5e1a5 100%);
    font-size: 18px;
}

/* 🌳 Title Styling */
h1 {
    color: #1b5e20 !important;
    font-weight: 800 !important;
    letter-spacing: 1px;
    font-size: 42px !important;   /* Bigger Title */
}

/* 🌻 Section Heading */
h3 {
    color: #bf8f00 !important;
    font-weight: 700 !important;
    font-size: 26px !important;   /* Bigger Section Text */
}

/* 🌾 Labels */
label {
    color: #996515 !important;
    font-weight: 600 !important;
    font-size: 20px !important;   /* Bigger Input Labels */
}

/* ⚪ Input Cards */
div[data-baseweb="input"] {
    background: #ffffff !important;
    border-radius: 14px !important;
    border: 1px solid #c8e6c9 !important;
    box-shadow: 0 4px 10px rgba(0,0,0,0.05);
}

/* Input Text */
input {
    background-color: white !important;
    color: #2e2e2e !important;
    font-size: 18px !important;   /* Bigger Input Numbers */
}

/* 🚜 Agriculture Button */
.stButton>button {
    background: linear-gradient(90deg, #2e7d32, #388e3c);
    color: white;
    border-radius: 40px;
    height: 60px;
    font-size: 20px;   /* Bigger Button Text */
    font-weight: bold;
    border: none;
    transition: all 0.3s ease;
    box-shadow: 0 8px 18px rgba(46,125,50,0.3);
}

.stButton>button:hover {
    background: linear-gradient(90deg, #1b5e20, #2e7d32);
    transform: translateY(-3px);
    box-shadow: 0 12px 25px rgba(46,125,50,0.4);
}

/* 💧 Success Box */
.stAlert-success {
    background-color: #d0f0c0 !important;
    color: #1b5e20 !important;
    font-weight: bold;
    font-size: 22px !important;   /* Bigger Result Text */
}

/* 🚫 Error Box */
.stAlert-error {
    background-color: #ffebee !important;
    color: #b71c1c !important;
    font-weight: bold;
    font-size: 22px !important;   /* Bigger Result Text */
}

</style>
""", unsafe_allow_html=True)

st.set_page_config(page_title="Smart Irrigation", layout="wide")

# Load model
with open("Random_Forest_model.pkl", "rb") as file:
    model = pickle.load(file)

st.title("🌱 Irrigation Status Prediction")
st.markdown("### 🌾 Enter Field Parameters")

# ---- Row 1 ----
col1, col2, col3 = st.columns(3)
with col1:
    soil_moisture = st.number_input("Soil Moisture")
with col2:
    temperature = st.number_input("Temperature")
with col3:
    soil_humidity = st.number_input("Soil Humidity")

# ---- Row 2 ----
col4, col5, col6 = st.columns(3)
with col4:
    time = st.number_input("Time")
with col5:
    air_temp = st.number_input("Air Temperature (C)")
with col6:
    wind_speed = st.number_input("Wind Speed (Km/h)")

# ---- Row 3 ----
col7, col8, col9 = st.columns(3)
with col7:
    air_humidity = st.number_input("Air Humidity (%)")
with col8:
    wind_gust = st.number_input("Wind Gust (Km/h)")
with col9:
    pressure = st.number_input("Pressure (KPa)")

# ---- Row 4 ----
col10, col11, col12 = st.columns(3)
with col10:
    ph = st.number_input("Soil pH")
with col11:
    rainfall = st.number_input("Rainfall")
with col12:
    N = st.number_input("Nitrogen (N)")

# ---- Row 5 ----
col13, col14 = st.columns(2)
with col13:
    P = st.number_input("Phosphorus (P)")
with col14:
    K = st.number_input("Potassium (K)")

st.markdown("---")

# Centered Predict Button
col_btn1, col_btn2, col_btn3 = st.columns([1,2,1])
with col_btn2:
    if st.button("🚜 Predict Irrigation"):

        input_data = np.array([[soil_moisture, temperature, soil_humidity, time,
                                air_temp, wind_speed, air_humidity, wind_gust,
                                pressure, ph, rainfall, N, P, K]])

        prediction = model.predict(input_data)

        if prediction[0] == 1:
            st.success("💧 Irrigation: ON")
        else:
            st.error("🚫 Irrigation: OFF")