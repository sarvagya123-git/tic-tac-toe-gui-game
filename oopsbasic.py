class Car:
  def __init__(self, brand, color):
    self.brand = brand
    self.color = color

  def start_engine(self):
    print(f"{self.color} {self.brand} engine started.")


#Creating object
car1 = Car("Toyota", "Red")
car2 = Car("BMW", "BlaCK")

#accessing method and attributes
car1.start_engine()     #Red Toyota engine started.
car2.start_engine()     #Black BMW engine started.