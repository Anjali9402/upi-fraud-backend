import requests

url = "http://127.0.0.1:5000/predict"

# model needs 39 features
features = [0] * 39

# sample amount
features[-1] = 5000

data = {
    "transaction_id": 1,
    "features": features
}

response = requests.post(url, json=data)

print("Status Code:", response.status_code)
print("Response:", response.text)