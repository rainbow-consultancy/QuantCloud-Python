# python - classes (Object Oriented Programming)

class Employee:
    name = "Lokesh"
    age = 30
    salary = 40000
    
    def greet(self):
        return "Good Evening!"

# emp = Employee()
# print(emp.greet())

class Employee:
    def __init__(self, name: str, age: int, salary: int):
        self.name = name
        self.age = age
        self.salary = salary
        print("init method invoked")
    
    def get_emp_details(self):
        return self.name, self.age, self.salary

emp1 = Employee("Lokesh", 45, 30000)
print(emp1.get_emp_details())

emp2 = Employee("Kiran", 20, 15000)
print(emp2.get_emp_details())
    
    
    

    

