# Grok 出題
class TaskError(Exception):
    def __init__(self, task_name, message):
        self.task_name = task_name
        super().__init__(message)

def task_A():
    print("task_A 失敗！")
    raise ValueError("值錯誤")

def task_B():
    print("task_B 成功！")

def task_C():
    print("task_C 失敗！")
    raise TaskError("task_C", "任務失敗")

def run_tasks(tasks):
    """依序執行任務，如果任務失敗，捕捉例外，並在最後一次拋出"""
    failures = []

    for task in tasks:
        try:
            task()
        except Exception as e: # Exception 可改為 (ValueError, TaskError)
            e.add_note(f"發生在任務 {task.__name__}")
            failures.append(e)
    if failures:
        raise ExceptionGroup("任務失敗", failures)

try:
    run_tasks([task_A, task_B, task_C])
except* ValueError as eg:
    print("發生 ValueError")
    for err in eg.exceptions:
        notes = "；".join(err.__notes__) if err.__notes__ else "無"
        print(f"  - {err} ({notes})")
except* TaskError as eg:
    print("發生 TaskError")
    for err in eg.exceptions:
        notes = "；".join(err.__notes__) if err.__notes__ else "無"
        print(f"  - {err} ({notes})")