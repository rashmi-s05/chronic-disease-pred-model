# run_trainer.py
from src.modeling.trainer import train_model, upload_model_to_s3
import pandas as pd
from sklearn.model_selection import train_test_split

# Load your dataset
df = pd.read_csv("data/raw/heart.csv")  # change path
X = df.drop("condition", axis=1)
y = df["condition"]

# Split into train and validation
X_train, X_val, y_train, y_val = train_test_split(X, y, test_size=0.2, random_state=42)

# Training parameters
params = {"n_estimators": 100, "max_depth": 3, "learning_rate": 0.1}
training_args = {}

# Call the function
tar_file = train_model(X_train, y_train, X_val, y_val, params, training_args)
print(f"Model saved and compressed to: {tar_file}")

# Upload to S3
bucket_name = "your-s3-bucket-name"
s3_path = upload_model_to_s3(tar_file, bucket_name)
print(f"Model uploaded to: {s3_path}")
