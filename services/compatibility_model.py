from sklearn.ensemble import RandomForestRegressor
import joblib
import os
from services.preprocess import load_data

def train_model():
    X_train, X_test, y_train, y_test, ct = load_data()
    model = RandomForestRegressor(n_estimators=200, random_state=42)
    model.fit(X_train, y_train)

    os.makedirs("models", exist_ok=True)
    joblib.dump(model, "models/compatibility_model.pkl")
    joblib.dump(ct, "models/column_transformer.pkl")
    print("Compatibility model trained successfully.")

if __name__ == "__main__":
    train_model()