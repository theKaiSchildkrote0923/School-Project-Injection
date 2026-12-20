x = input("請輸入：")
firstx = int(x[0])

match firstx:
    case 1:
        print("1xx informational response")
    case 2:
        print("2xx success")
    case 3:
        print("3xx redirection")
    case 4:
        print("4xx client error")
    case 5:
        print("5xx server error")
    case _:
        print("not found")