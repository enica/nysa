import http.client
import json

# 测试 POST /test
conn = http.client.HTTPConnection("127.0.0.1", 8888)
headers = {"Content-Type": "application/json"}
data = {"test": "data"}

print("Testing POST /test")
try:
    conn.request("POST", "/test", json.dumps(data), headers)
    response = conn.getresponse()
    print(f"Status Code: {response.status}")
    print(f"Response: {response.read().decode('utf-8')}")
    conn.close()
except Exception as e:
    print(f"Error: {e}")
    conn.close()
