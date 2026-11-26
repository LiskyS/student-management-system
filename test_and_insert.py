import requests
import pymysql

BASE_URL = 'http://localhost:8080'

r = requests.post(f'{BASE_URL}/login', json={'username': 'admin', 'password': 'admin123'})
token = r.json()['token']
headers = {'Authorization': f'Bearer {token}'}
print('登录成功！')

conn = pymysql.connect(host='localhost', database='ry', user='root', password='123456', charset='utf8mb4')
cursor = conn.cursor()

print("\n" + "="*60)
print("开始测试并插入更多数据...")
print("="*60)

modules = [
    {
        'name': '学生信息',
        'table': 'lq_students',
        'api': '/air/studentsaf',
        'data': [
            {'studentName': '赵六', 'gender': '男', 'college': '信息学院', 'major': '软件工程', 'grade': '2021级', 'class': '软件二班', 'studentId': '2021007', 'phone': '13800138007', 'email': 'zhaoliu@example.com'},
            {'studentName': '钱七', 'gender': '女', 'college': '外国语学院', 'major': '英语', 'grade': '2022级', 'class': '英语一班', 'studentId': '2022008', 'phone': '13800138008', 'email': 'qianqi@example.com'},
            {'studentName': '孙八', 'gender': '男', 'college': '数学学院', 'major': '应用数学', 'grade': '2020级', 'class': '数学二班', 'studentId': '2020009', 'phone': '13800138009', 'email': 'sunba@example.com'},
            {'studentName': '周九', 'gender': '女', 'college': '物理学院', 'major': '物理学', 'grade': '2021级', 'class': '物理一班', 'studentId': '2021010', 'phone': '13800138010', 'email': 'zhoujiu@example.com'},
            {'studentName': '吴十', 'gender': '男', 'college': '化学学院', 'major': '化学工程', 'grade': '2022级', 'class': '化工一班', 'studentId': '2022011', 'phone': '13800138011', 'email': 'wushi@example.com'},
            {'studentName': '郑十一', 'gender': '女', 'college': '生物学院', 'major': '生物技术', 'grade': '2020级', 'class': '生物二班', 'studentId': '2020012', 'phone': '13800138012', 'email': 'zheng11@example.com'},
            {'studentName': '王十二', 'gender': '男', 'college': '信息学院', 'major': '计算机科学', 'grade': '2021级', 'class': '计科一班', 'studentId': '2021013', 'phone': '13800138013', 'email': 'wang12@example.com'},
        ],
        'user_id': [5, 6, 7, 8, 9, 10, 11]
    },
    {
        'name': '学习情况',
        'table': 'lq_academicrecords',
        'api': '/air/academicrecordsac',
        'data': [
            ('线性代数', '88', '3.7', 10, 3, 5, '赵六'),
            ('大学物理', '90', '3.9', 8, 4, 6, '钱七'),
            ('计算机网络', '93', '4.1', 3, 3, 7, '孙八'),
            ('数据结构', '85', '3.5', 12, 4, 8, '周九'),
            ('操作系统', '91', '4.0', 6, 4, 9, '吴十'),
            ('数据库原理', '89', '3.8', 9, 3, 10, '郑十一'),
            ('软件工程', '94', '4.2', 2, 3, 11, '王十二'),
        ],
        'is_tuple': True
    },
    {
        'name': '学籍管理',
        'table': 'lq_xueji',
        'api': '/air/xuejiaa',
        'data': [
            {'studentName': '赵六', 'studentId': '2021007', 'major': '软件工程', 'grade': '2021级', 'class': '软件二班', 'status': '在校'},
            {'studentName': '钱七', 'studentId': '2022008', 'major': '英语', 'grade': '2022级', 'class': '英语一班', 'status': '在校'},
            {'studentName': '孙八', 'studentId': '2020009', 'major': '应用数学', 'grade': '2020级', 'class': '数学二班', 'status': '在校'},
            {'studentName': '周九', 'studentId': '2021010', 'major': '物理学', 'grade': '2021级', 'class': '物理一班', 'status': '在校'},
            {'studentName': '吴十', 'studentId': '2022011', 'major': '化学工程', 'grade': '2022级', 'class': '化工一班', 'status': '在校'},
            {'studentName': '郑十一', 'studentId': '2020012', 'major': '生物技术', 'grade': '2020级', 'class': '生物二班', 'status': '在校'},
            {'studentName': '王十二', 'studentId': '2021013', 'major': '计算机科学', 'grade': '2021级', 'class': '计科一班', 'status': '在校'},
        ],
        'user_id': [5, 6, 7, 8, 9, 10, 11]
    },
    {
        'name': '奖惩管理',
        'table': 'lq_awardsandpenalties',
        'api': '/air/awardsandpenaltiesad',
        'data': [
            {'studentName': '赵六', 'studentId': '2021007', 'awardType': '校级奖学金', 'awardReason': '成绩优异', 'awardTime': '2024-03-01', 'penaltyType': '', 'penaltyReason': '', 'penaltyTime': ''},
            {'studentName': '钱七', 'studentId': '2022008', 'awardType': '院级优秀学生', 'awardReason': '综合素质优秀', 'awardTime': '2024-04-15', 'penaltyType': '', 'penaltyReason': '', 'penaltyTime': ''},
            {'studentName': '孙八', 'studentId': '2020009', 'awardType': '', 'awardReason': '', 'awardTime': '', 'penaltyType': '警告', 'penaltyReason': '迟到', 'penaltyTime': '2024-05-20'},
            {'studentName': '周九', 'studentId': '2021010', 'awardType': '国家奖学金', 'awardReason': '成绩突出', 'awardTime': '2024-06-01', 'penaltyType': '', 'penaltyReason': '', 'penaltyTime': ''},
            {'studentName': '吴十', 'studentId': '2022011', 'awardType': '', 'awardReason': '', 'awardTime': '', 'penaltyType': '记过', 'penaltyReason': '违反校规', 'penaltyTime': '2024-05-10'},
            {'studentName': '郑十一', 'studentId': '2020012', 'awardType': '优秀团员', 'awardReason': '表现优秀', 'awardTime': '2024-03-20', 'penaltyType': '', 'penaltyReason': '', 'penaltyTime': ''},
            {'studentName': '王十二', 'studentId': '2021013', 'awardType': '创新竞赛奖', 'awardReason': '编程比赛获奖', 'awardTime': '2024-04-01', 'penaltyType': '', 'penaltyReason': '', 'penaltyTime': ''},
        ],
        'user_id': [5, 6, 7, 8, 9, 10, 11]
    },
    {
        'name': '违纪记录',
        'table': 'lq_disciplinary_records',
        'api': '/air/recordsad',
        'data': [
            {'studentName': '赵六', 'studentId': '2021007', 'violationType': '迟到', 'violationTime': '2024-05-01', 'processingResult': '警告', 'processingTime': '2024-05-02'},
            {'studentName': '钱七', 'studentId': '2022008', 'violationType': '早退', 'violationTime': '2024-05-10', 'processingResult': '批评教育', 'processingTime': '2024-05-11'},
            {'studentName': '孙八', 'studentId': '2020009', 'violationType': '旷课', 'violationTime': '2024-05-15', 'processingResult': '记过', 'processingTime': '2024-05-16'},
            {'studentName': '周九', 'studentId': '2021010', 'violationType': '宿舍卫生差', 'violationTime': '2024-05-20', 'processingResult': '通报批评', 'processingTime': '2024-05-21'},
            {'studentName': '吴十', 'studentId': '2022011', 'violationType': '使用违规电器', 'violationTime': '2024-05-25', 'processingResult': '警告', 'processingTime': '2024-05-26'},
            {'studentName': '郑十一', 'studentId': '2020012', 'violationType': '迟到', 'violationTime': '2024-06-01', 'processingResult': '警告', 'processingTime': '2024-06-02'},
            {'studentName': '王十二', 'studentId': '2021013', 'violationType': '考试作弊', 'violationTime': '2024-06-10', 'processingResult': '留校察看', 'processingTime': '2024-06-11'},
        ],
        'user_id': [5, 6, 7, 8, 9, 10, 11]
    },
    {
        'name': '招生管理',
        'table': 'lq_enrollment',
        'api': '/air/enrollmentae',
        'data': [
            {'studentName': '新生A', 'studentId': '2024001', 'major': '计算机科学', 'college': '信息学院', 'enrollmentTime': '2024-09-01', 'status': '已录取'},
            {'studentName': '新生B', 'studentId': '2024002', 'major': '软件工程', 'college': '信息学院', 'enrollmentTime': '2024-09-01', 'status': '已录取'},
            {'studentName': '新生C', 'studentId': '2024003', 'major': '人工智能', 'college': '信息学院', 'enrollmentTime': '2024-09-01', 'status': '已录取'},
            {'studentName': '新生D', 'studentId': '2024004', 'major': '英语', 'college': '外国语学院', 'enrollmentTime': '2024-09-01', 'status': '已录取'},
            {'studentName': '新生E', 'studentId': '2024005', 'major': '应用数学', 'college': '数学学院', 'enrollmentTime': '2024-09-01', 'status': '已录取'},
            {'studentName': '新生F', 'studentId': '2024006', 'major': '物理学', 'college': '物理学院', 'enrollmentTime': '2024-09-01', 'status': '已录取'},
            {'studentName': '新生G', 'studentId': '2024007', 'major': '化学工程', 'college': '化学学院', 'enrollmentTime': '2024-09-01', 'status': '已录取'},
        ],
        'user_id': [12, 13, 14, 15, 16, 17, 18]
    },
    {
        'name': '学籍档案',
        'table': 'student_records',
        'api': '/air/records',
        'data': [
            {'studentName': '赵六', 'studentId': '2021007', 'major': '软件工程', 'grade': '2021级', 'class': '软件二班', 'admissionTime': '2021-09-01', 'graduationTime': '2025-06-30'},
            {'studentName': '钱七', 'studentId': '2022008', 'major': '英语', 'grade': '2022级', 'class': '英语一班', 'admissionTime': '2022-09-01', 'graduationTime': '2026-06-30'},
            {'studentName': '孙八', 'studentId': '2020009', 'major': '应用数学', 'grade': '2020级', 'class': '数学二班', 'admissionTime': '2020-09-01', 'graduationTime': '2024-06-30'},
            {'studentName': '周九', 'studentId': '2021010', 'major': '物理学', 'grade': '2021级', 'class': '物理一班', 'admissionTime': '2021-09-01', 'graduationTime': '2025-06-30'},
            {'studentName': '吴十', 'studentId': '2022011', 'major': '化学工程', 'grade': '2022级', 'class': '化工一班', 'admissionTime': '2022-09-01', 'graduationTime': '2026-06-30'},
            {'studentName': '郑十一', 'studentId': '2020012', 'major': '生物技术', 'grade': '2020级', 'class': '生物二班', 'admissionTime': '2020-09-01', 'graduationTime': '2024-06-30'},
            {'studentName': '王十二', 'studentId': '2021013', 'major': '计算机科学', 'grade': '2021级', 'class': '计科一班', 'admissionTime': '2021-09-01', 'graduationTime': '2025-06-30'},
        ],
        'user_id': [5, 6, 7, 8, 9, 10, 11]
    },
    {
        'name': '宿舍信息',
        'table': 'ss_dormitory_information',
        'api': '/air/informationgc',
        'data': [
            {'studentName': '赵六', 'studentId': '2021007', 'dormitoryNumber': '3号楼401', 'bedNumber': '1', 'building': '3号楼', 'roomType': '四人间', 'telephone': '88880004'},
            {'studentName': '钱七', 'studentId': '2022008', 'dormitoryNumber': '4号楼302', 'bedNumber': '2', 'building': '4号楼', 'roomType': '四人间', 'telephone': '88880005'},
            {'studentName': '孙八', 'studentId': '2020009', 'dormitoryNumber': '2号楼503', 'bedNumber': '3', 'building': '2号楼', 'roomType': '六人间', 'telephone': '88880006'},
            {'studentName': '周九', 'studentId': '2021010', 'dormitoryNumber': '5号楼204', 'bedNumber': '1', 'building': '5号楼', 'roomType': '四人间', 'telephone': '88880007'},
            {'studentName': '吴十', 'studentId': '2022011', 'dormitoryNumber': '3号楼605', 'bedNumber': '4', 'building': '3号楼', 'roomType': '四人间', 'telephone': '88880008'},
            {'studentName': '郑十一', 'studentId': '2020012', 'dormitoryNumber': '4号楼406', 'bedNumber': '2', 'building': '4号楼', 'roomType': '四人间', 'telephone': '88880009'},
            {'studentName': '王十二', 'studentId': '2021013', 'dormitoryNumber': '2号楼307', 'bedNumber': '1', 'building': '2号楼', 'roomType': '六人间', 'telephone': '88880010'},
        ],
        'user_id': [5, 6, 7, 8, 9, 10, 11]
    },
    {
        'name': '卫生检查',
        'table': 'ss_sanitation_inspection_notice',
        'api': '/air/noticegl',
        'data': [
            {'dormitoryNumber': '3号楼401', 'inspectionTime': '2024-06-01', 'inspectionResult': '优秀', 'inspector': '张老师', 'remarks': '卫生良好'},
            {'dormitoryNumber': '4号楼302', 'inspectionTime': '2024-06-01', 'inspectionResult': '良好', 'inspector': '张老师', 'remarks': '需改进'},
            {'dormitoryNumber': '2号楼503', 'inspectionTime': '2024-06-01', 'inspectionResult': '不合格', 'inspector': '张老师', 'remarks': '卫生较差'},
            {'dormitoryNumber': '5号楼204', 'inspectionTime': '2024-06-02', 'inspectionResult': '优秀', 'inspector': '李老师', 'remarks': '卫生良好'},
            {'dormitoryNumber': '3号楼605', 'inspectionTime': '2024-06-02', 'inspectionResult': '良好', 'inspector': '李老师', 'remarks': '需改进'},
            {'dormitoryNumber': '4号楼406', 'inspectionTime': '2024-06-02', 'inspectionResult': '优秀', 'inspector': '李老师', 'remarks': '卫生良好'},
            {'dormitoryNumber': '2号楼307', 'inspectionTime': '2024-06-03', 'inspectionResult': '良好', 'inspector': '王老师', 'remarks': '需改进'},
        ]
    },
    {
        'name': '网络报修',
        'table': 'ss_network_fault_repair_application',
        'api': '/air/applicationgh',
        'data': [
            {'studentName': '赵六', 'studentId': '2021007', 'dormitoryNumber': '3号楼401', 'faultDescription': '网络断连', 'applicationTime': '2024-06-01', 'repairStatus': '已修复'},
            {'studentName': '钱七', 'studentId': '2022008', 'dormitoryNumber': '4号楼302', 'faultDescription': '网速慢', 'applicationTime': '2024-06-02', 'repairStatus': '已修复'},
            {'studentName': '孙八', 'studentId': '2020009', 'dormitoryNumber': '2号楼503', 'faultDescription': 'Wi-Fi信号弱', 'applicationTime': '2024-06-03', 'repairStatus': '处理中'},
            {'studentName': '周九', 'studentId': '2021010', 'dormitoryNumber': '5号楼204', 'faultDescription': '网络断连', 'applicationTime': '2024-06-04', 'repairStatus': '已修复'},
            {'studentName': '吴十', 'studentId': '2022011', 'dormitoryNumber': '3号楼605', 'faultDescription': 'IP地址冲突', 'applicationTime': '2024-06-05', 'repairStatus': '处理中'},
            {'studentName': '郑十一', 'studentId': '2020012', 'dormitoryNumber': '4号楼406', 'faultDescription': '网速慢', 'applicationTime': '2024-06-06', 'repairStatus': '已修复'},
            {'studentName': '王十二', 'studentId': '2021013', 'dormitoryNumber': '2号楼307', 'faultDescription': 'Wi-Fi无法连接', 'applicationTime': '2024-06-07', 'repairStatus': '待处理'},
        ],
        'user_id': [5, 6, 7, 8, 9, 10, 11]
    },
    {
        'name': '宿舍违规',
        'table': 'ss_dormitory_violation',
        'api': '/air/violationgy',
        'data': [
            {'studentName': '赵六', 'studentId': '2021007', 'dormitoryNumber': '3号楼401', 'violationType': '使用违规电器', 'violationTime': '2024-06-01', 'processingResult': '警告'},
            {'studentName': '钱七', 'studentId': '2022008', 'dormitoryNumber': '4号楼302', 'violationType': '晚归', 'violationTime': '2024-06-02', 'processingResult': '批评教育'},
            {'studentName': '孙八', 'studentId': '2020009', 'dormitoryNumber': '2号楼503', 'violationType': '大声喧哗', 'violationTime': '2024-06-03', 'processingResult': '警告'},
            {'studentName': '周九', 'studentId': '2021010', 'dormitoryNumber': '5号楼204', 'violationType': '使用违规电器', 'violationTime': '2024-06-04', 'processingResult': '记过'},
            {'studentName': '吴十', 'studentId': '2022011', 'dormitoryNumber': '3号楼605', 'violationType': '夜不归宿', 'violationTime': '2024-06-05', 'processingResult': '记过'},
            {'studentName': '郑十一', 'studentId': '2020012', 'dormitoryNumber': '4号楼406', 'violationType': '晚归', 'violationTime': '2024-06-06', 'processingResult': '批评教育'},
            {'studentName': '王十二', 'studentId': '2021013', 'dormitoryNumber': '2号楼307', 'violationType': '使用违规电器', 'violationTime': '2024-06-07', 'processingResult': '警告'},
        ],
        'user_id': [5, 6, 7, 8, 9, 10, 11]
    },
    {
        'name': '宿舍维修',
        'table': 'ss_dormitory_maintenance',
        'api': '/air/maintenancegd',
        'data': [
            {'dormitoryNumber': '3号楼401', 'maintenanceType': '水管维修', 'maintenanceDescription': '水龙头漏水', 'applicationTime': '2024-06-01', 'maintenanceStatus': '已完成'},
            {'dormitoryNumber': '4号楼302', 'maintenanceType': '灯具维修', 'maintenanceDescription': '灯泡损坏', 'applicationTime': '2024-06-02', 'maintenanceStatus': '已完成'},
            {'dormitoryNumber': '2号楼503', 'maintenanceType': '空调维修', 'maintenanceDescription': '空调不制冷', 'applicationTime': '2024-06-03', 'maintenanceStatus': '处理中'},
            {'dormitoryNumber': '5号楼204', 'maintenanceType': '门锁维修', 'maintenanceDescription': '门锁损坏', 'applicationTime': '2024-06-04', 'maintenanceStatus': '已完成'},
            {'dormitoryNumber': '3号楼605', 'maintenanceType': '水管维修', 'maintenanceDescription': '下水堵塞', 'applicationTime': '2024-06-05', 'maintenanceStatus': '处理中'},
            {'dormitoryNumber': '4号楼406', 'maintenanceType': '灯具维修', 'maintenanceDescription': '灯管损坏', 'applicationTime': '2024-06-06', 'maintenanceStatus': '已完成'},
            {'dormitoryNumber': '2号楼307', 'maintenanceType': '空调维修', 'maintenanceDescription': '空调异响', 'applicationTime': '2024-06-07', 'maintenanceStatus': '待处理'},
        ]
    },
    {
        'name': '留校申请',
        'table': 'ss_campus_stay_application',
        'api': '/air/applicationga',
        'data': [
            {'studentName': '赵六', 'studentId': '2021007', 'stayReason': '参加竞赛培训', 'stayStartTime': '2024-07-01', 'stayEndTime': '2024-07-31', 'applicationStatus': '已批准'},
            {'studentName': '钱七', 'studentId': '2022008', 'stayReason': '实习', 'stayStartTime': '2024-07-01', 'stayEndTime': '2024-08-31', 'applicationStatus': '已批准'},
            {'studentName': '孙八', 'studentId': '2020009', 'stayReason': '毕业设计', 'stayStartTime': '2024-07-01', 'stayEndTime': '2024-08-15', 'applicationStatus': '待审核'},
            {'studentName': '周九', 'studentId': '2021010', 'stayReason': '参加竞赛培训', 'stayStartTime': '2024-07-01', 'stayEndTime': '2024-07-31', 'applicationStatus': '已批准'},
            {'studentName': '吴十', 'studentId': '2022011', 'stayReason': '实习', 'stayStartTime': '2024-07-01', 'stayEndTime': '2024-08-31', 'applicationStatus': '待审核'},
            {'studentName': '郑十一', 'studentId': '2020012', 'stayReason': '毕业设计', 'stayStartTime': '2024-07-01', 'stayEndTime': '2024-08-15', 'applicationStatus': '已批准'},
            {'studentName': '王十二', 'studentId': '2021013', 'stayReason': '参加竞赛培训', 'stayStartTime': '2024-07-01', 'stayEndTime': '2024-07-31', 'applicationStatus': '待审核'},
        ],
        'user_id': [5, 6, 7, 8, 9, 10, 11]
    },
    {
        'name': '综合素质',
        'table': 'per_integration',
        'api': '/air/integrationfg',
        'data': [
            {'studentName': '赵六', 'studentId': '2021007', 'totalScore': '92', 'conductScore': '95', 'academicScore': '90', 'practiceScore': '92', 'year': '2024'},
            {'studentName': '钱七', 'studentId': '2022008', 'totalScore': '88', 'conductScore': '90', 'academicScore': '85', 'practiceScore': '90', 'year': '2024'},
            {'studentName': '孙八', 'studentId': '2020009', 'totalScore': '85', 'conductScore': '82', 'academicScore': '88', 'practiceScore': '85', 'year': '2024'},
            {'studentName': '周九', 'studentId': '2021010', 'totalScore': '95', 'conductScore': '98', 'academicScore': '92', 'practiceScore': '95', 'year': '2024'},
            {'studentName': '吴十', 'studentId': '2022011', 'totalScore': '80', 'conductScore': '75', 'academicScore': '85', 'practiceScore': '80', 'year': '2024'},
            {'studentName': '郑十一', 'studentId': '2020012', 'totalScore': '90', 'conductScore': '92', 'academicScore': '88', 'practiceScore': '90', 'year': '2024'},
            {'studentName': '王十二', 'studentId': '2021013', 'totalScore': '87', 'conductScore': '88', 'academicScore': '85', 'practiceScore': '88', 'year': '2024'},
        ],
        'user_id': [5, 6, 7, 8, 9, 10, 11]
    },
    {
        'name': '选课管理',
        'table': 'per_elective',
        'api': '/air/electivefd',
        'data': [
            {'studentName': '赵六', 'studentId': '2021007', 'courseName': '人工智能导论', 'courseId': 'AI001', 'teacherName': '李教授', 'credit': '2', 'semester': '2024春'},
            {'studentName': '钱七', 'studentId': '2022008', 'courseName': '西方文学', 'courseId': 'LIT001', 'teacherName': '王教授', 'credit': '2', 'semester': '2024春'},
            {'studentName': '孙八', 'studentId': '2020009', 'courseName': '数值计算', 'courseId': 'MATH001', 'teacherName': '张教授', 'credit': '3', 'semester': '2024春'},
            {'studentName': '周九', 'studentId': '2021010', 'courseName': '量子力学', 'courseId': 'PHY001', 'teacherName': '刘教授', 'credit': '3', 'semester': '2024春'},
            {'studentName': '吴十', 'studentId': '2022011', 'courseName': '有机化学', 'courseId': 'CHEM001', 'teacherName': '陈教授', 'credit': '3', 'semester': '2024春'},
            {'studentName': '郑十一', 'studentId': '2020012', 'courseName': '基因工程', 'courseId': 'BIO001', 'teacherName': '杨教授', 'credit': '2', 'semester': '2024春'},
            {'studentName': '王十二', 'studentId': '2021013', 'courseName': '深度学习', 'courseId': 'AI002', 'teacherName': '李教授', 'credit': '3', 'semester': '2024春'},
        ],
        'user_id': [5, 6, 7, 8, 9, 10, 11]
    },
    {
        'name': '课程考勤',
        'table': 'per_attendance',
        'api': '/air/attendancefa',
        'data': [
            ('人工智能导论', '赵六', '2024-06-01', 1, '2021级软件二班', '信息学院', 5),
            ('西方文学', '钱七', '2024-06-01', 1, '2022级英语一班', '外国语学院', 6),
            ('数值计算', '孙八', '2024-06-01', 0, '2020级数学二班', '数学学院', 7),
            ('量子力学', '周九', '2024-06-02', 1, '2021级物理一班', '物理学院', 8),
            ('有机化学', '吴十', '2024-06-02', 0, '2022级化工一班', '化学学院', 9),
            ('基因工程', '郑十一', '2024-06-02', 1, '2020级生物二班', '生物学院', 10),
            ('深度学习', '王十二', '2024-06-03', 1, '2021级计科一班', '信息学院', 11),
        ],
        'is_tuple': True
    },
    {
        'name': '课程信息',
        'table': 'per_attendance_type',
        'api': '/air/typefs',
        'data': [
            ('人工智能导论', '赵六', '2024-06-01', '2021级软件二班', '信息学院', '2021级', 5),
            ('西方文学', '钱七', '2024-06-01', '2022级英语一班', '外国语学院', '2022级', 6),
            ('数值计算', '孙八', '2024-06-01', '2020级数学二班', '数学学院', '2020级', 7),
            ('量子力学', '周九', '2024-06-02', '2021级物理一班', '物理学院', '2021级', 8),
            ('有机化学', '吴十', '2024-06-02', '2022级化工一班', '化学学院', '2022级', 9),
            ('基因工程', '郑十一', '2024-06-02', '2020级生物二班', '生物学院', '2020级', 10),
            ('深度学习', '王十二', '2024-06-03', '2021级计科一班', '信息学院', '2021级', 11),
        ],
        'is_tuple': True
    },
    {
        'name': '公寓管理',
        'table': 'gz_students',
        'api': '/air/studentset',
        'data': [
            {'studentName': '赵六', 'studentId': '2021007', 'dormitoryNumber': '3号楼401', 'building': '3号楼', 'roomType': '四人间', 'phone': '13800138007'},
            {'studentName': '钱七', 'studentId': '2022008', 'dormitoryNumber': '4号楼302', 'building': '4号楼', 'roomType': '四人间', 'phone': '13800138008'},
            {'studentName': '孙八', 'studentId': '2020009', 'dormitoryNumber': '2号楼503', 'building': '2号楼', 'roomType': '六人间', 'phone': '13800138009'},
            {'studentName': '周九', 'studentId': '2021010', 'dormitoryNumber': '5号楼204', 'building': '5号楼', 'roomType': '四人间', 'phone': '13800138010'},
            {'studentName': '吴十', 'studentId': '2022011', 'dormitoryNumber': '3号楼605', 'building': '3号楼', 'roomType': '四人间', 'phone': '13800138011'},
            {'studentName': '郑十一', 'studentId': '2020012', 'dormitoryNumber': '4号楼406', 'building': '4号楼', 'roomType': '四人间', 'phone': '13800138012'},
            {'studentName': '王十二', 'studentId': '2021013', 'dormitoryNumber': '2号楼307', 'building': '2号楼', 'roomType': '六人间', 'phone': '13800138013'},
        ],
        'user_id': [5, 6, 7, 8, 9, 10, 11]
    },
    {
        'name': '健康管理',
        'table': 'gz_studenthealth',
        'api': '/air/studenthealther',
        'data': [
            {'studentName': '赵六', 'studentId': '2021007', 'height': '175', 'weight': '65', 'bloodType': 'A型', 'medicalHistory': '无', 'checkTime': '2024-03-01'},
            {'studentName': '钱七', 'studentId': '2022008', 'height': '165', 'weight': '55', 'bloodType': 'B型', 'medicalHistory': '无', 'checkTime': '2024-03-01'},
            {'studentName': '孙八', 'studentId': '2020009', 'height': '180', 'weight': '70', 'bloodType': 'O型', 'medicalHistory': '过敏史', 'checkTime': '2024-03-01'},
            {'studentName': '周九', 'studentId': '2021010', 'height': '160', 'weight': '50', 'bloodType': 'AB型', 'medicalHistory': '无', 'checkTime': '2024-03-01'},
            {'studentName': '吴十', 'studentId': '2022011', 'height': '178', 'weight': '75', 'bloodType': 'A型', 'medicalHistory': '无', 'checkTime': '2024-03-01'},
            {'studentName': '郑十一', 'studentId': '2020012', 'height': '168', 'weight': '58', 'bloodType': 'B型', 'medicalHistory': '无', 'checkTime': '2024-03-01'},
            {'studentName': '王十二', 'studentId': '2021013', 'height': '172', 'weight': '62', 'bloodType': 'O型', 'medicalHistory': '无', 'checkTime': '2024-03-01'},
        ],
        'user_id': [5, 6, 7, 8, 9, 10, 11]
    },
    {
        'name': '纪律管理',
        'table': 'gz_studentdiscipline',
        'api': '/air/studentdisciplineef',
        'data': [
            {'studentName': '赵六', 'studentId': '2021007', 'disciplineScore': '95', 'lateCount': '1', 'absentCount': '0', 'violationCount': '0', 'year': '2024'},
            {'studentName': '钱七', 'studentId': '2022008', 'disciplineScore': '90', 'lateCount': '2', 'absentCount': '0', 'violationCount': '0', 'year': '2024'},
            {'studentName': '孙八', 'studentId': '2020009', 'disciplineScore': '75', 'lateCount': '3', 'absentCount': '1', 'violationCount': '1', 'year': '2024'},
            {'studentName': '周九', 'studentId': '2021010', 'disciplineScore': '98', 'lateCount': '0', 'absentCount': '0', 'violationCount': '0', 'year': '2024'},
            {'studentName': '吴十', 'studentId': '2022011', 'disciplineScore': '70', 'lateCount': '4', 'absentCount': '2', 'violationCount': '1', 'year': '2024'},
            {'studentName': '郑十一', 'studentId': '2020012', 'disciplineScore': '92', 'lateCount': '1', 'absentCount': '0', 'violationCount': '0', 'year': '2024'},
            {'studentName': '王十二', 'studentId': '2021013', 'disciplineScore': '85', 'lateCount': '2', 'absentCount': '0', 'violationCount': '1', 'year': '2024'},
        ],
        'user_id': [5, 6, 7, 8, 9, 10, 11]
    },
    {
        'name': '奖学金',
        'table': 'gz_scholarshipapplications',
        'api': '/air/scholarshipapplicationsec',
        'data': [
            {'studentName': '赵六', 'studentId': '2021007', 'scholarshipType': '校级一等奖学金', 'applicationTime': '2024-03-01', 'applicationStatus': '已批准', 'amount': '5000'},
            {'studentName': '钱七', 'studentId': '2022008', 'scholarshipType': '校级二等奖学金', 'applicationTime': '2024-03-01', 'applicationStatus': '已批准', 'amount': '3000'},
            {'studentName': '孙八', 'studentId': '2020009', 'scholarshipType': '校级三等奖学金', 'applicationTime': '2024-03-01', 'applicationStatus': '待审核', 'amount': '2000'},
            {'studentName': '周九', 'studentId': '2021010', 'scholarshipType': '国家奖学金', 'applicationTime': '2024-03-01', 'applicationStatus': '已批准', 'amount': '8000'},
            {'studentName': '吴十', 'studentId': '2022011', 'scholarshipType': '校级三等奖学金', 'applicationTime': '2024-03-01', 'applicationStatus': '待审核', 'amount': '2000'},
            {'studentName': '郑十一', 'studentId': '2020012', 'scholarshipType': '校级一等奖学金', 'applicationTime': '2024-03-01', 'applicationStatus': '已批准', 'amount': '5000'},
            {'studentName': '王十二', 'studentId': '2021013', 'scholarshipType': '校级二等奖学金', 'applicationTime': '2024-03-01', 'applicationStatus': '待审核', 'amount': '3000'},
        ],
        'user_id': [5, 6, 7, 8, 9, 10, 11]
    },
    {
        'name': '奖惩记录',
        'table': 'gz_rewardspunishments',
        'api': '/air/rewardspunishmentseb',
        'data': [
            {'studentName': '赵六', 'studentId': '2021007', 'rewardType': '校级一等奖学金', 'rewardTime': '2024-04-01', 'punishmentType': '', 'punishmentTime': '', 'reason': '成绩优异'},
            {'studentName': '钱七', 'studentId': '2022008', 'rewardType': '校级二等奖学金', 'rewardTime': '2024-04-01', 'punishmentType': '', 'punishmentTime': '', 'reason': '成绩优秀'},
            {'studentName': '孙八', 'studentId': '2020009', 'rewardType': '', 'rewardTime': '', 'punishmentType': '警告', 'punishmentTime': '2024-05-01', 'reason': '迟到'},
            {'studentName': '周九', 'studentId': '2021010', 'rewardType': '国家奖学金', 'rewardTime': '2024-04-01', 'punishmentType': '', 'punishmentTime': '', 'reason': '成绩突出'},
            {'studentName': '吴十', 'studentId': '2022011', 'rewardType': '', 'rewardTime': '', 'punishmentType': '记过', 'punishmentTime': '2024-05-01', 'reason': '违反校规'},
            {'studentName': '郑十一', 'studentId': '2020012', 'rewardType': '校级一等奖学金', 'rewardTime': '2024-04-01', 'punishmentType': '', 'punishmentTime': '', 'reason': '成绩优异'},
            {'studentName': '王十二', 'studentId': '2021013', 'rewardType': '', 'rewardTime': '', 'punishmentType': '警告', 'punishmentTime': '2024-05-01', 'reason': '使用违规电器'},
        ],
        'user_id': [5, 6, 7, 8, 9, 10, 11]
    },
    {
        'name': '成绩管理',
        'table': 'gz_academicrecords',
        'api': '/air/academicrecordsea',
        'data': [
            {'studentName': '赵六', 'studentId': '2021007', 'subject': '人工智能导论', 'grade': '92', 'credit': '2', 'semester': '2024春', 'aclass': '软件二班'},
            {'studentName': '钱七', 'studentId': '2022008', 'subject': '西方文学', 'grade': '88', 'credit': '2', 'semester': '2024春', 'aclass': '英语一班'},
            {'studentName': '孙八', 'studentId': '2020009', 'subject': '数值计算', 'grade': '85', 'credit': '3', 'semester': '2024春', 'aclass': '数学二班'},
            {'studentName': '周九', 'studentId': '2021010', 'subject': '量子力学', 'grade': '95', 'credit': '3', 'semester': '2024春', 'aclass': '物理一班'},
            {'studentName': '吴十', 'studentId': '2022011', 'subject': '有机化学', 'grade': '80', 'credit': '3', 'semester': '2024春', 'aclass': '化工一班'},
            {'studentName': '郑十一', 'studentId': '2020012', 'subject': '基因工程', 'grade': '90', 'credit': '2', 'semester': '2024春', 'aclass': '生物二班'},
            {'studentName': '王十二', 'studentId': '2021013', 'subject': '深度学习', 'grade': '87', 'credit': '3', 'semester': '2024春', 'aclass': '计科一班'},
        ],
        'user_id': [5, 6, 7, 8, 9, 10, 11]
    },
    {
        'name': '毕业管理',
        'table': 'lixiao_graduate_management',
        'api': '/air/managementpe',
        'data': [
            {'studentName': '孙八', 'studentId': '2020009', 'major': '应用数学', 'graduationStatus': '已毕业', 'graduationTime': '2024-06-30', 'degree': '学士'},
            {'studentName': '郑十一', 'studentId': '2020012', 'major': '生物技术', 'graduationStatus': '已毕业', 'graduationTime': '2024-06-30', 'degree': '学士'},
            {'studentName': '张三', 'studentId': '2020001', 'major': '计算机科学', 'graduationStatus': '已毕业', 'graduationTime': '2024-06-30', 'degree': '学士'},
            {'studentName': '李四', 'studentId': '2020002', 'major': '软件工程', 'graduationStatus': '已毕业', 'graduationTime': '2024-06-30', 'degree': '学士'},
            {'studentName': '王五', 'studentId': '2020003', 'major': '人工智能', 'graduationStatus': '已毕业', 'graduationTime': '2024-06-30', 'degree': '学士'},
            {'studentName': '赵六', 'studentId': '2021007', 'major': '软件工程', 'graduationStatus': '在读', 'graduationTime': '2025-06-30', 'degree': ''},
            {'studentName': '周九', 'studentId': '2021010', 'major': '物理学', 'graduationStatus': '在读', 'graduationTime': '2025-06-30', 'degree': ''},
        ],
        'user_id': [7, 10, 2, 3, 4, 5, 8]
    },
    {
        'name': '离校通知',
        'table': 'lixiao_departurenotices',
        'api': '/air/departurenotices',
        'data': [
            {'noticeTitle': '2024届毕业生离校须知', 'noticeContent': '请毕业生于6月30日前办理离校手续', 'publishTime': '2024-06-01', 'publisher': '教务处'},
            {'noticeTitle': '关于宿舍退宿的通知', 'noticeContent': '毕业生请于7月1日前办理退宿手续', 'publishTime': '2024-06-05', 'publisher': '后勤处'},
            {'noticeTitle': '档案转移通知', 'noticeContent': '毕业生档案将于7月5日前寄出', 'publishTime': '2024-06-10', 'publisher': '学生处'},
            {'noticeTitle': '毕业典礼安排', 'noticeContent': '毕业典礼将于6月28日上午9点举行', 'publishTime': '2024-06-15', 'publisher': '教务处'},
            {'noticeTitle': '关于领取毕业证的通知', 'noticeContent': '请毕业生于6月25日-27日领取毕业证', 'publishTime': '2024-06-20', 'publisher': '教务处'},
            {'noticeTitle': '离校手续办理流程', 'noticeContent': '详细流程请查看学生系统', 'publishTime': '2024-06-01', 'publisher': '学生处'},
            {'noticeTitle': '图书归还通知', 'noticeContent': '毕业生请于6月25日前归还图书', 'publishTime': '2024-06-18', 'publisher': '图书馆'},
        ]
    },
    {
        'name': '离校申请',
        'table': 'lixiao_departureapplications',
        'api': '/air/departureapplicationspa',
        'data': [
            {'studentName': '孙八', 'studentId': '2020009', 'departureReason': '已找到工作', 'departureTime': '2024-06-20', 'applicationStatus': '已批准'},
            {'studentName': '郑十一', 'studentId': '2020012', 'departureReason': '升学', 'departureTime': '2024-06-22', 'applicationStatus': '已批准'},
            {'studentName': '张三', 'studentId': '2020001', 'departureReason': '已找到工作', 'departureTime': '2024-06-18', 'applicationStatus': '已批准'},
            {'studentName': '李四', 'studentId': '2020002', 'departureReason': '已找到工作', 'departureTime': '2024-06-21', 'applicationStatus': '待审核'},
            {'studentName': '王五', 'studentId': '2020003', 'departureReason': '升学', 'departureTime': '2024-06-23', 'applicationStatus': '待审核'},
            {'studentName': '赵六', 'studentId': '2021007', 'departureReason': '实习', 'departureTime': '2024-07-01', 'applicationStatus': '待审核'},
            {'studentName': '周九', 'studentId': '2021010', 'departureReason': '参加培训', 'departureTime': '2024-07-05', 'applicationStatus': '待审核'},
        ],
        'user_id': [7, 10, 2, 3, 4, 5, 8]
    },
    {
        'name': '院校信息',
        'table': 'yx_schoolinformation',
        'api': '/air/schoolinformationdf',
        'data': [
            {'schoolName': '信息学院', 'dean': '李教授', 'address': '教学楼A栋', 'phone': '88881001', 'email': 'info@school.edu.cn'},
            {'schoolName': '外国语学院', 'dean': '王教授', 'address': '教学楼B栋', 'phone': '88881002', 'email': 'foreign@school.edu.cn'},
            {'schoolName': '数学学院', 'dean': '张教授', 'address': '教学楼C栋', 'phone': '88881003', 'email': 'math@school.edu.cn'},
            {'schoolName': '物理学院', 'dean': '刘教授', 'address': '教学楼D栋', 'phone': '88881004', 'email': 'physics@school.edu.cn'},
            {'schoolName': '化学学院', 'dean': '陈教授', 'address': '教学楼E栋', 'phone': '88881005', 'email': 'chemistry@school.edu.cn'},
            {'schoolName': '生物学院', 'dean': '杨教授', 'address': '教学楼F栋', 'phone': '88881006', 'email': 'biology@school.edu.cn'},
            {'schoolName': '管理学院', 'dean': '赵教授', 'address': '教学楼G栋', 'phone': '88881007', 'email': 'management@school.edu.cn'},
        ]
    },
]

