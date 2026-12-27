# Grok 出題
from pathlib import Path

students = [
    ("Sjoerd", 4127),
    ("Jack", 4098),
    ("Dcab", 7678),
    ("Alice", 9521)
]
file_path = Path(__file__).parent / "scores.txt"

# 使用手動字串格式化，印出對齊良好的表格
print("姓名".ljust(6), "分數".rjust(4))
print("---------------") # print("-" * 16)
for name, score in students:
    print(name.ljust(10), score)

# 使用 with 語法，把表格寫入 scores.txt。
# with open(file_path, 'r+', encoding='utf-8') as f:
#     f.write(f"{"姓名".ljust(8)}{"分數\n"}")
#     f.write("---------------\n")
#     for i, j in students:
#         f.write(f"{i.ljust(10)}{str(j)}\n")
# 訂正
with open(file_path, 'w', encoding='utf-8') as f:
    f.write("姓名".ljust(8) + "分數".rjust(4) + "\n")
    f.write("-" * 16 + "\n")
    for name, score in students:
        f.write(name.ljust(10) + str(score).rjust(6) + "\n")