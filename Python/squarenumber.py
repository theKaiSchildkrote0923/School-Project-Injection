def square_number(n):
    """印出小於 n 的平方數。"""
    for i in range(0, n):
        for j in range(0, i):
            if j ** 2 == i:
                print("{n1}是{n2}的平方。".format(n1 = i, n2 = j))

def square_number_list(n):
    """回傳list，包含小於 n 的平方數。"""
    result = []
    for i in range(0, n):
        for j in range(0, i):
            if j ** 2 == i:
                result.append(i)
    return result

x = int(input("請輸入："))
square_number(x)
print(square_number_list(x))