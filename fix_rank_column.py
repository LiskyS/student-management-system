import pymysql

conn = pymysql.connect(host='localhost', database='ry', user='root', password='123456', charset='utf8mb4')
cursor = conn.cursor()

try:
    cursor.execute("ALTER TABLE lq_academicrecords CHANGE COLUMN `rank` `rank_num` INT")
    conn.commit()
    print("已将rank列重命名为rank_num")
except Exception as e:
    print(f"错误: {e}")
    conn.rollback()

conn.close()