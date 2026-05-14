import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
import joblib

# Load dataset
data = pd.read_csv("dataset/transactions.csv")

# Show first 5 rows
print(data.head())

# Keep only numeric columns
numeric_data = data.select_dtypes(include=['int64', 'float64'])

# Features and target
X = numeric_data.drop("is_fraud", axis=1)
y = numeric_data["is_fraud"]

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

# Create Random Forest model
model = RandomForestClassifier(
    n_estimators=100,
    random_state=42
)

# Train model
model.fit(X_train, y_train)

# Save trained model
joblib.dump(model, "ml/model.pkl")

print("Model trained successfully")