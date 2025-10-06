import xgboost as xgb
import os
import pandas as pd
import joblib

model_path = "/opt/ml/model/model.xgb"



def model_fnc(model_dir):
    model = joblib.load(model_path)
    return model

def input_fn(request_body, content_type="application/json"):
    if content_type="application/json":
      return pd.DataFrame(request_body)
    else:
        raise ValueError("Unsupported Content Type")


def predict_fn(input_data, model):
    prediction = model.predict(input_data)
    return prediction.tolist()

def output_fn(prediction, accept='application/json'):
    return  {'prediction' : prediction}
    