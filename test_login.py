import requests
import pymysql
import json

# 1. 检查数据库连接
print("=== 1. 检查数据库 ===")
conn = pymysql.connect(
    host='localhost',
    database='ry',
    user='root',
    password='123456',
    charset='utf8mb4'
)
cursor = conn.cursor()

# 检查admin用户
cursor.execute('SELECT user_id, user_name, password, status, del_flag, dept_id FROM sys_user WHERE user_name = %s', ('admin',))
user = cursor.fetchone()
if user:
    print(f"用户存在: ID={user[0]}, name={user[1]}, status={user[3]}, del_flag={user[4]}, dept_id={user[5]}")
    print(f"密码哈希: {user[2]}")
    print(f"密码长度: {len(user[2])}")
else:
    print("用户不存在！")

# 检查角色关联
cursor.execute('SELECT ur.user_id, ur.role_id, r.role_name FROM sys_user_role ur LEFT JOIN sys_role r ON ur.role_id = r.role_id WHERE ur.user_id = 1')
roles = cursor.fetchall()
print(f"角色关联: {roles}")

# 检查部门
cursor.execute('SELECT dept_id, dept_name, status FROM sys_dept WHERE dept_id = %s', (user[5] if user else 103))
dept = cursor.fetchone()
print(f"部门信息: {dept}")

conn.close()

# 2. 测试登录API
print("\n=== 2. 测试登录API ===")
try:
    r = requests.post('http://localhost:8080/login', json={'username':'admin','password':'123456'}, timeout=10)
    print(f"状态码: {r.status_code}")
    print(f"响应: {r.text}")
except Exception as e:
    print(f"请求失败: {e}")

# 3. 检查端口
print("\n=== 3. 检查服务状态 ===")
import socket
s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
try:
    s.connect(('localhost', 8080))
    print("端口8080可访问")
    s.close()
except:
    print("端口8080不可访问")