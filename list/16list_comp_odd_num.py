'''
Task: Extract odd numbers and store them in a list
'''
lst = []
for i in range(1, 11):
    if i % 2:
        lst.append(i)
print(f'List with for loop: {lst}')

i = 1
lst
while i < 11: 
    print(i)
    i += 1 

    

#print('***** List Comprehension ******')

lst_comp = [i for i in range(1, 11) if i % 2 == 1]
print(f'With List comprehension: {lst_comp}')

#print(lst_comp)

    
    
