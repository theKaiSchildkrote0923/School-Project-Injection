# Grok 出題
# 使用 from ... import ...：只引入 say_hello，並直接呼叫它（不需要模組前綴）。
from greetings import say_hello
print(say_hello("Kai"))

# 使用 as 重新命名：把整個模組 import 成別名 g，再用 g.say_goodbye(...) 呼叫。
import greetings as g
print(g.say_goodbye("Kai"))

# 使用 from ... import ... as ...：把 say_hello 重新命名為 hello，並呼叫。
from greetings import say_hello as hello
print(hello("Kai"))