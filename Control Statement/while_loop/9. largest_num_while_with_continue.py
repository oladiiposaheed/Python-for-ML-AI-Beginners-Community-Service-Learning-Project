number = int(input('Enter a number greater than 1 to compare: '))
largest_number = -99999
counter = 0
while number != -1:
    
    if number == -1:
        continue
    
    counter += 1
    
    if number > largest_number:
        largest_number = number

    number = int(input('Enter a number to compare: '))

if counter:
    print(f'Largest number: {largest_number}')
    
else:
    print('No number has entered, please enter numbers except to compare and determine the largest among them')
