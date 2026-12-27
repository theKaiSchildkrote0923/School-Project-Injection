# Grok 出題，list 章節練習改寫，結合 class
from collections import deque
from typing import Optional

class TodoManager:
    def __init__(self):
        """初始化"""
        self.stack = []
        self.queue = deque()
        self.done = set()

    def __str__(self):
        return (
        f"TodoManager(\n"
        f"  stack: {self.stack},\n"
        f"  queue: {list(self.queue)},\n"
        f"  done:  {self.done}\n"
        f")"
    )

    def add_todo(self, item: str) -> None:
        """加入新事項。"""
        self.stack.append(item)

    def undo(self) -> Optional[str]:
        """移除並回傳最近加入的事項（若為空則回傳 None）。"""
        if not self.stack:
            return None
        return self.stack.pop()

    def enqueue(self, item: str) -> None:
        """加入事項。"""
        self.queue.append(item)

    def process(self) -> Optional[str]:
        """處理（移除並回傳）最早加入的事項。"""
        if not self.queue:
            return None
        return self.queue.popleft()

    def mark_done(self, item: str) -> None:
        """標記完成。"""
        self.done.add(item)

    def is_done(self, item: str) -> bool:
        """檢查是否已完成。"""
        return item in self.done

    def get_lengths(self) -> tuple[int, int]:
        """回傳長度"""
        return len(self.stack), len(self.queue)

manager = TodoManager()

manager.add_todo("寫作業")
manager.add_todo("洗衣服")
manager.add_todo("買菜")
print("Undo:", manager.undo())          # 應印出：買菜

manager.enqueue("開會")
manager.enqueue("回信")
manager.enqueue("運動")
print("Process:", manager.process())    # 應印出：開會

manager.mark_done("寫作業")
manager.mark_done("回信")

print("寫作業是否完成？", manager.is_done("寫作業"))  # True
print("買菜是否完成？", manager.is_done("買菜"))      # False

stack_len, queue_len = manager.get_lengths()
print(f"Stack 長度：{stack_len}，Queue 長度：{queue_len}")

print(manager)   # 若有實作 __str__，應能漂亮顯示狀態