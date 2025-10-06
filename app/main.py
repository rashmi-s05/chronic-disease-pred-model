from fastapi import FastAPI
import joblib
import pandas as pd

app = FastAPI(title="Chronic Disease Prediction API")

model = joblib.load("model/model.xgb")

@app.get("/")
def home():
    return {"message": "Chronic Disease Model is running!"}

@app.post("/predict")
def predict(data: dict):
    df = pd.DataFrame([data])
    prediction = model.predict(df)[0]
    return {"prediction": int(prediction)}
