import requests
import json

# 测试 /destiny/all 端点
def test_destiny_all():
    url = "http://localhost:10002/api/v1/destiny/all"
    headers = {"Content-Type": "application/json"}
    data = {
        "current": 1,
        "size": 10
    }
    
    try:
        response = requests.post(url, headers=headers, data=json.dumps(data), timeout=5)
        print(f"Status Code: {response.status_code}")
        print(f"Response: {response.json()}")
    except Exception as e:
        print(f"Error: {str(e)}")

if __name__ == "__main__":
    test_destiny_all()
