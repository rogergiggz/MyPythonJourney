# 1)import sqlite3
# 2) sqlite3.connect(enter name of database.....herein db)
# 3) connect.cursor()
# 4) cursor.execute()
# 5) use cursor.fetchall() or cursor.fetchone() or cursor.fetchmany() to read query result
# 6) use cursor.close() or connection.close() to close cursor & sqlite connection
#
# CREATING A TABLE IN SQLITE3
# import sqlite3
# sqliteCon = None
# try:
#     sqliteCon = sqlite3.connect('SQLite_Python.db')
#     sqlite_create_table_query = '''CREATE TABLE SQLiteDb_developers
#                                 (id INTEGER PRIMARY KEY,
#                                 name TEXT NOT NULL,
#                                 email TEXT NOT NULL UNIQUE,
#                                 joining_date datetime,
#                                 salary REAL NOT NULL);'''
#
#
#     cursor = sqliteCon.cursor()
#     print('Successfully connected to sqlite')
#     cursor.execute(sqlite_create_table_query)
#     sqliteCon.commit()
#     print('sqlite table created')
#     cursor.close()
#
# except sqlite3.Error as error:
#     print('Error while creating sqlite table', error)
#
# finally:
#     if sqliteCon:
#         sqliteCon.close()
#         print('sqlite connection is closed')

import sqlite3
#sqliteCon = None
try:
    sqliteCon = sqlite3.connect('SQLite_Python.db')
    cursor = sqliteCon.cursor()
    sqlite_insert_query = '''INSERT INTO SQLiteDb_developers
                             (id, name, email, joining_date, salary)
                            VALUES 
                           (1, 'Roger', 'giggz4eva@gmail.com', '2012-07-22', 150000)'''
    entry = cursor.execute(sqlite_insert_query)
    sqliteCon.commit()
    print('Entry inserted successfully', cursor.rowcount)
    cursor.close()

except sqlite3.Error as error:
    print("failed to insert entry", error)

finally:
    if sqliteCon:
        sqliteCon.close()
        print('sqlite connection is closed')

# We use parameterized query to insert Python variables into the table.
import sqlite3
sqliteCon = None
def insertVariableIntoTable(id, name, email, joining_date, salary):
    try:
        sqliteCon = sqlite3.connect('SQLite_Python.db')
        cursor = sqliteCon.cursor()
        print('connected to SQLite')

        sqlite_insert_para = '''INSERT INTO SQLiteDb_developers
                            (id, name, email, joining_date, salary)
                            VALUES (?, ?, ?, ?, ?);
                            '''
        data_tuple = (id, name, email, joining_date, salary)
        cursor.execute(sqlite_insert_para, data_tuple)
        sqliteCon.commit()
        print('Python variables inserted successfully')
        cursor.close()

    except sqlite3.Error as error:
        print('Failed to enter python parameters', error)

    finally:
        if sqliteCon:
            sqliteCon.close()
            print('sqlite connection is closed')

insertVariableIntoTable(2, "Leo", "LeoO@yahoo.com", '2015-02-01', 110000)
insertVariableIntoTable(3, "Helena", "Helenloco@gmail.com", '2000-02-01', 160000)

#Using the executemany() query allows u to enter multiple rows all at once.The executemany() method takes two arguments SQL query and records to update

import sqlite3
sqliteCon = None
def insertMultipleRecords(records):
    try:
        sqliteCon = sqlite3.connect('SQLite_Python.db')
        cursor = sqliteCon.cursor()
        print('Successfully connected to SQLite database')

        sqlite_insert_query = '''INSERT INTO SQLiteDb_developers
                                 (id, name, email, joining_date, salary)
                                  VALUES (?, ?, ?, ?, ?);'''
        cursor.executemany(sqlite_insert_query, records)
        sqliteCon.commit()
        print('Records inserted successfully into rows', cursor.rowcount)
        cursor.close()

    except sqlite3.Error as error:
        print('Failed to insert records', error)

    finally:
        if sqliteCon:
            sqliteCon.close()
            print('sqlite connection is closed')

records = [(4, 'Angela', 'angela2@gmail.com', '2013-05-13', 120000 ), (5, 'Penny', 'stfu13@gmail.com', '2019-11-04', 110000),
           (6, 'Bart', 'bart22@aol.com', '2014-07-12', 100000)]

insertMultipleRecords(records)

