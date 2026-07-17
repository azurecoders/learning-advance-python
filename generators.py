def generator_function():
    print("begin")
    for i in range(3):
        print(f"Iteration # {i}")
        yield i
        print("Post yield")
    print("end")


# generator_instance = generator_function()

# print(generator_instance)
# print(type(generator_instance))

# print(iter(generator_instance) is generator_instance)

# item = next(generator_instance)

# gen = generator_function()
# print(next(gen))
# print(next(gen))
# print(next(gen))
# print(next(gen))

# for i in generator_function():
# print(i)

# print(list(generator_function()))


def digits(string):
    for ch in string:
        if ch.isdecimal():
            yield ch
        else:
            yield


print(list(digits("March 21")))
