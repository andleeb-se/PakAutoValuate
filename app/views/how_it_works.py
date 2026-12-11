"""Page 3: how the app works, what it cannot see, and privacy."""

import streamlit as st

from common import card, show_notice

st.header("How it works")

with card():
    st.subheader("How this works")
    st.markdown(
        "We compare your car with similar listings from PakWheels and estimate "
        "a fair price in PKR. The likely range comes from how far our estimates "
        "missed on validation cars.")

with card():
    st.subheader("Reading the result")
    st.markdown(
        "- **Estimated fair price:** what similar cars were listed for.\n"
        "- **Likely range:** about 80% of validation cars fell inside it.\n"
        "- **Deal verdict** (only if you enter an asking price):\n"
        "  - *Great Deal*: asking price is more than 10% below the estimate.\n"
        "  - *Fair Price*: within 10% above or below.\n"
        "  - *Overpriced*: more than 10% above the estimate.")

with card():
    st.subheader("What the estimate cannot see")
    st.markdown(
        "Car condition, colour and accident history are not in the data. Asking "
        "prices are not final sale prices. The data is a snapshot from 28 "
        "September 2026.")

with card():
    st.subheader("Your privacy")
    st.markdown("We do not store what you enter or save any estimates.")
show_notice()
