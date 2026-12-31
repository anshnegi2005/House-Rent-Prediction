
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

st.title("📋 Prediction History")

if len(df) == 0:

    st.info("No prediction history available yet.")

else:

    st.metric("Total Records", len(df))

    st.divider()

    st.subheader("Filter Predictions")

    col1, col2, col3 = st.columns(3)

    with col1:

        selected_location = st.selectbox(
            "Location",
            ["All"] + sorted(df["Location"].dropna().unique().tolist())
        )

    with col2:

        selected_type = st.selectbox(
            "Property Type",
            ["All"] + sorted(df["Property_Type"].dropna().unique().tolist())
        )

    with col3:

        selected_furnishing = st.selectbox(
            "Furnishing",
            ["All"] + sorted(df["Furnishing"].dropna().unique().tolist())
        )

    filtered_df = df.copy()

    if selected_location != "All":

        filtered_df = filtered_df[
            filtered_df["Location"] == selected_location
        ]

    if selected_type != "All":

        filtered_df = filtered_df[
            filtered_df["Property_Type"] == selected_type
        ]

    if selected_furnishing != "All":

        filtered_df = filtered_df[
            filtered_df["Furnishing"] == selected_furnishing
        ]

    st.subheader("Prediction Records")

    st.write(f"Showing {len(filtered_df)} records")

    st.dataframe(
        filtered_df,
        use_container_width=True
    )

    csv = filtered_df.to_csv(
        index=False
    ).encode("utf-8")

    col1, col2 = st.columns(2)

    with col1:

        st.download_button(
            label="📥 Download Prediction History",
            data=csv,
            file_name="prediction_history.csv",
            mime="text/csv",
            use_container_width=True
        )

    with col2:

        if st.button(
            "🗑️ Delete All CSV",
            use_container_width=True
        ):
            st.session_state.confirm_delete = True

    if st.session_state.get("confirm_delete", False):

        st.warning("⚠️ Want to delete all CSV? This action cannot be undone.")

        col1, col2 = st.columns(2)

        with col1:

            if st.button("Yes, Delete All", use_container_width=True):

                if os.path.exists(file_path):
                    os.remove(file_path)

                st.session_state.confirm_delete = False

                st.success("All prediction CSV data deleted successfully!")

                st.rerun()

        with col2:

            if st.button("No, Cancel", use_container_width=True):

                st.session_state.confirm_delete = False

                st.info("Deletion cancelled.")

                st.rerun()
