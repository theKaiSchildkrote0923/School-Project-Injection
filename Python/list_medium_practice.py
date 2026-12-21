# Grok 出題
students = [
    {'name': 'Alice', 'scores': [85, 92, 78]},
    {'name': 'Bob', 'scores': [90, 88, 95]},
    {'name': 'Charlie', 'scores': [70, 65, 80]},
    {'name': 'Diana', 'scores': [95, 98, 92]}
]

# 使用 list comprehension 建立一個只包含平均分數 ≥ 85 的學生姓名清單。
Scorethan85 = [student['name'] for student in students if sum(student['scores'])/len(student['scores']) >= 85]
print(Scorethan85)

# 使用 dict comprehension 建立一個字典，鍵為學生姓名，值為該學生的最高分。
StudentMaxScore = {x['name']: max(x['scores']) for x in students}
print(StudentMaxScore)

# 使用 enumerate 與 zip 的概念，印出「第幾位學生：姓名 - 平均分數」（從 1 開始編號）。
for a, b in enumerate(students, start = 1):
    print(f"第 {a} 位學生：{b['name']} - {sum(b['scores']) / len(b['scores'])}")

# 把所有學生的分數合併成一個一維清單（flatten），並用 set 去除重複後，再排序印出。
AllScores = set(j for i in students for j in i['scores'])
print(AllScores)

print("-----------------------------------------------------------------------")

# 訂正

# 使用 list comprehension 建立一個只包含平均分數 ≥ 85 的學生姓名清單。
high_avg_students = [
    student['name']
    for student in students
    if sum(student['scores'])/len(student['scores']) >= 85
]
print(high_avg_students)

# 使用 dict comprehension 建立一個字典，鍵為學生姓名，值為該學生的最高分。
student_max_scores = {x['name']: max(x['scores']) for x in students}
print(student_max_scores)

# 使用 enumerate 與 zip 的概念，印出「第幾位學生：姓名 - 平均分數」（從 1 開始編號）。
for idx, student in enumerate(students, start = 1):
    average = sum(student['scores']) / len(student['scores'])
    print(f"第 {idx} 位學生：{student['name']} - {average}")

# 把所有學生的分數合併成一個一維清單（flatten），並用 set 去除重複後，再排序印出。
all_scores = sorted({
    score
    for student in students
    for score in student['scores']
})
print(all_scores)