import requests
import time

# 测试获取命运列表
def test_get_destiny_list():
    url = 'http://127.0.0.1:10001/api/v1/destiny/all'
    data = {'current': 1, 'size': 10}
    
    try:
        print(f'Sending request to {url}')
        start_time = time.time()
        response = requests.post(url, json=data, timeout=5)
        end_time = time.time()
        print(f'Request took {end_time - start_time:.2f} seconds')
        print(f'Status code: {response.status_code}')
        print(f'Response: {response.text}')
        return response.status_code
    except Exception as e:
        print(f'Error: {str(e)}')
        return None

if __name__ == '__main__':
    print('Testing simple API endpoint...')
    test_get_destiny_list()