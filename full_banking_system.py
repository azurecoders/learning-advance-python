from abc import ABC, abstractmethod


class Account(ABC):
    bank_name = "Python Bank"

    def __init__(self, owner, balance=0):
        self.owner = owner
        self._balance = balance

    @abstractmethod
    def account_type(self):
        pass

    def deposit(self, amount):
        if amount <= 0:
            print("Deposit amount must be positive")

        self._balance += amount
        print(f"Deposited: {amount}. New Balance: {self._balance}")

    def withdraw(self, amount):
        if 0 <= amount <= self._balance:
            self._balance -= amount
            print(f"Withdrew: {amount}. Remaining Balance: {self._balance}")
        else:
            print("Invalid withdrawl amount")

    def __repr__(self):
        return f"{self.__class__.__name__}(owner={self.owner!r}, balance={self._balance!r})"


class SavingsAccount(Account):
    def __init__(self, owner, balance, interest_rate):
        super().__init__(owner, balance)
        self.interest_rate = interest_rate

    def account_type(self):
        return "Savings"

    def add_interest(self):
        interest = self._balance * self.interest_rate / 100
        self._balance += interest
        print(f"Interest: {interest} added. New balance: {self._balance}")


class CurrentAccount(Account):
    def account_type(self):
        return "Current"


class Bank:
    def __init__(self):
        self.accounts = []

    def add_account(self, account: Account):
        self.accounts.append(account)

    def total_balance(self):
        return sum(a._balance for a in self.accounts)

    def list_accounts(self):
        for a in self.accounts:
            print(f"Owner: {a.owner} -> {a.account_type()} | Balance: {a._balance}")


bank = Bank()
s1 = SavingsAccount("Alice", 5000, 5)
c1 = CurrentAccount("Bob", 3000)

s1.deposit(1000)
s1.add_interest()
c1.withdraw(500)

bank.add_account(s1)
bank.add_account(c1)
bank.list_accounts()

print(f"Total balance in bank: {bank.total_balance()}")