# Python Select from SQLite Table
# Reading all rows from SQLite table


#How to execute SQLite SELECT Query from python to retrieve rows
import sqlite3

def readSQLiteTable():
    try:
        sqliteCon = sqlite3.connect('SQLite_Python.db')
        cursor = sqliteCon.cursor()
        print('successfully connected to SQLite')

        sqlite_select_query = '''SELECT * from SQLiteDb_developers'''
        cursor.execute(sqlite_select_query)
        records = cursor.fetchall()
        print('Total num of rows are: ', len(records))
        for row in records:
            print("Id: ", row[0])
            print("Name: ", row[1])
            print("Email: ", row[2])
            print("Date Joined: ", row[3])
            print("Salary: ", row[4])
            print('\n')
        cursor.close()

    except sqlite3.Error as error:
        print('Failed to retrieve records', error)

    finally:
        if sqliteCon:
            sqliteCon.close()
            print('sqlite connection is closed')

readSQLiteTable()

# Using Python variable as a parameter for SQLite SELECT Query
import sqlite3

def getDeveloperInfo(Id):
    try:
        sqliteCon = sqlite3.connect('SQLite_Python.db')
        cursor = sqliteCon.cursor()
        print('Successfully connected to SQLite')

        sqlite_select_query = '''SELECT * from SQLiteDb_developers where Id = ?'''
        cursor.execute(sqlite_select_query, (Id,))
        records = cursor.fetchall()
        print('Printing Id', Id)
        for row in records:
            print("Name: ", row[1])
            print("Email: ", row[2])
            print("Date Joined: ", row[3])
            print("Salary: ", row[4])
            print('\n')
        cursor.close()

    except sqlite3.Error as error:
        print('Failed to retrieve records', error)

    finally:
        if sqliteCon:
            sqliteCon.close()
            print('sqlite connection is closed')


getDeveloperInfo(1)


# We use the fetchmany(SIZE) to select a few rows in a table as fetching all uses more space & processing time.

import sqlite3
def readLimitedRows(rowSize):
    try:
        sqliteCon = sqlite3.connect('SQLite_Python.db')
        cursor = sqliteCon.cursor()
        print("Successfully connected to SQLite-->for fetchmany")

        sqlite_select_query = '''SELECT * from SQLiteDb_developers'''
        cursor.execute(sqlite_select_query)
        records = cursor.fetchmany(rowSize)
        print('printing each row \n')
        # if rowSize == 0:
        #     print('No data requested')
        #     return

        for row in records:
            print('Id: ', row[0])
            print("Name: ", row[1])
            print("Email: ", row[2])
            print("Date Joined: ", row[3])
            print("Salary: ", row[4])
            print('\n')
        cursor.close()

    except sqlite3.Error as error:
        print('Failed to get data', error)

    finally:
        if sqliteCon:
            sqliteCon.close()
            print('SQLite is now closed')

readLimitedRows(2)

# When u want to retrieve only one row, we use the cursor.fetchone() method
import sqlite3
def readOneRow(developerName):
    try:
        sqliteCon = sqlite3.connect('SQLite_Python.db')
        cursor = sqliteCon.cursor()
        print('Successfully connected to SQLite -->fetchone discussion')

        sqlite_select_query = '''SELECT * from SQLiteDb_developers where Name = ? Collate NOCASE'''
        cursor.execute(sqlite_select_query, (developerName,))
        records = cursor.fetchone()

        print('Id: ', records[0])
        print("Name: ", records[1])
        print("Email: ", records[2])
        print("Date Joined: ", records[3])
        print("Salary: ", records[4])
        print('\n')
        cursor.close()

    except sqlite3.Error as error:
        print('Failed to get data', error)

    finally:
        if sqliteCon:
            sqliteCon.close()
            print('SQLite is now closed')

readOneRow('helena')

#Python Update SQLite Table

import sqlite3
def updateRow():
    try:
        sqliteCon = sqlite3.connect('SQLite_Python.db')
        cursor = sqliteCon.cursor()
        print('Successfully connected to SQLite-->Update query')

        sqlite_update_query = '''Update SQLiteDb_developers set Name = 'Rog' WHERE Id = 1'''
        cursor.execute(sqlite_update_query)
        sqliteCon.commit()
        print('Record updated successfully')
        cursor.close()

    except sqlite3.Error as error:
        print('Failed to update data', error)

    finally:
        if sqliteCon:
            sqliteCon.close()
            print('SQLite is now closed')

