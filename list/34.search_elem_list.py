'''Search for the index of element in a list'''

lst = [60, -714, 10, 8, 100]
target = 89

if target in lst:
    print(f'{target} is in the index {lst.index(target)}')
    
else:
    print(f'{target} not found in the {lst}')


# [12, 13, 14, 15, 16] # median= 14
# [2, 6, 3, 8, 4] # median = 4 
# [2, 3, 4, 6, 8, 5] # 
# [2, 3, 4, 5, 6, 8]