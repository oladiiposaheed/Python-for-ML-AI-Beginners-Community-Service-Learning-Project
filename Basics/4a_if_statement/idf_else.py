# An if statement can have an optional else clause. The else statement executes 
# if the condition in the if statement evaluates to False

# Syntax

# if condition:
    # body of if statement
# else:
    # body of else statement

number = int(input('Enter a number: '))

if number > 0:
    print('Positive number')
else:
    print('Not a positive number')

print('This statement always executes')