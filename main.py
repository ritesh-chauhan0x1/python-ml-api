# Python ML API Example (main.py)
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List
import random

app = FastAPI()

class PredictRequest(BaseModel):
    features: List[float]

class PredictResponse(BaseModel):
    prediction: int
    sum: float

@app.get("/")
def home():
    return {"message": "Welcome to the ML API!"}

@app.post("/predict", response_model=PredictResponse)
def predict(req: PredictRequest):
    s = sum(req.features)
    prediction = 1 if s > 10 else 0
    return PredictResponse(prediction=prediction, sum=s)

@app.get("/random_predict", response_model=PredictResponse)
def random_predict():
    features = [random.uniform(0, 10) for _ in range(5)]
    s = sum(features)
    prediction = 1 if s > 10 else 0
    return PredictResponse(prediction=prediction, sum=s)
