import pymysql

conn = pymysql.connect(host='localhost', database='ry', user='root', password='123456', charset='utf8mb4')
cursor = conn.cursor()

try:
    cursor.execute("ALTER TABLE lq_academicrecords CHANGE COLUMN rank_num `rank` INT")
    conn.commit()
    print("已恢复rank列")
except Exception as e:
    print(f"错误: {e}")
    conn.rollback()

conn.close()