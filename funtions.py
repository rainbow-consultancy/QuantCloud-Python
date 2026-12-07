# funtions/methods

# -- in-line conditional statements
# input_val = int(input("Enter a number: "))
# result = f"{input_val} is a even number" if input_val%2 == 0 else f"{input_val} is a odd number"
# print(result)

# -- static method

def greet():
    return "Good Evening!"

# print(greet())

# -- dynamic function

def greet_me(name: str) -> str:
    return f"Good Evening {name}!"

# print(greet_me("Lokesh"))
# print(greet_me("Kalyan"))
# print(greet_me("Harish"))

def add(num1: int, num2: int) -> int:
    return num1+num2

# print(add(200, 467))
# print(add(20, 67))
# print(add(100, 467))


# -- write a funtion that takes 2 param's start, end and return a list of even_numbers btw that range

def get_evens(start: int, end: int) -> list:
    
    if not (isinstance(start, int) and isinstance(end, int)):
        return f"Hey, please pass integer aruguments only, you have passed {type(start)}"
    
    if start > end:
        # lowest = end
        # highest = start
        lowest, highest = end, start
    else:
        # lowest = start
        # highest = end
        lowest, highest = start, end
        
    return [i for i in range(lowest, highest+1) if i%2 == 0]

# print(get_evens(200, 250))
# print(get_evens(10, 20))
print(get_evens(30, 100))
print(get_evens(100, 10))

print(get_evens("100", "10"))
print(get_evens([100], [10]))
