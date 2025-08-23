#importing necessary libraries
import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.linear_model import LinearRegression

import joblib

def load_preprocesser():
    preprocesser = joblib.load("./models/preprocesser.joblib")
    return preprocesser

def load_lr_model():
    lr_model = joblib.load("./models/lr_model.joblib")
    return lr_model

def predict(input_data: list, preprocesser, lr_model):
    input_data = pd.DataFrame([input_data],
                            columns=['Region', 'Soil_Type', 'Crop', 'Rainfall_mm',
                                    'Temperature_Celsius', 'Fertilizer_Used', 'Irrigation_Used',
                                    'Weather_Condition', 'Days_to_Harvest'])

    # Apply the ColumnTransformer
    processed_data = preprocesser.transform(input_data)

    # Make the prediction
    prediction = lr_model.predict(processed_data)
    return prediction[0]




    return result