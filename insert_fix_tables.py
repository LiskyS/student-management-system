import pymysql

conn = pymysql.connect(host='localhost', database='ry', user='root', password='123456', charset='utf8mb4')
cursor = conn.cursor()

print("修复并插入失败的表数据...")

# per_integration - 整数类型字段
sql = "INSERT INTO per_integration (ethnicity, nnt, result, elective, grade_name, 学院) VALUES (%s, %s, %s, %s, %s, %s)"
data_list = [
    (1, 95, 92, 90, '2021级软件二班', '信息学院'),
    (1, 90, 88, 85, '2022级英语一班', '外国语学院'),
    (1, 82, 85, 88, '2020级数学二班', '数学学院'),
    (1, 98, 95, 92, '2021级物理一班', '物理学院'),
    (1, 75, 80, 85, '2022级化工一班', '化学学院'),
    (1, 92, 90, 88, '2020级生物二班', '生物学院'),
    (1, 88, 87, 85, '2021级计科一班', '信息学院'),
]
try:
    for data in data_list:
        cursor.execute(sql, data)
    conn.commit()
    cursor.execute('SELECT COUNT(*) FROM per_integration')
    print(f'per_integration: 总计{cursor.fetchone()[0]}条')
except Exception as e:
    print(f'per_integration: 错误 - {e}')
    conn.rollback()

# per_elective - 整数类型字段
sql = "INSERT INTO per_elective (liberal, major, elective, grade_name) VALUES (%s, %s, %s, %s)"
data_list = [
    (1, 101, 1, '2021级软件二班'),
    (2, 201, 2, '2022级英语一班'),
    (3, 301, 3, '2020级数学二班'),
    (1, 401, 4, '2021级物理一班'),
    (2, 501, 5, '2022级化工一班'),
    (3, 601, 6, '2020级生物二班'),
    (1, 701, 7, '2021级计科一班'),
]
try:
    for data in data_list:
        cursor.execute(sql, data)
    conn.commit()
    cursor.execute('SELECT COUNT(*) FROM per_elective')
    print(f'per_elective: 总计{cursor.fetchone()[0]}条')
except Exception as e:
    print(f'per_elective: 错误 - {e}')
    conn.rollback()

# gz_students - gender是int, dateOfBirth是datetime
sql = "INSERT INTO gz_students (name, age, gender, dateOfBirth, address, phone, user_id) VALUES (%s, %s, %s, %s, %s, %s, %s)"
data_list = [
    ('赵六', 23, 1, '2001-05-15 00:00:00', '北京市朝阳区', '13800138007', 5),
    ('钱七', 22, 0, '2002-08-20 00:00:00', '天津市和平区', '13800138008', 6),
    ('孙八', 24, 1, '2000-03-10 00:00:00', '石家庄市', '13800138009', 7),
    ('周九', 23, 0, '2001-12-25 00:00:00', '太原市', '13800138010', 8),
    ('吴十', 22, 1, '2002-06-08 00:00:00', '呼和浩特', '13800138011', 9),
    ('郑十一', 24, 0, '2000-09-12 00:00:00', '沈阳市', '13800138012', 10),
    ('王十二', 23, 1, '2001-04-18 00:00:00', '长春市', '13800138013', 11),
]
try:
    for data in data_list:
        cursor.execute(sql, data)
    conn.commit()
    cursor.execute('SELECT COUNT(*) FROM gz_students')
    print(f'gz_students: 总计{cursor.fetchone()[0]}条')
except Exception as e:
    print(f'gz_students: 错误 - {e}')
    conn.rollback()

conn.close()
print("\n修复完成！")