# Grok 出題
from advanced_practice.utils import count_words
from advanced_practice.filters import *
import advanced_practice.filters

# 使用絕對 import 引入 count_words 並測試
print(count_words("Hello, World!"))

# 使用 from advanced_practice.filters import *，確認可以存取 basic 與 advanced。
print(basic.to_lower("HELLO, WORLD!"))
print(basic.to_upper("hello, world!"))

# 呼叫 advanced.clean_and_lower("Hello, World!")，確認結果正確。
print(advanced.clean_and_lower("Hello, World!"))

# # 使用 dir() 檢查 advanced_practice.filters 的內容。
print(dir(advanced_practice.filters))