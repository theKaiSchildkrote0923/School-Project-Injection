# Grok 出題
def say_hello(name):
    return f"Hello, {name}!"

def say_goodbye(name):
    return f"Goodbye, {name}!"

# 讓模組可以當成腳本執行：
# 在 module_greetings.py 的最下方加入適當的程式碼，使當直接執行該檔案時，
# 會印出問候語；但被其他檔案 import 時，這段程式碼不會執行。
if __name__ == "__main__":
    import sys
    # print(say_hello(sys.argv[1:]))
    # 訂正
    print(say_hello(sys.argv[1]))

    # sys.argv:
    # 完整串列：[]
    # 腳本名稱：[0]
    # 第一個使用者參數：[1]
    # 使用者參數：[1:]
    # 總長度：len(sys.argv)
    # 實際傳入的參數個數：len(sys.argv) - 1