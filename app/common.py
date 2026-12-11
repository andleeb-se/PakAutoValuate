"""Shared helpers and styling for the PakAutoValuate app pages."""

import base64
import html
import sys
from contextlib import contextmanager
from pathlib import Path

import streamlit as st

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from src.evaluate import deal_verdict  # noqa: E402
from src.predict import OTHER, load_assets, load_segmenter  # noqa: E402

NOTICE = ("Estimates come from past listings, can be wrong, and must not be "
          "the only basis for a financial decision.")
MODEL_ERROR = "The price model could not be loaded. Please try again later."
ASSETS = Path(__file__).resolve().parent / "assets"

CSS = """
<style>
[data-testid="stMainBlockContainer"], .block-container {max-width: 860px; padding-top: 4.5rem;}
header[data-testid="stHeader"] {background: #F1F3EF;}
[data-testid="stAppDeployButton"] {display: none;}
[data-testid="stSidebarNav"] {padding-top: 0.5rem;}
.pav-header {background: linear-gradient(135deg, #0F766E, #115E59); color: #fff;
  padding: 20px 24px; border-radius: 16px; display: flex; gap: 16px;
  align-items: center; margin-bottom: 18px;}
.pav-badge {background: #CCFBF1; color: #115E59; font-weight: 800; font-size: 15px;
  border-radius: 10px; padding: 10px 12px; letter-spacing: 1px;}
.pav-title {font-size: 28px; font-weight: 800; line-height: 1.1;}
.pav-tag {font-size: 14px; color: #CCFBF1; margin-top: 2px;}
[data-testid="stLogo"] {height: 2.9rem; max-width: 100%;}
[data-testid="stSidebarHeader"] {padding-top: 1.1rem; padding-bottom: 0.6rem;}
[data-testid="stVerticalBlock"]:has(> [data-testid="stElementContainer"] .pav-card-marker) {background: #FFFFFF; border-radius: 16px;}
[data-testid="stElementContainer"]:has(.pav-card-marker) {display: none;}
.pav-banner {background: linear-gradient(135deg, #0F766E, #115E59); color: #fff; border-radius: 18px;
  padding: 26px 28px; margin-bottom: 18px; display: flex; align-items: center;
  justify-content: space-between; gap: 12px; overflow: hidden;}
.pav-banner h2 {font-size: 30px; line-height: 1.15; margin: 0 0 8px 0; color: #fff; padding: 0;}
.pav-banner p {margin: 0 0 14px 0; color: #CCFBF1; font-size: 15px;}
.pav-feat {display: inline-block; background: rgba(255,255,255,0.14); border-radius: 99px;
  padding: 5px 12px; font-size: 13px; margin: 0 8px 6px 0;}
.pav-banner img {width: 300px; max-width: 38%; flex-shrink: 0;}
.pav-footer {text-align: center; color: #5B6770; font-size: 12px; margin: 28px 0 70px;}
[data-testid="stSidebarNavLink"] {border-radius: 10px; padding: 0.5rem 0.75rem; margin: 2px 0;}
[data-testid="stSidebarNavLink"]:hover {background: #E6F4F1;}
[data-testid="stSidebarNavLink"][aria-current="page"] {background: #0F766E;}
[data-testid="stSidebarNavLink"][aria-current="page"] * {color: #FFFFFF !important; font-weight: 600;}
[data-testid="stNavSectionHeader"] {text-transform: uppercase; letter-spacing: 0.08em; font-size: 0.72rem;
  color: #6B7280; margin-top: 0.8rem;}
.pav-side {background: #F1F8F6; border: 1px solid #D3E8E3; border-radius: 14px; padding: 14px 16px;
  font-size: 13px; color: #1B1F23; line-height: 1.5;}
.pav-side b {color: #0F766E;}
.pav-side a {color: #0F766E; font-weight: 600; text-decoration: none;}
.pav-vs {border-radius: 14px; padding: 14px 18px; margin: 14px 0; background: #E0E7FF; color: #312E81; font-size: 15px;}
.pav-chips {display: flex; flex-wrap: wrap; gap: 8px; margin: 14px 0;}
.pav-chip {background: #fff; border: 1px solid #D9DED7; border-radius: 99px;
  padding: 4px 12px; font-size: 13px; color: #1B1F23;}
.pav-hero {background: #0B3F3A; color: #F0FDFA; border-radius: 16px; padding: 24px;}
.pav-hero-label {font-size: 14px; color: #99F6E4;}
.pav-hero-price {font-size: 44px; font-weight: 800; line-height: 1.15; margin: 4px 0;}
.pav-hero-sub {font-size: 15px; color: #CCFBF1;}
.pav-hero-note {font-size: 12px; color: #99F6E4; margin-top: 12px;}
.pav-bar {position: relative; height: 12px; border-radius: 6px; background: #14524C; margin: 36px 4px 8px;}
.pav-bar-range {position: absolute; top: 0; height: 12px; border-radius: 6px; background: #5EEAD4;}
.pav-mark {position: absolute; top: -5px; width: 4px; height: 22px; border-radius: 2px; background: #fff;}
.pav-mark-ask {background: #FBBF24;}
.pav-tagline {position: absolute; top: -30px; transform: translateX(-50%); font-size: 11px;
  font-weight: 700; padding: 2px 8px; border-radius: 99px; background: #FBBF24; color: #422006;
  white-space: nowrap;}
.pav-bar-labels {display: flex; justify-content: space-between; font-size: 12px; color: #99F6E4; margin: 0 4px;}
.pav-verdict {border-radius: 14px; padding: 16px 20px; border-left: 8px solid; margin: 14px 0;}
.pav-verdict-title {font-size: 22px; font-weight: 800;}
.pav-verdict-text {font-size: 14px; margin-top: 2px;}
.pav-note {border-radius: 12px; padding: 12px 16px; margin-top: 10px; font-size: 14px;
  background: #FEF3C7; color: #78350F; margin-bottom: 10px;}
.pav-info {border-radius: 12px; padding: 12px 16px; margin-top: 14px; font-size: 14px;
  background: #E0E7FF; color: #312E81;}
/* Phones: smaller text so nothing is cut off at the edge */
@media (max-width: 640px) {
  [data-testid="stMainBlockContainer"], .block-container {padding-left: 1rem; padding-right: 1rem;}
  .pav-header {padding: 14px 16px; gap: 12px;}
  .pav-header > div {min-width: 0;}
  .pav-title {font-size: 22px; overflow-wrap: anywhere;}
  .pav-tag {font-size: 12px;}
  .pav-badge {font-size: 13px; padding: 8px 10px;}
  .pav-banner {flex-direction: column; align-items: flex-start; padding: 20px 18px;}
  .pav-banner h2 {font-size: 22px;}
  .pav-banner p {font-size: 14px;}
  .pav-banner img {max-width: 70%; align-self: center;}
  .pav-hero {padding: 18px;}
  .pav-hero-price {font-size: 32px;}
  .pav-verdict-title {font-size: 19px;}
}
</style>
"""

