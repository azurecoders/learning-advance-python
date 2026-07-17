# def greet(name):
#     return f"Hello, {name}"


# say_hello = greet
# print(say_hello("Alice"))


# def make_multiplier(n):
#     def multiplier(x):
#         return n * x

#     return multiplier


# times_two = make_multiplier(2)
# times_three = make_multiplier(3)

# print(times_two(5))
# print(times_three(5))


# def outer():
#     msg = "Python Closures"

#     def inner():
#         print(msg)

#     return inner


# func = outer()
# func()

# print(func.__closure__)
# print(func.__closure__[0].cell_contents)


# def counter():
#     count = 0

#     def increase():
#         nonlocal count
#         count = count + 1
#         return count

#     return increase


# count_func = counter()
# print(count_func())
# print(count_func())
# print(count_func())


# class Counter:
#     def __init__(self):
#         self.count = 0

#     def increase(self):
#         self.count += 1
#         return self.count


# counter_class = Counter()
# print(counter_class.increase())
# print(counter_class.increase())
# print(counter_class.increase())
# print(counter_class.increase())


def log_message(prefix):
    def decorator(func):
        def wrapper(*args, **kwargs):
            print(f"{prefix}: Calling {func.__name__} with arguments {args}")
            result = func(*args, **kwargs)
            print(f"{prefix}: {func.__name__} returned {result}")
            return result

        return wrapper

    return decorator


@log_message("INFO")
def sum(a, b):
    return a + b


sum(3, 4)
