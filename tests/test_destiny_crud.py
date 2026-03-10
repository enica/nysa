import requests

# 测试获取命运列表
def test_get_destiny_list():
    url = 'http://127.0.0.1:10001/api/v1/destiny/all'
    data = {'current': 1, 'size': 10}
    
    try:
        response = requests.post(url, json=data)
        print('GET /destiny/all - Status code:', response.status_code)
        print('Response:', response.json())
        return response.status_code
    except Exception as e:
        print('Error:', str(e))
        return None

# 测试创建命运
def test_create_destiny():
    url = 'http://127.0.0.1:10001/api/v1/destiny/create'
    data = {
        'name': '测试',
        'year': 2024,
        'month': 3,
        'day': 6,
        'isLeapMonth': 0,
        'bornTimeGround': '子',
        'configType': 'SKY',
        'gender': '男',
        'lunar': '1'
    }
    
    try:
        response = requests.post(url, json=data)
        print('POST /destiny/create - Status code:', response.status_code)
        print('Response:', response.json())
        return response.json()['data']['created_id'] if response.status_code == 200 else None
    except Exception as e:
        print('Error:', str(e))
        return None

# 测试获取单个命运
def test_get_destiny(destiny_id):
    url = f'http://127.0.0.1:10001/api/v1/destiny/{destiny_id}'
    
    try:
        response = requests.get(url)
        print('GET /destiny/{destiny_id} - Status code:', response.status_code)
        print('Response:', response.json())
        return response.status_code
    except Exception as e:
        print('Error:', str(e))
        return None

# 测试更新命运
def test_update_destiny(destiny_id):
    url = f'http://127.0.0.1:10001/api/v1/destiny/{destiny_id}'
    data = {
        'name': '测试更新',
        'year': 2024,
        'month': 3,
        'day': 6,
        'isLeapMonth': 0,
        'bornTimeGround': '子',
        'configType': 'SKY',
        'gender': '男',
        'lunar': '1'
    }
    
    try:
        response = requests.patch(url, json=data)
        print('PATCH /destiny/{destiny_id} - Status code:', response.status_code)
        print('Response:', response.json())
        return response.status_code
    except Exception as e:
        print('Error:', str(e))
        return None

# 测试删除命运
def test_delete_destiny(destiny_id):
    url = f'http://127.0.0.1:10001/api/v1/destiny/{destiny_id}'
    
    try:
        response = requests.delete(url)
        print('DELETE /destiny/{destiny_id} - Status code:', response.status_code)
        print('Response:', response.json())
        return response.status_code
    except Exception as e:
        print('Error:', str(e))
        return None

# 测试批量删除命运
def test_batch_delete_destiny():
    url = 'http://127.0.0.1:10001/api/v1/destiny/batch?ids=1,2,3'
    
    try:
        response = requests.delete(url)
        print('DELETE /destiny/batch - Status code:', response.status_code)
        print('Response:', response.json())
        return response.status_code
    except Exception as e:
        print('Error:', str(e))
        return None

if __name__ == '__main__':
    print('Testing all API endpoints...')
    print('=' * 50)
    test_get_destiny_list()
    print('=' * 50)
    destiny_id = test_create_destiny()
    print('=' * 50)
    if destiny_id:
        test_get_destiny(destiny_id)
        print('=' * 50)
        test_update_destiny(destiny_id)
        print('=' * 50)
        test_delete_destiny(destiny_id)
    print('=' * 50)
    test_batch_delete_destiny()
    print('=' * 50)
    print('All tests completed!')
