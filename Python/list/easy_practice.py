# Grok 出題
fruits = ['apple', 'banana', 'orange', 'apple', 'kiwi', 'banana', 'pear']

# 計算 'apple' 出現幾次。
print("'apple' 出現", fruits.count('apple'), "次")

# 找出第一個 'banana' 的索引位置。
print("第一個 'banana' 出現在", fruits.index('banana'))

# 將清單反轉後，再把 'grape' 加到最後。
fruits.reverse()
fruits.append('grape')
print(fruits)

# 對清單進行排序，並移除最後一個元素。
fruits.sort()
fruits.pop(-1) # Grok 指出：程式可跑也正確，但寫 fruits.pop() 即可刪除最後一個元素，不用 .pop(-1)
print(fruits)

# 使用 del 刪除索引 1 到 3 的元素（不含索引 3）。
del fruits[1:3]
print(fruits)

# 最後印出清單內容與長度。
print("清單：", fruits, "清單長度：", len(fruits))