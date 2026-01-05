'''
Basic list projects on fruits
Instructions:
Step 1: Create an empty list named fruits
Step 2: Use the append() method to add the following fruits
        to the list fruits: Orange, Banana and Apple
Step 3: Use the for loop and the append() method to 
        prompt the user to add the following fruits to
        the list: Guava and Pineapple 
Step 4: Use del to remove Guava and Pineapple from the list
Step 5: Use the insert() method to add Pear to the beginning of the list.
'''
#Step 1:
fruits = []
print(f'Step 1: {fruits}')

# Step 2:
fruits.append('Orange')
fruits.append('Banana')
fruits.append('Apple')
print(f'Step 2 result: {fruits}') # ['Orange', 'Banana', 'Apple']

# Step 3 method 1:
# fruit_add = ['Guava', 'Pineapple']
# for fruit in fruit_add:  # fruit = 'Guava', 'Pineapple'
#     #print(fruit)
#      fruits.append(fruit)
# print(f'#Step 3 result: {fruits}')

# Step 3 method 2:
print()
for i in range(len(fruits)): # i = 0, 1, 2
    if i <= 1: # i = 0, 1 
        new_fruit = input(f'i = {i} Enter the fruit to the list fruits: ')
        fruits.append(new_fruit)
        print(f'Step 3 method: {fruits}')
    
#print(range(5) == range(len([1, 2, 3, 4, 5])))


