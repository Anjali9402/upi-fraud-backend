import requests

try:
    url = "http://127.0.0.1:5000/add"

    data = {
        "user_id": 1,
        "upi_id": "test@upi",
        "amount": 5000,
        "merchant": "Amazon"
    }

    response = requests.post(url, json=data)

    # Print status code
    print("Status Code:", response.status_code)

    # Print response safely
    print("Response:", response.json())

except requests.exceptions.ConnectionError:
    print("Error: Backend is not running. Start Flask app first.")

except Exception as e:
    print("Error:", str(e))