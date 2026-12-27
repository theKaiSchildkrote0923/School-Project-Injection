# Grok 出題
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

class PriorityTodoManager(TodoManager):
    def __init__(self):
        super().__init__()
        self.priority_list = []

    def add_priority_todo(self, item: str, priority: int) -> None:
        self.priority_list.append((priority, item))

    def process_highest(self) -> Optional[str]:
        if not self.priority_list:
            return None
        highest = min(self.priority_list)
        self.priority_list.remove(highest)
        return highest[1]

    def __str__(self):
        return (
        f"PriorityTodoManager(\n"
        f"  priority_list: {self.priority_list},\n"
        f"  {super().__str__()}\n"
        f")"
    )

priority_manager = PriorityTodoManager()

priority_manager.add_priority_todo("學習", 1)
priority_manager.add_priority_todo("運動", 2)
priority_manager.add_priority_todo("打電動", 3)

print(f"優先度最高：{priority_manager.process_highest()}")

print(priority_manager)