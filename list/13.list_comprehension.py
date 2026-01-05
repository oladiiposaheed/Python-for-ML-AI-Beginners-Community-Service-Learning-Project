'''
Syntax
---------
a= [item for item in iterable]
print(a)

List comprehension to create a list of squares of numbers 
from 1 to n
and then create a list of cubes of the same numbers.
'''

lst = [] # empty list
nums = int(input('Enter the positive integer: '))
#num = 10

for i in range(1, nums):
    #print(i)
    lst.append(i)
print(f'Without List Comprehension: {lst}')

lst_comp = [i for i in range(1, nums)]
print(f'With List comprehension: {lst_comp}')
