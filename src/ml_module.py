import pandas as pd
from sklearn.ensemble import RandomForestRegressor
import joblib
import os

def train_demand_model():
    data_path = 'data/borrowing_history.csv'
    if not os.path.exists(data_path):
        return "Error: borrowing_history.csv data target missing."

    df = pd.read_csv(data_path)
    df.columns = df.columns.str.strip()

    feature_cols = []
    target_col = None

    if 'Square Feet' in df.columns and 'Population Size' in df.columns:
        feature_cols = ['Square Feet', 'Population Size']
        if 'Inventory' in df.columns:
            target_col = 'Inventory'

    if not feature_cols or not target_col:
        numeric_cols = df.select_dtypes(include=['number']).columns.tolist()
        if len(numeric_cols) >= 3:
            feature_cols = numeric_cols[:2]
            target_col = numeric_cols[2]
        else:
            return "Dataset matrix requires at least three numerical columns to balance prediction algorithms."

    X = df[feature_cols].fillna(0)
    y = df[target_col].fillna(0)

    model = RandomForestRegressor(n_estimators=50, random_state=42)
    model.fit(X, y)

    os.makedirs('models', exist_ok=True)
    joblib.dump(model, 'models/demand_predictor.pkl')
    
    return f"Success: Regression matrix compiled using parameters {feature_cols} against target attribute '{target_col}'."

def predict_demand(feature_values):
    model_path = 'models/demand_predictor.pkl'
    if not os.path.exists(model_path):
        return "Prediction framework requires module training execution initialization first."
    
    model = joblib.load(model_path)
    prediction = model.predict([feature_values])
    return prediction[0]