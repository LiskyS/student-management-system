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

for table in tables:
    cursor.execute(f'DESCRIBE {table}')
    columns = [col[0] for col in cursor.fetchall()]
    print(f'{table}: {columns}')

conn.close()