# Abstraction 
# (hiding the unnecessary implementation details and showing only the essential functionlity)

# abc - abstract base class

from abc import ABC, abstractmethod

class Vehicle(ABC):  # abstract base class
    
    @abstractmethod
    def start(self):
        pass
    
class Car(Vehicle): # child class
    
    def start(self):
        print("Car starts with a key!")
    
    def stop(self):
        print("Car stoped, engine is idel!")


class Bike(Vehicle): # child class
    
    def start(self):
        print("Bike Started!")
    
    def stop(self):
        print("Bike stoped, engine is idel!")

# c = Car()
# c.start()
# c.stop()

b = Bike()
b.stop()
