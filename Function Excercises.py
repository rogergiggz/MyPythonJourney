# Write a program to create a function show_employee() with the following specifications:
# It should accept the employee’s name and salary.
# It should display both the name and salary.
# If the salary is not provided in the function call, it should default to 9000.


def show_employee(name, salary = 9000):
    print("Name", name, "Salary", salary)
    if not "salary":
       print("Name", name, "Salary", salary == 9000)

show_employee("Ben", 12000)
show_employee("Jessa")

# Define an outer function that accepts two parameters, a and b.
# Inside this outer function, define an inner function that calculates the sum of a and b.
# The outer function should then add 5 to this sum.
# Finally, the outer function should return the resulting value.”

def outer(a,b):
    pass

    def inner(a,b):
        return (a + b)

    value = 5 + inner(a,b)
    return value

print(outer(3,7))


# Exercise 6: Create a recursive function
# Write a program to create a recursive function that calculates the sum of numbers from 0 to 10.
# A recursive function is a function that calls itself repeatedly.
# Expected Output:
# 55

def recursive(n):
    if n == 0:
        return 0
    else:
        return n + recursive(n-1)

output = recursive(10)
print(output)

# Exercise 7: Assign a different name to function and call it through the new name
# Below is the function display_student(name, age). Assign a new name show_student(name, age) to it and call it using the new name.

def display_student(name,age):
    print("Name", name, "Age", age)



display_student("Emma", 26)
show_student = display_student
show_student("Emma", 26)

# Exercise 8: Generate a Python list of all the even numbers between 4 to 30

lst = []
for number in range(4,30):
    if number%2 == 0:
        lst.append(number)
print(lst)


lst = [number for number in range (4,30) if number % 2 == 0]
print(lst)

# Exercise 9: Find the largest item from list
# Given: x = [4, 6, 8, 24, 12, 2]

x = [4, 6, 8, 24, 12, 2]
print(max(x))
print(min(x))

# Exercise 10: Call Function using both positional and keyword arguments
# Define a function describe_pet(animal_type, pet_name) that prints a description of a pet. Call this function using both positional and keyword arguments.

def describe_pet(animal_type, pet_name):
  print(f'I have a {animal_type} called {pet_name}')
describe_pet("cat", "cindy")
describe_pet(animal_type = "dog", pet_name = "george")


# Exercise 11: Create a function with keyword arguments
# The exercise requires you to create a function that can accept any number of keyword arguments.
# A keyword argument is where you specify the name of the argument along with its value (e.g., name="Alice", age=30).
# Inside the function, you need to access these arguments and print them in a key-value format.
# Create a function print_info(**kwargs) that accepts keyword arguments and prints the key-value pairs. Call it with different keyword arguments



def print_info(**kwargs):
    for key, value in kwargs.items():
        print(f'{key} : {value}')




print_info(age = 13, pet_type = "dog", name = "ben", gender = "trans")

# Exercise 12: Modifies global variable
# Define a global variable global_var = 10. Write a function that modifies a global variable value.

global_var = 10
def modify_global_var():
    global global_var
    global_var = 20

modify_global_var()
print(global_var)

#Exercise 13: Write a recursive function to calculate the factorial
# Write a recursive function to calculate the factorial of a non-negative integer.

def recursive(n):
    if n == 0:
        return 1
    else:
       return n * recursive(n-1)


result = recursive(8)
print(result)

# Exercise 14: Create a lambda function that squares a given number
# A lambda function in Python is a small anonymous function defined using the lambda keyword.
# The syntax is lambda arguments: expression. The expression is evaluated and returned.

result = lambda x: x + 2
x = 10
output = result(x)
print(output)

# Exercise 15: Use a lambda with the filter() function to get all even numbers from a list
# Given: numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
given = list(filter(lambda x: x % 2 == 0, numbers))
print(given)

# Exercise 16: Use a lambda with the map() function to double each element in a list
# Given: numbers = [1, 2, 3, 4, 5]

numbers = [1, 2, 3, 4, 5]
output = list(map(lambda x: x*2, numbers))
print(output)

# Exercise 17: Use a lambda with the sorted() function to sort a list of tuples based on the second element
# Given: data = [('apple', 5), ('banana', 2), ('cherry', 8), ('date', 1)]

data = [('apple', 5), ('banana', 2), ('cherry', 8), ('date', 1)]
result = sorted(data, key = lambda item: item[1],)
print(result)

# Exercise 18: Create Higher-Order Function
# Write a function apply_operation(func, x, y) that takes a function func and two numbers x and y as arguments, and returns the result of calling func(x, y).
# Demonstrate its use with different functions (e.g., addition, subtraction).

def apply_operations(func, x,y):
     return func(x,y)

addition = lambda x,y: x+y
result = apply_operations(addition, 7,3)
print(result)

def multiplication(x,y):
    return x*y

outcome = apply_operations(multiplication, 2,4)
print(outcome)

subtraction = lambda x,y: x-y
result = apply_operations(subtraction, 9,7)
print(result)

def agent(x,y):
    return x%y == 0

remainder = apply_operations(agent,10,2)
print(remainder)

