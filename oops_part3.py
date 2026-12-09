# -- super() method

class Employee():  # parent class
    def __init__(self, emp_name):
        self.emp_name = emp_name
    
    def dummy(self):
        print("Hey, I'm being called!")
    

class DataEngineer(Employee): # child class
    def __init__(self, emp_name, skill):
        super().__init__(emp_name)
        # self.emp_name = emp_name
        self.skill = skill
    
    def display(self):
        super().dummy()
        print(self.emp_name, self.skill)
        
d = DataEngineer("Sandeep", "PySpark")
d.display()
