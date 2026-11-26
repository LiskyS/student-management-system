import pymysql

conn = pymysql.connect(host='localhost', database='ry', user='root', password='123456', charset='utf8mb4')
cursor = conn.cursor()

print("=== 修复学习情况模块 ===")
cursor.execute("INSERT INTO lq_academicrecords (subject, grade, gpa, `rank`, credits, user_id, student_Name) VALUES (%s,%s,%s,%s,%s,%s,%s)", 
               ('高等数学', '95', '4.5', 1, 4, 2, '张三'))
cursor.execute("INSERT INTO lq_academicrecords (subject, grade, gpa, `rank`, credits, user_id, student_Name) VALUES (%s,%s,%s,%s,%s,%s,%s)", 
               ('大学英语', '88', '3.7', 5, 3, 3, '李四'))
cursor.execute("INSERT INTO lq_academicrecords (subject, grade, gpa, `rank`, credits, user_id, student_Name) VALUES (%s,%s,%s,%s,%s,%s,%s)", 
               ('计算机基础', '92', '4.2', 2, 3, 4, '王五'))

print("=== 修复课程考勤模块 ===")
cursor.execute("INSERT INTO per_attendance (courseName, student_Name, attendance_Status, salary, grade_name, xueyuan, user_id) VALUES (%s,%s,%s,%s,%s,%s,%s)", 
               ('高等数学', '张三', '2024-06-01', 1, '2020级计算机一班', '信息学院', 2))
cursor.execute("INSERT INTO per_attendance (courseName, student_Name, attendance_Status, salary, grade_name, xueyuan, user_id) VALUES (%s,%s,%s,%s,%s,%s,%s)", 
               ('大学英语', '李四', '2024-06-02', 1, '2021级英语一班', '外国语学院', 3))
cursor.execute("INSERT INTO per_attendance (courseName, student_Name, attendance_Status, salary, grade_name, xueyuan, user_id) VALUES (%s,%s,%s,%s,%s,%s,%s)", 
               ('计算机基础', '王五', '2024-06-03', 1, '2020级数学一班', '数学学院', 4))

print("=== 修复课程信息模块 ===")
cursor.execute("INSERT INTO per_attendance_type (courseName, student_Name, attendance_Status, grade_name, xueyuan, nianji, user_id) VALUES (%s,%s,%s,%s,%s,%s,%s)", 
               ('高等数学', '张三', '2024-06-01', '2020级计算机一班', '信息学院', '2020级', 2))
cursor.execute("INSERT INTO per_attendance_type (courseName, student_Name, attendance_Status, grade_name, xueyuan, nianji, user_id) VALUES (%s,%s,%s,%s,%s,%s,%s)", 
               ('大学英语', '李四', '2024-06-02', '2021级英语一班', '外国语学院', '2021级', 3))
cursor.execute("INSERT INTO per_attendance_type (courseName, student_Name, attendance_Status, grade_name, xueyuan, nianji, user_id) VALUES (%s,%s,%s,%s,%s,%s,%s)", 
               ('计算机基础', '王五', '2024-06-03', '2020级数学一班', '数学学院', '2020级', 4))

conn.commit()
print("\n所有数据修复完成！")
conn.close()