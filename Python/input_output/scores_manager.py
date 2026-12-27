# Grok 出題
from pathlib import Path
import json

scores_txt_path = Path(__file__).parent / "scores.txt"
scores_json_path = Path(__file__).parent / "scores.json"
data = {}
sum_score = 0

# 讀取 scores.tx，存成 dicts。
with open(scores_txt_path, "r", encoding="utf-8") as f:
    for idx, line in enumerate(f):
        if idx >= 2:
            name, score = line.strip("\n").split()
            data[name] = int(score)

for name, score in data.items():
    sum_score += score

# 計算平均分數
avg_score = sum_score / len(data)
# print(f"全班平均分為：{avg_score} 分")
print(f"全班平均分為： {avg_score:.2f} 分") # 加 :.2f 控制小數

# 使用 json 模組，把 data 寫入 scores.json 檔案。
with open(scores_json_path, 'w', encoding="utf-8") as f:
    json.dump(data, f)

# 再次讀取 scores.json，確認內容正確後，用 str.format() 印出
with open(scores_json_path, 'r', encoding="utf-8") as f:
    x = json.load(f)

# print(f"最高分是 {name}，分數為 {score}。".format(name = max(x), score = x[max(x)]))
# 訂正
top_name = max(x, key = x.get)
top_score = x[top_name]
print("最高分是 {}，分數為 {}。".format(top_name, top_score))