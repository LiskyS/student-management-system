import pymysql
from pymysql import Error

def create_connection():
    connection = None
    try:
        connection = pymysql.connect(
            host='localhost',
            database='ry',
            user='root',
            password='123456',
            charset='utf8mb4'
        )
        if connection.open:
            print("成功连接到MySQL数据库")
    except Error as e:
        print(f"连接错误: {e}")
    return connection

def execute_sql(connection, sql):
    cursor = connection.cursor()
    try:
        cursor.execute(sql)
        connection.commit()
        print(f"SQL执行成功")
    except Error as e:
        print(f"SQL执行错误: {e}")
        connection.rollback()
    finally:
        cursor.close()

def main():
    connection = create_connection()
    if not connection:
        return

    tables = [
        """
        CREATE TABLE IF NOT EXISTS lq_students (
            student_id BIGINT AUTO_INCREMENT PRIMARY KEY COMMENT '学生ID',
            name VARCHAR(50) COMMENT '姓名',
            gender VARCHAR(10) COMMENT '性别',
            date_birth DATE COMMENT '出生日期',
            idcard_number VARCHAR(18) COMMENT '身份证号',
            ethnicity VARCHAR(50) COMMENT '民族',
            hometown VARCHAR(100) COMMENT '籍贯',
            home_address VARCHAR(200) COMMENT '家庭住址',
            contact_number VARCHAR(20) COMMENT '联系电话',
            email VARCHAR(100) COMMENT '电子邮箱',
            avatar VARCHAR(200) COMMENT '存照',
            user_id BIGINT COMMENT '用户id',
            create_by VARCHAR(64) COMMENT '创建者',
            create_time DATETIME COMMENT '创建时间',
            update_by VARCHAR(64) COMMENT '更新者',
            update_time DATETIME COMMENT '更新时间',
            remark VARCHAR(500) COMMENT '备注'
        ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='学生信息'
        """,
        """
        CREATE TABLE IF NOT EXISTS lq_academicrecords (
            student_id BIGINT AUTO_INCREMENT PRIMARY KEY COMMENT '学生ID',
            subject VARCHAR(100) COMMENT '学科',
            grade VARCHAR(20) COMMENT '成绩',
            gpa VARCHAR(20) COMMENT '绩点',
            `rank` BIGINT COMMENT '排名',
            credits BIGINT COMMENT '学分',
            user_id BIGINT COMMENT '用户id',
            student_name VARCHAR(50) COMMENT '学生姓名',
            create_by VARCHAR(64) COMMENT '创建者',
            create_time DATETIME COMMENT '创建时间',
            update_by VARCHAR(64) COMMENT '更新者',
            update_time DATETIME COMMENT '更新时间',
            remark VARCHAR(500) COMMENT '备注'
        ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='学习情况'
        """,
        """
        CREATE TABLE IF NOT EXISTS lq_xueji (
            id BIGINT AUTO_INCREMENT PRIMARY KEY COMMENT 'ID',
            grade_class VARCHAR(50) COMMENT '班级',
            admission_date DATE COMMENT '入学时间',
            academic_system VARCHAR(50) COMMENT '学制',
            department VARCHAR(100) COMMENT '所属院系',
            major VARCHAR(100) COMMENT '专业',
            student_name VARCHAR(50) COMMENT '学生姓名',
            user_id BIGINT COMMENT '用户id',
            create_by VARCHAR(64) COMMENT '创建者',
            create_time DATETIME COMMENT '创建时间',
            update_by VARCHAR(64) COMMENT '更新者',
            update_time DATETIME COMMENT '更新时间',
            remark VARCHAR(500) COMMENT '备注'
        ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='学籍调动'
        """,
        """
        CREATE TABLE IF NOT EXISTS lq_gerendangan (
            id BIGINT AUTO_INCREMENT PRIMARY KEY COMMENT 'ID',
            name VARCHAR(50) COMMENT '姓名',
            gender VARCHAR(10) COMMENT '性别',
            date_birth DATE COMMENT '出生日期',
            idcard_number VARCHAR(18) COMMENT '身份证号',
            home_address VARCHAR(200) COMMENT '家庭住址',
            contact_number VARCHAR(20) COMMENT '联系电话',
            email VARCHAR(100) COMMENT '电子邮箱',
            avatar VARCHAR(200) COMMENT '存照',
            academic_system VARCHAR(50) COMMENT '学制',
            department VARCHAR(100) COMMENT '所属院系',
            major VARCHAR(100) COMMENT '专业',
            type VARCHAR(50) COMMENT '是否存在违纪',
            subject VARCHAR(100) COMMENT '学科',
            grade VARCHAR(20) COMMENT '成绩',
            gpa VARCHAR(20) COMMENT '绩点',
            `rank` BIGINT COMMENT '排名',
            credits BIGINT COMMENT '学分',
            user_id BIGINT COMMENT '用户id',
            create_by VARCHAR(64) COMMENT '创建者',
            create_time DATETIME COMMENT '创建时间',
            update_by VARCHAR(64) COMMENT '更新者',
            update_time DATETIME COMMENT '更新时间',
            remark VARCHAR(500) COMMENT '备注'
        ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='学生档案维护'
        """,
        """
        CREATE TABLE IF NOT EXISTS lq_enrollment (
            student_id BIGINT AUTO_INCREMENT PRIMARY KEY COMMENT '学生ID',
            grade_class VARCHAR(50) COMMENT '班级',
            admission_date DATE COMMENT '入学时间',
            academic_system VARCHAR(50) COMMENT '学制',
            department VARCHAR(100) COMMENT '所属院系',
            major VARCHAR(100) COMMENT '专业',
            student_name VARCHAR(50) COMMENT '学生姓名',
            user_id BIGINT COMMENT '用户id',
            create_by VARCHAR(64) COMMENT '创建者',
            create_time DATETIME COMMENT '创建时间',
            update_by VARCHAR(64) COMMENT '更新者',
            update_time DATETIME COMMENT '更新时间',
            remark VARCHAR(500) COMMENT '备注'
        ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='学籍情况'
        """,
        """
        CREATE TABLE IF NOT EXISTS lq_disciplinary_records (
            record_id BIGINT AUTO_INCREMENT PRIMARY KEY COMMENT '记录ID',
            student_name VARCHAR(50) COMMENT '学生姓名',
            record_date DATE COMMENT '违纪日期',
            behavior VARCHAR(200) COMMENT '违纪行为',
            location VARCHAR(100) COMMENT '违纪地点',
            punishment VARCHAR(200) COMMENT '处罚措施',
            responsible_person VARCHAR(50) COMMENT '责任人',
            result VARCHAR(200) COMMENT '处理结果',
            user_id BIGINT COMMENT '用户id',
            create_by VARCHAR(64) COMMENT '创建者',
            create_time DATETIME COMMENT '创建时间',
            update_by VARCHAR(64) COMMENT '更新者',
            update_time DATETIME COMMENT '更新时间',
            remark VARCHAR(500) COMMENT '备注'
        ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='个人违纪处分'
        """,
        """
        CREATE TABLE IF NOT EXISTS lq_dery (
            id BIGINT AUTO_INCREMENT PRIMARY KEY COMMENT 'ID',
            grade_class VARCHAR(50) COMMENT '班级',
            admission_date DATE COMMENT '入学时间',
            academic_system VARCHAR(50) COMMENT '学制',
            department VARCHAR(100) COMMENT '所属院系',
            major VARCHAR(100) COMMENT '专业',
            student_name VARCHAR(50) COMMENT '学生姓名',
            ma_tr INT COMMENT '调动结果',
            user_id BIGINT COMMENT '用户id',
            create_by VARCHAR(64) COMMENT '创建者',
            create_time DATETIME COMMENT '创建时间',
            update_by VARCHAR(64) COMMENT '更新者',
            update_time DATETIME COMMENT '更新时间',
            remark VARCHAR(500) COMMENT '备注'
        ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='学籍调动结果'
        """,
        """
        CREATE TABLE IF NOT EXISTS lq_awardsandpenalties (
            student_id BIGINT AUTO_INCREMENT PRIMARY KEY COMMENT '学生ID',
            type VARCHAR(50) COMMENT '类型',
            description VARCHAR(500) COMMENT '处理方案',
            create_by VARCHAR(64) COMMENT '创建者',
            create_time DATETIME COMMENT '创建时间',
            update_by VARCHAR(64) COMMENT '更新者',
            update_time DATETIME COMMENT '更新时间',
            remark VARCHAR(500) COMMENT '备注'
        ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='奖惩通告'
        """,
        """
        CREATE TABLE IF NOT EXISTS student_records (
            student_id BIGINT AUTO_INCREMENT PRIMARY KEY COMMENT 'ID',
            name VARCHAR(50) COMMENT '姓名',
            gender VARCHAR(10) COMMENT '性别',
            date_of_birth DATE COMMENT '学生出生日期',
            address VARCHAR(200) COMMENT '学生地址',
            phone_number VARCHAR(20) COMMENT '学生联系电话',
            email VARCHAR(100) COMMENT '学生电子邮件地址',
            guardian_name VARCHAR(50) COMMENT '学生监护人姓名',
            guardian_phone VARCHAR(20) COMMENT '学生监护人联系电话',
            admission_date DATE COMMENT '入学日期',
            graduation_date DATE COMMENT '毕业日期',
            aclass VARCHAR(50) COMMENT '学生所属班级',
            major VARCHAR(100) COMMENT '学生所修专业',
            previous_school VARCHAR(100) COMMENT '先前就读学校',
            academic_year BIGINT COMMENT '学生所属学年',
            create_by VARCHAR(64) COMMENT '创建者',
            create_time DATETIME COMMENT '创建时间',
            update_by VARCHAR(64) COMMENT '更新者',
            update_time DATETIME COMMENT '更新时间',
            remark VARCHAR(500) COMMENT '备注'
        ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='档案查询'
        """,
        """
        CREATE TABLE IF NOT EXISTS ss_dormitory_information (
            dormitory_id BIGINT AUTO_INCREMENT PRIMARY KEY COMMENT '宿舍编号',
            dormitory_name VARCHAR(100) COMMENT '宿舍名称',
            building VARCHAR(50) COMMENT '楼栋',
            floor BIGINT COMMENT '楼层',
            student_name VARCHAR(50) COMMENT '学生姓名',
            user_id BIGINT COMMENT '用户id',
            create_by VARCHAR(64) COMMENT '创建者',
            create_time DATETIME COMMENT '创建时间',
            update_by VARCHAR(64) COMMENT '更新者',
            update_time DATETIME COMMENT '更新时间',
            remark VARCHAR(500) COMMENT '备注'
        ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='宿舍信息'
        """,
        """
        CREATE TABLE IF NOT EXISTS ss_sanitation_inspection_notice (
            inspection_id BIGINT AUTO_INCREMENT PRIMARY KEY COMMENT '通知编号',
            inspection_date DATE COMMENT '检查日期',
            remarks VARCHAR(500) COMMENT '备注',
            create_by VARCHAR(64) COMMENT '创建者',
            create_time DATETIME COMMENT '创建时间',
            update_by VARCHAR(64) COMMENT '更新者',
            update_time DATETIME COMMENT '更新时间',
            remark VARCHAR(500) COMMENT '备注'
        ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='卫生检查通知'
        """,
        """
        CREATE TABLE IF NOT EXISTS ss_network_fault_repair_application (
            application_id BIGINT AUTO_INCREMENT PRIMARY KEY COMMENT '申请编号',
            dormitory_name VARCHAR(100) COMMENT '宿舍名称',
            report_date DATE COMMENT '报修日期',
            report_description VARCHAR(500) COMMENT '报修描述',
            create_by VARCHAR(64) COMMENT '创建者',
            create_time DATETIME COMMENT '创建时间',
            update_by VARCHAR(64) COMMENT '更新者',
            update_time DATETIME COMMENT '更新时间',
            remark VARCHAR(500) COMMENT '备注'
        ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='网络故障保修'
        """,
        """
        CREATE TABLE IF NOT EXISTS ss_dormitory_violation (
            violation_id BIGINT AUTO_INCREMENT PRIMARY KEY COMMENT '违纪ID',
            student_name VARCHAR(50) COMMENT '学生姓名',
            violation_date DATE COMMENT '违纪日期',
            description VARCHAR(500) COMMENT '违纪描述',
            user_id BIGINT COMMENT '用户id',
            create_by VARCHAR(64) COMMENT '创建者',
            create_time DATETIME COMMENT '创建时间',
            update_by VARCHAR(64) COMMENT '更新者',
            update_time DATETIME COMMENT '更新时间',
            remark VARCHAR(500) COMMENT '备注'
        ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='宿舍违纪'
        """,
        """
        CREATE TABLE IF NOT EXISTS ss_dormitory_maintenance (
            maintenance_id BIGINT AUTO_INCREMENT PRIMARY KEY COMMENT '报修编号',
            dormitory_name VARCHAR(100) COMMENT '宿舍名称',
            report_date DATE COMMENT '报修日期',
            report_description VARCHAR(500) COMMENT '报修描述',
            create_by VARCHAR(64) COMMENT '创建者',
            create_time DATETIME COMMENT '创建时间',
            update_by VARCHAR(64) COMMENT '更新者',
            update_time DATETIME COMMENT '更新时间',
            remark VARCHAR(500) COMMENT '备注'
        ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='宿舍报修'
        """,
        """
        CREATE TABLE IF NOT EXISTS ss_campus_stay_application (
            application_id BIGINT AUTO_INCREMENT PRIMARY KEY COMMENT '申请编号',
            student_id BIGINT COMMENT '学号',
            start_date DATE COMMENT '开始日期',
            end_date DATE COMMENT '结束日期',
            reason VARCHAR(500) COMMENT '申请原因',
            user_id BIGINT COMMENT '用户id',
            create_by VARCHAR(64) COMMENT '创建者',
            create_time DATETIME COMMENT '创建时间',
            update_by VARCHAR(64) COMMENT '更新者',
            update_time DATETIME COMMENT '更新时间',
            remark VARCHAR(500) COMMENT '备注'
        ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='假期留校申请'
        """,
        """
        CREATE TABLE IF NOT EXISTS ss_campus_stay_application_type (
            id BIGINT AUTO_INCREMENT PRIMARY KEY COMMENT 'ID',
            student_id BIGINT COMMENT '学生编号',
            start_date DATE COMMENT '开始日期',
            end_date DATE COMMENT '结束日期',
            reason VARCHAR(500) COMMENT '申请原因',
            status INT COMMENT '申请结果',
            user_id BIGINT COMMENT '用户id',
            create_by VARCHAR(64) COMMENT '创建者',
            create_time DATETIME COMMENT '创建时间',
            update_by VARCHAR(64) COMMENT '更新者',
            update_time DATETIME COMMENT '更新时间',
            remark VARCHAR(500) COMMENT '备注'
        ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='假期留校申请反馈'
        """,
        """
        CREATE TABLE IF NOT EXISTS ss_dormitory_maintenance_woif (
            id BIGINT AUTO_INCREMENT PRIMARY KEY COMMENT 'ID',
            dormitory_name VARCHAR(100) COMMENT '宿舍名称',
            report_date DATE COMMENT '报修日期',
            report_description VARCHAR(500) COMMENT '报修描述',
            status INT COMMENT '处理状态',
            status_typeop VARCHAR(50) COMMENT '审核',
            create_by VARCHAR(64) COMMENT '创建者',
            create_time DATETIME COMMENT '创建时间',
            update_by VARCHAR(64) COMMENT '更新者',
            update_time DATETIME COMMENT '更新时间',
            remark VARCHAR(500) COMMENT '备注'
        ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='宿舍报修反馈'
        """,
        """
        CREATE TABLE IF NOT EXISTS ss_network_fault_repair_application_demo (
            id BIGINT AUTO_INCREMENT PRIMARY KEY COMMENT 'ID',
            dormitory_name VARCHAR(100) COMMENT '宿舍名称',
            report_date DATE COMMENT '报修日期',
            report_description VARCHAR(500) COMMENT '报修描述',
            status INT COMMENT '处理状态',
            create_by VARCHAR(64) COMMENT '创建者',
            create_time DATETIME COMMENT '创建时间',
            update_by VARCHAR(64) COMMENT '更新者',
            update_time DATETIME COMMENT '更新时间',
            remark VARCHAR(500) COMMENT '备注'
        ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='网络故障保修反馈'
        """,
        """
        CREATE TABLE IF NOT EXISTS per_attendance (
            id BIGINT AUTO_INCREMENT PRIMARY KEY COMMENT 'ID',
            course_name VARCHAR(100) COMMENT '课程',
            student_name VARCHAR(50) COMMENT '学员姓名',
            attendance_status DATE COMMENT '上课日期',
            salary INT COMMENT '考勤',
            grade_name VARCHAR(50) COMMENT '班级',
            xueyuan VARCHAR(100) COMMENT '学院',
            user_id BIGINT COMMENT '用户id',
            create_by VARCHAR(64) COMMENT '创建者',
            create_time DATETIME COMMENT '创建时间',
            update_by VARCHAR(64) COMMENT '更新者',
            update_time DATETIME COMMENT '更新时间',
            remark VARCHAR(500) COMMENT '备注'
        ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='课程考勤'
        """,
        """
        CREATE TABLE IF NOT EXISTS per_attendance_type (
            id BIGINT AUTO_INCREMENT PRIMARY KEY COMMENT 'ID',
            course_name VARCHAR(100) COMMENT '课程',
            student_name VARCHAR(50) COMMENT '学员姓名',
            attendance_status DATE COMMENT '上课日期',
            grade_name VARCHAR(50) COMMENT '班级',
            xueyuan VARCHAR(100) COMMENT '学院',
            nianji VARCHAR(50) COMMENT '年级',
            user_id BIGINT COMMENT '用户id',
            create_by VARCHAR(64) COMMENT '创建者',
            create_time DATETIME COMMENT '创建时间',
            update_by VARCHAR(64) COMMENT '更新者',
            update_time DATETIME COMMENT '更新时间',
            remark VARCHAR(500) COMMENT '备注'
        ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='课程信息'
        """,
        """
        CREATE TABLE IF NOT EXISTS per_integration (
            id BIGINT AUTO_INCREMENT PRIMARY KEY COMMENT 'ID',
            ethnicity BIGINT COMMENT '民族',
            nnt BIGINT COMMENT '人数',
            result BIGINT COMMENT '成绩',
            elective BIGINT COMMENT '课程',
            grade_name VARCHAR(50) COMMENT '班级',
            xueyuan VARCHAR(100) COMMENT '学院',
            create_by VARCHAR(64) COMMENT '创建者',
            create_time DATETIME COMMENT '创建时间',
            update_by VARCHAR(64) COMMENT '更新者',
            update_time DATETIME COMMENT '更新时间',
            remark VARCHAR(500) COMMENT '备注'
        ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='数据集成'
        """,
        """
        CREATE TABLE IF NOT EXISTS per_elective (
            id BIGINT AUTO_INCREMENT PRIMARY KEY COMMENT 'ID',
            liberal BIGINT COMMENT '通识教育',
            major BIGINT COMMENT '专业必修',
            elective BIGINT COMMENT '选修课程',
            grade_name VARCHAR(50) COMMENT '班级',
            create_by VARCHAR(64) COMMENT '创建者',
            create_time DATETIME COMMENT '创建时间',
            update_by VARCHAR(64) COMMENT '更新者',
            update_time DATETIME COMMENT '更新时间',
            remark VARCHAR(500) COMMENT '备注'
        ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='学员成绩'
        """,
        """
        CREATE TABLE IF NOT EXISTS yx_registration (
            registration_id BIGINT AUTO_INCREMENT PRIMARY KEY COMMENT '预报到登记ID',
            student_name VARCHAR(50) COMMENT '学生姓名',
            train_number VARCHAR(50) COMMENT '车次',
            flight_number VARCHAR(50) COMMENT '航班号',
            arrival_time DATE COMMENT '到达时间',
            pickup_location VARCHAR(100) COMMENT '接站地点',
            approval_status VARCHAR(50) COMMENT '审核结果',
            user_id BIGINT COMMENT '用户id',
            create_by VARCHAR(64) COMMENT '创建者',
            create_time DATETIME COMMENT '创建时间',
            update_by VARCHAR(64) COMMENT '更新者',
            update_time DATETIME COMMENT '更新时间',
            remark VARCHAR(500) COMMENT '备注'
        ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='预报到登记反馈'
        """,
        """
        CREATE TABLE IF NOT EXISTS yx_registration_opgh (
            id BIGINT AUTO_INCREMENT PRIMARY KEY COMMENT 'ID',
            student_name VARCHAR(50) COMMENT '学生姓名',
            train_number VARCHAR(50) COMMENT '车次',
            flight_number VARCHAR(50) COMMENT '航班号',
            arrival_time DATE COMMENT '到达时间',
            pickup_location VARCHAR(100) COMMENT '接站地点',
            user_id BIGINT COMMENT '用户id',
            create_by VARCHAR(64) COMMENT '创建者',
            create_time DATETIME COMMENT '创建时间',
            update_by VARCHAR(64) COMMENT '更新者',
            update_time DATETIME COMMENT '更新时间',
            remark VARCHAR(500) COMMENT '备注'
        ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='预报到登记'
        """,
        """
        CREATE TABLE IF NOT EXISTS yx_transportationstorage (
            transportation_storage_id BIGINT AUTO_INCREMENT PRIMARY KEY COMMENT '接送与寄存ID',
            student_name VARCHAR(50) COMMENT '学生姓名',
            service_type VARCHAR(50) COMMENT '服务类型',
            service_time DATE COMMENT '服务时间',
            service_location VARCHAR(100) COMMENT '服务地点',
            user_id BIGINT COMMENT '用户id',
            create_by VARCHAR(64) COMMENT '创建者',
            create_time DATETIME COMMENT '创建时间',
            update_by VARCHAR(64) COMMENT '更新者',
            update_time DATETIME COMMENT '更新时间',
            remark VARCHAR(500) COMMENT '备注'
        ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='接送与寄存'
        """,
        """
        CREATE TABLE IF NOT EXISTS yx_schoolinformation (
            information_id BIGINT AUTO_INCREMENT PRIMARY KEY COMMENT '信息ID',
            student_title VARCHAR(200) COMMENT '学校概况',
            student_content TEXT COMMENT '学校政策',
            student_name VARCHAR(200) COMMENT '学校活动',
            create_by VARCHAR(64) COMMENT '创建者',
            create_time DATETIME COMMENT '创建时间',
            update_by VARCHAR(64) COMMENT '更新者',
            update_time DATETIME COMMENT '更新时间',
            remark VARCHAR(500) COMMENT '备注'
        ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='学校信息'
        """,
        """
        CREATE TABLE IF NOT EXISTS yx_op_registration_process (
            record_id BIGINT AUTO_INCREMENT PRIMARY KEY COMMENT '记录ID',
            name VARCHAR(50) COMMENT '学生姓名',
            student_number VARCHAR(50) COMMENT '学号',
            submission_time DATE COMMENT '提交时间',
            arrival_time DATE COMMENT '抵达时间',
            arrival_location VARCHAR(100) COMMENT '抵达地点',
            approval_status VARCHAR(50) COMMENT '审核状态',
            approver VARCHAR(50) COMMENT '审核人',
            user_id BIGINT COMMENT '用户id',
            create_by VARCHAR(64) COMMENT '创建者',
            create_time DATETIME COMMENT '创建时间',
            update_by VARCHAR(64) COMMENT '更新者',
            update_time DATETIME COMMENT '更新时间',
            remark VARCHAR(500) COMMENT '备注'
        ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='报到行政流程反馈'
        """,
        """
        CREATE TABLE IF NOT EXISTS yx_op_regis (
            id BIGINT AUTO_INCREMENT PRIMARY KEY COMMENT 'ID',
            name VARCHAR(50) COMMENT '学生姓名',
            student_number VARCHAR(50) COMMENT '学号',
            submission_time DATE COMMENT '提交时间',
            arrival_time DATE COMMENT '抵达时间',
            arrival_location VARCHAR(100) COMMENT '抵达地点',
            user_id BIGINT COMMENT '用户id',
            create_by VARCHAR(64) COMMENT '创建者',
            create_time DATETIME COMMENT '创建时间',
            update_by VARCHAR(64) COMMENT '更新者',
            update_time DATETIME COMMENT '更新时间',
            remark VARCHAR(500) COMMENT '备注'
        ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='行政报到'
        """,
        """
        CREATE TABLE IF NOT EXISTS yx_op_onsite_reception (
            record_id BIGINT AUTO_INCREMENT PRIMARY KEY COMMENT '记录ID',
            student_name VARCHAR(50) COMMENT '学生姓名',
            receptionist VARCHAR(50) COMMENT '接待人员',
            reception_date DATE COMMENT '接待日期',
            reception_time DATE COMMENT '接待时间',
            issue_description VARCHAR(500) COMMENT '问题描述',
            reception_remarks VARCHAR(500) COMMENT '接待备注',
            user_id BIGINT COMMENT '用户id',
            create_by VARCHAR(64) COMMENT '创建者',
            create_time DATETIME COMMENT '创建时间',
            update_by VARCHAR(64) COMMENT '更新者',
            update_time DATETIME COMMENT '更新时间',
            remark VARCHAR(500) COMMENT '备注'
        ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='现场接待数据'
        """,
        """
        CREATE TABLE IF NOT EXISTS gz_students (
            student_id BIGINT AUTO_INCREMENT PRIMARY KEY COMMENT '学生ID',
            name VARCHAR(50) COMMENT '姓名',
            age BIGINT COMMENT '年龄',
            gender INT COMMENT '性别',
            date_of_birth DATE COMMENT '出生日期',
            address VARCHAR(200) COMMENT '联系地址',
            phone VARCHAR(20) COMMENT '联系电话',
            user_id BIGINT COMMENT '用户id',
            create_by VARCHAR(64) COMMENT '创建者',
            create_time DATETIME COMMENT '创建时间',
            update_by VARCHAR(64) COMMENT '更新者',
            update_time DATETIME COMMENT '更新时间',
            remark VARCHAR(500) COMMENT '备注'
        ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='学生证办理'
        """,
        """
        CREATE TABLE IF NOT EXISTS gz_studenthealth (
            record_id BIGINT AUTO_INCREMENT PRIMARY KEY COMMENT '记录ID',
            student_name VARCHAR(50) COMMENT '学生姓名',
            medical_date DATE COMMENT '体检日期',
            height DECIMAL(5,2) COMMENT '身高',
            weight DECIMAL(5,2) COMMENT '体重',
            other_health_info VARCHAR(500) COMMENT '其他健康信息',
            user_id BIGINT COMMENT '用户id',
            create_by VARCHAR(64) COMMENT '创建者',
            create_time DATETIME COMMENT '创建时间',
            update_by VARCHAR(64) COMMENT '更新者',
            update_time DATETIME COMMENT '更新时间',
            remark VARCHAR(500) COMMENT '备注'
        ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='学员健康'
        """,
        """
        CREATE TABLE IF NOT EXISTS gz_studentdiscipline (
            record_id BIGINT AUTO_INCREMENT PRIMARY KEY COMMENT '记录ID',
            student_name VARCHAR(50) COMMENT '学生姓名',
            violation_date DATE COMMENT '违纪日期',
            violation_content VARCHAR(500) COMMENT '违纪内容',
            disciplinary_action VARCHAR(200) COMMENT '处分措施',
            user_id BIGINT COMMENT '用户id',
            create_by VARCHAR(64) COMMENT '创建者',
            create_time DATETIME COMMENT '创建时间',
            update_by VARCHAR(64) COMMENT '更新者',
            update_time DATETIME COMMENT '更新时间',
            remark VARCHAR(500) COMMENT '备注'
        ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='学员通报'
        """,
        """
        CREATE TABLE IF NOT EXISTS gz_scholarshipapplications (
            application_id BIGINT AUTO_INCREMENT PRIMARY KEY COMMENT '申请ID',
            student_name VARCHAR(50) COMMENT '学生姓名',
            application_date DATE COMMENT '申请日期',
            amount DECIMAL(10,2) COMMENT '申请金额',
            user_id BIGINT COMMENT '用户id',
            create_by VARCHAR(64) COMMENT '创建者',
            create_time DATETIME COMMENT '创建时间',
            update_by VARCHAR(64) COMMENT '更新者',
            update_time DATETIME COMMENT '更新时间',
            remark VARCHAR(500) COMMENT '备注'
        ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='资助申请'
        """,
        """
        CREATE TABLE IF NOT EXISTS gz_scholarshipapplications_iohjk (
            id BIGINT AUTO_INCREMENT PRIMARY KEY COMMENT 'ID',
            student_name VARCHAR(50) COMMENT '学生姓名',
            application_date DATE COMMENT '申请日期',
            amount DECIMAL(10,2) COMMENT '申请金额',
            status INT COMMENT '审批状态',
            user_id BIGINT COMMENT '用户id',
            create_by VARCHAR(64) COMMENT '创建者',
            create_time DATETIME COMMENT '创建时间',
            update_by VARCHAR(64) COMMENT '更新者',
            update_time DATETIME COMMENT '更新时间',
            remark VARCHAR(500) COMMENT '备注'
        ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='资助申请结果'
        """,
        """
        CREATE TABLE IF NOT EXISTS gz_rewardspunishments (
            record_id BIGINT AUTO_INCREMENT PRIMARY KEY COMMENT '记录ID',
            student_name VARCHAR(50) COMMENT '学生姓名',
            type VARCHAR(50) COMMENT '奖惩类型',
            date DATE COMMENT '奖惩日期',
            reason VARCHAR(500) COMMENT '奖惩原因',
            user_id BIGINT COMMENT '用户id',
            create_by VARCHAR(64) COMMENT '创建者',
            create_time DATETIME COMMENT '创建时间',
            update_by VARCHAR(64) COMMENT '更新者',
            update_time DATETIME COMMENT '更新时间',
            remark VARCHAR(500) COMMENT '备注'
        ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='学员奖惩'
        """,
        """
        CREATE TABLE IF NOT EXISTS gz_academicrecords (
            record_id BIGINT AUTO_INCREMENT PRIMARY KEY COMMENT '记录ID',
            student_name VARCHAR(50) COMMENT '学生姓名',
            course_name VARCHAR(100) COMMENT '课程姓名',
            grade DECIMAL(5,2) COMMENT '成绩',
            class_rank BIGINT COMMENT '班级排名',
            gpa DECIMAL(3,2) COMMENT '绩点',
            name VARCHAR(50) COMMENT '姓名',
            aclass VARCHAR(50) COMMENT '班级',
            user_id BIGINT COMMENT '用户id',
            create_by VARCHAR(64) COMMENT '创建者',
            create_time DATETIME COMMENT '创建时间',
            update_by VARCHAR(64) COMMENT '更新者',
            update_time DATETIME COMMENT '更新时间',
            remark VARCHAR(500) COMMENT '备注'
        ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='学籍成绩'
        """,
        """
        CREATE TABLE IF NOT EXISTS lixiao_graduate_management (
            student_id BIGINT AUTO_INCREMENT PRIMARY KEY COMMENT '学生ID',
            name VARCHAR(50) COMMENT '姓名',
            student_number VARCHAR(50) COMMENT '学号',
            major VARCHAR(100) COMMENT '专业',
            enrollment_date DATE COMMENT '入学日期',
            graduation_date DATE COMMENT '毕业日期',
            thesis_title VARCHAR(200) COMMENT '毕业论文题目',
            supervisor VARCHAR(50) COMMENT '指导教师',
            gpa DECIMAL(3,2) COMMENT '毕业成绩',
            certificate_number VARCHAR(50) COMMENT '毕业证书号码',
            user_id BIGINT COMMENT '用户id',
            create_by VARCHAR(64) COMMENT '创建者',
            create_time DATETIME COMMENT '创建时间',
            update_by VARCHAR(64) COMMENT '更新者',
            update_time DATETIME COMMENT '更新时间',
            remark VARCHAR(500) COMMENT '备注'
        ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='准毕业生管理数据'
        """,
        """
        CREATE TABLE IF NOT EXISTS lixiao_departurenotices (
            notice_id BIGINT AUTO_INCREMENT PRIMARY KEY COMMENT '公告ID',
            title VARCHAR(200) COMMENT '标题',
            content TEXT COMMENT '内容',
            publish_date DATE COMMENT '发布日期',
            create_by VARCHAR(64) COMMENT '创建者',
            create_time DATETIME COMMENT '创建时间',
            update_by VARCHAR(64) COMMENT '更新者',
            update_time DATETIME COMMENT '更新时间',
            remark VARCHAR(500) COMMENT '备注'
        ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='离校注意事项公告'
        """,
        """
        CREATE TABLE IF NOT EXISTS lixiao_departureapplications (
            application_id BIGINT AUTO_INCREMENT PRIMARY KEY COMMENT '申请ID',
            student_name VARCHAR(50) COMMENT '学生姓名',
            application_date DATE COMMENT '申请日期',
            departure_date DATE COMMENT '离校日期',
            reason VARCHAR(500) COMMENT '离校事由',
            user_id BIGINT COMMENT '用户id',
            create_by VARCHAR(64) COMMENT '创建者',
            create_time DATETIME COMMENT '创建时间',
            update_by VARCHAR(64) COMMENT '更新者',
            update_time DATETIME COMMENT '更新时间',
            remark VARCHAR(500) COMMENT '备注'
        ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='离校申请'
        """,
        """
        CREATE TABLE IF NOT EXISTS lixiao_departureapplications_ifop (
            id BIGINT AUTO_INCREMENT PRIMARY KEY COMMENT 'ID',
            student_name VARCHAR(50) COMMENT '学生姓名',
            application_date DATE COMMENT '申请日期',
            departure_date DATE COMMENT '离校日期',
            reason VARCHAR(500) COMMENT '离校事由',
            status VARCHAR(50) COMMENT '审核状态',
            user_id BIGINT COMMENT '用户id',
            status_sjfh VARCHAR(50) COMMENT '审核结果',
            create_by VARCHAR(64) COMMENT '创建者',
            create_time DATETIME COMMENT '创建时间',
            update_by VARCHAR(64) COMMENT '更新者',
            update_time DATETIME COMMENT '更新时间',
            remark VARCHAR(500) COMMENT '备注'
        ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='离校审核结果'
        """
    ]

    for i, sql in enumerate(tables):
        print(f"\n创建表 {i+1}/{len(tables)}...")
        execute_sql(connection, sql)

    connection.close()
    print("\n所有表创建完成！")

if __name__ == "__main__":
    main()
