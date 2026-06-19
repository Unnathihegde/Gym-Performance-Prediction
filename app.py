import streamlit as st
import pickle
import numpy as np

# Load model and scaler
model = pickle.load(open("model.pkl", "rb"))
scaler = pickle.load(open("scaler.pkl", "rb"))

st.set_page_config(
    page_title="Gym Performance Predictor",
    page_icon="🏋️",
    layout="centered"
)

st.title("🏋️ Gym Performance Prediction")
st.write("Predict calories burned based on workout and fitness data")

# User Inputs
age = st.slider("Age", 18, 60, 25)

weight = st.number_input("Weight (kg)", 40.0, 150.0, 70.0)

height = st.number_input("Height (m)", 1.4, 2.2, 1.7)

max_bpm = st.slider("Max BPM", 150, 200, 180)

avg_bpm = st.slider("Average BPM", 100, 180, 140)

resting_bpm = st.slider("Resting BPM", 40, 100, 65)

session_duration = st.slider(
    "Session Duration (hours)",
    0.5,
    3.0,
    1.0
)

fat_percentage = st.slider(
    "Fat Percentage",
    5.0,
    40.0,
    20.0
)

water_intake = st.slider(
    "Water Intake (liters)",
    1.0,
    5.0,
    2.5
)

workout_frequency = st.slider(
    "Workout Frequency (days/week)",
    1,
    7,
    3
)

experience_level = st.slider(
    "Experience Level",
    1,
    3,
    2
)

bmi = st.number_input("BMI", 10.0, 50.0, 22.0)

gender = st.selectbox("Gender", ["Male", "Female"])

workout_type = st.selectbox(
    "Workout Type",
    ["Cardio", "HIIT", "Strength", "Yoga"]
)

# Encoding categorical values
gender_male = 1 if gender == "Male" else 0

workout_hiit = 1 if workout_type == "HIIT" else 0
workout_strength = 1 if workout_type == "Strength" else 0
workout_yoga = 1 if workout_type == "Yoga" else 0

# Prediction
if st.button("Predict Calories Burned"):

    input_data = np.array([[
        age,
        weight,
        height,
        max_bpm,
        avg_bpm,
        resting_bpm,
        session_duration,
        fat_percentage,
        water_intake,
        workout_frequency,
        experience_level,
        bmi,
        gender_male,
        workout_hiit,
        workout_strength,
        workout_yoga
    ]])

    # Scale input
    input_scaled = scaler.transform(input_data)

    # Predict
    prediction = model.predict(input_scaled)

    st.success(
        f"🔥 Estimated Calories Burned: {prediction[0]:.2f}"
    )