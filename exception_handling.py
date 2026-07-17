# * Zero Division Error
# print(10 / 0) #& Zero Division Error

# * Calculator with Exception Handling

# try:
#     num = int(input("Enter number to be divided by 100: "))
#     print(100 / num)
# except ValueError:
#     print("Please enter a valid integer")
# except ZeroDivisionError:
#     print("You can not divide number by zero")

# * Handling Multiple Exceptions

# try:
#     number = int(input("Enter number: "))
# except (ValueError, TypeError):
#     print("Invalid Input")

# * Generic Exception

# try:
# x = 10 / 0
# except Exception as e:
# print(type(e).__name__)
# print(e)

# * Runs Only When No Exceptions Occured

# try:
#     x = 10 / 2
# except ZeroDivisionError:
#     print("Zero Division Error Occured")
# else:
#     print("Everything worked fine")

# ? Finally -> Runs whether an exception occured or not

# try:
#     print("Opening a file")
# finally:
#     print("Close a file")

# * Raising Exception
# try:
#     age = -5

#     if age < 0:
#         raise ValueError("Age can't be negative")
# except Exception as e:
#     print(e)

# * Custom Exception


# class InvalidAgeError(Exception):  # & Inheriting Class
#     pass


# try:
#     age = -5

#     if age < 0:
#         raise InvalidAgeError("Invalid Age")
# except Exception as e:
#     print(e)

# ^ Real World Example


def withdraw(balance, amount):
    if balance < amount:
        raise ValueError("Insufficient Balance")
    return balance - amount


try:
    print(withdraw(800, 300))
except ValueError as e:
    print(e)
