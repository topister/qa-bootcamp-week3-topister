# if statement
x = 5
if x > 0:
    print("x is positive")

# if/ else statement
y = -3
if y > 0:
    print("y is positive")
else:
    print("y is not positive")

# if/ elif/ else statement
z = 0
if z > 0:
    print("z is positive")
elif z < 0:
    print("z is negative")
else:
    print("z is zero")

# nested if statements
a = 10
if a > 0:
    if a % 2 == 0:
        print("a is a positive even number")
    else:
        print   ("a is a positive odd number")
else:
    print("a is not a positive number")

# logical operators
b = 7
if b > 0 and b % 2 == 0:
    print("b is a positive even number")
elif b > 0 and b % 2 != 0:
    print("b is a positive odd number")
else:
    print("b is not a positive number")

# or operator
c = -2
if c < 0 or c % 2 == 0:
    print("c is either negative or even")

# not operator
d = 3
if not d < 0:
    print("d is not negative")

# membership operators
fruits = ["apple", "banana", "cherry"]
if "apple" in fruits:
    print("Apple is in the list")
if "orange" not in fruits:
    print("Orange is not in the list")

# identity operators
e = [1, 2, 3]
f = [1, 2, 3]
g = e

if e is f:
    print("e and f are the same object")
if e is g:
    print("e and g are the same object")

# is not operator
if e is not f:
    print("e and f are not the same object")