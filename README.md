# Student Management System

> A student records and academic-affairs management system built on the RuoYi-Vue 3.8.5 scaffold, with a custom `grade` business module.

## 项目简介

本项目是在若依（RuoYi-Vue 3.8.5）脚手架基础上二次开发的学生信息管理系统，采用前后端分离架构：后端是 Java 多模块 Maven 工程，前端是 Vue 2 + Element UI 单页应用。

系统保留了若依自带的用户、角色、菜单、部门、岗位、字典、参数、通知公告、操作日志、代码生成与定时任务等基础能力，并新增独立的 `grade` 业务模块，覆盖学生档案、学籍与成绩、奖惩与资助、健康档案、学生工作、宿舍生活、迎新和离校等校园事务。

- 业务代码集中在 `grade` 模块，包名为 `com.grade.air`，接口统一以 `/air/**` 开头。
- 业务页面集中在 `ruoyi-ui/src/views/air/**`。
- `grade` 模块目前包含 40 个 Controller、40 个 Service、40 个 Mapper 和 40 个实体类，与 40 个前端页面、40 张业务表一一对应，均由若依代码生成器生成后整理而来。

## 技术栈

| 层次 | 技术 | 版本 |
|------|------|------|
| 后端语言 | Java | 1.8 |
| 基础框架 | Spring Boot | 2.5.14 |
| 权限认证 | Spring Security + JWT（jjwt） | jjwt 0.9.1 |
| 持久层 | MyBatis + PageHelper | PageHelper 1.4.6 |
| 数据库 | MySQL | 5.7 / 8.0 |
| 连接池 | Druid | 1.2.16 |
| 缓存 | Redis（Lettuce 客户端） | — |
| 定时任务 | Quartz | 随 Spring Boot 依赖管理 |
| 代码生成 | Velocity | 2.3 |
| 接口文档 | Springfox Swagger | 3.0.0 |
| Excel | Apache POI | 4.1.2 |
| 前端框架 | Vue | 2.6.12 |
| UI 组件库 | Element UI | 2.15.12 |
| 前端路由/状态 | Vue Router 3 / Vuex 3 | 3.4.9 / 3.6.0 |
| 图表 | ECharts | 5.4.0 |
| 构建 | Maven（后端）/ Vue CLI 4 + Webpack 4（前端） | — |

## 模块与目录结构

```
student-management-system/
├─ pom.xml                    # Maven 聚合工程（packaging=pom），统一版本与模块声明
├─ ruoyi-admin/               # 启动模块：Web 入口、控制器、application*.yml、打包配置
├─ ruoyi-common/              # 公共模块：通用返回、分页、注解、工具类、Excel、上传、异常
├─ ruoyi-framework/           # 框架模块：Security + JWT、Redis、Druid、AOP 日志、XSS、限流
├─ ruoyi-system/              # 系统模块：用户/角色/菜单/部门/岗位/字典/参数/公告/日志
├─ ruoyi-quartz/              # 定时任务模块：sys_job 调度与执行日志
├─ ruoyi-generator/           # 代码生成模块：读取表结构，按 Velocity 模板生成前后端代码
├─ grade/                     # 学生业务模块：com.grade.air，40 个 Controller/Mapper/实体
│  └─ src/main/
│     ├─ java/com/grade/air/{controller,domain,mapper,service,service/impl}
│     └─ resources/mapper/air/*.xml
├─ ruoyi-ui/                  # Vue 2 前端工程（视图在 src/views，业务页在 src/views/air）
├─ ry_20230801.sql            # 早期基础库导出：16 张 sys_* 表 + 基础数据（缺 sys_notice）
├─ business_tables.sql        # 40 张业务表的建表脚本（无数据）
├─ gen_table.sql              # 完整数据库快照（Navicat 导出）：69 张表 + 演示数据（缺 student_records）
├─ *.py                       # 开发期一次性脚本（fix_/insert_/test_/verify_ 等，共 25 个）
└─ start_frontend.bat         # 原开发机上的前端启动脚本（绝对路径，不具可移植性）
```

### 后端模块职责

