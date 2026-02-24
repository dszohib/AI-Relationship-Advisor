import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import OneHotEncoder
from sklearn.compose import ColumnTransformer

def load_data():
    df = pd.read_csv("data/couples_dataset.csv")
    X = df[["person1_type","person2_type","conversation_style"]]
    y = df["compatibility_score"]

    # One-hot encoding for categorical variables
    ct = ColumnTransformer([("ohe", OneHotEncoder(), ["person1_type","person2_type","conversation_style"])], remainder="passthrough")
    X_encoded = ct.fit_transform(X)

    X_train, X_test, y_train, y_test = train_test_split(
        X_encoded, y, test_size=0.2, random_state=42
    )

    return X_train, X_test, y_train, y_test, ct