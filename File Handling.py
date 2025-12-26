# Exercise 1: Read a File
# Write a Python program to read the entire contents of a text file named “sample.txt” and print it to the console.
try:
    with open("sample.txt", "r") as spl:
        content = spl.read()
        print(content)
except FileNotFoundError:
    print(f'File Not Found')

# Exercise 2: Read File Line by Line
# Write a Python program to read the text file named “sample.txt” line by line and print each line.
#

with open("sample.txt", "r") as spl:
    for line in spl:
        print(line)

# Exercise 3: Read Specific Lines From a File
# Write a Python program to read only the first 5 lines of “sample.txt”.
with open("sample.txt", "r") as spl:
    for i in range(5):
        line = spl.readline()
        print(line.strip())

# Exercise 4: Count Words From a File
# Create a function that takes a filename as input and returns the total number of words in that file.
def count_words(filename):
    with open(filename, 'r') as hdl:
        total = 0
        for line in hdl:
            words = line.split()
            total = total + len(words)
        return total

entry = input("enter filename: ")
total = count_words(entry)
print(f'Counts: {total}')

# Exercise 5: Count Total Number of Characters in File
# Write a function that takes a filename as input and returns the total number of characters in that file (including spaces and newlines).


def count_character(filename):
    with open(filename, 'r') as hdl:
        total = 0
        content = hdl.read().lower()
        total = len(content)
        return total

entry = input("enter filename: ")
total = count_character(entry)
print(total)

# Exercise 6: Count Specific Word From a File
# Write a program to count the occurrences of a specific word (e.g., “hello”) in a given file.
def count_words(filename, target):
    with (open(filename, 'r') as hdl):
        total = 0
        for lines in hdl:
            words = lines.split()
            for word in words:
                if word.lower() == target.lower():
                    total = total + 1

    return total
entry = input('enter filename: ')
target = 'hello'
total = count_words(entry, "hello")
print(total)

# Write To a File
# Write a Python program to create a new file named “output.txt” and write the string “Hello, PYnative!” into it.
with open("output.txt", "w") as hdl:
    content = hdl.write("Hello PYnative!")
    print(content)

# Append To a File
# Modify the previous program to append the string “This is an appended line.” to the end of “output.txt”.
with open("output.txt", "w") as hdl:
    content = hdl.write("This is an appended line")
    print(content)

# Exercise 9: Copy a File
# Write a program that takes two filenames as input (source and destination) and copies the content of the source file to the destination file.
def intake(filename1, filename2):
    with open(filename1, 'r') as hdl:
        content1 = hdl.read()
    with open(filename2, 'w') as ldl:
        content2 = ldl.write(content1)
    return content2


source = input('enter filename1: ')
destination = input('enter filename2: ')
output = intake(source, destination)
print(output)

# Exercise 10: Read and Write Binary
# Write a program to read data from a binary file (“input.bin”) and write it to another binary file (“output.bin”).
with open('input.bin', 'rb') as hdl:
    content1 = hdl.read()
with open('output.bin', 'wb') as ldl:
    content2 = ldl.write(content1)
print(content2)

# Exercise 11: File Existence Check
# Write a function that takes a filename as input and returns True if the file exists and False otherwise.
import os
def existence(filename):
    return os.path.exists(filename)

entry= input('enter filename: ')
check = existence(entry)
print(check)

# Exercise 12: Get File Size
# Write a program to get the size of a file (in bytes)
import os
def glass(filename):
    return os.path.getsize(filename)

filename = input('enter filename: ')
output = glass(filename)
print(output)

# Exercise 13: Rename a File
# Write a program that takes an old filename and a new filename as input and renames the file. Handle potential errors if the old file doesn’t exist.
import os
def rename(old_file, new_file):
    # if not os.path.exists(old_file):
    #     return f'{old_file} does not exists'
    try:
        os.rename(old_file, new_file)
        return f'{old_file} renamed {new_file}'
    except FileNotFoundError:
        print(f'{old_file} does not exist')

old_file = "eatshit.txt"
new_file = "suckdick.txt"
output = rename(old_file, new_file)
print(output)

# Exercise 14: Delete a File
# Write a program that takes a filename as input and deletes the file. Handle potential errors if the file doesn’t exist.
import os
def delete_file(filename1):
    try:
        os.remove(filename1)
        return f'{filename1} has been deleted'
    except FileNotFoundError:
        return (f'{filename1} does not exist')
    except PermissionError:
        return f'Permission denied. {filename1} could not be deleted'
    except Exception as e:
        return f'An unexpected error occurred {e}'

filename1 = input("Enter filename: ")
output = delete_file(filename1)
print(output)
Herein, a file is deleted. How would u verify if the file has been deleted?


# Exercise 15: Replace In File
# Write a program that reads a text file, replaces all occurrences of a specific word with another word, and writes the modified content to a new file.
with open('file_name1.txt', 'r') as hdl:
    content = hdl.read()
    content = content.replace("specific word", 'another word')

with open('file_name2.txt', "w") as ldl:
    content2 = ldl.write(content)
    print(content2)