| 模块 | 说明 |
|------|------|
| `ruoyi-admin` | 唯一可执行模块，产出 `ruoyi-admin.jar`；包含登录/注册、系统管理、监控、工具等 Controller 以及全部配置文件 |
| `ruoyi-framework` | 认证鉴权、Redis 缓存、数据源、AOP 日志、XSS 过滤、请求限流、动态数据源等框架能力 |
| `ruoyi-system` | 若依系统管理的领域对象、Mapper 与 Service |
| `ruoyi-quartz` | Quartz 定时任务；本仓库中 `ScheduleConfig` 已被整段注释，也未配置 JDBC JobStore，按 Spring Boot 默认使用内存 JobStore，不依赖 `qrtz_*` 表 |
| `ruoyi-generator` | 代码生成器，提供 `gen_table` / `gen_table_column` 管理页面与模板渲染 |
| `ruoyi-common` | 公共工具与基础类，被其余模块共同依赖 |
| `grade` | 学生业务模块，依赖 `ruoyi-common` 与 `ruoyi-system`，由 `ruoyi-admin` 聚合启动 |

`ruoyi-admin` 的启动类 `com.ruoyi.RuoYiApplication` 通过 `scanBasePackages = {"com.ruoyi.*", "com.grade.*"}` 同时扫描若依与业务模块；`application.yml` 的 `mybatis.typeAliasesPackage` 也已包含 `com.grade.**.domain`。

### 业务模块（grade）

| 业务域 | 代表 Controller（表前缀） | 功能 |
|--------|---------------------------|------|
| 学生档案与学籍 | `LqStudents`、`LqGerendangan`、`LqEnrollment`、`LqXueji`、`LqDery`、`StudentRecords`（`lq_*`、`student_records`） | 学生信息、个人档案维护、学籍情况、学籍调动与结果、档案查询 |
| 成绩与考勤 | `LqAcademicrecords`、`GzAcademicrecords`、`PerElective`、`PerAttendance`、`PerAttendanceType`、`PerIntegration` | 学习情况、学籍成绩、学员成绩、课程信息、课程考勤、数据集成 |
| 奖惩、资助与健康 | `GzRewardspunishments`、`LqAwardsandpenalties`、`LqDisciplinaryRecords`、`GzStudentdiscipline`、`GzScholarshipapplications`、`GzScholarshipapplicationsIohjk`、`GzStudenthealth` | 学员奖惩、奖惩通告、违纪处分与通报、资助申请与结果、健康档案 |
| 学生工作 | `GzStudents` | 学生证办理 |
| 宿舍与生活 | `SsDormitoryInformation`、`SsDormitoryViolation`、`SsDormitoryMaintenance`、`SsDormitoryMaintenanceWoif`、`SsSanitationInspectionNotice`、`SsNetworkFaultRepairApplication`、`SsNetworkFaultRepairApplicationDemo`、`SsCampusStayApplication`、`SsCampusStayApplicationType` | 宿舍信息、宿舍违纪、宿舍报修与反馈、卫生检查通知、网络报修与反馈、假期留校申请与反馈 |
| 迎新 | `YxRegistration`、`YxRegistrationOpgh`、`YxTransportationstorage`、`YxSchoolinformation`、`YxOpRegis`、`YxOpRegistrationProcess`、`YxOpOnsiteReception` | 预报到登记与反馈、接送与寄存、学校信息、行政报到、报到流程反馈、现场接待 |
| 离校与毕业 | `LixiaoDepartureapplications`、`LixiaoDepartureapplicationsIfop`、`LixiaoDeparturenotices`、`LixiaoGraduateManagement` | 离校申请、离校审核结果、离校注意事项、准毕业生管理 |

Controller 的 `@RequestMapping` 与前端目录名一一对应，例如 `GzStudentsController` → `/air/studentset` → `views/air/studentset`；目录名末尾的字母是代码生成器生成的模块后缀，不是业务含义。

## 数据库初始化

### 1. 准备 MySQL

- MySQL 5.7 或 8.0，字符集建议 `utf8mb4`。
- 默认连接信息写在 `ruoyi-admin/src/main/resources/application-druid.yml`：

```yaml
url: jdbc:mysql://localhost:3306/ry?useUnicode=true&characterEncoding=utf8&zeroDateTimeBehavior=convertToNull&useSSL=false&serverTimezone=GMT%2B8
username: root
password: 123456
```

数据库名固定为 `ry`。如本机口令不同，请先修改该文件再启动。

### 2. 创建数据库

```sql
CREATE DATABASE IF NOT EXISTS ry DEFAULT CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci;
```

### 3. 导入表结构与数据

仓库提供三份 SQL，用途并不相同：

