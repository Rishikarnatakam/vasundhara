
import requests
import json

url = "http://127.0.0.1:8000/analyze/manual"

payload = {
    "crop": "Paddy",
    "soil_type": "Red",
    "n": 200,
    "p": 20,
    "k": 150,
    "ph": 6.5,
    "ec": 0.5,
    "oc": 0.5
}

try:
    response = requests.post(url, json=payload)
    print(f"Status Code: {response.status_code}")
    print("Response JSON:")
    print(json.dumps(response.json(), indent=2))
except requests.exceptions.ConnectionError:
    print("Error: Could not connect to API. Is it running?")
