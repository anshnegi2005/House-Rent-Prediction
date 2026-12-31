
import streamlit as st
import requests

api_url = "http://127.0.0.1:8000"

st.title("🏠 Predict House Rent")

st.write("Enter your property details to estimate monthly rent.")

with st.form("prediction_form"):

    col1, col2 = st.columns(2)

    with col1:

        bhk = st.number_input(
            "BHK",
            min_value=1,
            max_value=10,
            value=2
        )

        area = st.number_input(
            "Area (sq. ft.)",
            min_value=100,
            max_value=10000,
            value=1200
        )

        bathrooms = st.number_input(
            "Bathrooms",
            min_value=1,
            max_value=10,
            value=2
        )

        floor = st.number_input(
            "Floor",
            min_value=0,
            max_value=100,
            value=1
        )

    with col2:

        parking = st.selectbox(
            "Parking",
            ["Yes", "No"]
        )

        location = st.selectbox(
            "Location",
            ["Noida", "Dwarka", "Gurugram", "South Delhi"]
        )

        furnishing = st.selectbox(
            "Furnishing",
            ["Unfurnished", "Semi-Furnished", "Fully-Furnished"]
        )

        property_type = st.selectbox(
            "Property Type",
            ["Apartment", "Builder Floor", "Independent House"]
        )

    submit = st.form_submit_button("Predict Monthly Rent")

if submit:

    payload = {
        "BHK": bhk,
        "Area_sqft": area,
        "Bathrooms": bathrooms,
        "Floor": floor,
        "Parking": parking,
        "Location": location,
        "Furnishing": furnishing,
        "Property_Type": property_type
    }

    try:

        response = requests.post(
            f"{api_url}/predict",
            json=payload,
            timeout=10
        )

        if response.status_code == 200:

            result = response.json()

            st.success("Prediction completed successfully!")

            st.markdown(
                f"""
                <div class="result-card">
                    <div class="result-label">PREDICTED MONTHLY RENT</div>
                    <div class="result-value">₹{result['predicted_rent']:,.2f}</div>
                </div>
                """,
                unsafe_allow_html=True
            )

            st.info("Your prediction has been saved successfully.")

        else:

            st.error(response.text)

    except requests.exceptions.RequestException:

        st.error("Unable to connect to FastAPI backend. Please start the backend server.")
