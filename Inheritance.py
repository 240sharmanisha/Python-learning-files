# class Animal:
#    def speak(self):
#     print("Animal speaks")
# class Dog(Animal):
#   def speak(self):
#     print("Dog barks")
# dog=Dog()
# dog.speak() 
# OOP Exercise 1: Create a Class with instance attributes
# class fruit:
#     def __init__(self, name, color):
#         self.name =name
#         self.color =color
#     def display_info(self):
#         print(f"The fruit is {self.name} and its color is {self.color}.")
# Fruit=fruit("Apple","Red")
# Fruit.display_info()
# # OOP Exercise 2: Create a Vehicle class without any variables and methods
# class Vehicle:
#     pass
# OOP Exercise 3: Create a child class Bus that will inherit all of the variables and methods of the Vehicle class
# class Vehicle:
#     def display_info(self):
#         print("This is a Vehicle.")
# class Bus(Vehicle):
#     def display_info(self):
#         print("This is a Bus, which is a Vehicle.")
# bus=Bus()
# bus.display_info()
# OOP Exercise 4: Class Inheritance
# OOP Exercise 5: Define a property that must have the same value for every class instance (object)
class Car:
    wheels=4
    def __init__(self, color):
        self.color = color
car1 = Car("Blue")
car2 = Car("Black")

print(car1.wheels)
print(car2.wheels)
class BMW(Car):
    def display_info(self):
        print(f"This is a {self.color} BMW with {self.wheels} wheels.")
bmw=BMW("Blue")
bmw.display_info()

# OOP Exercise 6: Class Inheritance