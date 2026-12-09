# OOPS - Object Oriented Programming

# 1. Encapsulation
# 2. Inheritance
# 3. Polymorphism
# 4. Abstraction

class Bank:
    def __init__(self, name):
        self.name = name  # instance variable
        self.__balance = 20_000  # private variable
        self.interest_amount = 0
    
    def deposit(self, amount):
        self.__balance += amount
    
    def withdraw(self, amount):
        self.__balance -= amount
    
    def __interest(self):  # private method
        self.interest_amount += 1000
        
    def show_balance(self):
        return self.__balance
    
    def show_interest(self):
        self.__interest()
        return self.interest_amount


abinay = Bank("Abhinay")
# print(abinay.name)
# print(abinay.__balance)
# abinay.deposit(10_000)
# abinay.deposit(5_000)
# abinay.withdraw(2_000)
# print(abinay.show_balance())
print(abinay.show_interest())