| 文件 | 内容 | 说明 |
|------|------|------|
| `gen_table.sql` | 69 张表的完整快照：若依系统表（含 `sys_notice`、`sys_oper_log`）、39 张业务表、`gen_table*`、`qrtz_*`，共 1958 条 INSERT | 主体数据源，但缺 `student_records` 表 |
| `ry_20230801.sql` | 16 张 `sys_*` 表与 34 条 INSERT | 早期基础库导出：缺 `sys_notice`，且操作日志表名为 `sys_operlog`（代码使用 `sys_oper_log`），单独导入会让通知公告、操作日志模块报表不存在 |
| `business_tables.sql` | 40 张业务表的 `CREATE TABLE IF NOT EXISTS`，无 INSERT | 补齐 `gen_table.sql` 缺失的 `student_records`，其余 39 张因已存在会被自动跳过 |

**推荐：完整快照 + 补齐缺失业务表**

```bash
mysql -uroot -p123456
```

```sql
USE ry;
SOURCE F:/path/to/student-management-system/gen_table.sql;
SOURCE F:/path/to/student-management-system/business_tables.sql;
```

先导入 `gen_table.sql` 得到系统表、菜单权限、演示数据和 39 张业务表；再导入 `business_tables.sql`，由于全部使用 `CREATE TABLE IF NOT EXISTS`，只会补建 `student_records`（档案查询模块使用），不会覆盖已有数据。

> `gen_table.sql` 含 69 条 `DROP TABLE IF EXISTS`，会覆盖同名表，请勿对已有数据的库直接执行；该文件不含 `CREATE DATABASE` / `USE`，导入前必须先 `USE ry;`。

**不推荐：只导入 `ry_20230801.sql` + `business_tables.sql`**

这两份脚本合起来只有 56 张表，缺少 `sys_notice` 与 `sys_oper_log`，启动后通知公告、操作日志等模块会在运行时报“表不存在”（`qrtz_*` 也未创建，但当前单机内存调度不依赖它们）。如果确实需要空业务表，建议先导入 `gen_table.sql`，再按需清理业务数据，而不是用这两份脚本拼库。

### 4. 准备 Redis

若依使用 Redis 缓存登录令牌、字典等数据，默认配置为 `localhost:6379`、数据库 `0`、无密码（见 `application.yml` 的 `spring.redis`）。启动前请确保本机 Redis 已运行，否则登录与鉴权会失败。

### 5. 上传目录

`application.yml` 中 `ruoyi.profile: D:/ruoyi/uploadPath` 为文件上传根目录。首次运行前请在 Windows 上创建该目录（或在配置中改成实际路径），否则上传接口会报错。

## 后端启动

### 环境要求

| 依赖 | 版本 |
|------|------|
| JDK | 8（`pom.xml` 中 `java.version=1.8`） |
| Maven | 3.6+（仓库未提供 Maven Wrapper，需自行安装 `mvn`） |
| MySQL | 5.7 / 8.0 |
| Redis | 本机可用实例即可，默认 6379 端口、无密码 |

### 方式一：打包运行

在项目根目录执行：

```bash
mvn clean package -DskipTests
java -jar ruoyi-admin/target/ruoyi-admin.jar
```

`ruoyi-admin` 的 `finalName` 为 `ruoyi-admin`，因此产物为 `ruoyi-admin/target/ruoyi-admin.jar`。启动成功后服务监听 `http://localhost:8080`（`server.port=8080`，`context-path=/`）。

### 方式二：IDE 运行

用 IntelliJ IDEA 以 Maven 工程导入根目录 `pom.xml`，等待依赖下载完成后运行 `ruoyi-admin` 模块中的 `com.ruoyi.RuoYiApplication`。

## 前端启动

### 环境要求

Node.js 建议使用 14 / 16 / 18。`ruoyi-ui/package.json` 的 `dev` 脚本已内置 `SET NODE_OPTIONS=--openssl-legacy-provider`，以兼容 Vue CLI 4 / Webpack 4 在 Node 17+ 下的 OpenSSL 限制。

### 开发模式

```bash
cd ruoyi-ui
npm install
npm run dev
```

- 开发服务器端口为 `9528`（见 `vue.config.js` 的 `port`），访问 `http://localhost:9528`。
- 开发环境接口前缀为 `/dev-api`（`.env.development`），由 devServer 代理到 `http://localhost:8080` 并去掉前缀。
- 请先启动后端，否则登录与列表接口会失败。

