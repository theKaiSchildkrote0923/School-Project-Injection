a = float(input("請輸入："))
b = float(input("請輸入："))
operator = input("請輸入（+, -, *, /, //, %）：")

if operator == "+" :
    print(a + b)
elif operator == "-" :
    print(a - b)
elif operator == "*" :
    print(a * b)
elif operator == "/" :
    print(a / b)
elif operator == "//" :
    print(a // b)
elif operator == "%" :
    print(a % b)