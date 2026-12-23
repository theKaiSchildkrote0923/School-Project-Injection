import copy

# .append()
a = [1, 2, 3]
a.append([4, 5])
print("1. ", a, "長度：", len(a))

# .extend()
a = [1, 2, 3]
a.extend([4, 5])
print("2. ", a, "長度：", len(a))

# .remove()
a = [1, 2, 3, 1, 2, 3]
a.remove(2)
print("3. ", a)

# .pop()
a = [1, 2, 3]
print("4.1. ", a.pop(-1))
print("4.2. ", a)

# .clear()
a = [1, 2, 3]
a.clear()
print("5. ", a)

# .index()
a = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9', '10']
print("5. ", a.index('7', 4))

# .count()
a = [1, 2, 3, 1, 2, 3, 1, 2, 3, 1, 2, 3, 1, 2, 3]
print("6. ", a.count(1))

# .reverse()
a = [1, 2, 3]
a.reverse()
print("7. ", a)

# .sort()
a = [1, 2, 3, 1, 2, 3, 1, 2, 3, 1, 2, 3, 1, 2, 3]
a.sort(reverse = True)
print("8.2. ", a)

a = [("一", 1), ("二", 2), ("三", 3), ("一", 1), ("二", 2), ("三", 3)]
a.sort(key = lambda number: number[1])
print("8.2. ", a)

# .copy()
a = [1, 2, [3, 4]]
b = a.copy()
c = copy.deepcopy(a)

a[1] = 3
a[2].append(5)
print("9. ", a, b, c)