### 生产构建

```bash
cd ruoyi-ui
npm run build:prod
```

产物输出到 `ruoyi-ui/dist/`，可交给 Nginx 等静态服务器托管，并把 `/prod-api` 反向代理到后端。

## 默认账号

| 入口 | 账号 | 密码 | 说明 |
|------|------|------|------|
| 完整快照 `gen_table.sql`（推荐） | `adminroot` | `admin123` | 快照中 `user_id=1` 的超级管理员，密码哈希对应若依默认密码 `admin123` |
| 基础库 `ry_20230801.sql`（不完整） | `admin` | `admin123` | `ruoyi-ui/src/views/login.vue` 中预填的账号，仅在导入该基础库时存在 |

登录页默认填入的是 `admin / admin123`，按推荐方式（先 `gen_table.sql`、再 `business_tables.sql`）初始化后，请把账号改成 `adminroot` 再登录。

验证码开关由 `sys_config` 表的 `sys.account.captchaEnabled` 控制：`gen_table.sql` 中为 `true`，`ry_20230801.sql` 未写入该行时代码默认返回 `true`。`application.yml` 里的 `ruoyi.captchaType: off` 不是若依支持的取值（只识别 `math` / `char`），因此验证码接口可能生成空图片并导致登录失败。若遇到此问题，把 `captchaType` 改为 `math` 或 `char`，或把 `sys.account.captchaEnabled` 设为 `false` 后重启服务。

## 已知限制

1. **SQL 脚本与代码存在表结构差异**：`ry_20230801.sql` 缺 `sys_notice`，操作日志表名为 `sys_operlog`，而 Mapper 中查询的是 `sys_oper_log`；`gen_table.sql` 虽有系统表，却独缺 `student_records`。因此必须按“先 `gen_table.sql`、再 `business_tables.sql`”的顺序导入才能得到完整结构。三份脚本还有数据重叠，`gen_table.sql` 会 `DROP TABLE`，请勿混用其他顺序。
2. **前端环境文件未入库**：根目录 `.gitignore` 忽略了 `.env.*`，`ruoyi-ui/.env.development`、`.env.production`、`.env.staging` 不会进入版本库。新克隆仓库后需要自行补回这些文件（至少 `VUE_APP_BASE_API=/dev-api` 与 `VUE_APP_TITLE`），否则前端无法正确代理接口。
3. **业务模块是代码生成器产物**：业务表按 `lq_`、`gz_`、`ss_`、`per_`、`yx_`、`lixiao_` 等前缀划分（`student_records` 例外），命名与字段风格不统一，且存在语义重叠（如 `lq_academicrecords` 与 `gz_academicrecords`、多套“奖惩/成绩”表）。前端目录名（如 `studentsaf`、`academicrecordsac`）同样是生成器后缀，可读性较差。
4. **部分页面仅具备生成后的 CRUD 骨架**：如“数据集成”“离校注意事项”等模块，主要是列表、新增、修改、删除与导出，缺少统一的业务校验、流程引擎和单元测试。
5. **配置中的安全项为演示值**：数据库口令、Redis（无密码）、JWT 密钥、Druid 控制台账号 `ruoyi/123456`、`demoEnabled: true` 均为开发便利设置，部署到公网前必须逐项修改；`captchaType: off` 还可能直接导致登录失败，见“默认账号”一节的说明。
6. **上传目录为固定 Windows 路径**：默认 `D:/ruoyi/uploadPath`，在 Linux 或未创建该目录的机器上会导致上传失败。
7. **开发期 Python 脚本不参与构建**：根目录 25 个 `fix_*.py` / `insert_*.py` / `test_*.py` / `verify_*.py` 是一次性调试脚本，内含本机绝对路径与明文数据库口令，仅作参考，不应在生产环境执行。
8. **`start_frontend.bat` 不可移植**：脚本写死了原开发机的绝对路径，换机器后无法使用；前端开发请直接用 `npm run dev`。
9. **工程缺少 Maven Wrapper 与自动化测试**：构建依赖本机 Maven；`pom.xml` 未配置测试插件，仓库内也没有测试用例。
10. **品牌文案未统一**：前端标题与登录页仍为“学生信息管理系统”，后端 `ruoyi.name` 仍为 `RuoYi`，注册页（`ruoyi-ui/src/views/register.vue`）保留若依默认版权文案。
