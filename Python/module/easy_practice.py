# Grok 出題
import math_utils

a = 1
b = 2

# 在另一個檔案（或互動模式）中，用 最基本的 import 方式 引入這個模組，並呼叫兩個函式。
print(math_utils.add(a, b))
print(math_utils.multiply(a, b))

# 使用 dir() 印出 math_utils 模組中定義的名稱。
print(dir(math_utils))

# 將模組中的 add 函式指定給一個區域變數（例如 sum_func），再透過這個區域變數呼叫它。
# sum_func = math_utils.add(a, b)
# print(sum_func)
# 訂正
sum_func = math_utils.add
print(sum_func(a, b))

# 印出模組的 __name__ 屬性。
print(math_utils.__name__)