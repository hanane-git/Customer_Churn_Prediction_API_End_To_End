from fastapi import FastAPI
from pydantic import BaseModel
import pickle
import numpy as np

app = FastAPI()

model = pickle.load(open("churn_model.pkl", "rb"))
scaler = pickle.load(open("scaler.pkl", "rb"))

class InputData(BaseModel):
    data: list

@app.get("/")
def home():
    return {"message": "Customer Churn Prediction API"}

@app.post("/predict")
def predict(input_data: InputData):

    data = np.array(input_data.data)

    data = data.reshape(1, -1)

    data = scaler.transform(data)

    prediction = model.predict(data)

    return {
        "prediction": int(prediction[0])
    }