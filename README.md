# Python ML API

A FastAPI-based API for serving ML model predictions.

## Features
- REST API endpoint `/predict`
- `/random_predict` for random input demo
- Pydantic models for request/response

## Usage
Install requirements and run:
```
pip install fastapi uvicorn pydantic
uvicorn main:app --reload
```

POST `/predict` with JSON `{ "features": [1,2,3,4,5] }`
GET `/random_predict` for random prediction