VERDICT_STYLE = {
    "Great Deal": ("#DCFCE7", "#14532D", "#16A34A"),
    "Fair Price": ("#FEF3C7", "#78350F", "#D97706"),
    "Overpriced": ("#FEE2E2", "#7F1D1D", "#DC2626"),
}


@st.cache_resource
def get_segmenter():
    """Load the K-Means segmenter once per server start."""
    return load_segmenter()


@st.cache_resource
def get_assets():
    """Load the model and options once per server start."""
    return load_assets()


def pkr(value):
    """Format a number as PKR with thousands separators."""
    return f"PKR {value:,.0f}"


def _data_uri(name):
    """Return an asset file as a base64 data URI."""
    data = (ASSETS / name).read_bytes()
    return "data:image/svg+xml;base64," + base64.b64encode(data).decode()


def apply_style():
    """Add the page styling, the cars background and the header band."""
    background = (
        "<style>.stApp {background-image: url(\"" + _data_uri("cars_bg.svg") + "\");"
        "background-repeat: no-repeat; background-position: center bottom;"
        "background-size: 1600px auto; background-attachment: fixed;}</style>")
    st.markdown(CSS + background, unsafe_allow_html=True)
    st.markdown(
        '<div class="pav-header"><div class="pav-badge">PAK</div><div>'
        '<div class="pav-title">PakAutoValuate</div>'
        '<div class="pav-tag">Know the fair price before you negotiate</div>'
        '</div></div>', unsafe_allow_html=True)
    st.logo(str(ASSETS / "logo.svg"), icon_image=str(ASSETS / "icon.svg"), size="large")
    st.sidebar.markdown(
        '<div class="pav-side"><b>Used car price estimator</b><br>Model: Random Forest<br>'
        'Data: PakWheels listings, 28 Sep 2026<br>'
        '<a href="https://github.com/andleeb-se/PakAutoValuate" target="_blank">Source code</a>'
        '<br><span style="color:#6B7280">CS-451 AI project, IIU Islamabad</span></div>',
        unsafe_allow_html=True)


