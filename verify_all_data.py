import pymysql

conn = pymysql.connect(host='localhost', database='ry', user='root', password='123456', charset='utf8mb4')
cursor = conn.cursor()

tables = {
    '学生信息': 'lq_students',
    '学习情况': 'lq_academicrecords',
    '学籍管理': 'lq_xueji',
    '奖惩记录': 'lq_awardsandpenalties',
    '违纪记录': 'lq_disciplinary_records',
    '招生录取': 'lq_enrollment',
    '学生档案': 'student_records',
    '宿舍信息': 'ss_dormitory_information',
    '卫生检查': 'ss_sanitation_inspection_notice',
    '网络报修': 'ss_network_fault_repair_application',
    '宿舍违规': 'ss_dormitory_violation',
    '宿舍维修': 'ss_dormitory_maintenance',
    '留校申请': 'ss_campus_stay_application',
    '综合测评': 'per_integration',
    '选课管理': 'per_elective',
    '课程考勤': 'per_attendance',
    '考勤统计': 'per_attendance_type',
    '学生信息(管助)': 'gz_students',
    '健康管理': 'gz_studenthealth',
    '纪律管理': 'gz_studentdiscipline',
    '奖学金管理': 'gz_scholarshipapplications',
    '奖惩管理': 'gz_rewardspunishments',
    '成绩管理': 'gz_academicrecords',
    '毕业管理': 'lixiao_graduate_management',
    '离校通知': 'lixiao_departurenotices',
    '离校申请': 'lixiao_departureapplications',
    '学院信息': 'yx_schoolinformation',
}

total = 0
print("=== 各模块数据统计 ===")
for name, table in tables.items():
    cursor.execute(f'SELECT COUNT(*) FROM {table}')
    count = cursor.fetchone()[0]
    total += count
    print(f'{name}: {count}条')

print(f'\n总计: {total}条数据')
conn.close()