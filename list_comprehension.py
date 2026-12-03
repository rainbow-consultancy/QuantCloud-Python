# list-comprehension

# evens = []
# for i in range(1, 51):
#     if i%2 == 0:
#         evens.append(i)
# print(evens)

# evens = [i for i in range(1, 51) if i%2==0]
# print(evens)

# nums = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
# odd_nums = [i for i in nums if i%2!=0]
# print(odd_nums)

nums = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
valid_nums = ["even" if i%2==0 else "odd" for i in nums]
print(valid_nums)
