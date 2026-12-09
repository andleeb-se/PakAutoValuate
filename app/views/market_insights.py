"""Page 2: market insights drawn from the training listings."""

import json

import pandas as pd
import streamlit as st

from common import card, show_notice
from src.predict import ROOT

TEAL = "#0F766E"
STATS_PATH = ROOT / "models" / "market_stats.json"

st.header("Market insights")
st.caption("What the training listings say about the used car market in Pakistan "
           "(asking prices, PakWheels, 28 September 2026).")

try:
    stats = json.loads(STATS_PATH.read_text(encoding="utf-8"))
except Exception:
    st.error("**Market data could not be loaded.** Please try again later.")
    show_notice()
    st.stop()

a, b, c, d = st.columns(4)
a.metric("Listings", f"{stats['n_listings']:,}")
b.metric("Brands", stats["n_brands"])
c.metric("Cities", stats["n_cities"])
d.metric("Median price", f"PKR {stats['median_price_million']:.2f}M")

with card():
    st.subheader("Median price by model year")
    by_year = pd.Series(stats["median_by_year"], name="Median price (PKR million)")
    st.line_chart(by_year, color=TEAL, y_label="PKR million", x_label="Model year")
    st.caption("Newer cars cost more, and prices climb fastest for the latest years.")

left, right = st.columns(2)
with left, card():
    st.subheader("Most listed brands")
    brands = pd.DataFrame({"Brand": list(stats["top_brands"]),
                           "Listings": list(stats["top_brands"].values())})
    st.bar_chart(brands, x="Brand", y="Listings", color=TEAL, horizontal=True,
                 sort="-Listings")
with right, card():
    st.subheader("Median price of those brands")
    prices = pd.DataFrame({"Brand": list(stats["median_by_brand_million"]),
                           "PKR million": list(stats["median_by_brand_million"].values())})
    st.bar_chart(prices, x="Brand", y="PKR million", color="#D97706",
                 horizontal=True, sort="-PKR million")

left, right = st.columns(2)
with left, card():
    st.subheader("Listings by fuel type")
    fuels = pd.DataFrame({"Fuel type": list(stats["listings_by_fuel"]),
                          "Listings": list(stats["listings_by_fuel"].values())})
    st.bar_chart(fuels, x="Fuel type", y="Listings", color=TEAL,
                 sort="-Listings")
with right, card():
    st.subheader("Top cities")
    cities = pd.DataFrame({"City": list(stats["top_cities"]),
                           "Listings": list(stats["top_cities"].values())})
    st.bar_chart(cities, x="City", y="Listings", color=TEAL, horizontal=True,
                 sort="-Listings")
show_notice()
