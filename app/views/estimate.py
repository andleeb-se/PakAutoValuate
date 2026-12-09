"""Page 1: the car form, price estimate, likely range and deal verdict."""

import streamlit as st

from common import (MODEL_ERROR, card, get_assets, get_segmenter, show_chips,
                    show_hero, show_notice, show_reliability, show_result,
                    show_segment, show_verdict)
from src.predict import (OTHER, car_segment, estimate_price, likely_range,
                         reliability_notes, validate_inputs)

show_hero()

try:
    model, options, price_range = get_assets()
except Exception:  # model or option files missing or unreadable
    st.error("**Model could not be loaded.** " + MODEL_ERROR)
    show_notice()
    st.stop()

with card():
    st.subheader("Tell us about the car")
    left, right = st.columns(2)
    brand = left.selectbox("Brand", options["brands"] + [OTHER])
    model_choices = options["models"].get(brand, [])
    car_model = right.selectbox("Model", model_choices + [OTHER],
                                index=None, placeholder="Choose a model")
    city = left.selectbox("City", options["cities"] + [OTHER])
    year = right.number_input("Model year", value=2018, step=1)
    mileage = left.number_input("Mileage (km)", value=60000, step=1000)
    fuel = right.selectbox("Fuel type", options["fuels"])
    is_electric = fuel == "Electric"
    engine = left.number_input("Engine size (cc)",
                               value=0 if is_electric else 1300, step=50,
                               disabled=is_electric,
                               help="Electric cars have no engine size.")
    transmission = right.selectbox("Transmission", options["transmissions"])
    asking_text = st.text_input("Asking price (optional)",
                                placeholder="PKR e.g. 3,500,000")

if st.button("Estimate price", type="primary", use_container_width=True):
    engine_cc = 0 if is_electric else engine
    errors, asking = validate_inputs(car_model, int(year), mileage,
                                     engine_cc, fuel, asking_text)
    if errors:
        for title, message in errors:
            st.error(f"**{title}.** {message}")
    else:
        car = {"year": int(year), "mileage_km": mileage,
               "engine_cc": engine_cc, "brand": brand, "model": car_model,
               "city": city, "fuel_type": fuel, "transmission": transmission}
        try:
            with st.spinner("Estimating the price..."):
                estimate = estimate_price(model, car)
        except Exception:
            st.error("**Model could not be loaded.** " + MODEL_ERROR)
            show_notice()
            st.stop()
        low, high = likely_range(estimate, price_range)

        show_chips(car)
        show_result(estimate, low, high, asking, price_range["coverage"])
        try:
            segmenter, segment_names = get_segmenter()
            show_segment(car_segment(segmenter, segment_names, car))
        except Exception:  # segment is extra: never stop the estimate
            pass
        show_verdict(asking, estimate)
        for note in reliability_notes(options, brand, car_model, fuel, estimate):
            show_reliability(note)

show_notice()
