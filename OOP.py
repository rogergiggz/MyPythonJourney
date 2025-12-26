# Exercise 1: Create a Class with instance attributes
# Write a Python program to create a Vehicle class with max_speed and mileage instance attributes

class Vehicle:
     def __init__(self, mileage, max_speed):
         self.mileage = mileage
         self.max_speed = max_speed

toyota = Vehicle(100000, 85)
print(toyota.mileage, toyota.max_speed)

infiniti = Vehicle(20000, 100000)
print(infiniti.max_speed, infiniti.mileage)

# Exercise 2: Create a Vehicle class without any variables and methods
class Vehicle:
    def __init__(self):
        pass

# Exercise 3: Create a child class Bus that will inherit all of the variables and methods of the Vehicle class
# Given:
# class Vehicle:
#
#     def __init__(self, name, max_speed, mileage):
#         self.name = name
#         self.max_speed = max_speed
#         self.mileage = mileage
#
# Create a Bus object that will inherit all of the variables and methods of the parent Vehicle class and display it.
# Expected Output:
# Vehicle Name: School Volvo Speed: 180 Mileage: 12

class Vehicle:

     def __init__(self, name, max_speed, mileage):
         self.name = name
         self.max_speed = max_speed
         self.mileage = mileage

class Bus(Vehicle):
    pass

Volvo = Bus("School Volvo", 180, 12 )
print(f'Vehicle name: {Volvo.name} Speed: {Volvo.max_speed} Mileage: {Volvo.mileage}')


# Exercise 4: Class Inheritance
# Given:
# Create a Bus class that inherits from the Vehicle class. Give the capacity argument of Bus.seating_capacity() a default value of 50.
# Use the following code for your parent Vehicle class.
# class Vehicle:
#     def __init__(self, name, max_speed, mileage):
#         self.name = name
#         self.max_speed = max_speed
#         self.mileage = mileage
#
#     def seating_capacity(self, capacity):
#         return f"The seating capacity of a {self.name} is {capacity} passengers"
#
# Expected Output:
# The seating capacity of a bus is 50 passengers.

class Vehicle:
     def __init__(self, name, max_speed, mileage):
         self.name = name
         self.max_speed = max_speed
         self.mileage = mileage

     def seating_capacity(self, capacity):
         return f"The seating capacity of a {self.name} is {capacity} passengers"

class Bus(Vehicle):
    def seating_capacity(self, capacity =50):
        return super().seating_capacity(capacity = 50)

bus = Bus("bus", 180, 12)
print(bus.seating_capacity())

# Define a class attribute”color” with a default value white. I.e., Every Vehicle should be white.
# Use the following code for this exercise.
# class Vehicle:
#
#     def __init__(self, name, max_speed, mileage):
#         self.name = name
#         self.max_speed = max_speed
#         self.mileage = mileage
#
# class Bus(Vehicle):
#     pass
#
# class Car(Vehicle):
#     pass
# Expected Output:
# Color: White, Vehicle name: School Volvo, Speed: 180, Mileage: 12
# Color: White, Vehicle name: Audi Q5, Speed: 240, Mileage: 18

class Vehicle:

    Color = 'White'

    def __init__(self, name, max_speed, mileage):

         self.name = name
         self.max_speed = max_speed
         self.mileage = mileage


class Bus(Vehicle):
     pass

class Car(Vehicle):
     pass

bus = Bus("School Volvo", 180, 12)
car = Car ('Audi Q5', 240, 18)

print(f'Color: {bus.Color}, Vehicle name: {bus.name}, Speed: {bus.max_speed}, Mileage: {bus.mileage}')
print(f'Color: {car.Color}, Vehicle name: {car.name}, Speed: {car.max_speed}, Mileage: {car.mileage}')

# Exercise 6: Class Inheritance
# Given:
# Create a Bus child class that inherits from the Vehicle class.
# The default fare charge for any vehicle is its seating capacity multiplied by 100 (seating capacity * 100).
#
# If the vehicle is a Bus instance, we need to add an extra 10% to the full fare as a maintenance charge.
# Therefore, the total fare for a Bus instance will be the final amount,
# calculated as total fare plus 10% of the total fare. (final amount = total fare + 10% of the total fare.)
# Note: The bus seating capacity is 50, so the final fare amount should be 5500.
#
# Use the following code for your parent Vehicle class. We need to access the parent class from within a method of a child class.
# class Vehicle:
#     def __init__(self, name, mileage, capacity):
#         self.name = name
#         self.mileage = mileage
#         self.capacity = capacity
#
#     def fare(self):
#         return self.capacity * 100
#
# class Bus(Vehicle):
#     pass

# School_bus = Bus("School Volvo", 12, 50)
# print("Total Bus fare is:", School_bus.fare())
# Expected Output:
# Total Bus fare is: 5500.0

class Vehicle:
     def __init__(self, name, mileage, capacity):
         self.name = name
         self.mileage = mileage
         self.capacity = capacity

     def fare(self):
         return self.capacity * 100

class Bus(Vehicle):
    def fare(self):
        amount = super().fare()
        amount = amount + (10/100)*amount
        return amount


bus = Bus("School Volvo", 12, 50)
print("Total Bus fare is:", bus.fare())

# Exercise 7: Check type of an object
# Write a program to determine which class a given Bus object belongs to.
# Given:
#
class Vehicle:
     def __init__(self, name, mileage, capacity):
         self.name = name
         self.mileage = mileage
         self.capacity = capacity

bmw = Vehicle("bmw25", 50000, 5)
print(bmw.name, bmw.mileage, bmw.capacity)
print(type(bmw))
class Bus(Vehicle):
     pass

bus = Bus("School Volvo", 12, 50)
print(type(bus))

# Exercise 8: Determine if School_bus is also an instance of the Vehicle class
# Given:
class Vehicle:
     def __init__(self, name, mileage, capacity):
         self.name = name
         self.mileage = mileage
         self.capacity = capacity
class Bus(Vehicle):
     pass
bus = Bus("School Volvo", 12, 50)
print(isinstance(bus,Vehicle))

# Exercise 9: Check object is a subclass of a particular class
# Given:
# class Animal:
#     pass
#
# class Dog(Animal):
#     pass
#
# class Puppy(Dog):
#     pass
#
# class Cat:
#     pass
# Write a code to check the following
# Dog is a subclass of Animal? –> True
# Animal is a subclass of Dog? –> False
# Cat is a subclass of Animal? –> False
# Puppy is a subclass of Animal –> True

class Animal:
     pass

class Dog(Animal):
     pass

class Puppy(Dog):
     pass

class Cat:
     pass

print(issubclass(Dog, Animal))
print(issubclass(Animal, Dog))
print(issubclass(Cat, Animal))
print(issubclass(Puppy, Animal))

# Exercise 10: Calculate the area of different shapes using OOP
# Given:
# You have given a Shape class and subclasses Circle  and Square. The parent class (Shape) has a area() method.
# Now, Write a OOP code to calculate the area of each shapes (each subclass must write its own implementation of area() method to calculates its area).
# Use the following code
#
class Shape:
     def area(self):
         raise NotImplementedError("Area method must be implemented by subclasses")

class Circle(Shape):
     def __init__(self, radius):
         self.radius = radius

     def area(self):
         return self.radius**2*3.142


class Square(Shape):
     def __init__(self, side):
         self.side = side

     def area(self):
         return self.side*self.side

# # Example of polymorphism
shapes = [Circle(5), Square(7), Circle(3)]

for shape in shapes:
     print(shape.area(), end = ' ')




