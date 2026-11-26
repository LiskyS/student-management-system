import zipfile
import os

jar_path = r'C:\Users\lenovo\Desktop\student-master\ruoyi-admin\target\ruoyi-admin.jar'
temp_dir = r'C:\Users\lenovo\Desktop\student-master\temp_jar'

os.makedirs(temp_dir, exist_ok=True)

with zipfile.ZipFile(jar_path, 'r') as z:
    z.extractall(temp_dir)
    print("已解压jar包")

mapper_path = os.path.join(temp_dir, 'BOOT-INF', 'lib', 'grade-3.8.5.jar')

inner_temp = os.path.join(temp_dir, 'inner')
os.makedirs(inner_temp, exist_ok=True)

with zipfile.ZipFile(mapper_path, 'r') as z:
    z.extractall(inner_temp)
    print("已解压grade-3.8.5.jar")

xml_path = os.path.join(inner_temp, 'mapper', 'air', 'LqAcademicrecordsMapper.xml')
with open(xml_path, 'r', encoding='utf-8') as f:
    content = f.read()

content = content.replace('rank, credits', '`rank`, credits')

with open(xml_path, 'w', encoding='utf-8') as f:
    f.write(content)
print("已修复Mapper XML中的rank字段")

with zipfile.ZipFile(mapper_path, 'w', zipfile.ZIP_STORED) as z:
    for root, dirs, files in os.walk(inner_temp):
        for file in files:
            file_path = os.path.join(root, file)
            arcname = os.path.relpath(file_path, inner_temp)
            z.write(file_path, arcname)
print("已重新打包grade-3.8.5.jar")

with zipfile.ZipFile(jar_path, 'w', zipfile.ZIP_STORED) as z:
    for root, dirs, files in os.walk(temp_dir):
        for file in files:
            file_path = os.path.join(root, file)
            arcname = os.path.relpath(file_path, temp_dir)
            z.write(file_path, arcname)
print("已重新打包ruoyi-admin.jar")

import shutil
shutil.rmtree(temp_dir)
print("清理临时文件完成")