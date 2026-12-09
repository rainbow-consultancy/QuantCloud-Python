# Lambda Functions - Single Line Functions or Anonymous Functions

def get_number(num: int) -> str:
    return f"{num} is even" if num%2 == 0 else f"{num} is odd"

# print(get_number(100))
# print(get_number(11))

get_number2 = lambda num: f"{num} is even" if num%2 == 0 else f"{num} is odd"
# print(get_number2(300))
# print(get_number2(311))

numbers1 = [1, 2, 3, 4, 5]  # output -> [1, 4, 9, 16, 25]
numbers2 = [6, 7, 8, 9, 10] 

def get_squares(nums: list) -> list:
    result = []
    for num in nums:
        result.append(num**2)
    return result

# print(get_squares(numbers1))
# print(get_squares(numbers2))

# map -> applies a function to every element in a iterable (list)

square_root_logic = lambda x: x**2

find_squares = list(map(square_root_logic, numbers1))
# print(find_squares)

find_squares = list(map(square_root_logic, numbers2))
# print(find_squares)


# filter

numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

even_logic = lambda x : x%2 == 0
even_numbers = tuple(filter(even_logic, numbers))
# print(even_numbers)

# -- Quick Exerices

# 1. write a lambda function that add's 10 to each element in a list
# [10, 20, 30] --> [20, 30, 40]

input_list1 = [10, 20, 30]

add_value = list(map(lambda a: a+10, input_list1))
# print(add_value)

# 2. write a lambda function that filters numbers > 50 in a given list
# [10, 20, 30, 50, 60, 70, 80] --> [60, 70, 80]

input_list1 = [10, 20, 30, 50, 60, 70, 80]
filter_nums = list(filter(lambda x: x > 50, input_list1))
print(filter_nums)

input_list1 = [10, 20, 30, 50, 60, 70, 80]
filter_nums = list(map(lambda x: x > 50, input_list1))
print(filter_nums)
