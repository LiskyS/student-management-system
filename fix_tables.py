import pymysql

conn = pymysql.connect(host='localhost', database='ry', user='root', password='123456', charset='utf8mb4')
cursor = conn.cursor()

cursor.execute('DESCRIBE per_integration')
print('per_integration:')
for col in cursor.fetchall():
    print(f'  {col[0]}: {col[1]}')

cursor.execute('DESCRIBE per_elective')
print('\nper_elective:')
for col in cursor.fetchall():
    print(f'  {col[0]}: {col[1]}')

cursor.execute('DESCRIBE gz_students')
print('\ngz_students:')
for col in cursor.fetchall():
    print(f'  {col[0]}: {col[1]}')

conn.close()