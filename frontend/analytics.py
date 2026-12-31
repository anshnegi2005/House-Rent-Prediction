
import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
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

st.title("📊 Prediction Analytics")
st.caption("Explore rental prediction insights and property trends.")

if len(df) == 0:

    st.info("No prediction data available. Make predictions first.")

else:

    purple = "#A78BFA"
    violet = "#7C3AED"
    pink = "#EC4899"
    blue = "#60A5FA"

    chart_layout = {
        "template": "plotly_dark",
        "paper_bgcolor": "rgba(0,0,0,0)",
        "plot_bgcolor": "rgba(0,0,0,0)",
        "font": {
            "color": "#E5E7EB",
            "family": "Arial"
        },
        "title": {
            "font": {"size": 17, "color": "#F9FAFB"}
        },
        "margin": dict(l=30, r=25, t=55, b=35),
        "hoverlabel": {
            "bgcolor": "#202033",
            "font_color": "#FFFFFF"
        }
    }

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
        "Minimum Rent",
        f"₹{df['Predicted_Rent'].min():,.0f}"
    )

    col4.metric(
        "Maximum Rent",
        f"₹{df['Predicted_Rent'].max():,.0f}"
    )

    st.divider()

    # Rent Distribution

    col1, col2 = st.columns(2)

    with col1:

        st.subheader("Rent Distribution")

        fig = px.histogram(
            df,
            x="Predicted_Rent",
            nbins=20,
            color_discrete_sequence=[violet],
            labels={
                "Predicted_Rent": "Predicted Rent (₹)",
                "count": "Number of Predictions"
            }
        )

        fig.update_traces(
            marker_line_color="#C4B5FD",
            marker_line_width=1,
            opacity=0.85,
            hovertemplate="Rent: ₹%{x:,.0f}<br>Predictions: %{y}<extra></extra>"
        )

        fig.update_layout(
            **chart_layout,
            xaxis_title="Predicted Rent (₹)",
            yaxis_title="Number of Predictions"
        )

        st.plotly_chart(fig, use_container_width=True)

    # Location Analysis

    with col2:

        st.subheader("Average Rent by Location")

        location_data = df.groupby(
            "Location",
            as_index=False
        )["Predicted_Rent"].mean().sort_values(
            "Predicted_Rent"
        )

        fig = px.bar(
            location_data,
            x="Predicted_Rent",
            y="Location",
            orientation="h",
            color="Predicted_Rent",
            color_continuous_scale=["#4C1D95", "#7C3AED", "#C4B5FD"],
            labels={
                "Predicted_Rent": "Average Rent (₹)",
                "Location": "Location"
            }
        )

        fig.update_traces(
            hovertemplate="%{y}<br>Average Rent: ₹%{x:,.0f}<extra></extra>",
            marker_line_width=0
        )

        fig.update_layout(
            **chart_layout,
            xaxis_title="Average Rent (₹)",
            yaxis_title="",
            coloraxis_showscale=False
        )

        st.plotly_chart(fig, use_container_width=True)

    st.divider()

    # Furnishing Analysis

    col1, col2 = st.columns(2)

    with col1:

        st.subheader("Furnishing Analysis")

        furnishing_data = df.groupby(
            "Furnishing",
            as_index=False
        )["Predicted_Rent"].mean().sort_values(
            "Predicted_Rent",
            ascending=False
        )

        fig = px.bar(
            furnishing_data,
            x="Furnishing",
            y="Predicted_Rent",
            color="Furnishing",
            color_discrete_sequence=[violet, purple, pink],
            labels={
                "Predicted_Rent": "Average Rent (₹)",
                "Furnishing": "Furnishing Type"
            }
        )

        fig.update_traces(
            marker_line_width=0,
            hovertemplate="%{x}<br>Average Rent: ₹%{y:,.0f}<extra></extra>"
        )

        fig.update_layout(
            **chart_layout,
            xaxis_title="",
            yaxis_title="Average Rent (₹)",
            showlegend=False
        )

        st.plotly_chart(fig, use_container_width=True)

    # Property Type Donut

    with col2:

        st.subheader("Property Type Analysis")

        property_data = df.groupby(
            "Property_Type",
            as_index=False
        )["Predicted_Rent"].mean()

        fig = px.pie(
            property_data,
            names="Property_Type",
            values="Predicted_Rent",
            hole=0.65,
            color_discrete_sequence=[
                "#7C3AED",
                "#A78BFA",
                "#EC4899"
            ]
        )

        fig.update_traces(
            textposition="inside",
            textinfo="percent+label",
            hovertemplate="%{label}<br>Average Rent: ₹%{value:,.0f}<extra></extra>"
        )

        fig.update_layout(
            **chart_layout,
            showlegend=True,
            legend=dict(
                orientation="h",
                y=-0.15
            ),
            annotations=[
                dict(
                    text="Property<br>Types",
                    x=0.5,
                    y=0.5,
                    font_size=15,
                    font_color="#FFFFFF",
                    showarrow=False
                )
            ]
        )

        st.plotly_chart(fig, use_container_width=True)

    st.divider()

    # Area vs Rent

    st.subheader("Property Area vs Predicted Rent")

    fig = px.scatter(
        df,
        x="Area_sqft",
        y="Predicted_Rent",
        color="Location",
        size="BHK",
        hover_data=[
            "Bathrooms",
            "Furnishing",
            "Property_Type"
        ],
        color_discrete_sequence=[
            "#A78BFA",
            "#60A5FA",
            "#EC4899",
            "#34D399"
        ],
        labels={
            "Area_sqft": "Property Area (sq.ft.)",
            "Predicted_Rent": "Predicted Rent (₹)"
        }
    )

    fig.update_traces(
        marker=dict(
            opacity=0.8,
            line=dict(width=1, color="#FFFFFF")
        ),
        hovertemplate=(
            "Area: %{x} sq.ft.<br>"
            "Predicted Rent: ₹%{y:,.0f}<br>"
            "Location: %{fullData.name}<extra></extra>"
        )
    )

    fig.update_layout(
        **chart_layout,
        xaxis_title="Property Area (sq.ft.)",
        yaxis_title="Predicted Rent (₹)"
    )

    st.plotly_chart(fig, use_container_width=True)

    st.divider()

    # BHK Analysis

    st.subheader("BHK-wise Average Rent")

    bhk_data = df.groupby(
        "BHK",
        as_index=False
    )["Predicted_Rent"].mean().sort_values("BHK")

    fig = px.line(
        bhk_data,
        x="BHK",
        y="Predicted_Rent",
        markers=True,
        labels={
            "BHK": "Number of Bedrooms",
            "Predicted_Rent": "Average Rent (₹)"
        }
    )

    fig.update_traces(
        line=dict(color=purple, width=4),
        marker=dict(
            size=11,
            color=pink,
            line=dict(width=2, color="#FFFFFF")
        ),
        hovertemplate="%{x} BHK<br>Average Rent: ₹%{y:,.0f}<extra></extra>"
    )

    fig.update_layout(
        **chart_layout,
        xaxis_title="Number of Bedrooms",
        yaxis_title="Average Rent (₹)",
        xaxis=dict(dtick=1)
    )

    st.plotly_chart(fig, use_container_width=True)

    st.divider()

    st.subheader("Complete Prediction Overview")

    st.dataframe(
        df,
        use_container_width=True,
        hide_index=True
    )
