# from abc import ABC, abstractmethod

# class BankAccount:
#     def __init__(self, owner, balance=0):
#         self.owner = owner
#         self.balance = balance

#     def deposit(self, amount):
#         self.balance += amount
#         print(f"Deposited Rs.{amount}. New Balance: Rs.{self.balance}")

#     def withdraw(self, amount):
#         if amount <= self.balance:
#             self.balance -= amount
#             print(f"Withdrew Rs.{amount}. New Balance: Rs.{self.balance}")
#         else:
#             print("Insufficient Balance")


# acc1 = BankAccount("Alice", 5000)
# acc2 = BankAccount("Bob", 2000)

# acc1.deposit(200)
# acc2.withdraw(400)


# class Customer:
#     def __init__(self, name, account_type):
#         self.name = name
#         self.account_type = account_type
#         print(f"New Custom Created: {name}, {self.account_type} account")

#     @classmethod
#     def from_name(cls, name):
#         print("Creating customer using from_name() constructor...")
#         return cls(name, "Savings")

#     @classmethod
#     def from_dict(cls, data):
#         print("Creating customer using dict() constructor")
#         return cls(data.get("name"), data.get("account_type", "Checking"))


# c1 = Customer("Alice", "Premium")

# c2 = Customer.from_name("Bob")

# customer_data = {"name": "Charlie", "account_type": "Gold"}
# c3 = Customer.from_dict(customer_data)


# class Bank:
#     bank_name = "National Bank"

#     def __init__(self, account_holder):
#         self.account_holder = account_holder

#     def welcome(self):
#         print(f"Welcome {self.account_holder} to {Bank.bank_name}")


# customer1 = Bank("Alice")
# customer2 = Bank("Bob")
# customer1.welcome()
# customer2.welcome()

# Bank.bank_name = "Global Trust Bank"
# customer1.welcome()
# customer2.welcome()


# class Bank:
#     def __init__(self, owner, balance):
#         self.owner = owner
#         self._status = "Active"
#         self.__balance = balance

#     def deposit(self, amount):
#         if amount > 0:
#             self.__balance += amount
#             print(f"Deposited {amount}. New Balance: {self.__balance}")
#         else:
#             print("Deposit amount must be positive")

#     def withdraw(self, amount):
#         if 0 < amount <= self.__balance:
#             self.__balance -= amount
#             print(f"Withdrew {amount}. Remaining Balance: {self.__balance}")
#         else:
#             print("Invalid Withdrawl Amount")

#     def get_balance(self):
#         return self.__balance


# acc = Bank("Alice", 500)
# acc.deposit(200)
# acc.withdraw(100)
# acc.get_balance()

# print(acc.__balance)

# print(acc._Bank__balance)


# class Account:
#     def __init__(self, owner, balance):
#         self.owner = owner
#         self.balance = balance

#     def deposit(self, amount):
#         if amount > 0:
#             self.balance += amount
#             print(f"Deposited {amount}. New Balance: {self.balance}")
#         else:
#             print("Deposit amount must be positive")

#     def withdraw(self, amount):
#         if 0 < amount <= self.balance:
#             self.balance -= amount
#             print(f"Withdrew {amount}. Remaining Balance: {self.balance}")
#         else:
#             print("Invalid withdrawl amount")


# class SavingsAccount(Account):
#     def __init__(self, owner, balance, interest_rate):
#         super().__init__(owner, balance)
#         self.interest_rate = interest_rate

#     def add_interest(self):
#         interest = self.balance * self.interest_rate / 100
#         self.balance += interest
#         print(f"Interest of {interest} added. New balance: {self.balance}")


# class PremiumSavings(SavingsAccount):
#     def __init__(self, owner, balance, interest_rate, bonus_rate):
#         super().__init__(owner, balance, interest_rate)
#         self.bonus_rate = bonus_rate

#     def add_bonus(self):
#         bonus = self.balance * self.bonus_rate / 100
#         self.balance += bonus
#         print(f"Bonus of {bonus} added. New balance: {self.balance}")


# class Rewards:
#     def redeem_points(self):
#         print("Redeeming reward points...")


# class RewardedAccounts(SavingsAccount, Rewards):
#     def __init__(self, owner, balance, interest_rate, points):
#         super().__init__(owner, balance, interest_rate)
#         self.points = points

#     def show_points(self):
#         self.redeem_points()
#         print(f"You have {self.points} reward points.")


