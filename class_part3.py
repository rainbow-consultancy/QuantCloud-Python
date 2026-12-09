# class methods vs static methods

# Instance Method

class Employee:
    def __init__(self, name):
        self.name = name
    
    def show(self):
        return self.name
    
# emp = Employee("Harish")
# print(emp.show())

# emp = Employee("Lokesh")
# print(emp.show())

class Employee:
    company = "TCS"
    
    @classmethod
    def change_company(cls, name):
        cls.company = name

# Employee.change_company("Infosys")

# print(Employee.company)

# static method

class Employee:
    
    @staticmethod
    def calculate_salary(salary, bonus):
        return salary + bonus

print(Employee.calculate_salary(25000, 2500))
