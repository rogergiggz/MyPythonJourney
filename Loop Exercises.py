# Exercise 1: Print first 10 natural numbers using while loop
x = 1
while x<=10:
    print(x)
    x = x + 1


# Exercise 2: Print the following pattern
# Write a Python code to print the following number pattern using a loop.
#
# 1
# 1 2
# 1 2 3
# 1 2 3 4
# 1 2 3 4 5

for i in range(1,6):
    for j in range(1, i+1):
        print(j, end =' ')
    print()


# Exercise 3: Calculate sum of all numbers from 1 to a given number
# Write a Python program to accept a number from a user and calculate the sum of all numbers from 1 to a given number
# For example, if the user entered 10, the output should be 55 (1+2+3+4+5+6+7+8+9+10)
# Expected Output:
# Enter number 10
# Sum is:  55
# while True:
#     try:
#         user_entry = int(input('enter a number:'))
#         if user_entry < 0:
#             print("please enter a positive number")
#             continue
#         total = sum(range(user_entry+1))
#         print(total)
#         break
#     except ValueError:
#         print('please enter a number')


# total = 0
# while True:
#     try:
#         user_entry = int(input('enter a number: '))
#         if user_entry < 0:
#             print('please enter a positive number')
#             continue
#         for num in range(user_entry+1):
#             total = total + num
#         print(total)
#         break
#
#
#     except ValueError:
#         print("Please enter a number")


# Exercise 4: Print multiplication table of a given number
# Given:
# num = 2
# Expected output:
# 2
# 4
# 6
# 8
# 10
# 12
# 14
# 16
# 18
# 20

for num in range(1,11):
    print(num*2)
#
# Exercise 5: Display numbers from a list using a loop
# Write a Python program to display only those numbers from a list that satisfy the following conditions
#
# The number must be divisible by five
# If the number is greater than 150, then skip it and move to the following number
# If the number is greater than 500, then stop the loop
# Given:
#
# numbers = [12, 75, 150, 180, 145, 525, 50]
# Expected output:
#
# 75
# 150
# 145
# numbers = [12, 75, 150, 180, 145, 525, 50]
# for num in numbers:
#     if num > 500:
#         break
#     elif num > 150:
#         continue
#     elif num % 5 == 0:
#         print(num, end =' ')

# Exercise 6: Count the total number of digits in a number
# Write a Python program to count the total number of digits in a number using a while loop.
# For example, the number is 75869, so the output should be 5
num = 75869
count = 0
while num >0:
    num = num//10
    count = count + 1
print(count)

# Exercise 7: Print the following pattern
# Write a Python program to print the reverse number pattern using a for loop.
#
# 5 4 3 2 1
# 4 3 2 1
# 3 2 1
# 2 1
# 1

for i in range(5, 0, -1):
    for j in range(i, 0, -1):
        print(j, end= ' ')
    print()

# Exercise 8: Print list in reverse order using a loop
# Given:
#
# list1 = [10, 20, 30, 40, 50]
# Expected output:
# 50
# 40
# 30
# 20
# 10
# list1 = [10, 20, 30, 40, 50]
# list2 = reversed(list1)
# for num in list2:
#     print(num, end =' ')

# Exercise 9: Display numbers from -10 to -1 using for loop
# Expected output:
#
# -10
# -9
# -8
# -7
# -6
# -5
# -4
# -3
# -2
# -1

# number = [-1,-2, -3, -4, -5, -6, -7, -8, -9, -10]
# number1 = reversed(number)
# for i in number1:
#     print(i, end=' ')

for num in range(-10,0):
    print(num)

# Exercise 10: Display a message “Done” after the successful execution of the for loop
# For example, the following loop will execute without any error.
#
# Given:
#
# for i in range(5):
#     print(i)

for i in range(5):
    print(i)
print("Done!")

# Exercise 11: Print all prime numbers within a range
# Given:
# # range
# start = 25
# end = 50
# Expected output:
# Prime numbers between 25 and 50 are:
# 29
# 31
# 37
# 41
# 43
# 47
# for i in range (25,51):
#         for j in range(2,i):
#             if i%j == 0:
#                 break
#         else:
#             print(i, end=' ')

# Exercise 12: Display Fibonacci series up to 10 terms
# Have you ever wondered about the Fibonacci Sequence? It’s a series of numbers in which the next number is found by adding up the two numbers before it.
# The first two numbers are 0 and 1.
#
# For example, 0, 1, 1, 2, 3, 5, 8, 13, 21. The next number in this series is 13 + 21 = 34.
#
# Expected output:
# Fibonacci sequence:
# 0  1  1  2  3  5  8  13  21  34

# num1, num2 = 0, 1
# for i in range(10):
#     print(num1, end=' ')
#     next_num = num1 + num2
#     num1= num2
#     num2 = next_num

