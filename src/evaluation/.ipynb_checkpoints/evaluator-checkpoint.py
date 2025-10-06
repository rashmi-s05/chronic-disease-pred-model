from sklearn.metrics import accuracy_score, roc_auc_score, classification_report

def evaluate_model(model, X_test, y_test):
    preds = model.predict(X_test)
    probs = model.predict_probs(X_test)

    acc = accuracy_score(y_test, preds)
    roc = roc_auc_score(y_test, probs)
    classif_report =  classification_report(y_test, preds)

    return {'accuracy' : acc, 'roc' : roc, 'classif_report' : classif_report}
    