updateRow()

#Commit() saves the changes made to the database permanently. When u INSERT, UPDATE, & DELETE (IUD), the changes happen in memory first & not on disk
# Changes  become permanent once u use commit().
  # When commit is used:
#INSERT → adding new rows

#UPDATE → changing existing rows

#DELETE → removing rows
# When commit is NOT used:

# You don’t need commit() when you are just reading data:
# SELECT → fetching rows
# fetchone(), fetchall(), fetchmany()

# Using Python variables as parameters in SQLite Update Query
import sqlite3
def updateRow(Id, Salary):
    try:
        sqliteCon = sqlite3.connect('SQLite_Python.db')
        cursor = sqliteCon.cursor()
        print("Successfully connected to SQLite --> using para")

        sqlite_update_query = '''Update SQLiteDb_developers set Salary = ? WHERE Id = ?'''
        cursor.execute(sqlite_update_query, (Id, Salary,))
        sqliteCon.commit()
        print("Record updated successfully")
        cursor.close()

    except sqlite3.Error as error:
        print('Failed to update data', error)

    finally:
        if sqliteCon:
            sqliteCon.close()
            print('SQLite is now closed')

updateRow(2, 155000)

# Updating multiple rows in SQLite using executemany(). Herein, executemany() accepts two parameters --> the query & the list of records to be updated

import sqlite3
def updateMany(Records):
    try:
        sqliteCon = sqlite3.connect('SQLite_Python.db')
        cursor = sqliteCon.cursor()
        print('Successfully connected SQLite--> updating multiple records')

        sqlite_update_query = '''Update SQLiteDb_developers 
                            set Salary = ? WHERE Id = ?'''
        cursor.executemany(sqlite_update_query, Records)
        sqliteCon.commit()
        print('Records updated successfully')
        cursor.close()

    except sqlite3.Error as error:
        print('Failed to update data', error)

    finally:
        if sqliteCon:
            sqliteCon.close()
            print('SQLite is now closed')
Records = [(2, 133000), (3, 155001), (4, 162000)]
updateMany(Records)

# We can have an instance whereby multiple columns might need to be updated. Herein, we use cursor.execute() but we parameterize with
# python variables as shown below.
import sqlite3
def updateMany(Id, Email, Salary):
    try:
        sqliteCon = sqlite3.connect('SQLite_Python.db')
        cursor = sqliteCon.cursor()
        print('Successfully connected SQLite--> updating multiple columns')

        sqlite_update_query = '''Update SQLiteDb_developers set
                              Email =?, Salary = ? WHERE Id = ?'''
        variables = (Id, Email, Salary)
        cursor.execute(sqlite_update_query, variables)
        sqliteCon.commit()
        print('Records updated successfully')
        cursor.close()

    except sqlite3.Error as error:
        print('Failed to update data', error)

    finally:
        if sqliteCon:
            sqliteCon.close()
            print('SQLite is now closed')

updateMany(6, 'bartnii2@yahoo.com', 125000)
updateMany(5, 'penny12@aol.com', 121000)

import sqlite3
def updateMany(Id, Email, Salary, Name, joining_date):
    try:
        sqliteCon = sqlite3.connect('SQLite_Python.db')
        cursor = sqliteCon.cursor()
        print('Successfully connected SQLite--> updating with new employees')

        sqlite_update_query = '''Update SQLiteDb_developers set Email =?, Salary = ?, Name = ?, joining_date =? WHERE Id = ?'''
        variables = (Id, Email, Salary, Name, joining_date)
        cursor.execute(sqlite_update_query, variables)
        sqliteCon.commit()
        print('Records updated successfully')
        cursor.close()

    except sqlite3.Error as error:
        print('Failed to update data', error)

    finally:
        if sqliteCon:
            sqliteCon.close()
            print('SQLite is now closed')

# updateMany(6, 'bartnii2@yahoo.com', 125000)
# updateMany(5, 'penny12@aol.com', 121000)
updateMany(7, 'sidpak@gmail.com', 110000, 'Sidney Parker', '01-12-2024')
updateMany(8, 'aubreyg@yahoo.com', 170000, 'Aubrey Graham', '01-12-2009')
updateMany(9, 'teknomiles@gmail.com', 110000, 'Tekno Miles', '01-12-2017')

