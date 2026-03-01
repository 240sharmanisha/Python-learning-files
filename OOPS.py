# class Car:
#     wheels=4
#     def __init__(self, brand, model):
#         self.brand=brand
#         self.model=model
#     def display_info(self):
#         print(f"{self.brand} {self.model} has {self.wheels} wheels.")
# my_car=Car("Toyota","Corolla")
# my_car.display_info()

class Dog:
    def __init__(self, name, breed):
        self.name = name
        self.breed = breed
    def bark(self):
        print(f"{self.name} says Woof!")
dog= Dog ("Buddy", "Golden Retriever")
dog.bark()