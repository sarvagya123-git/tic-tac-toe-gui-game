# 42nd inheritance 

# class Animal:
    
#     alive= True
    
#     def eat(self):
#         print("This animal is eating.")
        
#     def sleep(self):
#         print("This animal is sleeping.")
        
# class Rabbit(Animal):
#     def run(self):
#         print("This rabbit is running.")

# class Fish(Animal):
#     def swim(self):
#         print("This fish is swimminfg.")

# class Hawk(Animal):
#     def fly(self):
#         print("THis hawk is flying.")

# rabbit=Rabbit()
# fish=Fish()
# hawk=Hawk()

# print(rabbit.alive)
# fish.eat()
# hawk.sleep()

# rabbit.run()
# fish.swim()
# hawk.fly()

# 43rd multilevel inheritance

# class Organism:
#     alive=True
    
# class Animal(Organism):
#     def eat(self):
#         print ("This animal is eating.")
        
# class Dog(Animal):
#     def bark(self):
#         print("The dog is barking.")
        
# dog=Dog()

# print(dog.alive)
# dog.bark()
# dog.eat()

        
#  44th multiple inheritance

# class Prey:
#     def flee (self):
#         print("The animal flees.")
        
# class Predator:
#     def hunt(self):
#         print("The animal is hunting.")
        
        
# class Rabbit(Prey):
#     pass

# class Hawk(Predator):
#     pass

# class Fish(Predator,Prey):
#     pass

# rabbit = Rabbit()
# hawk= Hawk()
# fish= Fish()

# rabbit.flee()
# hawk.hunt()
# fish.hunt()
# fish.flee()


# 45th method overriding


class Animal:
    
    alive= True
    
    def eat(self):
        print("This animal is eating.")
        
class Rabbit (Animal):
    def eat (self):
        print("Rabbit is eating a carrot.")

rabbit=Rabbit()
rabbit.eat()

# 46th method chaining 

class Car: 
    def turn_on(self):
        print("You turn on the car.")
        return self
    def drive(self):
        print("You drive the car.")
        return self

    def brake(self):
        print("You step on the brakes.")
        return self

    def turn_off(self):
        print("You turn off the car.")
        return self

car = Car()
car.turn_on().drive().brake().turn_off()
