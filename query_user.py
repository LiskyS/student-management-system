import pymysql

conn = pymysql.connect(
    host='localhost',
    database='ry',
    user='root',
    password='123456',
    charset='utf8mb4'
)
cursor = conn.cursor()

# 执行selectUserVo查询（模拟selectUserByUserName）
sql = """
SELECT u.user_id, u.dept_id, u.user_name, u.nick_name, u.email, u.avatar, u.phonenumber, u.password, u.sex, u.status, u.del_flag, u.login_ip, u.login_date, u.create_by, u.create_time, u.remark,
       d.dept_id, d.parent_id, d.ancestors, d.dept_name, d.order_num, d.leader, d.status as dept_status,
       r.role_id, r.role_name, r.role_key, r.role_sort, r.data_scope, r.status as role_status
FROM sys_user u
LEFT JOIN sys_dept d ON u.dept_id = d.dept_id
LEFT JOIN sys_user_role ur ON u.user_id = ur.user_id
LEFT JOIN sys_role r ON r.role_id = ur.role_id
WHERE u.user_name = 'admin' AND u.del_flag = '0'
"""

cursor.execute(sql)
results = cursor.fetchall()
print(f"查询结果数量: {len(results)}")
for row in results:
    print(f"用户ID: {row[0]}, 用户名: {row[2]}, 密码: {row[7]}")
    print(f"部门: {row[16]}, ancestors: {row[18]}")
    print(f"角色ID: {row[23]}, 角色名: {row[24]}")
    print("---")

# 检查sys_dept的ancestors字段
cursor.execute("SELECT dept_id, dept_name, ancestors FROM sys_dept WHERE dept_id = 103")
dept = cursor.fetchone()
print(f"\n部门103: {dept}")

conn.close()