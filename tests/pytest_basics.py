# pytest
def get_weather(temperature):
    if temperature < 0:
        return "Freezing"
    elif temperature < 20:
        return "Cold"
    elif temperature < 30:
        return "Warm"
    else:
        return "Hot"

def add(a, b):
    return a + b

def divide(a, b):
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b

# parameterized test
def is_prime(n):
    if n <= 1:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True