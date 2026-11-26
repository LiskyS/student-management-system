import pymysql

conn = pymysql.connect(
    host='localhost',
    database='ry',
    user='root',
    password='123456',
    charset='utf8mb4'
)
cursor = conn.cursor()

# 先删除已有的adminroot用户（user_id=1）
cursor.execute('DELETE FROM sys_user WHERE user_id = 1')

# BCrypt密码哈希 (123456)
password_hash = '$2a$10$7JB720yubVSZvUI0rEqK/.VqGOZTH.ulu33dHOiBE8ByOhJIrdAu2'

# 创建admin用户
cursor.execute("""
INSERT INTO sys_user (user_id, dept_id, user_name, nick_name, email, phonenumber, sex, avatar, password, status, del_flag, login_ip, login_date, create_by, create_time, update_by, update_time)
VALUES (1, 103, 'admin', '超级管理员', 'admin@example.com', '15888888888', '0', '', %s, '0', '0', '', NOW(), 'admin', NOW(), '', NULL)
""", (password_hash,))

# 分配管理员角色 (role_id=1)
cursor.execute('DELETE FROM sys_user_role WHERE user_id = 1')
cursor.execute('INSERT INTO sys_user_role (user_id, role_id) VALUES (1, 1)')

conn.commit()
print('admin用户创建成功，密码：123456')
conn.close()