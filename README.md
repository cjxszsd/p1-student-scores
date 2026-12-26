# P1 成绩统计工具

## 1. 这是什么？

P1 成绩统计工具是一个使用 Python 编写的小型成绩处理程序。

它可以读取 CSV 格式的学生成绩数据，根据成绩划分等级，并自动计算统计结果。

主要功能：

- 读取学生姓名和成绩。
- 判断成绩等级：优秀、合格、不合格。
- 统计学生人数和总成绩。
- 计算平均成绩、最高分和最低分。
- 将统计结果显示在屏幕上，并保存到 `output/result.txt`。

## 2. 怎么使用？

### 环境要求

- 安装 Python 3。
- 准备 CSV 格式的学生成绩文件。

### 项目文件结构

```text
P1_GitHub_发布版/
├── student_scores.py
├── config.json
├── 使用说明书.md
├── input/
│   └── student_scores.csv
├── output/
│   └── result.txt
└── screenshots/
    └── program_result.png
```

### 运行方法

在项目根目录打开 PowerShell，执行：

```powershell
python -X utf8 .\student_scores.py
```

程序会读取 `config.json` 指定的输入文件，处理成绩，并将结果保存到 `output` 文件夹。

### 输入数据格式

CSV 文件需要包含 `name` 和 `score` 两个字段，例如：

```csv
name,score
张三,85
李四,92
王五,95
赵六,88
```

更多详细操作和常见错误处理，请查看：

**[使用说明书.md](使用说明书.md)**

## 3. 程序运行截图

![P1成绩统计工具运行结果](screenshots/program_result.png)

这是程序实际运行后的结果截图，展示了学生成绩等级和整体统计数据。

---

**项目版本：** P1 v0.3

**项目类型：** Python 学习与实践项目

**测试数据：** 虚构学生成绩数据

## 4. 版本管理

本项目使用 Git 进行版本管理。

- 使用 Git 记录项目的修改历史。
- 使用 GitHub 保存远程仓库。
- 可以通过 Git 历史记录查看和恢复以前的版本。
