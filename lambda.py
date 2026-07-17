from functools import reduce

square = lambda x: x * x
print(square(5))

greet = lambda: "Hello"
print(greet())

double = lambda x: x * 2
print(double(3))

multiply = lambda a, b: a * b
print(multiply(3, 4))

average = lambda a, b, c: (a + b + c) / 3
print(average(10, 20, 30))


def calculate(func, number):
    return func(number)


print(calculate(lambda x: x * x, 10))

students = [
    ("Ali", 80),
    ("Ahmed", 65),
    ("Sara", 95),
]


# def get_marks(student):
#     return student[1]


# students.sort(key=get_marks)
# print(students)

# students.sort(key=lambda student: student[1])
# print(students)

top = max(students, key=lambda student: student[1])
print(top)

bottom = min(students, key=lambda student: student[1])
print(bottom)

numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]


def is_even(x):
    return x % 2 == 0


evens = filter(is_even, numbers)
print(list(evens))

lambda_evens = filter(lambda x: x % 2 == 0, numbers)
print(list(lambda_evens))

result = map(lambda x: x**2, numbers)
print(list(result))

reduce_result = reduce(lambda a, b: a + b, numbers)
print(reduce_result)

check = lambda age: "Adult" if age >= 18 else "Minor"

print(check(20))
print(check(14))


def power(n):
    return lambda x: x**n


square = power(2)
cube = power(3)

print(square(5))
print(cube(5))

temperatures = [0, 10, 20, 30]

fahrenheit = list(map(lambda c: c * 9 / 5 + 32, temperatures))
print(fahrenheit)
