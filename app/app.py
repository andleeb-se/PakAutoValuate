"""PakAutoValuate: used car price estimator for Pakistan (Streamlit app).

Run from the project folder:  streamlit run app/app.py
"""

import streamlit as st

st.set_page_config(page_title="PakAutoValuate", page_icon="🚗")

from common import apply_style, show_footer  # noqa: E402

pages = {
    "Price tool": [
        st.Page("views/estimate.py", title="Estimate price",
                icon=":material/directions_car:", default=True),
        st.Page("views/compare.py", title="Compare cars",
                icon=":material/compare_arrows:"),
    ],
    "Learn": [
        st.Page("views/market_insights.py", title="Market insights",
                icon=":material/monitoring:"),
        st.Page("views/how_it_works.py", title="How it works",
                icon=":material/lightbulb:"),
        st.Page("views/faq.py", title="FAQ", icon=":material/quiz:"),
    ],
    "About": [
        st.Page("views/model_info.py", title="About the model",
                icon=":material/model_training:"),
        st.Page("views/about_project.py", title="About the project",
                icon=":material/school:"),
    ],
}

apply_style()
st.navigation(pages).run()
show_footer()