#Python Delete from SQLite Table
import sqlite3
def removeRecord():
    try:
        sqliteCon = sqlite3.connect('SQLite_Python.db')
        cursor = sqliteCon.cursor()
        print("Successfully connected to SQLite --> delete info")

        sqlite_delete_query = '''DELETE from SQLiteDb_developers WHERE Id = 9'''
        cursor.execute(sqlite_delete_query)
        sqliteCon.commit()
        print("data deleted from database")
        cursor.close()

    except sqlite3.Error as error:
        print('Failed to update data', error)

    finally:
        if sqliteCon:
            sqliteCon.close()
            print('SQLite is now closed')

removeRecord()

# Use Python Variable in a query to Delete Row from SQLite table
import sqlite3
def removeRecord(Id):
    try:
        sqliteCon = sqlite3.connect('SQLite_Python.db')
        cursor = sqliteCon.cursor()
        print("Successfully connected to SQLite --> delete using parameterized varia")

        sqlite_delete_query = '''DELETE from SQLiteDb_developers WHERE Id =?'''
        cursor.execute(sqlite_delete_query,(Id,))
        sqliteCon.commit()
        print("data deleted from database")
        cursor.close()

    except sqlite3.Error as error:
        print('Failed to update data', error)

    finally:
        if sqliteCon:
            sqliteCon.close()
            print('SQLite is now closed')

removeRecord(8)

# Delete multiple rows from SQLite table
import sqlite3
def removeMultiple(Records):
    try:
        sqliteCon = sqlite3.connect('SQLite_Python.db')
        cursor = sqliteCon.cursor()
        print("Successfully connected to SQLite --> delete multiple rows")

        sqlite_delete_query = '''DELETE from SQLiteDb_developers WHERE Id=?'''
        cursor.executemany(sqlite_delete_query, Records)
        sqliteCon.commit()
        print("data deleted from database")
        cursor.close()

    except sqlite3.Error as error:
        print('Failed to update data', error)
        if sqliteCon:
            sqliteCon.rollcall()
            print('Roll back changes due to error')
    finally:
        if sqliteCon:
            sqliteCon.close()
            print('SQLite is now closed')

Records = [(7,), (6,)]
removeMultiple(Records)

#Execute SQL File (scripts) from Python using cursor’s executescript


                #HARDWARE TABLE
import sqlite3
try:
    sqliteCon = sqlite3.connect('SQLite_Python.db')
    cursor = sqliteCon.cursor()
    print('Successfully connected to SQLite -->create Hardware table')

    sqlite_create_table = '''CREATE TABLE hardware (id INTEGER PRIMARY KEY,
                            name TEXT NOT NULL,
                            price REAL NOT NULL);'''
    cursor.execute(sqlite_create_table)
    sqliteCon.commit()
    print('Hardware table created')
    cursor.close()

except sqlite3.Error as error:
    print('Failed to update data', error)
    # if sqliteCon:
    #     sqliteCon.rollcall()
    #     print('Roll back changes due to error')
finally:
    if sqliteCon:
        sqliteCon.close()
        print('SQLite is now closed')

        #SOFTWARE TABLE

import sqlite3
try:
    sqliteCon = sqlite3.connect('SQLite_Python.db')
    cursor = sqliteCon.cursor()
    print('Successfully connected to SQLite -->create Software Table')

    sqlite_create_table = '''CREATE TABLE software (id INTEGER PRIMARY KEY,
                            name TEXT NOT NULL,
                            price REAL NOT NULL);'''
    cursor.execute(sqlite_create_table)
    sqliteCon.commit()
    print('Software table created')
    cursor.close()

except sqlite3.Error as error:
    print('Failed to update data', error)
    # if sqliteCon:
    #     sqliteCon.rollcall()
    #     print('Roll back changes due to error')
finally:
    if sqliteCon:
        sqliteCon.close()
        print('SQLite is now closed')

  #Executing SQLite script from Python
# U can execute ur SQLite script from SQLite command line using .read command.
# SQLite scripts are a set of SQL commands saved as a file (in .sql format)

import sqlite3
try:
    sqliteCon = sqlite3.connect('SQLite_Python.db')
    cursor = sqliteCon.cursor()
    print('Successfully connected to SQLite')

    with open(r'C:\Users\giggz\Desktop\MyPythonJourney\sqliteTable.sql', 'r') as sqlite_file:
        sqlite_content = sqlite_file.read()

    cursor.executescript(sqlite_content)
    print('SQL file successfully opened')
    cursor.close()

