class BankAccount:
    def __init__(self, balance):
        if not isinstance(balance, int) or balance < 0:
            raise ValueError("Balance must be a non-negative integer")
        self.balance = balance
    def withdraw(self, amount):
        if not isinstance(amount, int) or amount <= 0:
            raise ValueError("Amount must be a positive integer")
        if amount > self.balance:
            raise ValueError("Insufficient balance")
        self.balance -= amount
        return self.balance
    
    try:
        account = BankAccount(1000)
        account.withdraw(1500)
        print(account)
    except ValueError as e:
        print(e)
            