def show_notice():
    """Show the notice that estimates can be wrong."""
    st.warning(NOTICE)


def show_chips(car):
    """Show the entered car details as small chips."""
    parts = [f"{car['brand']} {car['model']}", str(car["year"]),
             f"{car['mileage_km']:,.0f} km", car["city"], car["fuel_type"],
             car["transmission"]]
    chips = "".join(f'<span class="pav-chip">{html.escape(p)}</span>' for p in parts)
    st.markdown(f'<div class="pav-chips">{chips}</div>', unsafe_allow_html=True)


def _bar(low, estimate, high, asking):
    """HTML for the range bar with the estimate and asking-price markers."""
    start = min(low, asking or low) * 0.92
    end = max(high, asking or high) * 1.05

    def pos(value):
        return min(max((value - start) / (end - start) * 100, 3), 97)

    ask = ""
    if asking:
        ask = (f'<div class="pav-tagline" style="left:{pos(asking):.1f}%">Asking</div>'
               f'<div class="pav-mark pav-mark-ask" style="left:{pos(asking):.1f}%"></div>')
    return (f'<div class="pav-bar"><div class="pav-bar-range" style="left:{pos(low):.1f}%;'
            f'width:{pos(high) - pos(low):.1f}%"></div>'
            f'<div class="pav-mark" style="left:{pos(estimate):.1f}%"></div>{ask}</div>'
            f'<div class="pav-bar-labels"><span>{pkr(low)}</span><span>{pkr(high)}</span></div>')


def show_result(estimate, low, high, asking, coverage):
    """Show the big estimate card with the likely range."""
    st.markdown(
        '<div class="pav-hero"><div class="pav-hero-label">Estimated fair price</div>'
        f'<div class="pav-hero-price">{pkr(estimate)}</div>'
        f'<div class="pav-hero-sub">Likely range: {pkr(low)} to {pkr(high)}</div>'
        f'{_bar(low, estimate, high, asking)}'
        f'<div class="pav-hero-note">The range comes from validation errors: about '
        f'{coverage} of validation cars fell inside it.</div></div>', unsafe_allow_html=True)


SEGMENT_INFO = {
    "High-Mileage Older Budget": "Older cars with high mileage and smaller engines.",
    "Low-Mileage Newer Daily": "Newer cars with lower mileage and everyday engines.",
    "Large-Engine Premium": "Larger engines, usually higher priced cars.",
}


def show_segment(name):
    """Show the market segment (K-Means) the car belongs to."""
    st.info(f"**Market segment: {name}.** {SEGMENT_INFO.get(name, '')}")


def show_verdict(asking, estimate):
    """Show the deal verdict banner (or a hint when no asking price)."""
    if asking is None:
        st.markdown('<div class="pav-info"><b>No asking price entered.</b> Add an asking '
                    'price to see the deal verdict: Great Deal, Fair Price or '
                    'Overpriced.</div>', unsafe_allow_html=True)
        return
    verdict = deal_verdict(asking, estimate)
    pct = abs(asking - estimate) / estimate * 100
    if verdict == "Great Deal":
        text = f"Asking price is {pct:.1f}% below the estimate. Still check the car in person."
    elif verdict == "Overpriced":
        text = f"Asking price is {pct:.1f}% above the estimate. You can negotiate it down."
    else:
        side = "above" if asking >= estimate else "below"
        text = f"Asking price is {pct:.1f}% {side} the estimate, within 10%. It looks fair."
    bg, fg, accent = VERDICT_STYLE[verdict]
    st.markdown(f'<div class="pav-verdict" style="background:{bg};color:{fg};'
                f'border-color:{accent}"><div class="pav-verdict-title">{verdict}</div>'
                f'<div class="pav-verdict-text">{text}</div></div>', unsafe_allow_html=True)


