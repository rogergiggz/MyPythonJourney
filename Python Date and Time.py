# Exercise 1: Print Current Date and Time
from datetime import datetime

#dt = datetime.now()
#print(dt)
print(datetime.now().strftime('%A-%B-%d-%Y %I:%M%p:%S'))

#ALTERNATE SOLN using gmtime
from time import gmtime, strftime
print(strftime('%m-%d-%Y %I:%M:%S',gmtime()))

# Exercise 2: Convert String Into Datetime Object
# Write a code to convert the given date in string format into a Python DateTime object.
# Given:
# date_string = "Feb 25 2020 4:20PM"
# Expected output:
# 2020-02-25 16:20:00

from datetime import datetime
date_string = "Feb 25 2020 4:20PM"
dt_obj = datetime.strptime(date_string, "%b %d %Y %I:%M%p")
print(dt_obj)
print(dt_obj.strftime("%b %d %Y %I:%M%p"))

# Exercise 3: Subtract a Week From a Given Date
# Write a code to subtract a week (7 days) from a given date.
# Given:

from datetime import datetime, timedelta
given_date = datetime(2020, 2, 25)
one_week = 7
diff = given_date - timedelta(days = one_week)
print(diff)

# Exercise 4: Format DateTime
# Write a code to print date in the following format.
# Day_name  Day_number  Month_name  Year
# Given:
# given_date = datetime(2020, 2, 25)
# Expected output: Tuesday 25 February 2020

from datetime import datetime
given_date = datetime(2020, 2, 25)
str_date = datetime.strftime(given_date, "%A %d %B %Y")
print(str_date)

# Exercise 5: Find Day of Week
# Write a code to find the day of the week of a given date.
# Given:
# given_date = datetime(2020, 7, 26)
# Expected output:
# Sunday


from datetime import datetime
given_date = datetime(2020, 7, 26)
date_obj = given_date.strftime('%A')
print(date_obj)

#ALTERNATIVELY
date_obj = given_date.weekday()
print(date_obj)
dow = ["Mon", "Tues", "Wed", "Thurs", "Fri", "Sat", 'Sun']
print(dow[date_obj])

# Exercise 6: Add Week to Given Date
# Write a code to add a week (7 days) and 12 hours to a given date.
#
# Given:
#
# # 2020-03-22 10:00:00
# given_date = datetime(2020, 3, 22, 10, 0, 0)
# Expected output:
#
# 2020-03-29 22:00:00

from datetime import datetime, timedelta
given_date = datetime(2020, 3, 22, 10, 0, 0)
week = 7
hours = 12
diff = given_date + timedelta(days = week, hours = 12)
print(diff)

# Exercise 7: Print Current Time in Milliseconds
import time
milli = int(round(time.time()*1000))
print(milli)

# Exercise 8: Convert Datetime into String
# Write a code to convert a given datetime object into a string.
# Given:
# given_date = datetime(2020, 2, 25)
# Expected output:
# "2020-02-25 00:00:00"

from datetime import datetime
given_date = datetime(2020, 2, 25)
date_obj = datetime.strftime(given_date, '%Y-%m-%d %H:%M:%S')
print(date_obj)

# Exercise 9: Calculate the date 4 months from the current date
# Given:
# # 2020-02-25
# given_date = datetime(2020, 2, 25).date()
# Expected Output:
# 2020-06-25

from datetime import datetime
from dateutil.relativedelta import relativedelta
given_date = datetime(2020, 2, 25).date()
new_date = given_date + relativedelta(months = 4)
print(new_date)

# Exercise 10: Calculate Days Between Two Dates
# Write a code to calculate the days between two dates.
# Given:
# # 2020-02-25
# date_1 = datetime(2020, 2, 25)
#
# # 2020-09-17
# date_2 = datetime(2020, 9, 17)
# Expected output:
#
# 205 days

from datetime import datetime, timedelta
date_1 = datetime(2020, 2, 25).date()
date_2 = datetime(2020, 9, 17).date()
diff = date_2 - date_1
print(diff.days)