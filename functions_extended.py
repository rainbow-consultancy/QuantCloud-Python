# args | kwargs

def add(*nums):
    print(type(nums)) # tuple
    return sum(nums)

# print(add(1, 2, 3, 4))
# print(add(1, 2, 3, 4, 5, 6, 7, 8))
# print(add(1, 2))

# kwargs - key word arguments

def emp_reg(**details):
    print(details) # dict


emp_reg(name="Lokesh", Age=30)
emp_reg(name="Kiran", Age=31, Department="IT")
emp_reg(name="Harish", Age=32, Salary=2_00_000, Department="HR")
