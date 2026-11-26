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

def main():
    connection = create_connection()
    if not connection:
        return

    print("\n=== 查询最大menu_id ===")
    cursor = connection.cursor()
    cursor.execute("SELECT MAX(menu_id) FROM sys_menu")
    max_id = cursor.fetchone()[0]
    print(f"当前最大menu_id: {max_id}")
    cursor.close()

    start_id = max_id + 1

    menus = [
        (start_id, "学生管理系统", 0, 1, "/grade", "", "", 1, 0, "M", "0", "0", "", "#", "admin", None, "admin", None, None),
        (start_id+1, "学生信息管理", start_id, 1, "/lqStudents", "grade/lqStudents", "", 1, 0, "C", "0", "0", "lqStudents:list", "", "admin", None, "admin", None, None),
        (start_id+2, "新增", start_id+1, 1, "", "", "", 1, 0, "F", "0", "0", "lqStudents:add", "", "admin", None, "admin", None, None),
        (start_id+3, "修改", start_id+1, 2, "", "", "", 1, 0, "F", "0", "0", "lqStudents:edit", "", "admin", None, "admin", None, None),
        (start_id+4, "删除", start_id+1, 3, "", "", "", 1, 0, "F", "0", "0", "lqStudents:remove", "", "admin", None, "admin", None, None),
        (start_id+5, "查询", start_id+1, 4, "", "", "", 1, 0, "F", "0", "0", "lqStudents:query", "", "admin", None, "admin", None, None),
    ]

    print(f"\n=== 插入 {len(menus)} 条菜单记录 ===")
    cursor = connection.cursor()
    sql = """
        INSERT INTO sys_menu (menu_id, menu_name, parent_id, order_num, path, component, query, is_frame, 
            is_cache, menu_type, visible, status, perms, icon, create_by, create_time, update_by, update_time, remark)
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
    """
    try:
        cursor.executemany(sql, menus)
        connection.commit()
        print(f"成功插入 {cursor.rowcount} 条菜单记录")
    except Error as e:
        print(f"插入菜单失败: {e}")
        connection.rollback()
    finally:
        cursor.close()

    print("\n=== 为管理员角色分配权限 ===")
    cursor = connection.cursor()
    cursor.execute("SELECT role_id FROM sys_role WHERE role_key = 'admin'")
    role_id = cursor.fetchone()[0]
    print(f"管理员角色ID: {role_id}")
    
    cursor.execute(f"SELECT menu_id FROM sys_menu WHERE menu_name = '学生管理系统'")
    grade_menu_id = cursor.fetchone()[0]
    print(f"学生管理系统菜单ID: {grade_menu_id}")

    cursor.execute(f"SELECT menu_id FROM sys_menu WHERE parent_id >= {grade_menu_id}")
    menu_ids = cursor.fetchall()
    print(f"需要分配的菜单数量: {len(menu_ids)}")

    role_menus = [(role_id, mid[0]) for mid in menu_ids]
    sql = "INSERT INTO sys_role_menu (role_id, menu_id) VALUES (%s, %s)"
    try:
        cursor.executemany(sql, role_menus)
        connection.commit()
        print(f"成功为管理员角色分配 {cursor.rowcount} 条权限")
    except Error as e:
        print(f"分配权限失败: {e}")
        connection.rollback()
    finally:
        cursor.close()

    connection.close()
    print("\n权限配置完成！")

if __name__ == "__main__":
    main()
