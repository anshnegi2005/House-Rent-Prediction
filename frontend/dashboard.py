
import streamlit as st
import pandas as pd
import os

file_path = "data/predictions.csv"


def load_data():

    if not os.path.exists(file_path):
        return pd.DataFrame()

    if os.path.getsize(file_path) == 0:
        return pd.DataFrame()

    try:

        df = pd.read_csv(file_path)

        required_columns = [
            "BHK",
            "Area_sqft",
            "Bathrooms",
            "Floor",
            "Parking",
            "Location",
            "Furnishing",
            "Property_Type",
            "Predicted_Rent"
        ]

        if not all(column in df.columns for column in required_columns):
            return pd.DataFrame()

        return df

    except pd.errors.EmptyDataError:
        return pd.DataFrame()


df = load_data()

# Dashboard Header

st.title("🏠 SmartRent AI")

st.subheader("House Rent Prediction Dashboard")

st.markdown(
    "An Intelligent House Rent Prediction System powered by "
    "**Machine Learning – Decision Tree Regressor**."
)

st.divider()

# Model Information

col1, col2 = st.columns(2)

with col1:
    st.markdown("### 🤖 Machine Learning Model")
    st.markdown("**Decision Tree Regressor**")

with col2:
    st.markdown("### 🎯 Project Objective")
    st.markdown("Predict house rental prices based on property features.")

st.divider()

# Dashboard Metrics

st.markdown("### 📊 Dashboard Overview")

if len(df) == 0:

    st.info("No prediction data available. Make predictions first.")

else:

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Total Predictions",
        f"{len(df):,}"
    )

    col2.metric(
        "Average Rent",
        f"₹{df['Predicted_Rent'].mean():,.0f}"
    )

    col3.metric(
        "Highest Rent",
        f"₹{df['Predicted_Rent'].max():,.0f}"
    )

    col4.metric(
        "Lowest Rent",
        f"₹{df['Predicted_Rent'].min():,.0f}"
    )

    st.divider()

    # Recent Predictions

    st.markdown("### 📋 Recent Predictions")

    recent_data = df.tail(5).iloc[::-1]

    st.dataframe(
        recent_data,
        use_container_width=True,
        hide_index=True
    )

    st.divider()

    st.markdown("### 🏡 About SmartRent AI")

    st.write(
        "SmartRent AI is a Machine Learning based house rent "
        "prediction application. It estimates rental prices using "
        "property details such as BHK, area, bathrooms, floor, "
        "parking, location, furnishing and property type."
    )

    st.write(
        "The project uses a Decision Tree Regressor model "
        "integrated with FastAPI and Streamlit."
    )
