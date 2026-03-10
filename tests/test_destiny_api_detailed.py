import requests

# 测试获取命运列表
def test_get_destiny_list():
    url = 'http://127.0.0.1:9997/api/v1/destiny/all'
    data = {'current': 1, 'size': 10}
    
    try:
        response = requests.post(url, json=data)
        print('Status code:', response.status_code)
        print('Response headers:', dict(response.headers))
        print('Response content:', response.text)
        try:
            print('Response JSON:', response.json())
        except Exception as e:
            print('Error parsing JSON:', str(e))
        return response.status_code
    except Exception as e:
        print('Error:', str(e))
        return None

if __name__ == '__main__':
    test_get_destiny_list()
