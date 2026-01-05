# lst = [] # create an empty, lst 

# for i in range(1, 11):
#     if i % 2 == 0:
#         square_i = i ** 2
#         lst.append(square_i)
# print(lst)


# lst_comp = [i ** 2 for i in range(1, 11) if i % 2 == 0]
# print(lst_comp)

#[1, 2, 4, 5, 6, 7, 8, 9, 10]

#[2, 4, 6, 8, 10]

#range(start, end, step) == range(0. 9, 1)

lst_num = []

for i in range(1, 11):
    if i % 2 == 0:
        lst_num.append(i)
    #lst_num.append(i)
    #print(f'i= {i}')
print(f'List result: {lst_num}')

lst_num = []    

# Using list comprehension
#Syntax [var i for var i in iterable]

print(f'With list comprehension: {[i for i in range(1, 11) if i % 2 == 0]}')



