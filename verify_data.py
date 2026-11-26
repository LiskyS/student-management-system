import requests

r = requests.post('http://localhost:8080/login', json={'username': 'admin', 'password': 'admin123'})
print('登录:', r.status_code)
token = r.json()['token']
headers = {'Authorization': f'Bearer {token}'}

modules = [
    ('学生信息', '/air/studentsaf/list'),
    ('学习情况', '/air/academicrecordsac/list'),
    ('学籍管理', '/air/xuejiaa/list'),
    ('奖惩管理', '/air/awardsandpenaltiesad/list'),
    ('违纪记录', '/air/recordsad/list'),
    ('招生管理', '/air/enrollmentae/list'),
    ('个人档案', '/air/gerendanganat/list'),
    ('学籍档案', '/air/records/list'),
    ('宿舍信息', '/air/informationgc/list'),
    ('卫生检查', '/air/noticegl/list'),
    ('网络报修', '/air/applicationgh/list'),
    ('宿舍违规', '/air/violationgy/list'),
    ('宿舍维修', '/air/maintenancegd/list'),
    ('留校申请', '/air/applicationga/list'),
    ('综合素质', '/air/integrationfg/list'),
    ('选课管理', '/air/electivefd/list'),
    ('课程考勤', '/air/attendancefa/list'),
    ('课程信息', '/air/typefs/list'),
    ('公寓管理', '/air/studentset/list'),
    ('健康管理', '/air/studenthealther/list'),
    ('纪律管理', '/air/studentdisciplineef/list'),
    ('奖学金', '/air/scholarshipapplicationsec/list'),
    ('奖惩记录', '/air/rewardspunishmentseb/list'),
    ('成绩管理', '/air/academicrecordsea/list'),
    ('毕业管理', '/air/managementpe/list'),
    ('离校通知', '/air/departurenotices/list'),
    ('离校申请', '/air/departureapplicationspa/list'),
    ('院校信息', '/air/schoolinformationdf/list'),
]

print("\n=== 各模块数据查询结果 ===")
total = 0
for name, url in modules:
    try:
        r = requests.get(f'http://localhost:8080{url}', headers=headers)
        count = len(r.json().get('rows', []))
        total += count
        print(f'{name}: {count}条')
    except Exception as e:
        print(f'{name}: 错误 - {e}')

print(f'\n总计: {total}条数据')