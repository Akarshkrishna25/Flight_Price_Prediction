import streamlit as st
import pickle
import numpy as np
from datetime import datetime

# -----------------------------
# Load Model
# -----------------------------
model = pickle.load(open("flight_rf.pkl", "rb"))

st.set_page_config(
    page_title="Flight Fare Prediction",
    
    layout="centered"
)

st.title(" Flight Fare Prediction")
st.markdown("Predict the airfare based on journey details.")

# -----------------------------
# Journey Date
# -----------------------------
date_of_journey = st.date_input("Journey Date")

Journey_day = date_of_journey.day
Journey_month = date_of_journey.month

# -----------------------------
# Departure Time
# -----------------------------
dep_time = st.time_input("Departure Time")

dep_hour = dep_time.hour
dep_min = dep_time.minute

# -----------------------------
# Arrival Time
# -----------------------------
arrival_time = st.time_input("Arrival Time")

Arrival_Hour = arrival_time.hour
Arrival_Min = arrival_time.minute

# -----------------------------
# Duration
# -----------------------------
duration_hours = st.number_input(
    "Duration Hours",
    min_value=0,
    max_value=30,
    value=2
)

duration_mins = st.number_input(
    "Duration Minutes",
    min_value=0,
    max_value=59,
    value=30
)

# -----------------------------
# Stops
# -----------------------------
Total_Stops = st.selectbox(
    "Total Stops",
    [0,1,2,3,4]
)

# -----------------------------
# Airline
# -----------------------------
airline = st.selectbox(
    "Airline",
    (
        "Jet Airways",
        "IndiGo",
        "Air India",
        "Multiple carriers",
        "SpiceJet",
        "Vistara",
        "Air Asia",
        "GoAir",
        "Multiple carriers Premium economy",
        "Jet Airways Business",
        "Vistara Premium economy",
        "Trujet"
    )
)

# -----------------------------
# Source
# -----------------------------
source = st.selectbox(
    "Source",
    (
        "Delhi",
        "Kolkata",
        "Mumbai",
        "Chennai"
    )
)

# -----------------------------
# Destination
# -----------------------------
destination = st.selectbox(
    "Destination",
    (
        "Cochin",
        "Delhi",
        "New Delhi",
        "Hyderabad",
        "Kolkata"
    )
)

# ==========================================================
# One Hot Encoding
# ==========================================================

Airline_Air_India = 1 if airline == "Air India" else 0
Airline_GoAir = 1 if airline == "GoAir" else 0
Airline_IndiGo = 1 if airline == "IndiGo" else 0
Airline_Jet_Airways = 1 if airline == "Jet Airways" else 0
Airline_Jet_Airways_Business = 1 if airline == "Jet Airways Business" else 0
Airline_Multiple_carriers = 1 if airline == "Multiple carriers" else 0
Airline_Multiple_carriers_Premium_economy = 1 if airline == "Multiple carriers Premium economy" else 0
Airline_SpiceJet = 1 if airline == "SpiceJet" else 0
Airline_Trujet = 1 if airline == "Trujet" else 0
Airline_Vistara = 1 if airline == "Vistara" else 0
Airline_Vistara_Premium_economy = 1 if airline == "Vistara Premium economy" else 0

Source_Chennai = 1 if source == "Chennai" else 0
Source_Delhi = 1 if source == "Delhi" else 0
Source_Kolkata = 1 if source == "Kolkata" else 0
Source_Mumbai = 1 if source == "Mumbai" else 0

Destination_Cochin = 1 if destination == "Cochin" else 0
Destination_Delhi = 1 if destination == "Delhi" else 0
Destination_Hyderabad = 1 if destination == "Hyderabad" else 0
Destination_Kolkata = 1 if destination == "Kolkata" else 0
Destination_New_Delhi = 1 if destination == "New Delhi" else 0

# ==========================================================
# Prediction
# ==========================================================

if st.button("Predict Fare"):

    features = np.array([[
        Total_Stops,
        Journey_day,
        Journey_month,
        dep_hour,
        dep_min,
        Arrival_Hour,
        Arrival_Min,
        duration_hours,
        duration_mins,

        Airline_Air_India,
        Airline_GoAir,
        Airline_IndiGo,
        Airline_Jet_Airways,
        Airline_Jet_Airways_Business,
        Airline_Multiple_carriers,
        Airline_Multiple_carriers_Premium_economy,
        Airline_SpiceJet,
        Airline_Trujet,
        Airline_Vistara,
        Airline_Vistara_Premium_economy,

        Source_Chennai,
        Source_Delhi,
        Source_Kolkata,
        Source_Mumbai,

        Destination_Cochin,
        Destination_Delhi,
        Destination_Hyderabad,
        Destination_Kolkata,
        Destination_New_Delhi
    ]])

    prediction = model.predict(features)

    st.success(f" Estimated Flight Fare: ₹ {round(prediction[0],2)}")