# Exercise 13: Find the factorial of a given number
# Write a Python program to use for loop to find the factorial of a given number.
# The factorial (symbol: !) means multiplying all numbers from the chosen number down to 1.
# For example, a factorial of 5! is 5 × 4 × 3 × 2 × 1 = 120
# Expected output:
# 120

n =1
for i in range(1,6):
   n = n*i
   print(n)

# Exercise 14: Reverse a integer number
# Given:
# 76542
# Expected output:
# 24567

numb = 76542
reverse_num = 0
while numb>0:
    remainder = numb%10
    numb = numb // 10
    reverse_num = (reverse_num*10) + remainder
print(reverse_num)

# Exercise 15: Print elements from a given list present at odd index positions
# Given:
# my_list = [10, 20, 30, 40, 50, 60, 70, 80, 90, 100]
# Note: The list index always starts at 0
# Expected output:
# 20 40 60 80 100
# my_list = [10, 20, 30, 40, 50, 60, 70, 80, 90, 100]
# print(len(my_list))
# new = my_list[1::2]
# for num in new:
#     print(num, end=' ')

# Exercise 16: Calculate the cube of all numbers from 1 to a given number
# Write a Python program to print the cube of all numbers from 1 to a given number
# Given:
# input_number = 6
# Expected output:
# Current Number is : 1  and the cube is 1
# Current Number is : 2  and the cube is 8
# Current Number is : 3  and the cube is 27
# Current Number is : 4  and the cube is 64
# Current Number is : 5  and the cube is 125
# Current Number is : 6  and the cube is 216

for num in range(1,7):
    cube = num**3
    print(f'Current Number is : {num} and the cube is {cube}')

# Exercise 17: Find the sum of a series of a number up to n terms
# Write a program to calculate the sum of this series up to n terms.
# For example, if the number is 2 and the number of terms is 5, then the series will be 2+22+222+2222+22222=2469
# Given:
# # number of terms
# num = 2
# terms = 5
# Expected output:
# 24690
n =2
total = 0
for num in range(1,6):
    #print(n)
    total = total + n
    n = (n * 10) + 2

print(total)

# Exercise 18: Print the following pattern
# Write a program to print the following start pattern using the for loop
#
# *
# * *
# * * *
# * * * *
# * * * * *
# * * * *
# * * *
# * *
# *

for i in range(1,6):
    print("*" * i)

for j in range(4, 0, -1):
    print('*' * j)

# Exercise 19: Print Full Multiplication Table
# The multiplication table from 1 to 10 is a table that shows the products of numbers from 1 to 10.
# Write a code to generates a complete multiplication table for numbers 1 through 10.
# Given:
# multiplication table of: 1
#  1 2 3 4 5 6 7 8 9 10
# multiplication table of: 2
#  2 4 6 8 10 12 14 16 18 20
# multiplication table of: 3
#  3 6 9 12 15 18 21 24 27 30
# ...
# multiplication table of: 10
#  10 20 30 40 50 60 70 80 90 100


for i in range(1,11):
    print(f'The multiplication table for {i} is: ')
    for j in range(1,11):
       print(i*j, end = ' ')

    print()

# Exercise 20: Print the alternate numbers pattern
# Pattern:
# 1
# 2 3
# 4 5 6
# 7 8 9 10
# 11 12 13 14 15

n = 1
for i in range(1,6):
    for j in range(i):
        print(n, end= ' ')
        n = n +1
    print()

# Exercise 21: Flatten a nested list using loops
# Write a program to flatten a nested list using loops.
# Given:
# nested_list = [1, [2, 3], [4, 5, 6], 7, [8, 9]]
# # write function 'flatten_list' to flatten a nested list
# flattened = flatten_list(nested_list)
# print("Flattened list:", flattened)
#
# # Output: [1, 2, 3, 4, 5, 6, 7, 8, 9]

nested_list = [1, [2, 3], [4, 5, 6], 7, [8, 9]]
flattened = []
def flatten_list(nested_list):

    for item in nested_list:
        #if type(item) == list:
        if isinstance(item,list):
            for num in item:
                flattened.append(num)
        else:
            flattened.append(item)
    return flattened

flattened = flatten_list(nested_list)
print(f'Flattened list: {flattened}')


# Exercise 22: Find largest and smallest digit in a number
# Write a program in Python identifies the digit with the highest value and the digit with the lowest value within that number.
#
# Input:
#
# num1 = 9876543210
# num2 = -5082
# Output:
# Largest digit in 9876543210: 9
# Smallest digit in 987654321: 1
#
# Largest digit in -5082: 8
# Smallest digit in -5082: 0

num1 = 9876543210
num2 = -5082

# convert1 = str(abs(num1))
# convert2 = str(abs(num2))

def digit(number):
    number = str(abs(number))
    largest = max(number)
    smallest = min(number)
    print(f'The Largest digit in {number} : {largest}')
    print(f'The Smallest digit in {number} : {smallest}')

digit(num1)
digit(num2)