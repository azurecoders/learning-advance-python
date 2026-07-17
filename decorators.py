import functools
import time
import random

# def log_function_call(func):
#     """A simple decorator to log when a function is called."""

#     @functools.wraps(func)
#     def wrapper(*args, **kwargs):
#         print(f"Calling function: '{func.__name__}'...")
#         result = func(*args, **kwargs)
#         print(f"Finished function: '{func.__name__}'...")
#         return result

#     return wrapper


# @log_function_call
# def greet(name):
#     """Prints a simple greeting."""
#     print(f"Hi, {name}")


# greet("Alice")
# print(greet.__name__)
# print(greet.__doc__)


# def my_decorator_factory(arg1, arg2):
#     print(f"Factory recieved: {arg1}, {arg2}")

#     def decorator(func):
#         print(f"Decorator recieved function: {func.__name__}")

#         @functools.wraps(func)
#         def wrapper(*args, **kwargs):
#             print("Wrapper is executing before the function...")
#             result = func(*args, **kwargs)
#             print("Wrapper is executing after the function...")
#             return result

#         return wrapper

#     return decorator


# @my_decorator_factory(3, 4)
# def greet(name):
#     """Prints a simple greeting."""
#     print(f"Hi, {name}")


# greet("Alice")


def auto_retry(retries=3, delay=1):
    def decorator(func):

        @functools.wraps(func)
        def wrapper(*args, **kwargs):

            for i in range(retries):
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    attempt = i + 1
                    print(f"Attempt {attempt}/{retries} failed for {func.__name__}")

                    if attempt < retries:
                        print(f"Retrying in {delay} second (s)...")
                        time.sleep(delay)
                    else:
                        print("All retry failed")
                        raise e

        return wrapper

    return decorator


@auto_retry(retries=5, delay=2)
def flaky_api_call(user_id):
    if random.random() < 0.55:
        raise IOError(f"Network Error: Couldn't fetch data for user {user_id}")

    print(f"Success! Fetched data for user {user_id}")
    return {"id": user_id, "data": "Sample Data"}


try:
    print("--- First Call ---")
    data = flaky_api_call(123)
    print("--- First Call End")

except Exception as e:
    print(f"First call permanently failed: {e}")

print("\n" + "=" * 30 + "\n")

try:
    print("--- Second Call ---")
    data = flaky_api_call(123)
    print("--- Second Call End")

except Exception as e:
    print(f"First call permanently failed: {e}")
