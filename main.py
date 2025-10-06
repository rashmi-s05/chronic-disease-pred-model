import mlflow
import mlflow.sklearn  # for sklearn API
import yaml
from src.data_preprocessing.cleaner import load_and_clean_data
from src.feature_engineering.transformer import preprocess_features
from src.modeling.trainer import train_model
from src.evaluation.evaluator import evaluate_model

# Load MLflow config
with open("mlflow_tracking/config.yaml", "r") as f:
    config = yaml.safe_load(f)

mlflow.set_tracking_uri(config['tracking_uri'])
mlflow.set_experiment(config['experiment_name'])

if __name__ == "__main__":
    
    df = load_and_clean_data("data/raw/heart.csv")
    X_train, X_val, X_test, y_train, y_val, y_test = preprocess_features(df)

    with mlflow.start_run():

        # Hyperparameters
        params = {
            'n_estimators': 500,
            'learning_rate': 0.05,
            'max_depth': 4
        }
        training_args = {
            'early_stopping_rounds': 20,
            'eval_metric': 'logloss',
            'use_label_encoder': False
        }

        # Train model
        model = train_model(X_train, y_train, X_val, y_val, params, training_args)

        # Evaluate
        metrics = evaluate_model(model, X_test, y_test)

        # Log to MLflow
        mlflow.log_params(params)
        mlflow.log_metrics(metrics)
        mlflow.sklearn.log_model(model, artifact_path="model")  # logs model

        print("✅ Model training and logging done!")
        print(metrics)
        print("Model and metrics logged to MLflow")