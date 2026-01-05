'''

Scenario
You are given a list of five numbers: [1, 2, 3, 4, 5].

Your task is to:

-- Step1:  write a line of code that prompts the user to replace the 
    middle number in the list with an integer number entered by
    the user (Step 1)
    
-- Step2: write a line of code that removes the last element 
   from the list (Step 2)
   
-- Step3: write a line of code that prints the length of the
   existing list (Step 3).
'''

lst = [1, 2, 3, 4, 5, 0, 51, 32, 12, 43, 99] # middle = (5+0/2=2.5
print(f'Original list: {lst}')
#print(len(lst)//2 == 2) # True
# Step 1
#lst[2] = int(input('Enter any integer: '))
lst[(len(lst))//2] = int(input('Enter any integer: '))
print(f'Step 1: {lst}')

# Step 2
lst.pop()

print(f'Step 2: {lst}')

# Step 3:
print(f'Step 3: Length of the list: {len(lst)}')
