import requests
import json

BASE_URL = 'http://localhost:8080'

r = requests.post(f'{BASE_URL}/login', data=json.dumps({'username': 'admin', 'password': 'admin123'}), headers={'Content-Type': 'application/json'})
token = r.json().get('token')
headers = {'Authorization': f'Bearer {token}'}

modules = [
    ('学生信息', '/air/studentsaf/list'),
    ('学习情况', '/air/academicrecordsac/list'),
    ('学籍管理', '/air/xuejiaa/list'),
    ('奖惩记录', '/air/awardsandpenaltiesad/list'),
    ('违纪记录', '/air/recordsad/list'),
    ('招生录取', '/air/enrollmentae/list'),
    ('学生档案', '/air/records/list'),
    ('宿舍信息', '/air/informationgc/list'),
    ('卫生检查', '/air/noticegl/list'),
    ('网络报修', '/air/applicationgh/list'),
    ('宿舍违规', '/air/violationgy/list'),
    ('宿舍维修', '/air/maintenancegd/list'),
    ('留校申请', '/air/applicationga/list'),
    ('综合测评', '/air/integrationfg/list'),
    ('选课管理', '/air/electivefd/list'),
    ('课程考勤', '/air/attendancefa/list'),
    ('考勤统计', '/air/typefs/list'),
    ('学生信息(管助)', '/air/studentset/list'),
    ('健康管理', '/air/studenthealther/list'),
    ('纪律管理', '/air/studentdisciplineef/list'),
    ('奖学金管理', '/air/scholarshipapplicationsec/list'),
    ('奖惩管理', '/air/rewardspunishmentseb/list'),
    ('成绩管理', '/air/academicrecordsea/list'),
    ('毕业管理', '/air/managementpe/list'),
    ('离校通知', '/air/departurenotices/list'),
    ('离校申请', '/air/departureapplicationspa/list'),
    ('学院信息', '/air/schoolinformationdf/list'),
]

print("=== API数据验证 ===")
success = 0
fail = 0
total_count = 0
for name, url in modules:
    try:
        r = requests.get(f'{BASE_URL}{url}', headers=headers)
        data = r.json()
        rows = data.get('rows', [])
        total = data.get('total', 0)
        if len(rows) > 0 or total > 0:
            print(f'{name}: {total}条 ✓')
            success += 1
            total_count += total
        else:
            print(f'{name}: {total}条 ✗')
            fail += 1
    except Exception as e:
        print(f'{name}: 错误 - {e} ✗')
        fail += 1

print(f'\n成功: {success}个模块 | 失败: {fail}个模块')
print(f'总计数据: {total_count}条')