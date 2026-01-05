'''
Extraction of inner list and element in the nested list
'''

lst = [ # outer list starts
    [3, 5], # position 0
    [8, 2], # position 1
    [-7, 0] # position 2
] # outer list ends
    
print(f'First inner list: {lst[0]}') # op: [3, 5]
print(f'Second inner list: {lst[1]}') # [8, 2]
print(f'Third inner list: {lst[2][0]}')
print(f'Second element in the first inner list: {lst[0][1]}')
print()
print(f'First element in the second inner list: {lst[1][0]}')
print(f'Second element in the second inner list: {lst[1][1]}]') # [-7, 0]
print()
print(f'First element in the first inner list: {lst[0]}')
print()
print(f'First element in the third inner list: {lst[2][0]}')
print(f'Second element in the third inner list: {lst[2][1]}')


# print(lst[2][0])
# print(lst[2][1])

# print(lst[2])
# print(lst[-1])

# print(lst[-1][-1])
# print(lst[-1][-2])
