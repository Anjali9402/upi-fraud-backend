import requests

url = "http://127.0.0.1:5000/transactions"

token = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ1c2VyX2lkIjoxLCJleHAiOjE3Nzg3NTEzOTh9.85BUqARgaTgiWC0zVBVNM7Gjj1xy4-CnUOuro2ZYB4Y"

headers = {
    "Authorization": token
}

response = requests.get(url, headers=headers)

print("Status Code:", response.status_code)
print("Response:", response.text)