"""PakAutoValuate: input form (model is connected later)."""

import streamlit as st

BRANDS = ["Toyota", "Suzuki", "Honda", "Daihatsu", "KIA", "Hyundai",
          "Nissan", "Haval", "Other"]
CITIES = ["Lahore", "Karachi", "Islamabad", "Rawalpindi", "Faisalabad",
          "Multan", "Peshawar", "Gujranwala", "Sialkot", "Sargodha", "Other"]
FUELS = ["Petrol", "Hybrid", "Diesel", "PHEV", "Electric", "CNG", "LPG"]

st.title("PakAutoValuate")
st.caption("Used car price estimator for Pakistan")

with st.form("car_form"):
    brand = st.selectbox("Brand", BRANDS)
    model = st.text_input("Model (for example Corolla, Alto, Civic)")
    city = st.selectbox("City", CITIES)
    year = st.number_input("Model year", min_value=1980, max_value=2026,
                           value=2018, step=1)
    mileage = st.number_input("Mileage (km)", min_value=0, max_value=500000,
                              value=60000, step=1000)
    fuel = st.selectbox("Fuel type", FUELS)
    engine = st.number_input("Engine size (cc, 0 for electric)", min_value=0,
                             max_value=8000, value=1300, step=50)
    transmission = st.selectbox("Transmission", ["Automatic", "Manual"])
    asking = st.number_input("Asking price in PKR (optional, 0 to skip)",
                             min_value=0, value=0, step=50000)
    submitted = st.form_submit_button("Estimate")

if submitted:
    if not model.strip():
        st.error("Please enter the car model.")
    else:
        st.info("The price model is not connected yet. Your inputs were valid.")

st.warning("Estimates come from past listings, can be wrong, and must not "
           "be the only basis for a financial decision.")