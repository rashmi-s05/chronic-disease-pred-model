import xgboost as xgb
import os
import pandas as pd
import json

model_path = "/opt/ml/model/model.xgb"



def model_fn(model_dir):
    model = xgb.XGBClassifier()
    model.load_model(os.path.join(model_dir, "model.xgb"))
    return model
    

def input_fn(request_body, content_type="application/json"):
    if content_type == "application/json":
      return pd.DataFrame(request_body)
    else:
      raise ValueError(f"Unsupported content type: {content_type}")


def predict_fn(input_data, model):
    prediction = model.predict(input_data)
    return prediction.tolist()

def output_fn(prediction, accept='application/json'):
    if accept == 'application/json':    
        return json.dumps({'prediction': prediction})
    else:
        raise ValueError("Unsupported Accept Type")     