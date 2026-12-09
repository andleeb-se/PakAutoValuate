"""Page 2: compare two cars side by side."""

import streamlit as st

from common import (MODEL_ERROR, car_inputs, card, get_assets, show_compare_card,
                    show_difference, show_notice, show_reliability)
from src.predict import (estimate_price, likely_range, reliability_notes,
                         validate_inputs)

st.header("Compare two cars")
st.caption("Check two cars side by side, for example two listings you are "
           "thinking about.")

try:
    model, options, price_range = get_assets()
except Exception:  # model or option files missing or unreadable
    st.error("**Model could not be loaded.** " + MODEL_ERROR)
    show_notice()
    st.stop()

left, right = st.columns(2)
with left, card():
    st.subheader("Car A")
    car_a = car_inputs("a", options)
with right, card():
    st.subheader("Car B")
    car_b = car_inputs("b", options)

if st.button("Compare cars", type="primary", use_container_width=True):
    cars = (("Car A", car_a), ("Car B", car_b))
    failed = False
    for label, car in cars:
        errors, _ = validate_inputs(car["model"], car["year"], car["mileage_km"],
                                    car["engine_cc"], car["fuel_type"], "")
        for title, message in errors:
            failed = True
            st.error(f"**{label}: {title}.** {message}")
    if not failed:
        try:
            with st.spinner("Comparing the two cars..."):
                estimates = [estimate_price(model, car) for _, car in cars]
        except Exception:
            st.error("**Model could not be loaded.** " + MODEL_ERROR)
            show_notice()
            st.stop()
        columns = st.columns(2)
        for column, (label, car), estimate in zip(columns, cars, estimates):
            low, high = likely_range(estimate, price_range)
            with column:
                show_compare_card(label, car, estimate, low, high)
        show_difference(estimates[0], estimates[1])
        for (label, car), estimate in zip(cars, estimates):
            for note in reliability_notes(options, car["brand"], car["model"],
                                          car["fuel_type"], estimate):
                show_reliability(f"{label}: {note}")
show_notice()