except sqlite3.Error as error:
    print('Failed to load SQLite file', error)

finally:
    if sqliteCon:
        sqliteCon.close()
        print('SQLite folder is closed')


import os
print(os.getcwd())
print(os.listdir())

import sqlite3
def convertToBinaryData(filename):
    with open(filename, 'rb') as file:
        blobData = file.read()
        return blobData

#SQLite doesn't store files directly. It stores binary data (bytes); so b4 inserting them, u convert to binary (bytes) aka BLOB.

def insertBLOB(id, name, photo, resume):
    try:
        sqliteCon = sqlite3.connect('SQLite_Python.db')
        cursor = sqliteCon.cursor()
        print('Successfully connected to SQLite')

        sqlite_insert_table = '''INSERT INTO new_employee 
                            (id, name, photo, resume)
                            VALUES (?,?,?,?);'''
        Emphoto = convertToBinaryData(photo)
        Empresume = convertToBinaryData(resume)
        data_tuple = (id, name, Emphoto, Empresume)

        cursor.execute(sqlite_insert_table, data_tuple)
        sqliteCon.commit()
        print('employee data inserted')
        cursor.close()

    except sqlite3.Error as error:
        print('employee data failed to insert', error)

    finally:
        if sqliteCon:
            sqliteCon.close()
            print('SQLite is closed')

insertBLOB(1, "Mary", 'mary_pic.jpg', "mary_resume.pdf")
insertBLOB(2, "Riddle", 'riddle_pic.jpg', "riddle_resume.pdf")

#Retrieve Image and File stored as a BLOB from SQLite Table
import sqlite3

def writeToFile(data,filename):
    with open(filename, 'wb') as file:
        file.write(data)
        print("Stored blob data into: ", filename, "\n")

def readBlobData(Id):
    try:
        sqliteCon = sqlite3.connect('SQLite_Python.db')
        cursor = sqliteCon.cursor()
        print('Successfully connected to SQLite--> retrieving BLOB')

        sqlite_blob_query = '''SELECT * from new_employee where id = ?'''
        cursor.execute(sqlite_blob_query, (Id,))
        record = cursor.fetchall()
        for row in record:
            print("id: ", row[0])
            print("Name: ", row[1])

            photo = row[2]
            resume = row[3]

            writeToFile(photo, f'{row[1]}_photo.jgp')
            writeToFile(resume, f'{row[1]}_resume.pdf')

    except sqlite3.Error as error:
        print('Failed to load SQLite file', error)

    finally:
        if sqliteCon:
            sqliteCon.close()
            print('SQLite folder is closed')

readBlobData(1)


# PRACTICE EXERCISES
# Create Database
# CREATE database python_db;

import sqlite3
try:
    pracCon = sqlite3.connect('python_db.db')
    cursor = pracCon.cursor()
    print('successfully connected to SQLite3')

    sqlite_create_query = '''CREATE TABLE Hospital (Hospital_Id INTEGER NOT NULL PRIMARY KEY, Hospital_Name TEXT NOT NULL, Bed_Count INTEGER NOT NULL);'''

    cursor.execute(sqlite_create_query)
    print('sqlite_create_query TABLE created')

    sqlite_insert_query = '''INSERT INTO Hospital (Hospital_Id, Hospital_Name, Bed_Count) 
                                VALUES 
                            (1, 'Mayo Clinic', 200), 
                            (2, 'Cleveland Clinic', 400), 
                            (3, 'Johns Hopkins', 1000), 
                            (4, 'UCLA Medical Center', 1500);'''

    cursor.executescript(sqlite_insert_query)
    print('Data inserted into Hospital Table')

    pracCon.commit()
    cursor.close()

except sqlite3.Error as error:
    print('Failed to create Table & Insert data', error)

finally:
    if pracCon:
        pracCon.close()
        print('SQLite folder is closed')

