# Grok 出題
from pathlib import Path

# file_name = str(input("請輸入檔名："))
file_name = input("請輸入檔名：") # input 回傳即是 str，不必再套 str()

try:
    file_path = Path(__file__).parent / file_name
    with open(file_path, "r", encoding="utf-8") as f:
        count_lines = len(f.readlines())
    print(f"檔案裡有 {count_lines} 行。") # 可不用 else
except FileNotFoundError:
    print("找不到檔案！")
# else:
#     print(f"檔案裡有 {count_lines} 行。")