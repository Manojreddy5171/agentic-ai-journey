from functools import wraps
def my_decorator(func_name):
    @wraps(func_name)
    def wrapper():
        print("Before function runs")
        func_name()
        print("After function runs")
    return wrapper

@my_decorator
def greet():
    print("Hello from decorators class from @")

greet()
print(greet.__name__)
