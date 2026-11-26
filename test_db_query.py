import pymysql

conn = pymysql.connect(host='localhost', database='ry', user='root', password='123456', charset='utf8mb4')
cursor = conn.cursor()

print("=== 直接数据库查询测试 ===")

# 测试学生信息表
cursor.execute("SELECT name, gender, contactNumber FROM lq_students LIMIT 5")
print("\nlq_students (前5条):")
for row in cursor.fetchall():
    print(f"  {row}")

# 测试学习情况表
cursor.execute("SELECT student_Name, subject, grade FROM lq_academicrecords LIMIT 5")
print("\nlq_academicrecords (前5条):")
for row in cursor.fetchall():
    print(f"  {row}")

# 测试宿舍信息表
cursor.execute("SELECT dormitory_name, building, student_name FROM ss_dormitory_information LIMIT 5")
print("\nss_dormitory_information (前5条):")
for row in cursor.fetchall():
    print(f"  {row}")

conn.close()