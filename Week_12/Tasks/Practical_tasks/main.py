import joblib
import numpy as np
from fastapi import FastAPI
from pydantic import BaseModel
from sklearn.linear_model import LinearRegression

app = FastAPI(title="Simple ML App")

X_train = np.array([[1], [2], [3], [4]])
y_train = np.array([[100_000], [200_000], [350_000], [500_000]])

model = LinearRegression()
model.fit(X_train, y_train)

class PredictionRequest(BaseModel):
    value: float

@app.get('/calculate')
def calculate(data: PredictionRequest) -> dict:
    input_data = np.array([[data.value]])
    prediction = model.predict(input_data)
    return {
        "input value": input_data,
        "prediction": float(prediction),
    }