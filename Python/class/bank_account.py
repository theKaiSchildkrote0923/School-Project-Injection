# Grok 出題
class BankAccount:
    def __init__(self, owner: str, balance: float = 0.0):
        """初始化帳戶持有人與餘額"""
        self.owner = owner
        self.balance = balance

    def deposit(self, amount: float) -> None:
        """存入金額（金額必須 > 0）"""
        if amount > 0:
            self.balance += amount

    def withdraw(self, amount: float) -> bool:
        """提款"""
        # if self.balance - amount < 0 or amount <= 0:
        # 修正
        if amount <= 0 or amount > self.balance:
            return False
        # else:
        #     self.balance -= amount
        #     return True
        # 修正
        self.balance -= amount
        return True

    def get_balance(self) -> float:
        """查看餘額"""
        return self.balance

    def __str__(self):
        return f"帳戶持有人：{self.owner}，餘額：{self.balance}"

acc = BankAccount("小明", 1000)
acc.deposit(500)
print(acc.withdraw(300))   # 應為 True
print(acc.withdraw(2000))  # 應為 False
print(acc.get_balance())   # 應為 1200
print(acc)