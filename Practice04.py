# Build an Object-Oriented Banking System
class BankAccount:

    def __init__(self, owner, balance=0):
        self.owner = owner
        self.__balance = balance

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Invalid deposit")

        self.__balance += amount

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Invalid withdrawal")

        if amount > self.__balance:
            raise ValueError("Insufficient balance")

        self.__balance -= amount

    def get_balance(self):
        return self.__balance


account = BankAccount("Rin", 1000)

account.deposit(500)
account.withdraw(200)

print(account.get_balance())