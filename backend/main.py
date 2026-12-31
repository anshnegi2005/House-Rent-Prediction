
import os
import joblib
import pandas as pd

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field


app = FastAPI(
    title="SmartRent AI API",
    description="House Rent Prediction API",
    version="1.0"
)


model = joblib.load("model/model.joblib")
columns = joblib.load("model/columns.joblib")


data_path = "data/predictions.csv"


class Property(BaseModel):

    BHK: int = Field(gt=0)
    Area_sqft: float = Field(gt=0)
    Bathrooms: int = Field(gt=0)
    Floor: int = Field(ge=0)

    Parking: str
    Location: str
    Furnishing: str
    Property_Type: str


@app.get("/")
def home():

    return {
        "message": "SmartRent AI API is running"
    }


@app.post("/predict")
def predict_rent(property: Property):

    try:

        if property.Parking not in ["Yes", "No"]:
            raise HTTPException(
                status_code=400,
                detail="Invalid parking value"
            )

        if property.Location not in [
            "Noida",
            "Dwarka",
            "Gurugram",
            "South Delhi"
        ]:
            raise HTTPException(
                status_code=400,
                detail="Invalid location"
            )

        if property.Furnishing not in [
            "Unfurnished",
            "Semi-Furnished",
            "Fully-Furnished"
        ]:
            raise HTTPException(
                status_code=400,
                detail="Invalid furnishing value"
            )

        if property.Property_Type not in [
            "Apartment",
            "Builder Floor",
            "Independent House"
        ]:
            raise HTTPException(
                status_code=400,
                detail="Invalid property type"
            )

        input_data = {
            "BHK": property.BHK,
            "Area_sqft": property.Area_sqft,
            "Bathrooms": property.Bathrooms,
            "Floor": property.Floor,
            "Parking": 1 if property.Parking == "Yes" else 0,
            "Location": property.Location,
            "Furnishing": property.Furnishing,
            "Property_Type": property.Property_Type
        }

        df = pd.DataFrame([input_data])

        categorical_data = pd.get_dummies(
            df[
                [
                    "Location",
                    "Furnishing",
                    "Property_Type"
                ]
            ]
        )

        numerical_data = df[
            [
                "BHK",
                "Area_sqft",
                "Bathrooms",
                "Floor",
                "Parking"
            ]
        ]

        final_data = pd.concat(
            [
                numerical_data,
                categorical_data
            ],
            axis=1
        )

        final_data = final_data.reindex(
            columns=columns,
            fill_value=0
        )

        prediction = model.predict(final_data)

        predicted_rent = round(float(prediction[0]), 2)

        os.makedirs("data", exist_ok=True)

        record = input_data.copy()

        record["Predicted_Rent"] = predicted_rent

        new_data = pd.DataFrame([record])

        if os.path.exists(data_path) and os.path.getsize(data_path) > 0:

            old_data = pd.read_csv(data_path)

            updated_data = pd.concat(
                [old_data, new_data],
                ignore_index=True
            )

            updated_data.to_csv(
                data_path,
                index=False
            )

        else:

            new_data.to_csv(
                data_path,
                index=False
            )

        return {
            "predicted_rent": predicted_rent,
            "message": "Rent predicted and saved successfully"
        }

    except HTTPException:
        raise

    except Exception as e:

        raise HTTPException(
            status_code=500,
            detail=str(e)
        )
