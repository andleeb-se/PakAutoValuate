"""Page 5: about the project, team and data credit."""

import streamlit as st

from common import card, show_notice

st.header("About the project")

with card():
    st.subheader("PakAutoValuate")
    st.markdown(
        "A used car price estimator and deal analyzer for ordinary buyers and "
        "sellers in Pakistan. Enter a car's details to see a fair price in PKR "
        "with a likely range, and add an asking price to see if the deal looks "
        "great, fair or overpriced.")

with card():
    st.subheader("Team")
    st.markdown(
        "- **Andleeb** (team lead): data and application\n"
        "- **Rafia Abrar**: modelling and evaluation\n\n"
        "Course: Artificial Intelligence (CS-451), Department of Software "
        "Engineering, Faculty of Computing & IT, International Islamic "
        "University Islamabad. Instructor: Dr. Ahmad Mustafa.")

with card():
    st.subheader("Data and credit")
    st.markdown(
        "Listings come from the Kaggle dataset *Pakistan Used Cars Dataset: "
        "Prices & Specs 2026* by danishjmeo, built from public PakWheels "
        "listings. The original content belongs to PakWheels and its users, "
        "and the data is shared for research and educational use only. This "
        "app is a non-commercial course project. It does not store anything "
        "you enter.")

with card():
    st.subheader("Built with")
    st.markdown("Python, scikit-learn (Random Forest), pandas and Streamlit. "
                "Code: https://github.com/andleeb-se/PakAutoValuate")
show_notice()
