import csv
import json
import sys
from pathlib import Path

# 1. 确定项目目录
BASE_DIR = Path(__file__).resolve().parent

# 2. 读取 JSON 配置
config_file = BASE_DIR / "config.json"

try:
    with config_file.open("r", encoding="utf-8-sig") as file:
        config = json.load(file)

except json.JSONDecodeError:
    print("错误：config.json 格式不正确，请检查配置文件。")
    sys.exit(1)

# 3. 根据配置确定输入和输出位置
input_file = BASE_DIR / config["input_file"]
output_dir = BASE_DIR / config["output_dir"]
output_file = output_dir / "result.txt"

# 4. 从 CSV 文件读取学生数据
try:
    with input_file.open("r", encoding="utf-8-sig", newline="") as file:
        reader = csv.DictReader(file)

        # 检查 CSV 是否包含必要字段
        required_fields = {"name", "score"}
        actual_fields = set(reader.fieldnames or [])
        missing_fields = required_fields - actual_fields

        if missing_fields:
            print(f"错误：CSV 缺少必要字段：{', '.join(sorted(missing_fields))}")
            sys.exit(1)

        students = []

        for row in reader:
            try:
                score = int(row["score"])
            except ValueError:
                print(f"错误：{row['name']}的成绩不是有效数字：{row['score']}")
                sys.exit(1)

            students.append({
                "name": row["name"],
                "score": score
            })
except FileNotFoundError:
    print(f"错误：找不到输入文件：{input_file}")
    sys.exit(1)
# 5. 计算学生人数和总成绩
total_students = len(students)
total_score = 0

for student in students:
    total_score += student["score"]

# 6. 整理成绩等级
report_lines = []

for student in students:
    if student["score"] >= 90:
        level = "优秀"
    elif student["score"] >= 80:
        level = "合格"
    else:
        level = "不合格"

    report_lines.append(
        f'{student["name"]} {student["score"]}分 {level}'
    )

# 7. 计算统计结果
average_score = total_score / total_students
highest_score = max(student["score"] for student in students)
lowest_score = min(student["score"] for student in students)

# 8. 整理完整报告
report_lines.extend([
    f"学生人数：{total_students}",
    f"总成绩：{total_score}",
    f"平均成绩：{average_score}",
    f"最高分：{highest_score}",
    f"最低分：{lowest_score}"
])

report_text = "\n".join(report_lines)

# 9. 在屏幕上显示报告
print(report_text)

# 10. 将报告写入配置指定的输出文件夹
try:
    output_dir.mkdir(parents=True, exist_ok=True)
    output_file.write_text(report_text + "\n", encoding="utf-8")

except OSError:
    print("错误：报告保存失败，请检查输出目录或文件权限。")
    sys.exit(1)

print(f"\n报告已保存到：{output_file}")

