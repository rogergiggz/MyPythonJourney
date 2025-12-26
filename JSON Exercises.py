# Exercise 1: Convert the following dictionary into JSON format
# data = {"key1" : "value1", "key2" : "value2"}
# Expected Output:
#
# data = {"key1" : "value1", "key2" : "value2"}

data = {"key1" : "value1", "key2" : "value2"}
import json
json_data = json.dumps(data)
print(json_data)

# Exercise 2: Access the value of key2 from the following JSON
# import json
# sampleJson = """{"key1": "value1", "key2": "value2"}"""
# # write code to print the value of key2
import json
sampleJson = """{"key1": "value1", "key2": "value2"}"""
import json

content = json.loads(sampleJson)
print(content['key2'])
print(type(content))

# Exercise 3: PrettyPrint following JSON data
# PrettyPrint following JSON data with indent level 2 and key-value separators should be (",", " = ").
#
# sampleJson = {"key1": "value1", "key2": "value2"}
# Expected Output:
# {
#   "key1" = "value2",
#   "key2" = "value2",
#   "key3" = "value3"
# }
import json
sampleJson = {"key1": "value1", "key2": "value2"}
content = json.dumps(sampleJson, indent = 4, separators = (',','='))
print(content)

# Exercise 4: Sort JSON keys in and write them into a file
# Sort following JSON data alphabetical order of keys
# sampleJson = {"id" : 1, "name" : "value2", "age" : 29}
# Expected Output:
#
# {
#     "age": 29,
#     "id": 1,
#     "name": "value2"
# }

sampleJson = {"id" : 1, "name" : "value2", "age" : 29}
import json
with open('sampleJson.json', 'w') as ldl:
    json.dump(sampleJson,ldl, indent = 3, sort_keys = True)
    print(json.dumps(sampleJson, indent = 3, sort_keys = True))

# Exercise 5: Access the nested key ‘salary’ from the following JSON
# import json
#
# sampleJson = """{
#    "company":{
#       "employee":{
#          "name":"emma",
#          "payble":{
#             "salary":7000,
#             "bonus":800
#          }
#       }
#    }
# }"""
#
# # write code to print the value of salary
# Expected Output:
#
# 7000

sampleJson = """{ 
    "company":{ 
       "employee":{ 
          "name":"emma",
          "payable":{ 
             "salary":7000,
             "bonus":800
          }
       }
    }
 }"""

import json
json_string = json.loads(sampleJson)
print(json_string['company']['employee']['payable']['salary'])

# Exercise 6: Convert the following Vehicle Object into JSON
# import json
#
# class Vehicle:
#     def __init__(self, name, engine, price):
#         self.name = name
#         self.engine = engine
#         self.price = price
#
# vehicle = Vehicle("Toyota Rav4", "2.5L", 32000)
#
# # Convert it into JSON format
# Expected Output:
#
# {
#     "name": "Toyota Rav4",
#     "engine": "2.5L",
#     "price": 32000
# }

class Vehicle:
     def __init__(self, name, engine, price):
         self.name = name
         self.engine = engine
         self.price = price

vehicle = Vehicle("Toyota Rav4", "2.5L", 32000)


import json
vehicle_json = json.dumps(vehicle.__dict__, indent = 2)
print(vehicle_json)

# Exercise 7: Convert the following JSON into Vehicle Object
# # { "name": "Toyota Rav4", "engine": "2.5L", "price": 32000 }
# # For example, we should be able to access Vehicle Object using the dot operator like this.
# #
# # vehicleObj.name, vehicleObj.engine, vehicleObj.price

vehicle_json = '{ "name": "Toyota Rav4", "engine": "2.5L", "price": 32000 }'

import json
vehicle_obj = json.loads(vehicle_json)
class Vehicle:
    def __init__(self, name, engine, price):
        self.name = name
        self. engine = engine
        self.price = price

vehicleobj = Vehicle("Toyota Rav4", "2.5", 32000)
print(vehicleobj.name, vehicleobj.engine, vehicleobj.price)

# Exercise 8: Check whether following json is valid or invalid. If Invalid correct it
eg_json =  """
{
    "company":{
       "employee":{
          "name":"emma",
          "payble":{
             "salary":7000
             "bonus":800
          }
       }
    }
 }
 """

import json
try:
    json.loads(eg_json)
    print('eg_json is valid')
except json.JSONDecodeError as e:
    print("Invalid json", e)

# Exercise 9: Parse the following JSON to get all the values of a key ‘name’ within an array
json_array = """[
   {
      "id":1,
      "name":"name1",
      "color":[
         "red",
         "green"
      ]
   },
   {
      "id":2,
      "name":"name2",
      "color":[
         "pink",
         "yellow"
      ]
   }
]"""
import json
json_conversion = json.loads(json_array)
for item in json_conversion:
    print(item['name'])
