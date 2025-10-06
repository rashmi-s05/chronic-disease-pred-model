from xgboost import XGBoostClassifier

def train_model(X_train, y_train, X_val, y_val, params, training_args):

    full_model_config = {**params, **training_args} 
    
    model = XGBoostClassifier(**full_model_config)
    model.fit(X_train, y_train, eval_set=[(X_val, y_val)], verbose=False)

    return model