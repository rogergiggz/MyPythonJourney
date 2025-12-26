# Exercise 1: Accept Numbers From User
# Write a program to accept two integer numbers from the user and calculate their product.

# user_entry1 = int(input("enter a number: "))
# user_entry2 = int(input("enter another number: "))
# product = user_entry1*user_entry2
# print(f'Product of the two integers are {product}')

# Exercise 2: Format Output String
# Write a program to display four string “My, “Name“, “Is“, “James” as “My**Name**Is**James“.
# Use the print() function to format the given words in the specified format. Display the ** separator between each string.
 #Given:
str1 = 'My'
str2 = 'Name'
str3 = 'Is'
str4 = 'James'

combo1 = str1 + " " + str2 + " " + str3 + " " + str4
print(combo1)
combo = str1 + "**" + str2 + "**" + str3 + "**" + str4
print(combo)
print(str1, str2, str3, str4, sep = ' ')


# Exercise 3: Display Decimal Number to Octal using print() function
# Given:
num = 8
print(oct(num))
print(oct(num)[2:])

oct_num = "347"
decimal = int(oct_num,8)
print(decimal)

# Exercise 4: Display Float Number with 2 Decimal Place
num = 458.541315
print(f'{num:.2f}')
print(round(num,5))

# Exercise 5: Accept a list of 5 float numbers as an input from the user
# e1 = float(input("Enter a num: "))
# e2 = float(input("Enter a num: "))
# e3 = float(input("Enter a num: "))
# e4 = float(input("Enter a num: "))
# e5 = float(input("Enter a num: "))
# lst = e1, e2, e3, e4, e5
# print(lst)
# new = list(lst)
# print(new)

# lst = []
# for num in range(5):
#     output = float(input("Enter a number: "))
#     lst.append(output)
# print(lst)


# Exercise 6: Write all content of a file into a new file by skipping line number 5
# Given test.txt file:
# test.txt =
# line1
# line2
# line3
# line4
# line5
# line6
# line7

# with open("test.txt", 'r') as fp:
#     lines = fp.readlines()
# #This method returns all lines from a file as a list
# with open("new_file.txt", 'w') as fp:
#     count = 0
#     for line in lines:
#         if count ==4:
#             count = count + 1
#             continue
#     else:
#         fp.write(line)
#         count = count + 1
#                OR
# with open('new_file.txt', 'w') as fp:
#     for line_no, line in enumerate(lines, start = 1):
#         if line_no == 5:
#             continue
#         fp.write(line)

# Write a program to take three names as input from the user in a single call to the input() function.

# name1, name2,  name3 = input('Enter three names: ').split()
# print(f'Name1: {name1}')
# print(f'Name2: {name2}')
# print(f'Name3: {name3}')

# Exercise 8: Format variables using string.format() method
# Write a program to use the string.format() method to format the following three variables according to the expected output.
# Given:
# totalMoney = 1000
# quantity = 3
# price = 450
# Expected output: I have 1000 dollars so I can buy 3 football for 450.00 dollars

totalMoney = 1000
quantity = 3
price = 450


print(f'I have {totalMoney} dollars so I can buy {quantity} football for {price:.2f} dollars')

# Check File is Empty or Not
# # Write a program to check if the given file is empty or not
# import os
#
# file_size = os.stat("box.txt").st_size
# if file_size ==0:
#     print("file is empty")
# else:
#     print('file is not empty')


#Exercise 10: Read Line Number 4 from File
# Create a test.txt file and add the below content to it.
# test.txt file:
#
# line1
# line2
# line3
# line4
# line5
# line6
# line7

with open("test.txt", 'w') as nf:
    nf.write('line1\n')
    nf.write('line2\n')
    nf.write('line3\n')
    nf.write('line4\n')
    nf.write('line5\n')
    nf.write('line6\n')
    nf.write('line7\n')

with open('test.txt', 'r') as nf:
    lines = nf.readlines()
    print(lines[3])

#Exercise 11: Percentage Display
#Ask the user for a numerator and a denominator. Calculate the percentage and display it with two decimal places followed by a percent sign (e.g., 75.50%).

# try:
#     numerator = float(input("Enter numerator: "))
#     denominator = float(input("Enter denominator: "))
#     if denominator == 0:
#         print("Denominator cannot be zero")
#
# except ValueError:
#     print("Invalid entry. Enter a non-zero number")
#
# percentage = numerator/denominator
# result = f'{percentage:.2f}%'
# print(result)

#Exercise 12: Interactive Menu
#Create a simple interactive menu with options like “1. Say Hello”, “2. Calculate Square”, “3. Exit”.
# Based on the user’s input, perform the corresponding action

# while True:
#     print('\nMenu: ')
#     print('1. Say Hello')
#     print('2. Calculate Square')
#     print('3. Exit')
#     try:
#         choice = int(input('Select choice(1-3): '))
#     except ValueError:
#         print("please enter a valid number between 1-3")
#
#     if choice == 1:
#         name = input('Enter your name: ')
#         print(f'Say Hello {name}')
#
#     elif choice == 2:
#         try:
#             number = int(input('Enter a number: '))
#             square = number**2
#             print(f'The square of {number} is {square}')
#         except ValueError:
#             print("Please enter a valid number")
#
#     elif choice == 3:
#         print('Exiting...')
#         break
#
#     else:
#         print('Invalid entry. Please enter a number between 1-3')


# Exercise 13: Display Right-Aligned Output
# Ask the user for a word and a number. Print the word right-aligned in a field of width 20, followed by the number.
#
# Expected Output:
#
# Enter a word:  PYnative
# Enter a number:  29
#             PYnative29

# word = input('Enter a word: ')
# number = input('Enter a number: ')
# combo = word+number
# print(f'{word:>20}{number}')

# Exercise 14: Tabular Output from Lists
# You have two lists: names = ["Alice", "Bob", "Charlie"] and scores = [85, 92, 78].
# Print these lists as a simple table with columns “Name” and “Score”.
#
# Expected Output:
#
# Name       Score
# ---------------
# Alice      85
# Bob        92
# Charlie    78

names = ["Alice", "Bob", "Charlie"]
scores = [85, 92, 78]

print("Name               Score")
print('----------------------------')

for name, score in zip(names,scores):
    print(f'{name:<12}{score:>10}')


# Exercise 15: Padding w/ Zeros
# Ask the user for a number. Print this number padded with leading zeros to a width of 5.
# For example, if the input is 12, the output should be “00012“

number = input("enter a number: ")
result = number.zfill(5)
print(result)