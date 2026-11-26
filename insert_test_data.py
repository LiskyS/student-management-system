import requests
import json

BASE_URL = "http://localhost:8080"
TOKEN = None

def login():
    global TOKEN
    login_url = f"{BASE_URL}/login"
    data = {"username": "admin", "password": "admin123"}
    try:
        response = requests.post(login_url, json=data)
        if response.status_code == 200:
            result = response.json()
            TOKEN = result.get("token")
            print(f"登录成功")
            return True
        else:
            print(f"登录失败: {response.status_code} - {response.text}")
            return False
    except Exception as e:
        print(f"登录请求异常: {e}")
        return False

def post(url, data):
    headers = {"Authorization": f"Bearer {TOKEN}", "Content-Type": "application/json"}
    try:
        response = requests.post(url, json=data, headers=headers)
        if response.status_code == 200:
            result = response.json()
            if result.get("code") == 200:
                print(f"成功: {url}")
                return True
            else:
                print(f"失败: {url} - {result.get('msg', '未知错误')}")
                return False
        else:
            print(f"请求失败: {url} - {response.status_code}")
            return False
    except Exception as e:
        print(f"请求异常: {url} - {e}")
        return False

def main():
    if not login():
        return

    print("\n=== 创建学生用户 ===")
    users = [
        {"userName": "zhangsan", "nickName": "张三", "password": "123456", "status": "0", "deptId": 103},
        {"userName": "lisi", "nickName": "李四", "password": "123456", "status": "0", "deptId": 103},
        {"userName": "wangwu", "nickName": "王五", "password": "123456", "status": "0", "deptId": 103},
        {"userName": "zhaoliu", "nickName": "赵六", "password": "123456", "status": "0", "deptId": 103},
        {"userName": "sunqi", "nickName": "孙七", "password": "123456", "status": "0", "deptId": 103},
        {"userName": "zhouba", "nickName": "周八", "password": "123456", "status": "0", "deptId": 103},
        {"userName": "xinshengA", "nickName": "新生A", "password": "123456", "status": "0", "deptId": 103},
        {"userName": "xinshengB", "nickName": "新生B", "password": "123456", "status": "0", "deptId": 103},
        {"userName": "xinshengC", "nickName": "新生C", "password": "123456", "status": "0", "deptId": 103},
    ]
    for user in users:
        post(f"{BASE_URL}/system/user", user)

    print("\n=== 学生信息管理模块 (/air/studentsaf) ===")
    for data in [
        {"name": "张三", "gender": "男", "dateBirth": "2000-01-15", "idcardNumber": "110101200001151234", 
         "ethnicity": "汉族", "hometown": "北京", "homeAddress": "北京市朝阳区", 
         "contactNumber": "13800138001", "email": "zhangsan@example.com"},
        {"name": "李四", "gender": "女", "dateBirth": "2001-05-20", "idcardNumber": "120101200105205678", 
         "ethnicity": "汉族", "hometown": "天津", "homeAddress": "天津市和平区", 
         "contactNumber": "13800138002", "email": "lisi@example.com"},
        {"name": "王五", "gender": "男", "dateBirth": "2000-09-10", "idcardNumber": "130101200009109012", 
         "ethnicity": "回族", "hometown": "河北", "homeAddress": "石家庄市桥西区", 
         "contactNumber": "13800138003", "email": "wangwu@example.com"}
    ]:
        post(f"{BASE_URL}/air/studentsaf", data)

    print("\n=== 学习情况模块 (/air/academicrecordsac) ===")
    for data in [
        {"studentName": "张三", "subject": "高等数学", "grade": "95", "gpa": "4.5", "rank": 1, "credits": 4},
        {"studentName": "李四", "subject": "大学英语", "grade": "88", "gpa": "3.7", "rank": 5, "credits": 3},
        {"studentName": "王五", "subject": "计算机基础", "grade": "92", "gpa": "4.2", "rank": 2, "credits": 3}
    ]:
        post(f"{BASE_URL}/air/academicrecordsac", data)

    print("\n=== 学籍调动模块 (/air/xuejiaa) ===")
    for data in [
        {"studentName": "张三", "gradeClass": "2020级计算机一班", "admissionDate": "2020-09-01", 
         "academicSystem": "4年", "department": "信息学院", "major": "计算机科学"},
        {"studentName": "李四", "gradeClass": "2021级英语一班", "admissionDate": "2021-09-01", 
         "academicSystem": "4年", "department": "外国语学院", "major": "英语"},
        {"studentName": "王五", "gradeClass": "2020级数学一班", "admissionDate": "2020-09-01", 
         "academicSystem": "4年", "department": "数学学院", "major": "应用数学"}
    ]:
        post(f"{BASE_URL}/air/xuejiaa", data)

    print("\n=== 奖惩通告模块 (/air/awardsandpenaltiesad) ===")
    for data in [
        {"type": "荣誉奖励", "description": "张三同学获得校级奖学金"},
        {"type": "违纪处罚", "description": "赵六同学因迟到早退受到警告处分"},
        {"type": "荣誉奖励", "description": "李四同学获得优秀学生称号"}
    ]:
        post(f"{BASE_URL}/air/awardsandpenaltiesad", data)

    print("\n=== 个人违纪处分模块 (/air/recordsad) ===")
    for data in [
        {"studentName": "赵六", "recordDate": "2024-03-15", "behavior": "迟到早退", 
         "location": "教学楼", "punishment": "警告", "responsiblePerson": "班主任", "result": "已处理"},
        {"studentName": "孙七", "recordDate": "2024-04-20", "behavior": "宿舍违规用电", 
         "location": "宿舍", "punishment": "通报批评", "responsiblePerson": "宿管", "result": "已处理"},
        {"studentName": "周八", "recordDate": "2024-05-10", "behavior": "考试作弊", 
         "location": "考场", "punishment": "记过", "responsiblePerson": "监考老师", "result": "已处理"}
    ]:
        post(f"{BASE_URL}/air/recordsad", data)

    print("\n=== 学籍情况模块 (/air/enrollmentae) ===")
    for data in [
        {"studentName": "张三", "gradeClass": "2020级计算机一班", "admissionDate": "2020-09-01", 
         "academicSystem": "4年", "department": "信息学院", "major": "计算机科学"},
        {"studentName": "李四", "gradeClass": "2021级英语一班", "admissionDate": "2021-09-01", 
         "academicSystem": "4年", "department": "外国语学院", "major": "英语"},
        {"studentName": "王五", "gradeClass": "2020级数学一班", "admissionDate": "2020-09-01", 
         "academicSystem": "4年", "department": "数学学院", "major": "应用数学"}
    ]:
        post(f"{BASE_URL}/air/enrollmentae", data)

    print("\n=== 档案查询模块 (/air/records) ===")
    for data in [
        {"name": "张三", "gender": "男", "dateOfBirth": "2000-01-15", "address": "北京市朝阳区", 
         "phoneNumber": "13800138001", "email": "zhangsan@example.com", "guardianName": "张父", 
         "guardianPhone": "13900139001", "admissionDate": "2020-09-01", "graduationDate": "2024-06-30",
         "aclass": "2020级计算机一班", "major": "计算机科学", "previousSchool": "北京一中", "academicYear": 2020},
        {"name": "李四", "gender": "女", "dateOfBirth": "2001-05-20", "address": "天津市和平区", 
         "phoneNumber": "13800138002", "email": "lisi@example.com", "guardianName": "李母", 
         "guardianPhone": "13900139002", "admissionDate": "2021-09-01", "graduationDate": "2025-06-30",
         "aclass": "2021级英语一班", "major": "英语", "previousSchool": "天津二中", "academicYear": 2021},
        {"name": "王五", "gender": "男", "dateOfBirth": "2000-09-10", "address": "石家庄市桥西区", 
         "phoneNumber": "13800138003", "email": "wangwu@example.com", "guardianName": "王父", 
         "guardianPhone": "13900139003", "admissionDate": "2020-09-01", "graduationDate": "2024-06-30",
         "aclass": "2020级数学一班", "major": "应用数学", "previousSchool": "石家庄三中", "academicYear": 2020}
    ]:
        post(f"{BASE_URL}/air/records", data)

    print("\n=== 宿舍信息模块 (/air/informationgc) ===")
    for data in [
        {"userId": "张三", "dormitoryName": "1号楼101", "building": "1号楼", "floor": 1, "studentName": "张三"},
        {"userId": "李四", "dormitoryName": "1号楼102", "building": "1号楼", "floor": 1, "studentName": "李四"},
        {"userId": "王五", "dormitoryName": "2号楼201", "building": "2号楼", "floor": 2, "studentName": "王五"}
    ]:
        post(f"{BASE_URL}/air/informationgc", data)

    print("\n=== 卫生检查通知模块 (/air/noticegl) ===")
    for data in [
        {"inspectionDate": "2024-06-01", "remarks": "期末卫生检查"},
        {"inspectionDate": "2024-06-15", "remarks": "端午节前卫生检查"},
        {"inspectionDate": "2024-07-01", "remarks": "暑假前卫生检查"}
    ]:
        post(f"{BASE_URL}/air/noticegl", data)

    print("\n=== 网络故障保修模块 (/air/applicationgh) ===")
    for data in [
        {"dormitoryName": "1号楼101", "reportDate": "2024-05-20", "reportDescription": "网络连接不稳定"},
        {"dormitoryName": "1号楼102", "reportDate": "2024-05-25", "reportDescription": "无法连接网络"},
        {"dormitoryName": "2号楼201", "reportDate": "2024-06-01", "reportDescription": "网速太慢"}
    ]:
        post(f"{BASE_URL}/air/applicationgh", data)

    print("\n=== 宿舍违纪模块 (/air/violationgy) ===")
    for data in [
        {"userId": "赵六", "studentName": "赵六", "violationDate": "2024-05-10", "description": "夜间晚归"},
        {"userId": "孙七", "studentName": "孙七", "violationDate": "2024-05-15", "description": "宿舍卫生不合格"},
        {"userId": "周八", "studentName": "周八", "violationDate": "2024-05-20", "description": "使用违规电器"}
    ]:
        post(f"{BASE_URL}/air/violationgy", data)

    print("\n=== 宿舍报修模块 (/air/maintenancegd) ===")
    for data in [
        {"dormitoryName": "1号楼101", "reportDate": "2024-05-18", "reportDescription": "水龙头漏水"},
        {"dormitoryName": "1号楼102", "reportDate": "2024-05-22", "reportDescription": "空调不制冷"},
        {"dormitoryName": "2号楼201", "reportDate": "2024-05-28", "reportDescription": "门锁损坏"}
    ]:
        post(f"{BASE_URL}/air/maintenancegd", data)

    print("\n=== 假期留校申请模块 (/air/applicationga) ===")
    for data in [
        {"studentName": "张三", "startDate": "2024-07-01", "endDate": "2024-08-31", "reason": "暑期实习"},
        {"studentName": "李四", "startDate": "2024-07-01", "endDate": "2024-07-15", "reason": "参加培训"},
        {"studentName": "王五", "startDate": "2024-07-01", "endDate": "2024-08-15", "reason": "准备考研"}
    ]:
        post(f"{BASE_URL}/air/applicationga", data)

    print("\n=== 课程考勤模块 (/air/attendancefa) ===")
    for data in [
        {"courseName": "高等数学", "studentName": "张三", "attendanceStatus": "2024-06-01", "salary": 1, 
         "gradeName": "2020级计算机一班", "xueyuan": "信息学院"},
        {"courseName": "大学英语", "studentName": "李四", "attendanceStatus": "2024-06-02", "salary": 1, 
         "gradeName": "2021级英语一班", "xueyuan": "外国语学院"},
        {"courseName": "计算机基础", "studentName": "王五", "attendanceStatus": "2024-06-03", "salary": 1, 
         "gradeName": "2020级数学一班", "xueyuan": "数学学院"}
    ]:
        post(f"{BASE_URL}/air/attendancefa", data)

    print("\n=== 课程信息模块 (/air/typefs) ===")
    for data in [
        {"courseName": "高等数学", "studentName": "张三", "attendanceStatus": "2024-06-01", 
         "gradeName": "2020级计算机一班", "xueyuan": "信息学院", "nianji": "2020级"},
        {"courseName": "大学英语", "studentName": "李四", "attendanceStatus": "2024-06-02", 
         "gradeName": "2021级英语一班", "xueyuan": "外国语学院", "nianji": "2021级"},
        {"courseName": "计算机基础", "studentName": "王五", "attendanceStatus": "2024-06-03", 
         "gradeName": "2020级数学一班", "xueyuan": "数学学院", "nianji": "2020级"}
    ]:
        post(f"{BASE_URL}/air/typefs", data)

    print("\n=== 数据集成模块 (/air/integrationfg) ===")
    for data in [
        {"ethnicity": 1, "nnt": 30, "result": 90, "elective": 5, "gradeName": "2020级计算机一班", "xueyuan": "信息学院"},
        {"ethnicity": 2, "nnt": 25, "result": 85, "elective": 4, "gradeName": "2021级英语一班", "xueyuan": "外国语学院"},
        {"ethnicity": 1, "nnt": 28, "result": 88, "elective": 6, "gradeName": "2020级数学一班", "xueyuan": "数学学院"}
    ]:
        post(f"{BASE_URL}/air/integrationfg", data)

    print("\n=== 学员成绩模块 (/air/electivefd) ===")
    for data in [
        {"liberal": 20, "major": 30, "elective": 10, "gradeName": "2020级计算机一班"},
        {"liberal": 18, "major": 32, "elective": 8, "gradeName": "2021级英语一班"},
        {"liberal": 22, "major": 28, "elective": 12, "gradeName": "2020级数学一班"}
    ]:
        post(f"{BASE_URL}/air/electivefd", data)

    print("\n=== 学校信息模块 (/air/schoolinformationdf) ===")
    for data in [
        {"studentTitle": "学校概况", "studentContent": "我校创建于1950年，是一所综合性大学", "studentName": "校园开放日活动"},
        {"studentTitle": "学校政策", "studentContent": "奖学金评定办法、助学金申请流程", "studentName": "迎新晚会"},
        {"studentTitle": "校园文化", "studentContent": "社团活动、体育赛事、学术讲座", "studentName": "运动会"}
    ]:
        post(f"{BASE_URL}/air/schoolinformationdf", data)

    print("\n=== 学生证办理模块 (/air/studentset) ===")
    for data in [
        {"userId": "张三", "name": "张三", "age": 24, "gender": 1, "dateOfBirth": "2000-01-15", 
         "address": "北京市朝阳区", "phone": "13800138001"},
        {"userId": "李四", "name": "李四", "age": 23, "gender": 2, "dateOfBirth": "2001-05-20", 
         "address": "天津市和平区", "phone": "13800138002"},
        {"userId": "王五", "name": "王五", "age": 24, "gender": 1, "dateOfBirth": "2000-09-10", 
         "address": "石家庄市桥西区", "phone": "13800138003"}
    ]:
        post(f"{BASE_URL}/air/studentset", data)

    print("\n=== 学员健康模块 (/air/studenthealther) ===")
    for data in [
        {"userId": "张三", "studentName": "张三", "medicalDate": "2024-03-01", "height": 175.5, "weight": 65.0, "otherHealthInfo": "身体健康"},
        {"userId": "李四", "studentName": "李四", "medicalDate": "2024-03-02", "height": 165.0, "weight": 55.0, "otherHealthInfo": "视力近视"},
        {"userId": "王五", "studentName": "王五", "medicalDate": "2024-03-03", "height": 180.0, "weight": 70.0, "otherHealthInfo": "身体健康"}
    ]:
        post(f"{BASE_URL}/air/studenthealther", data)

    print("\n=== 学员通报模块 (/air/studentdisciplineef) ===")
    for data in [
        {"userId": "赵六", "studentName": "赵六", "violationDate": "2024-04-01", "violationContent": "迟到早退", "disciplinaryAction": "警告"},
        {"userId": "孙七", "studentName": "孙七", "violationDate": "2024-04-10", "violationContent": "宿舍违规", "disciplinaryAction": "通报批评"},
        {"userId": "周八", "studentName": "周八", "violationDate": "2024-04-15", "violationContent": "考试作弊", "disciplinaryAction": "记过"}
    ]:
        post(f"{BASE_URL}/air/studentdisciplineef", data)

    print("\n=== 资助申请模块 (/air/scholarshipapplicationsec) ===")
    for data in [
        {"userId": "张三", "studentName": "张三", "applicationDate": "2024-05-01", "amount": 5000.00},
        {"userId": "李四", "studentName": "李四", "applicationDate": "2024-05-02", "amount": 3000.00},
        {"userId": "王五", "studentName": "王五", "applicationDate": "2024-05-03", "amount": 4000.00}
    ]:
        post(f"{BASE_URL}/air/scholarshipapplicationsec", data)

    print("\n=== 学员奖惩模块 (/air/rewardspunishmentseb) ===")
    for data in [
        {"studentName": "张三", "type": "奖励", "date": "2024-06-01", "reason": "获得奖学金"},
        {"studentName": "赵六", "type": "惩罚", "date": "2024-04-01", "reason": "迟到早退"},
        {"studentName": "李四", "type": "奖励", "date": "2024-06-05", "reason": "优秀学生"}
    ]:
        post(f"{BASE_URL}/air/rewardspunishmentseb", data)

    print("\n=== 学籍成绩模块 (/air/academicrecordsea) ===")
    for data in [
        {"userId": "张三", "studentName": "张三", "courseName": "高等数学", "grade": 95.00, "classRank": 1, "gpa": 4.5, "name": "张三", "aclass": "2020级计算机一班"},
        {"userId": "李四", "studentName": "李四", "courseName": "大学英语", "grade": 88.00, "classRank": 5, "gpa": 3.7, "name": "李四", "aclass": "2021级英语一班"},
        {"userId": "王五", "studentName": "王五", "courseName": "计算机基础", "grade": 92.00, "classRank": 2, "gpa": 4.2, "name": "王五", "aclass": "2020级数学一班"}
    ]:
        post(f"{BASE_URL}/air/academicrecordsea", data)

    print("\n=== 准毕业生管理模块 (/air/managementpe) ===")
    for data in [
        {"name": "张三", "studentNumber": "2020001", "major": "计算机科学", "enrollmentDate": "2020-09-01", 
         "graduationDate": "2024-06-30", "thesisTitle": "人工智能应用研究", "supervisor": "李教授", 
         "gpa": 3.8, "certificateNumber": "2024001"},
        {"name": "李四", "studentNumber": "2021001", "major": "英语", "enrollmentDate": "2021-09-01", 
         "graduationDate": "2025-06-30", "thesisTitle": "英美文学研究", "supervisor": "王教授", 
         "gpa": 3.9, "certificateNumber": "2025001"},
        {"name": "王五", "studentNumber": "2020002", "major": "应用数学", "enrollmentDate": "2020-09-01", 
         "graduationDate": "2024-06-30", "thesisTitle": "数据分析方法", "supervisor": "张教授", 
         "gpa": 3.7, "certificateNumber": "2024002"}
    ]:
        post(f"{BASE_URL}/air/managementpe", data)

    print("\n=== 离校注意事项公告模块 (/air/departurenotices) ===")
    for data in [
        {"title": "毕业离校注意事项", "content": "请毕业生按时办理离校手续，归还图书，结清费用", "publishDate": "2024-06-01"},
        {"title": "宿舍退宿通知", "content": "毕业生需在6月30日前完成宿舍退宿", "publishDate": "2024-06-10"},
        {"title": "档案转移说明", "content": "毕业后档案将根据就业情况转移", "publishDate": "2024-06-15"}
    ]:
        post(f"{BASE_URL}/air/departurenotices", data)

    print("\n=== 离校申请模块 (/air/departureapplicationspa) ===")
    for data in [
        {"studentName": "张三", "applicationDate": "2024-06-10", "departureDate": "2024-06-25", "reason": "回家就业"},
        {"studentName": "王五", "applicationDate": "2024-06-12", "departureDate": "2024-06-28", "reason": "外地工作"},
        {"studentName": "赵六", "applicationDate": "2024-06-15", "departureDate": "2024-06-30", "reason": "继续深造"}
    ]:
        post(f"{BASE_URL}/air/departureapplicationspa", data)

    print("\n\n所有模块数据插入完成！")

if __name__ == "__main__":
    main()