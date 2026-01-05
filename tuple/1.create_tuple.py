'''`
A tuple is a type of sequence that resembles a list, except that a tuple is immutable i.e it cannot be changed
'''
# How to create a tuple
empty_tuple = ()
single_elem_tuple = (10,)
single_elem_tuple_1 = 30,
single_elem_tuple_2 = 2., # (2.0,)
single_elem_without_tuple = (10)
print(f'Empty tuple: {empty_tuple} : {type(empty_tuple)}')
print(f'Single element tuple: {single_elem_tuple} : {type(single_elem_tuple)}')
print(f'Single element without tuple: {single_elem_without_tuple} : {type(single_elem_without_tuple)}')
print(f'Single element tuple 1: {single_elem_tuple_1} : {type(single_elem_tuple_1)}')
print(f'Single element tuple 2: {single_elem_tuple_2} : {type(single_elem_tuple_2)}')

# Extraction and slicing of elements in a tuple
tuple1 = (23, 12, 9, -3, -45)
print(f'First element: {tuple1[0]}')
print(f'Second element: {tuple1[1]}')
print(f'Last element: {tuple1[4]}')
print(f'Last element: {tuple1[-1]}')

# 12, 9, -3, -45
print(tuple1[1:])
print(tuple1[:])
print(tuple1[:3]) # (23, 12, 9) 3-1 =2 0, 1, 2

# Loop through the tuple
lst = []
for elem in tuple1:
    print(elem)
    lst.append(elem)
print(f'List created from tuple: {lst}')
    

