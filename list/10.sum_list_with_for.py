lst = [21, 6, -2, 6, 9]
print(sum(lst))
total = 0 
for i in lst:
    total = total + i
print(f'Sum: {total}')

print()
total_1 = 0
for i in range(len(lst)):
    total_1 += lst[i] # total_1 = total_1 + lst[4] = 31 + 9 = 40
print(total_1) 

nums_str = ['a', 'b', 5, '5', 78, '4.5', 4.5, 'python lang', 'c', 'd', 32]
print(nums_str[7])
print(nums_str[8])
print(len(nums_str))
# i = 0, 1, 2, 3, 4

# i = 0, total_1 = 21
# i = 1, total_1 = 27
# i = 2, total_1 = 25
# i = 3, total_1 = 31
# i = 4, total_1 = 40
