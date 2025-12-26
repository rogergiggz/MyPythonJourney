# Exercise 1: Generate 3 Random Integers
# Write a code to generate 3 random integers between 100 and 999 which is divisible by 5
import random
# for num in range(100,1000):
#     if num%5 == 0:
#         print(num)
#
numbers =random.sample([num for num in range(100,1000) if num % 5 == 0],4)
print(numbers)

#Usinhg random.choices allows the possibility of repeated numbers
possible_duplic = [random.choices([num for num in range(100,1000) if num % 5 == 0]) for _ in range(3)]
print(possible_duplic)

# Exercise 2: Random Lottery Pick
# Write a code to generate 100 random lottery tickets and pick two lucky tickets from it as a winner.
# Note you must adhere to the following conditions:
# The lottery number must be 10 digits long.
# All 100 ticket number must be unique.

import random
lott_num = random.sample(range(1_000_000_000,10_000_000_000), 100)
print(lott_num)
winner = random.sample(lott_num,2)
print(winner)

# Exercise 3: Generate 6 digit Random Secure OTP
import random
secure_OTP = random.randint(100_000,999_999)
print(secure_OTP)

# Exercise 4: Pick Random Character
# Write a code to select a random character from a given string name = 'pynative'.
name = 'pynative'
import random
rand_char = random.choice(name)
print(rand_char)

# Exercise 5: Generate Random String
# # Write a code to generate random string of length 5.
# # Note: String must be the combination of the UPPER case and lower case letters only. No numbers and a special symbol.
import random
import string
letters = string.ascii_letters
rand_str = "".join(random.choice(letters) for _ in range(5))
print(rand_str)

# Exercise 6: Generate Random Password
# Write a code to generate a random password which meets the following conditions.
# Password length must be 10 characters long.
# It must contain at least 2 upper case letters, 1 digit, and 1 special symbol.

import random
import string
upper = string.ascii_uppercase
lower = string.ascii_lowercase
numbers = string.digits
symbol = string.punctuation

password = [random.choice(upper), random.choice(upper), random.choice(numbers), random.choice(symbol)]
remaining_len = 10 - len(password)
all_char = upper+lower+numbers+symbol
password = password + [random.choice(all_char) for _ in range(remaining_len)]
random.shuffle(password)
random_pass = ''.join(password)
print(random_pass)
#
# Exercise 7: Calculate Multiplication
# Write a code to calculate multiplication of two random float numbers.
# Note:
# First random float number must be between 0.1 and 1
# Second random float number must be between 9.5 and 99.5

import random
first_num = random.uniform(0.1,1)
second_num = random.uniform(9.5, 99.5)
multi = first_num * second_num
print(multi)

import random
random.seed('roger')
print(random.randint(1,10))
print(random.randint(1,10))

# Exercise 8: Generate Random Token and URL
# Write a code to generate random secure token of 64 bytes and random URL.
import secrets
sec_byte = secrets.token_hex(64)
print(sec_byte)
rand_url = secrets.token_urlsafe(16)
print(rand_url)

# Exercise 9: Dice Roll
# Write a code to roll dice in such a way that every time you get the same number.
# Dice has 6 numbers (from 1 to 6). Roll dice in such a way that every time you must get the same output number. do this 5 times.
# Given:
import random
dice = [1, 2, 3, 4, 5, 6]
for i in range(5):
    random.seed(8)
    choice = random.choice(dice)
    print(choice)
     #OR

import random
dice = [1, 2, 3, 4, 5, 6]
choice = random.choice(dice)
for _ in range(5):
    print(choice)

import random
random.seed(0)
choice = random.randint(1, 6)
for _ in range(5):
    print(choice)

# Exercise 10: Generate Random Date
# Write a code to generate a random date between given start and end dates.
# Steps:
#1) the start & end dates are in string format. we need to convert to a form that Python can use. Convert string dates into structured date using
# strptime(with the given date). The result will give u the date & time in a format that Python can understand
# 2) Convert the structured time into timestamps(Unix epoch aka seconds from Jan 1st 1970). This will give u the time in seconds. Python CANNOT select
# a random date from structured time. However, it can pick from a timestamp. Additionally, it is easier for random.uniform to work with this format
# 3) Use random.uniform() to select a random time. random.uniform() works with float numbers & since timestamps are floating numbers.
# 4) convert timestamp back to string format time using strftime()


import random
import time

random.seed(time.time())
def getRandomDate(startDate, endDate ):
    start_time = time.strptime(startDate, '%m/%d/%Y')
    end_time = time.strptime(endDate, '%m/%d/%Y')

    st_conv = time.mktime(start_time)
    et_conv = time.mktime(end_time)

    ran_date = random.uniform(st_conv, et_conv)
    print(ran_date)

    str_date = time.strftime('%m/%d/%Y', time.localtime(ran_date))
    return str_date


print ("Random Date = ", getRandomDate("1/1/2016", "12/12/2018"))






