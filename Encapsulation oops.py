class Car:
    def __init__(self, brand, speed):
        self.__brand =brand
        self.__speed =speed
    def accelerate(self, increment):
        if increment > 0:
         self.__speed += increment
    def brake(self, decrement):
       if decrement > 0 and self.__speed - decrement >= 0:
         self.__speed -= decrement
    def get_speed(self):
          return self.__speed
    def get_brand(self):
          return self.__brand
my_car= Car ("Toyota", 50)
print(my_car.get_speed())
my_car.accelerate(30)
print(my_car.get_speed())
my_car.brake(20)
print(my_car.get_speed())
    