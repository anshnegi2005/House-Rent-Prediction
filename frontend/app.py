
import streamlit as st

st.set_page_config(
    page_title="SmartRent AI",
    page_icon="🏠",
    layout="wide"
)

import os

css_path = os.path.join(
    os.path.dirname(__file__),
    "style.css"
)

with open(css_path) as f:
    st.markdown(
        f"<style>{f.read()}</style>",
        unsafe_allow_html=True
    )
dashboard = st.Page(
    "dashboard.py",
    title="Dashboard",
    icon="🏠",
    default=True
)

predict = st.Page(
    "predict.py",
    title="Predict Rent",
    icon="💰",
    url_path="predict"
)

analytics = st.Page(
    "analytics.py",
    title="Prediction Analytics",
    icon="📊",
    url_path="analytics"
)

history = st.Page(
    "history.py",
    title="Prediction History",
    icon="📋",
    url_path="history"
)

navigation = st.navigation(
    [
        dashboard,
        predict,
        analytics,
        history
    ],
    position="sidebar"
)

st.sidebar.markdown("""
<div class="sidebar-brand">
    <h2>🏠 SmartRent AI</h2>
    <p>House Rent Prediction</p>
    <hr>
    <h4>🤖 Machine Learning Model</h4>
    <p class="model-name">Decision Tree Regressor</p>
    <p class="model-description">
        Predicting house rental prices using Machine Learning.
    </p>
</div>
""", unsafe_allow_html=True)

navigation.run()
