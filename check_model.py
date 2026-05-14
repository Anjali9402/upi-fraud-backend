import joblib

# load model
model = joblib.load("ml/model.pkl")

print("Model loaded successfully!")

# print feature count
print("Features needed:", model.n_features_in_)