import sqlite3
try:
    pracCon = sqlite3.connect('python_db.db')
    cursor = pracCon.cursor()
    print("Successfully connected to SQLite3 database -->doctor Table")

    sqlite_create_query = '''CREATE TABLE Doctor(
                            Doctor_Id INTEGER NOT NULL PRIMARY KEY,
                            Doctor_Name TEXT NOT NULL,
                            Hospital_Id INTEGER NOT NULL,
                            Joining_Date TEXT NOT NULL,
                            Speciality TEXT NOT NULL,
                            Salary INTEGER NOT NULL,
                            Experience INTEGER
                              );'''


    sqlite_insert_query = """INSERT INTO Doctor (Doctor_Id, Doctor_Name, Hospital_Id, Joining_Date, Speciality, Salary, Experience) 
                        VALUES 
                        (101, 'David', 1, '2005-2-10', 'Pediatric', 40000, NULL), 
                        (102, 'Michael', 1, '2018-07-23', 'Oncologist', 20000, NULL), 
                        (103, 'Susan', 2, '2016-05-19', 'Garnacologist', 25000, NULL), 
                        (104, 'Robert', 2, '2017-12-28', 'Pediatric ', 28000, NULL), 
                        (105, 'Linda', 3, '2004-06-04', 'Garnacologist', 42000, NULL), 
                        (106, 'William', 3, '2012-09-11', 'Dermatologist', 30000, NULL), 
                        (107, 'Richard', 4, '2014-08-21', 'Garnacologist', 32000, NULL), 
                        (108, 'Karen', 4, '2011-10-17', 'Radiologist', 30000, NULL);"""


    cursor.executescript(f'''{sqlite_create_query}{sqlite_insert_query}''')
   # cursor.executescript(sqlite_create_query)
    print("Doctor Table Successfully created")

    #cursor.executescript(sqlite_insert_query)
    print('Data successfully inserted')

    pracCon.commit()
    cursor.close()

except sqlite3.Error as error:
    print('Failed to create Table & Insert data', error)

finally:
    if pracCon:
        pracCon.close()
        print('SQLite folder is closed')


#Exercise 1: Connect to your database server and print its version
# Write SQL query to get the database server version.
# Connect to the database and use cursor.execute() to execute this query.
# Next, use cursor.fetchone() to fetch the record.

# Expected Output
#
# Question 2: Read given hospital and doctor details
# Printing Hospital record
# Hospital Id: 2
# Hospital Name: Cleveland Clinic
# Bed Count: 400
#
# Printing Doctor record
# Doctor Id: 105
# Doctor Name: Linda
# Hospital Id: 3
# Joining Date: 2004-06-04
# Specialty: Garnacologist
# Salary: 42000
# Experience: None


import sqlite3
try:
    pracCon = sqlite3.connect('python_db.db')
    cursor = pracCon.cursor()
    print('Successfully connected to the database')

    sqlite_version_query = 'SELECT sqlite_version();'
    cursor.execute(sqlite_version_query)
    version = cursor.fetchone()
    print('sqlite version is: ', version[0])
    cursor.close()

except sqlite3.Error as error:
    print('Failed to obtain sqlite version', error)

finally:
    if pracCon:
        pracCon.close()
        print('SQLite folder is closed')

# Question 2: Fetch Hospital and Doctor Information using hospital Id and doctor Id
# Implement the functionality to read the details of a given doctor from the doctor table and Hospital from the hospital table.
# i.e., read records from Hospital and Doctor Table as per given hospital Id and Doctor Id.

# Given:
# def get_hospital_detail(hospital_id):
#     #Read data from Hospital table
#
# def get_doctor_detail(doctor_id):
#     # Read data from Doctor table
# get_hospital_details(2)
# get_doctor_details(105)

import sqlite3
def hospital_detail(Hospital_Id):

    try:
        praCon = sqlite3.connect('python_db.db')
        cursor = praCon.cursor()
        print('successfully connected to sqlite')

        sqlite_select_query = '''SELECT * from Hospital where Hospital_Id = ?'''
        cursor.execute(sqlite_select_query, (Hospital_Id,))
        records = cursor.fetchall()
        for rows in records:
            print('Hospital Id: ', rows[0])
            print('Hospital Name: ', rows[1])
            print('Bed count: ', rows[2])


        cursor.close()

    except sqlite3.Error as error:
            print('Failed to obtain sqlite version', error)

    finally:
        if pracCon:
            pracCon.close()
            print('SQLite folder is closed')

hospital_detail(2)


