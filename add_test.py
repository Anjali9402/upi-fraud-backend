import requests

url = "http://127.0.0.1:5000/add"

data = {
    "user_id": 1,
    "upi_id": "anjali@upi",
    "amount": 7000,
    "merchant": "Amazon"
}

response = requests.post(url, json=data)

print("Status Code:", response.status_code)
print("Response:", response.text)