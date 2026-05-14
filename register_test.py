import requests

url = "http://127.0.0.1:5000/register"

data = {
    "username": "anjali",
    "email": "anjali@gmail.com",
    "password": "123456"
}

response = requests.post(url, json=data)

print("Status Code:", response.status_code)
print("Response:", response.text)