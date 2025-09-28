# 47th super function()

# class Rectangle:
#     def __init__(self, length,width):
#         self.length= length
#         self.width= width

#     def area(self):
#         return self.length * self.width

# class Square(Rectangle):
#     def __init__(self, length,width):
#         super().__init__(length,width)
#     def area(self):
#         return self.length * self.width
 
# class Cube(Rectangle):
#     def __init__(self, length,width,height):
#         super().__init__(length,width)
#         self.height= height
#     def volume(self):
#         return self.length * self.width * self.height
        
# Square= Square(3,3)
# Cube= Cube(3,3,3)

# print(Square.area())
# print(Cube.volume())

#48th absatract classes

# from abc import ABC, abstractmethod

# class Vehicle(ABC):
#     @abstractmethod
#     def go(self):
#         pass
#     @abstractmethod
#     def stop(self):
#         pass

# class Car(Vehicle):
#     def go(self):
#         print("Car is moving")
#     def stop(self):
#         print("Car has stopped")

# class Bike(Vehicle):
#     def go(self):
#         print("Bike is moving")
#     def stop(self):
#         print("Bike has stopped")
# # vehicle= Vehicle()
# car= Car()
# bike= Bike()    
# # vehicle.stop()
# car.go()
# car.stop()
# bike.go()
# bike.stop()

# 49th objects as arguments

# class Car:
    
#     color=None
    
# class Bike:
#     color=None
    
# def change_color(vehicle,color):
#     vehicle.color=color
    
# car1=Car()
# car2=Car() 
# car3=Car()

# bike1=Bike()

# change_color(car1,"red")
# change_color(car2,"gray")
# change_color(car3,"blue")
# change_color(bike1,"black")

# print(car1.color)
# print(car2.color)
# print(car3.color)
# print(bike1.color)
    
    
# 50th duck typing

# class Duck:
#     def walk(self):
#         print("Duck is walking.")
#     def talk(self):
#         print("Duck is quacking.")
        
# class Chicken:
#     def walk(self):
#         print("Cicken is walking.")
#     def talk (self):
#         print("Chicken is clucking.")
        
# class Person :
#     def catch(self,duck):
#         duck.walk()
#         duck.talk()
#         print("You caught the critter.")
        
# duck =Duck()
# chicken=Chicken()
# person = Person()

# person.catch(duck)
# person.catch(chicken)


# 51st walrus operator :=




# happy= True
# print(happy)

# print(happy:= True)

# foods =list()
# while True:
#     food=input("what food do you like?")
#     if food == "quit":
#         break
#     foods.append(food)
    
foods =list()
while food:= input("What food do you like?") != "quit":
    foods.append(food)
    