success_count = 0
fail_count = 0

for mod in modules:
    print(f"\n=== {mod['name']} ===")
    try:
        r = requests.get(f'{BASE_URL}{mod["api"]}/list', headers=headers)
        before_count = len(r.json().get('rows', []))
        print(f'当前数据量: {before_count}条')
        
        for i, item in enumerate(mod['data']):
            try:
                if mod.get('is_tuple'):
                    if mod['name'] == '学习情况':
                        sql = 'INSERT INTO lq_academicrecords (subject, grade, gpa, `rank`, credits, user_id, student_Name) VALUES (%s,%s,%s,%s,%s,%s,%s)'
                    elif mod['name'] == '课程考勤':
                        sql = 'INSERT INTO per_attendance (courseName, student_Name, attendance_Status, salary, grade_name, xueyuan, user_id) VALUES (%s,%s,%s,%s,%s,%s,%s)'
                    elif mod['name'] == '课程信息':
                        sql = 'INSERT INTO per_attendance_type (courseName, student_Name, attendance_Status, grade_name, xueyuan, nianji, user_id) VALUES (%s,%s,%s,%s,%s,%s,%s)'
                    cursor.execute(sql, item)
                else:
                    if 'user_id' in mod and mod['user_id'][i] is not None:
                        item['userId'] = mod['user_id'][i]
                    r2 = requests.post(f'{BASE_URL}{mod["api"]}', json=item, headers=headers)
                    if r2.status_code != 200:
                        raise Exception(f'API返回错误: {r2.status_code}')
                
                success_count += 1
                print(f'  ✓ 插入成功: {item[0] if isinstance(item, tuple) else item.get("studentName", item.get("dormitoryNumber", item.get("schoolName", "数据")))}')
            except Exception as e:
                fail_count += 1
                print(f'  ✗ 插入失败: {e}')
        
        conn.commit()
        
        r3 = requests.get(f'{BASE_URL}{mod["api"]}/list', headers=headers)
        after_count = len(r3.json().get('rows', []))
        print(f'插入后数据量: {after_count}条')
        
    except Exception as e:
        fail_count += 1
        print(f'  ✗ 模块测试失败: {e}')

print("\n" + "="*60)
print(f"测试完成！成功: {success_count}条, 失败: {fail_count}条")
print("="*60)

conn.close()