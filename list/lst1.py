a = list()
#a1 = list(2)
a1 = []
lst = [2, 4.3, 'python', '-4', -4]
print(f'Empty list:{a}')
print(f'Empty list:{a1}')
print(lst)

# Accessing of element in a list
print(f'Element at index 0: {lst[0], type(lst[0])}')
print(f'Element at index 1: {lst[1], type(lst[1])}')
print(f'Element at index 2: {lst[2], type(lst[2])}')
print(f'Element at index 3: {lst[3], type(lst[3])}')
print(f'Element at index 4: {lst[4], type(lst[4])}')


print(f'Original list contents: {lst}')

lst[1] = 100
lst[3] = 20
lst[2] = [12, 'Django', 'ML', 'DL']
print(f'New list contents: {lst}')
print('*'*20)
for ls in lst:
    print(ls)
    
print('*'*20)

for i in range(len(lst)):
    print(f'{i:4}: {lst[i:4]}')
    

#Delete an element from a list
print(f'Original list contents: {lst}')
del lst[0]
print(f'New list: {lst}')
    
print(f'Last element in the list: {lst[3]}')

# Negative indices 
print(f'Last element in the list: {lst[-1]}')
print(f'Second last element in the list: {lst[-2]}')
print(f'Third last element in the list: {lst[-3]}')


#Adding elements to a list: append() and insert() methods
'''Syntax for append: list.append(value)'''

print(f'New original list contents: {lst}')

lst.append(121)
lst.append([])
lst.append('python')
print(f'New List: {lst}')

'''Syntax for insert: list.insert(location, value)'''

print(f'New original list contents: {lst}')

lst.insert(1, 1000)
lst.insert(4, 'AI')
print(f'New List: {lst}')

for i in range(len(lst)):
    print(i, lst[i])
