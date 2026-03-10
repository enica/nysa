import requests
import json

# 测试 POST /api/v1/destiny/list
url = "http://127.0.0.1:9998/api/v1/destiny/list"
headers = {"Content-Type": "application/json"}
data = {"current": 1, "size": 10}

print(f"Testing POST {url}")
print(f"Headers: {headers}")
print(f"Data: {data}")

try:
    response = requests.post(url, headers=headers, data=json.dumps(data), timeout=5)
    print(f"Status Code: {response.status_code}")
    print(f"Response: {response.text}")
except Exception as e:
    print(f"Error: {e}")
