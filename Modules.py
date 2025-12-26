#
# import subprocess
# try:
#     completed = subprocess.run(['python3', 'other.py'], capture_output=True, text = True, check = True)
#     print(type(completed))
#
#     print('args', completed.args)
#     print('returncode', completed.returncode)
#     print('stderr', completed.stderr)
#     print('stdout', completed.stdout)
#
# except subprocess.CalledProcessError as ex:
#     print(ex)
#
# explain this to me like a beginner. I'm so lost'

print("hello", "world")
x = 5
y = complex(x)
print(y)
mylist = ['apple', 'banana', 'cherry']
i = 0
while i < len(mylist):
    print(mylist[i])
    i = i + 1

def func1(*args):
    print(args)

func1(20, 40, 60)

def calculation(a,b):
    return a+b, a - b

res = calculation(40,10)
print(res)




    # try:
    #     name_of_employee = int(input("Enter employee name: "))
    #     salary = int(input ("Enter employee salary: "))
    # except ValueError:
    #     print("Please enter a valid number")