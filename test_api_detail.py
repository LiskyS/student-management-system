import requests
import json

BASE_URL = 'http://localhost:8080'

r = requests.post(f'{BASE_URL}/login', data=json.dumps({'username': 'admin', 'password': 'admin123'}), headers={'Content-Type': 'application/json'})
print("登录响应:", r.json())

token = r.json().get('token')
headers = {'Authorization': f'Bearer {token}'}

r2 = requests.get(f'{BASE_URL}/air/studentsaf/list', headers=headers)
print("\n学生信息API响应:")
print("状态码:", r2.status_code)
print("响应内容:", r2.text[:800])