import requests

url = "http://localhost:9998/api/v1/ziwei/calculate"

data = {
    "lunar": {
        "year": 1944,
        "month": 5,
        "day": 11,
        "isLeapMonth": False,
        "bornTimeGround": "寅",
        "configType": "SKY",
        "gender": "F"
    }
}

response = requests.post(url, json=data)
print("Status:", response.status_code)
print("Response:", response.json())
