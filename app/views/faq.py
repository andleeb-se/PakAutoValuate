"""Page 5: frequently asked questions."""

import streamlit as st

from common import get_assets, show_notice

st.header("Frequently asked questions")

low_pct = high_pct = None
try:
    _, _, price_range = get_assets()
    low_pct = round(price_range["low"] * 100)
    high_pct = round(price_range["high"] * 100)
except Exception:  # the FAQ still works without the numbers
    pass

with st.expander("How is the price estimated?", expanded=True):
    st.markdown(
        "A Random Forest model learned from thousands of PakWheels listings. It "
        "looks at the brand, model, city, year, mileage, engine size, fuel type "
        "and transmission, and predicts a fair asking price.")

with st.expander("What does the likely range mean?"):
    if low_pct:
        st.markdown(
            f"For about 80% of the validation cars, the real asking price was "
            f"between {low_pct}% and {high_pct}% of our estimate. The range shown "
            "is built from those results.")
    else:
        st.markdown("The range is built from how far our estimates missed on "
                    "validation cars.")

with st.expander("How is the deal verdict decided?"):
    st.markdown(
        "Great Deal: the asking price is more than 10% below the estimate. Fair "
        "Price: within 10% above or below. Overpriced: more than 10% above. "
        "The 10% limit is a simple rule. Our estimates can miss by more than "
        "that, so a verdict close to a limit is not certain.")

with st.expander("Why are electric and very expensive cars less reliable?"):
    st.markdown(
        "There are far fewer electric and luxury listings in the data, so the "
        "model has less to learn from. The app shows a warning for these cars "
        "and for models with very few listings.")

with st.expander("My model or city is not in the list."):
    st.markdown(
        "Choose *Other*. The estimate still works, but it is less reliable, "
        "and the app tells you so.")

with st.expander("Does the app store what I enter?"):
    st.markdown("No. Nothing you enter is saved.")

with st.expander("Can I rely on this for a final decision?"):
    st.markdown(
        "No. It is a guide based on past asking prices. Always inspect the car "
        "and compare with current listings before you decide.")
show_notice()
