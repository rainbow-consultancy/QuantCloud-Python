# Inheritance

# Parent Class or Base Class
# Child Class or Derived Class

# 1. Single Inheritance

class Vehicle:  # parent class
    def start(self):
        print("Vehicle Started")
    
    def stop(self):
        print("Vehicle Stopped")
    
class Car(Vehicle):  # child class
    def drive(self):
        print("Car is running!")

# kia = Car()
# kia.drive()
# kia.start()
# kia.stop()

# 2. Multiple Inheritance

class Father:  # parent class
    def driving(self):
        print("Driving Skills")

class Mother: # parent class
    def cooking(self):
        print("Cooking Skills")
        
class Child(Father, Mother):  # child class
    pass


# obj = Child()
# obj.driving()
# obj.cooking()

# 3. Multilevel Inheritance

class GrandParent():  # parent class
    def hsr_complex(self):
        print("Owns a luxury complex in HSR Layout!")

class Father(GrandParent):  # Child class | parent class
    def coorg_estate(self):
        print("Owns a beautiful villa!")
        
class Child(Father):
    def luxury_villa(self):
        print("Owns a luxury villa in white field!")


ch_obj = Child()
ch_obj.luxury_villa()
ch_obj.coorg_estate()
ch_obj.hsr_complex()
