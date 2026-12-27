# Grok 出題
name = "Alice"
score = 87.456
rank = 3

# 使用 f-string
print(f"{name} 的分數是 {score:.2f}，目前排名第 {rank} 名。")

# 使用 format
print("{name} 的分數是 {score:.2f}，目前排名第 {rank} 名。".format(name=name, score=score, rank=rank))

# 使用 %
print("%s 的分數是 %.2f，目前排名第 %d 名。" %(name, score, rank))