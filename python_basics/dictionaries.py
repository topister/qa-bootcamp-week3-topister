# create dictionary
my_dict = {"name": "John", "age": 30, "city": "New York"}

# access values
print(my_dict["name"])  # Output: John
print(my_dict["age"])   # Output: 30
print(my_dict["city"])  # Output: New York

# use a constructor to create a dictionary
my_dict2 = dict(name="Alice", age=25, city="Los Angeles")
print(my_dict2["name"])  # Output: Alice
#  get a value
print(my_dict2["name"])  # Output: John
print(my_dict.get("age"))  # Output: 30

# add a new key-value pair
my_dict["email"] = "john@example.com"

# get dictionary keys and values
print(my_dict.keys())    # Output: dict_keys(['name', 'age', 'city', 'email'])
print(my_dict.values())  # Output: dict_values(['John', 30, 'New York', 'john@example.com'])    

# copy a dictionary
my_dict_copy = my_dict.copy()
my_dict_copy["name"] = "Jane"
print(my_dict["name"])        # Output: John
print(my_dict_copy["name"])   # Output: Jane

# remove items from a dictionary
del my_dict["age"]
print(my_dict)  # Output: {'name': 'John', 'city': 'New York', 'email': 'john@example.com'}
my_dict.pop("city")
print(my_dict)  # Output: {'name': 'John', 'email': 'john@example.com'}

# clear a dictionary
my_dict.clear()

# get length of a dictionary
print(len(my_dict))  # Output: 0

# list of dictionaries
students = [
    {"name": "Alice", "age": 20, "grade": 85},
    {"name": "Bob", "age": 22, "grade": 90},
    {"name": "Charlie", "age": 21, "grade": 78}
]

print(students)
print(students[0]["name"])  # Output: Alice
print(students[1]["name"])  # Output: Bob
print(students[2]["name"])  # Output: Charlie

