from functools import reduce, partial, wraps

# numbers = [1, 2, 3, 4]

# result = reduce(lambda a, b: a + b, numbers)

# print(result)


# def power(base, exponent):
#     return base**exponent


# square = partial(power, exponent=2)
# print(square(5))


def logger(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        print("Calling function")
        return func(*args, **kwargs)

    return wrapper


@logger
def sum(a, b):
    print(a + b)


sum(3, 4)
