import pymysql

conn = pymysql.connect(host='localhost', database='ry', user='root', password='123456', charset='utf8mb4')
cursor = conn.cursor()

tables = [
    'lq_students', 'lq_academicrecords', 'lq_xueji', 'lq_awardsandpenalties',
    'lq_disciplinary_records', 'lq_enrollment', 'lq_gerendangan', 'student_records',
    'ss_dormitory_information', 'ss_sanitation_inspection_notice',
    'ss_network_fault_repair_application', 'ss_dormitory_violation',
    'ss_dormitory_maintenance', 'ss_campus_stay_application',
    'per_integration', 'per_elective', 'per_attendance', 'per_attendance_type',
    'gz_students', 'gz_studenthealth', 'gz_studentdiscipline',
    'gz_scholarshipapplications', 'gz_rewardspunishments', 'gz_academicrecords',
    'lixiao_graduate_management', 'lixiao_departurenotices',
    'lixiao_departureapplications', 'yx_schoolinformation'
]

print("=== 各模块数据统计 ===")
total = 0
for table in tables:
    cursor.execute(f"SELECT COUNT(*) FROM {table}")
    count = cursor.fetchone()[0]
    total += count
    print(f"{table}: {count}条")

print(f"\n总计: {total}条数据")
conn.close()