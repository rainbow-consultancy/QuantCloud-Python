python - exception handling

num = int(input("Enter a number: "))
print("Number is taken, executing the code now...")

result = 100 / num
print(result)

print("Program Completed...")

try-except

try:
    num = int(input("Enter a number: "))
    print("Number is taken, executing the code now...")
    result = 100 / num
    print(result)
except Exception as e:
    print("Error: ", e)
finally:
    print("Program Completed...")
    
print("Code will continue to execute...")

try:
    num = int(input("Enter a number: "))
    print("Number is taken, executing the code now...")
    result = 100 / num
    print(result)
except ZeroDivisionError:
    print("Error: Can't divide by Zero")
except ValueError:
    print("Error: Please enter a valid number for the division..")
