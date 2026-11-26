import requests
import json

BASE_URL = 'http://localhost:8080'

r = requests.post(f'{BASE_URL}/login', data=json.dumps({'username': 'admin', 'password': 'admin123'}), headers={'Content-Type': 'application/json'})
token = r.json().get('token')
headers = {'Authorization': f'Bearer {token}'}

r2 = requests.get(f'{BASE_URL}/air/academicrecordsac/list', headers=headers)
print("学习情况API响应:")
print("状态码:", r2.status_code)
print("响应内容:", r2.text[:1000])

# 检查数据库中的数据
import pymysql
conn = pymysql.connect(host='localhost', database='ry', user='root', password='123456', charset='utf8mb4')
cursor = conn.cursor()
cursor.execute("SELECT * FROM lq_academicrecords LIMIT 5")
print("\n数据库中的lq_academicrecords数据:")
for row in cursor.fetchall():
    print(row)
conn.close()