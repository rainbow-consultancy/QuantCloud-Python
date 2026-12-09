# Polymorphism (one interface and multiple behaviours)
# poly - Many
# morph - forms

# live | live

def pay():  # upi, net banking, credit card, debit card
    pass

# 1. Method Over-Riding

class Animal:
    def sound(self):
        print("Animal makes a sound!")
    
    def dummy(self):
        print("dummy!!")
        
class Dog(Animal):
    def sound(self):
        print("Dog Barks!")
        
class Cat(Animal):
    def sound(self):
        print("Cat Meows!")       
        
# c = Cat()
# c.sound() 
# c.dummy()


# 2. Method Overloading

class Calculator:
    def add(self, a, b):
        return a+b
    
    def add(self, a, b, c=0):
        return a+b+c 
    
    def add(self, a, b, c=0, d=0):
        return a+b+c 
    
c = Calculator()
print(c.add(10, 30, 40))
print(c.add(10, 30))