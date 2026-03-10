import http.client
import json

def test_destiny_all():
    conn = http.client.HTTPConnection("localhost", 10002, timeout=10)
    headers = {
        "Content-Type": "application/json"
    }
    data = {
        "current": 1,
        "size": 10
    }
    
    try:
        conn.request("POST", "/api/v1/destiny/all", json.dumps(data), headers)
        response = conn.getresponse()
        print(f"Status Code: {response.status}")
        print(f"Response: {response.read().decode('utf-8')}")
    except Exception as e:
        print(f"Error: {str(e)}")
    finally:
        conn.close()

if __name__ == "__main__":
    test_destiny_all()
