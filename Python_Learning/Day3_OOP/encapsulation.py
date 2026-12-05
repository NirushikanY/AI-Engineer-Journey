# Deposit and Withdraw method (cannot exceed the available balance)
class BankAccount:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.__balance = balance

    def get_balance(self):
        return self.__balance

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            print(f"Deposited {amount}. New balance: {self.__balance}")
        else:
            print("Invalid deposit amount. Amount must be positive.")

    def withdraw(self, amount):
        if amount <= 0:
            print("Invalid withdrawal amount. Amount must be positive.")
        elif amount > self.__balance:
            print(f"Insufficient funds. Available balance: {self.__balance}")
        else:
            self.__balance -= amount
            print(f"Withdrew {amount}. New balance: {self.__balance}")


account = BankAccount("Nirushikan", 5000)
account.deposit(1500)     # balance 6500
account.withdraw(2000)    # balance 4500
account.withdraw(10000)   # rejected: more than available
account.withdraw(-50)     # rejected: not positive
print("Final balance:", account.get_balance())