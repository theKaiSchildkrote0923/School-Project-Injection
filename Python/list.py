import copy

# .append()
a = [1, 2, 3]
a.append([4, 5])
print(a, "長度：", len(a))

# .extend()
a = [1, 2, 3]
a.extend([4, 5])
print(a, "長度：", len(a))

# .remove()
a = [1, 2, 3, 1, 2, 3]
a.remove(2)
print(a)

# .pop()
a = [1, 2, 3]
print(a.pop(-1))
print(a)

# .clear()
a = [1, 2, 3]
a.clear()
print(a)

# .index()
a = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9', '10']
print(a.index('7', 4))

# .count()
a = [1, 2, 3, 1, 2, 3, 1, 2, 3, 1, 2, 3, 1, 2, 3]
print(a.count(1))

# .reverse()
a = [1, 2, 3]
a.reverse()
print(a)

# .sort()
a = [1, 2, 3, 1, 2, 3, 1, 2, 3, 1, 2, 3, 1, 2, 3]
a.sort(reverse = True)
print(a)

a = [("一", 1), ("二", 2), ("三", 3), ("一", 1), ("二", 2), ("三", 3)]
a.sort(key = lambda number: number[1])
print(a)

# .copy()
a = [1, 2, [3, 4]]
b = a.copy()
c = copy.deepcopy(a)

a[1] = 3
a[2].append(5)
print(a, b, c)