def show_reliability(note):
    """Show one reliability warning."""
    st.markdown(f'<div class="pav-note">{html.escape(note)}</div>', unsafe_allow_html=True)


def show_hero():
    """Show the big banner at the top of the estimate page."""
    st.markdown(
        '<div class="pav-banner"><div><h2>Know the fair price of any used car in Pakistan</h2>'
        '<p>Enter a few details and compare with real PakWheels listings.</p>'
        '<span class="pav-feat">Instant estimate</span>'
        '<span class="pav-feat">Likely price range</span>'
        '<span class="pav-feat">Deal verdict</span></div>'
        f'<img src="{_data_uri("hero_cars.svg")}" alt=""></div>', unsafe_allow_html=True)


def show_footer():
    """Show a small footer under every page."""
    st.markdown('<div class="pav-footer">PakAutoValuate · CS-451 course project, IIU '
                'Islamabad · Data: PakWheels listings via Kaggle (danishjmeo)</div>',
                unsafe_allow_html=True)


@contextmanager
def card():
    """A white bordered card (so the background cars do not show through)."""
    with st.container(border=True):
        st.markdown('<span class="pav-card-marker"></span>', unsafe_allow_html=True)
        yield


def car_inputs(prefix, options):
    """Draw the car fields (one column) and return the values as a dict."""
    brand = st.selectbox("Brand", options["brands"] + [OTHER], key=f"{prefix}_brand")
    car_model = st.selectbox("Model", options["models"].get(brand, []) + [OTHER],
                             index=None, placeholder="Choose a model", key=f"{prefix}_model")
    city = st.selectbox("City", options["cities"] + [OTHER], key=f"{prefix}_city")
    year = st.number_input("Model year", value=2018, step=1, key=f"{prefix}_year")
    mileage = st.number_input("Mileage (km)", value=60000, step=1000, key=f"{prefix}_km")
    fuel = st.selectbox("Fuel type", options["fuels"], key=f"{prefix}_fuel")
    electric = fuel == "Electric"
    engine = st.number_input("Engine size (cc)", value=0 if electric else 1300, step=50,
                             disabled=electric, key=f"{prefix}_cc")
    transmission = st.selectbox("Transmission", options["transmissions"],
                                key=f"{prefix}_trans")
    return {"year": int(year), "mileage_km": mileage, "engine_cc": 0 if electric else engine,
            "brand": brand, "model": car_model, "city": city, "fuel_type": fuel,
            "transmission": transmission}


def show_compare_card(label, car, estimate, low, high):
    """Compact estimate card used on the compare page."""
    name = html.escape(f"{car['brand']} {car['model']} {car['year']}")
    st.markdown(
        f'<div class="pav-hero"><div class="pav-hero-label">{label} · {name}</div>'
        f'<div class="pav-hero-price" style="font-size:32px">{pkr(estimate)}</div>'
        f'<div class="pav-hero-sub" style="font-size:13px">Likely range: {pkr(low)} to {pkr(high)}</div>'
        f'<div class="pav-hero-note">{car["mileage_km"]:,.0f} km · {html.escape(car["city"])} · '
        f'{html.escape(car["fuel_type"])} · {html.escape(car["transmission"])}</div></div>',
        unsafe_allow_html=True)


def show_difference(estimate_a, estimate_b):
    """Sentence that compares the two estimated prices."""
    diff = estimate_b - estimate_a
    if diff == 0:
        text = "Both cars have the same estimated price."
    else:
        pct = abs(diff) / estimate_a * 100
        word = "higher" if diff > 0 else "lower"
        text = (f"<b>Car B</b> is estimated {pkr(abs(diff))} ({pct:.1f}%) <b>{word}</b> "
                "than <b>Car A</b>.")
    st.markdown(f'<div class="pav-vs">{text}</div>', unsafe_allow_html=True)
