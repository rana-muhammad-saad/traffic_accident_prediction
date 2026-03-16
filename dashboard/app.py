import streamlit as st
import pandas as pd
import joblib
import folium

from streamlit_folium import st_folium

st.title("Traffic Accident Prediction Dashboard")

df = pd.read_csv("data/traffic_accidents_dataset.csv")

st.subheader("Accident Data Preview")
st.dataframe(df.head())

model = joblib.load("models/accident_model.pkl")

st.subheader("Predict Accident Severity")

lat = st.number_input("Latitude")
lng = st.number_input("Longitude")
temp = st.number_input("Temperature")
humidity = st.number_input("Humidity")
visibility = st.number_input("Visibility")
wind = st.number_input("Wind Speed")

if st.button("Predict Severity"):

    prediction = model.predict([[lat,lng,temp,humidity,visibility,wind]])

    st.success(f"Predicted Severity Level: {prediction[0]}")

st.subheader("Accident Location Map")

m = folium.Map(location=[30,70],zoom_start=5)

for i in range(100):
    folium.CircleMarker(
        location=[df.iloc[i]["Start_Lat"],df.iloc[i]["Start_Lng"]],
        radius=3,
        color="red"
    ).add_to(m)

st_folium(m)