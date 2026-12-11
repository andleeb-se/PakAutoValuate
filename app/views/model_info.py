"""Page 4: short model summary (intended use, data, results, limits)."""

import pandas as pd
import streamlit as st

from common import card, show_notice

st.header("About the model")

with card():
    st.subheader("Intended use")
    st.markdown(
        "Help ordinary buyers and sellers in Pakistan check what a used car "
        "may cost before they negotiate. It is not a professional valuation.")

with card():
    st.subheader("Training data")
    st.markdown(
        "10,589 public PakWheels listings collected on 28 September 2026 "
        "(Kaggle dataset by danishjmeo). Prices are asking prices.")

with card():
    st.subheader("Model and results")
    st.markdown(
        "A Random Forest trained on the log of the price, compared with a "
        "Linear Regression baseline that uses the same inputs as this app.")
    # Source: reports/tuning_results.md and the no-variant baseline (validation).
    results = pd.DataFrame(
        {"Mean error (PKR)": ["769,617", "501,023"],
         "R² on log price": ["0.9341", "0.9608"],
         "Median error (%)": ["9.44", "6.75"]},
        index=["Linear Regression (baseline)", "Random Forest (used here)"])
    st.table(results)
    st.caption("Validation set of 1,588 cars, used to choose the model.")

    # Source: reports/test_results.md (test set, used once).
    test_results = pd.DataFrame(
        {"Mean error (PKR)": ["734,157", "488,901"],
         "R² on log price": ["0.9307", "0.9502"],
         "Median error (%)": ["8.86", "6.39"]},
        index=["Linear Regression (baseline)", "Random Forest (used here)"])
    st.table(test_results)
    st.caption("Test set of 1,589 cars, used once for the final result.")

with card():
    st.subheader("Known limits")
    st.markdown(
        "- Condition, colour and accident history are not in the data.\n"
        "- Asking prices are not final sale prices, and the data is one snapshot.\n"
        "- About 77% of the listings come from five cities.\n"
        "- Electric cars (92 listings) and very expensive cars have little "
        "data, so their estimates are less reliable.")
show_notice()