# acc = SavingsAccount("Alice", 5000, 5)
# acc.deposit(200)
# acc.withdraw(100)
# acc.add_interest()

# acc = PremiumSavings("Alice", 5000, 5, 2)
# acc.deposit(200)
# acc.withdraw(100)
# acc.add_interest()
# acc.add_bonus()

# acc = RewardedAccounts("Alice", 5000, 5, 3)
# acc.deposit(200)
# acc.withdraw(100)
# acc.add_interest()
# acc.show_points()
# print(RewardedAccounts.mro())


# class Account:
#     def account_type(self):
#         print("General Account")


# class SavingsAccount(Account):
#     def account_type(self):
#         print("Savings Account")


# acc1 = Account()
# acc2 = SavingsAccount()

# acc1.account_type()
# acc2.account_type()


# class Account:
#     def __init__(self, amount, limit=None):
#         self.amount = amount
#         self.limit = limit

#     def withdraw(self):
#         if self.limit:
#             print(f"Withdrawing {self.amount} with limit {self.limit}")
#         else:
#             print(f"Withdrawing {self.amount}")

#     def process(self, *args, **kwargs):
#         if len(args) == 1:
#             print(f"Single argument: {args[0]}")
#         elif len(args) == 2:
#             print(f"Two arguments: {args[0]}, {args[1]}")
#         else:
#             print("Unsupported number of arguments")


# acc = Account(500, 100)
# acc.withdraw()
# acc.process(10)


# class Payment(ABC):
#     @abstractmethod
#     def make_payment(self, amount):
#         pass


# class CreditCardPayment(Payment):
#     def make_payment(self, amount):
#         print(f"Paid {amount} using credit card")


# class JazzCashPayment(Payment):
#     def make_payment(self, amount):
#         print(f"Paid {amount} using jazz cash")


# credit = CreditCardPayment()
# jazzCash = JazzCashPayment()
# credit.make_payment(300)
# jazzCash.make_payment(500)


# class Bank:
#     bank_name = "Global Bank"

#     def __init__(self, name):
#         self.name = name

#     def show_account(self):
#         print(f"Customer: {self.name} | Bank: {self.bank_name}")

#     @classmethod
#     def change_bank(cls, new_name):
#         cls.bank_name = new_name

#     @staticmethod
#     def info():
#         print("Static Utility Method: Bank Info")


# acc1 = Bank("Alic")
# acc2 = Bank("Bob")
# acc1.show_account()
# acc2.show_account()

# Bank.change_bank("Global Trust Bank")
# acc1.show_account()
# acc2.show_account()


# class Employee:
#     company_name = "TechCorp"

#     def __init__(self, name):
#         self.name = name

#     def show_info(self):
#         print(f"Employee: {self.name} | Company: {self.company_name}")


# e1 = Employee("Alice")
# e2 = Employee("Bob")

# print(Employee.company_name)

# e1.show_info()
# e2.show_info()

# Employee.company_name = "InnoTech"

# e1.show_info()
# e2.show_info()

# e1.company_name = "StartupX"

# e1.show_info()
# e2.show_info()


# class Money:
#     def __init__(self, amount):
#         self.amount = amount

#     def __lt__(self, other):
#         return self.amount < other.amount

#     def __add__(self, other):
#         return Money(self.amount + other.amount)

#     def __eq__(self, other):
#         return self.amount == other.amount

#     def __repr__(self):
#         return f"Money({self.amount})"

#     def __str__(self):
#         return f"Balance: Rs. {self.amount}"


# m1 = Money(100)
# m2 = Money(200)
# m3 = m1 + m2
# print(m3)
# print(repr(m3))
# print(m1 < m2)
# print(m2 < m1)
# print(m1 == Money(100))


# class Customer:
#     def __init__(self, name):
#         self.name = name


# class BankAccount:
#     def __init__(self, customer, balance=0):
#         self.customer = customer
#         self.balance = balance

#     def deposit(self, amount):
#         self.balance += amount
#         print(f"Deposited: {amount}. New Balance: {self.balance}")

#     def withdraw(self, amount):
#         self.balance -= amount
#         print(f"Withdrew: {amount}. Remaining Balance: {self.balance}")


# c = Customer("Alice")
# acc = BankAccount(c, 500)

# acc.deposit(200)
# acc.withdraw(100)
# print(f"{acc.customer.name}'s balance: {acc.balance}")
