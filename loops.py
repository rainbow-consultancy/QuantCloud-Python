# Python Loops

# 1. for loop

# syntax
# range(start=0, end+1, step=1) 

# print numbers from 10 - 20 ?

# for i in range(10, 21):
#     print(i)

# for i in range(0, 20):
#     print("Python")

# In python these are the iterable Datatypes (strings, lists, tuples)

# name = "QuantCloud"

# for ch in name:
#     print(ch)
    
fruits = ["apple", "banana", "orange"]

# for fruit in fruits:
#     print(fruit)
    

nums = (1, 2, 3, 4, 5)

# for num in nums:
#     print(num)


# print even numbers from 2 - 50 (inc)

# for num in range(1, 51): 
#     if num % 2 == 0:
#         print(num)

# nested looping

# for i in range(1, 5):
#     for j in range(1, 5):
#         print(f"{i, j}")


# 2. While Loops (dangerous loops)

# syntax 
# while condition:
#     code

# i = 1

# while i <= 10:
#     print(i)
#     i = i + 1
    
    
i = 1

while i <= 50:
    if i % 2 == 0:
        print(i)
    i += 1
