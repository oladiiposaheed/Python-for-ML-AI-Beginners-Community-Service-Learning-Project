'''
Task:
[3, -5] * [4, 9] = 3*4 + -5*9 = [12, -45]
'''
print('-----  Using For Loop--------')

lst = [
    [3, -5, 0],
    [4, 9, -2]
]
lst_res = []
for i in range(len(lst[0])): # i = 0, 1, 2
    product_lst = lst[0][i] * lst[1][i] 
    lst_res.append(product_lst)
    #print(product_lst)
print(lst_res)
    

print('-----  Using List Comprehension --------')

res = [lst[0][i] * lst[1][i] for i in range(len(lst[1]))]
print(res)

# When i - 0
# lst[0][i=0] * lst[1][i=0] = 3 * 4 = 12

# When i - 1
# lst[0][i=1] * lst[1][i=1] = -5 * 9 = -45

# When i - 2
# lst[0][i=2] * lst[1][i=2] = 0 * -2 = 0

