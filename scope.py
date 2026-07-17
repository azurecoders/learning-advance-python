# Local Scope


def greet():
    message = "Hello"
    print(message)


# greet()
# print(message)

# Global Scope

age = 20


# def print_age():
#     print(age)


# print_age()
# print(age)

# Local and Global Scope

x = 20


def print_num():
    x = 30
    print(x)


# print_num()
# print(x)

# Unbound Local Error

# count = 10


# def increase():
#     count = count + 1
#     print(count)


# increase()

# Changing Global Variable

count = 10


def increase():
    global count
    count = count + 1
    print(count)


# increase()

# Enclosing Scope


# def outer():
#     x = 10

#     def inner():
#         print(x)

#     inner()


# outer()

# Unbound Local Error


# def outer():
#     x = 10

#     def inner():
#         x = x + 1
#         print(x)

#     inner()


# outer()

# Changing Scoped Variable


def outer():
    x = 10

    def inner():
        nonlocal x
        x = x + 1
        print(x)

    inner()


outer()
