# create a function that says hello to a user
def say_hello(name):
    return f"Hello, {name}!"

say_hello("Alice")  # Output: "Hello, Alice!"
# Return values
def add_numbers(a, b):
    return a + b

result = add_numbers(5, 3)
print(result)  # Output: 8

# lambda functions
square = lambda x: x ** 2
print(square(4))  # Output: 16