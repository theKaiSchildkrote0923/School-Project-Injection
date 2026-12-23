# Grok 出題，list practice
from collections import deque

# 初始化
todo_stack = []
todo_queue = deque()
done_set = set()
# stack_len = 0 多餘
# queue_len = 0 多餘

# 使用 list 當作 stack，實作「最近新增的待辦事項」功能（後進先出）。
def add_todo(stack: list, item: str):
    """加入新事項。"""
    stack.append(item)

def undo(stack: list):
    """移除並回傳最近加入的事項（若為空則回傳 None）。"""
    # if len(stack) == 0:
    #     return None
    # else:
    #     return stack.pop()
    if not stack:
        return None
    return stack.pop()

# 使用 collections.deque 當作 queue，實作「依序處理待辦事項」功能（先進先出）。
def enqueue(queue: deque, item: str):
    """加入事項。"""
    queue.append(item)

def process(queue: deque):
    """處理（移除並回傳）最早加入的事項。"""
    # if len(queue) == 0:
    #     return None
    # else:
    #     return queue.popleft()
    if not queue:
        return None
    return queue.popleft()

# 使用 set 記錄「已完成的事項」（自動去除重複）。
def mark_done(done_set: set, item: str):
    """標記完成。"""
    done_set.add(item)

def is_done(done_set: set, item: str):
    """檢查是否已完成。"""
    return item in done_set

# 用 tuple packing / unpacking 一次回傳 stack 與 queue 的目前長度。
def get_lengths(stack: list, queue: deque):
    """回傳長度"""
    return len(stack), len(queue)

# 操作 Stack
add_todo(todo_stack, "寫作業")
add_todo(todo_stack, "洗衣服")
add_todo(todo_stack, "買菜")
print("目前 stack：", todo_stack)

print("Undo：", undo(todo_stack))          # 應回傳 "買菜"
print("Undo 後 stack：", todo_stack)

# 操作 Queue
enqueue(todo_queue, "開會")
enqueue(todo_queue, "回信")
enqueue(todo_queue, "運動")
print("目前 queue：", todo_queue)

print("Process：", process(todo_queue))    # 應回傳 "開會"
print("Process 後 queue：", todo_queue)

# 操作 Set
mark_done(done_set, "寫作業")
mark_done(done_set, "回信")
mark_done(done_set, "寫作業")         # 重複加入，應自動去重
print("已完成事項：", done_set)
print("「寫作業」是否完成？", is_done(done_set, "寫作業"))
print("「買菜」是否完成？", is_done(done_set, "買菜"))

# 取得長度（使用 tuple unpacking）
stack_len, queue_len = get_lengths(todo_stack, todo_queue)
print(f"Stack 長度：{stack_len}，Queue 長度：{queue_len}")

# 用 dictionary unpacking (**) 合併兩個狀態字典。
status = {
    'stack': todo_stack,
    'queue': todo_queue,
    'done': done_set
}
extra_info = {
    'stack_length': stack_len,
    'queue_length': queue_len
}
status = {**status, **extra_info}

# 最後用一個 dictionary 整合以上資訊，並用迴圈漂亮印出目前狀態：
# 1. 鍵包含 'stack'、'queue'、'done'。
# 2. 使用 .items() 同時取出鍵與值來印出。
print("\n----------目前狀態---------")
for key, value in status.items():
    print(f"{key}: {value}")