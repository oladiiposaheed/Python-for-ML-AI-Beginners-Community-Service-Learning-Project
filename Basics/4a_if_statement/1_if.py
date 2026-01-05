# -------   Python if Statement ------#

#  if statement is a conditional statement. It is used to execute 
# a block of code only when a specific condition is met.

#Syntax
# if condition:
    # body of if statement

number = int(input('Enter a number: '))
# check if number is greater than 0
if number > 0:
    print(f'{number} is a positive number.')

print('A statement outside the if statement.')