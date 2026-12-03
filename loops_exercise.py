# quick exercise with loops

# 1. Given a list of numbers, filter only the odd numbers and print them in a list
nums = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

odd_nums = []

for num in nums:
    if num%2 != 0:
        odd_nums.append(num)

# print(odd_nums)

# 2. Given a string, find out the count of vowel letters in that string (a,e,i,o,u)

input_str = "I am a good programmer!"
cnt = 0

for ch in input_str.lower():
    if ch in "aeiou":
        cnt += 1
        
# print(cnt)

# 3. print 2 table 
# 2 * 1 = 2
# 2 * 2 = 4

# 2 * 10 = 20

# for i in range(1, 11):
#     print(f"2 * {i} = {2*i}")
    
# 4. Print tables from 2 to 5

for i in range(2, 6): # i = 2, i = 3
    for j in range(1, 11):
        print(f"{i} * {j} = {i*j}")
    print("-"*70)