def doctor_detail(doctor_id):
    try:
        praCon = sqlite3.connect('python_db.db')
        cursor = praCon.cursor()
        print('successfully connected to SQLite -->get doc info')

        sqlite_select_query = '''SELECT * FROM Doctor where doctor_id =?'''
        cursor.execute(sqlite_select_query, (doctor_id,))
        records = cursor.fetchall()
        for row in records:
            print('Doctor Id: ',  row[0])
            print('Doctor Name: ', row[1])
            print('Hospital Id: ', row[2])
            print('Joining Date: ', row[3])
            print('Speciality: ', row[4])
            print('Salary: ', row[5])
            print('Experience: ', row[6])

        cursor.close()

    except sqlite3.Error as error:
            print('Failed to obtain sqlite version', error)

    finally:
        if pracCon:
            pracCon.close()
            print('SQLite folder is closed')


doctor_detail(105)

# Exercise 3: Get the list Of doctors as per the given specialty and salary
# Note: Fetch all doctors whose salary higher than the input amount and specialty is the same as the input specialty.

import sqlite3
def get_speciality(Speciality, Salary):
    try:
        pracCon = sqlite3.connect('python_db.db')
        cursor = pracCon.cursor()
        print('successfully connected to SQLite -->get doc information')

        sqlite_select_query = '''SELECT *
                                 FROM Doctor
                                 WHERE TRIM(Speciality) = ? AND Salary > ?'''

        cursor.execute(sqlite_select_query, (Speciality, Salary,))
        records = cursor.fetchall()
        for row in records:
            print('Doctor Id: ', row[0])
            print('Doctor Name: ', row[1])
            print('Hospital Id: ', row[2])
            print('Joining Date: ', row[3])
            print('Speciality: ', row[4])
            print('Salary: ', row[5])
            print('Experience: ', row[6])

        cursor.close()

    except sqlite3.Error as error:
        print('Failed to obtain doctor info', error)

    finally:
        if pracCon:
            pracCon.close()
            print('SQLite folder is closed')


get_speciality('Pediatric', 25000)

# Exercise 4: Get a list of doctors from a given hospital
# Note: Implement the functionality to fetch all the doctors as per the given Hospital Id. You must display the hospital name of a doctor.
# Given:
# def get_doctors(hospital_id):
#     #Fetch All doctors within given Hospital
# get_doctors(2)

import sqlite3
def get_doctors(hospital_id):
    try:
        pracCon = sqlite3.connect('python_db.db')
        cursor = pracCon.cursor()
        print('Successfully connected to SQLite --> get list of doc')

        sqlite_select_query = '''SELECT * from Doctor WHERE hospital_id = ?'''
        cursor.execute(sqlite_select_query, (hospital_id,))
        records = cursor.fetchall()
        for row in records:
            print("Doctor Id: ", row[0])
            print("Doctor Name: ", row[1])
            print("Speciality: ", row[4])

        cursor.close()

    except sqlite3.Error as error:
        print('Failed to obtain doctor info', error)

    finally:
        if pracCon:
            pracCon.close()
            print('SQLite folder is closed')

get_doctors(2)

# Operation 5: Update doctor experience in years
# The value of the experience column for each doctor is null. Implement the functionality to update the experience of a given doctor in years.
# Given:
# def update_doctor_experience(doctor_id):

import sqlite3
from datetime import datetime
def update_doctor_experience(doctor_id):
    try:
        pracCon = sqlite3.connect('python_db.db')
        cursor = pracCon.cursor()
        print('successfully connected to SQLite --> update doc experience')

        sqlite_select_query = '''SELECT Joining_date FROM Doctor WHERE doctor_id = ?'''
        cursor.execute(sqlite_select_query, (doctor_id,))
        result = cursor.fetchone()
        joining_date_str = result[0]

        joining_date_obj = datetime.strptime(joining_date_str, '%Y-%m-%d')
        today = datetime.today()
        experience_yrs = today.year - joining_date_obj.year
        if (today.month, today. day) < (joining_date_obj.month, joining_date_obj.day):
            experience_yrs = experience_yrs - 1


        sqlite_update_query = '''UPDATE Doctor set Experience = ? WHERE doctor_id = ?'''
        cursor.execute(sqlite_update_query, (experience_yrs, doctor_id))
        pracCon.commit()
        print('Doctor experience updated')
        cursor.close()

    except sqlite3.Error as error:
        print('Failed to obtain doctor info', error)

    finally:
        if pracCon:
            pracCon.close()
            print('SQLite folder is closed')

update_doctor_experience(101)
update_doctor_experience(102)