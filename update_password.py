import pymysql

# RuoYi默认BCrypt密码哈希（123456）
# 注意：这个哈希值是固定的，来自RuoYi官方
password_hash = "$2a$10$7JB720yubVSZvUI0rEqK/.VqGOZTH.ulu33dHOiBE8ByOhJIrdAu2"
print(f"密码哈希: {password_hash}")
print(f"密码长度: {len(password_hash)}")

# 更新数据库
conn = pymysql.connect(
    host='localhost',
    database='ry',
    user='root',
    password='123456',
    charset='utf8mb4'
)
cursor = conn.cursor()
cursor.execute('UPDATE sys_user SET password = %s WHERE user_name = %s', (password_hash, 'admin'))
conn.commit()
print('密码更新成功')

# 验证更新后的密码
cursor.execute('SELECT user_name, password FROM sys_user WHERE user_name = %s', ('admin',))
row = cursor.fetchone()
print(f"数据库中用户名: {row[0]}")
print(f"数据库中密码: {row[1]}")
print(f"数据库中密码长度: {len(row[1])}")
conn.close()