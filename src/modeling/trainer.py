from xgboost import XGBClassifier
import joblib, os, tarfile
import boto3
import pandas as pd

def train_model(X_train, y_train, X_val, y_val, params, training_args):
    params = params or {}
    training_args = training_args or {}

    full_model_config = {**params, **training_args} 
    
    model = XGBClassifier(**full_model_config)
    eval_set = [(X_val, y_val)] if X_val is not None and y_val is not None else None

    model.fit(X_train, y_train, eval_set=eval_set, verbose=False)

    #model.save_model("model.bst")

    os.makedirs("model", exist_ok=True)
    model_file = "model/model.xgb"
    joblib.dump(model, model_file)


    # Compress model
    tar_name = "model.tar.gz"
    with tarfile.open(tar_name, "w:gz") as tar:
        tar.add(model_file, arcname="model.xgb")

    print(f"Training completed! Model saved and compressed to: {tar_name}")

    return model


def upload_model_to_s3(tar_name, bucket_name, s3_key="models/model.tar.gz"):
    session = boto3.session.Session()
    s3 = session.client('s3')
    s3.upload_file(tar_name, bucket_name, s3_key)
    return f"s3://{bucket_name}/{s3_key}"

