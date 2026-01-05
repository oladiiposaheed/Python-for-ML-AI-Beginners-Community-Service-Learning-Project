#number = int(input('Enter a number greater than 1 to compare: '))
counter = 0
largest_number = -9999999999999999999999999
while True:
    number = int(input('Enter a number greater than 1 to compare: '))
    if number == -1:
        break
    counter += 1
    if number > largest_number: 
        largest_number = number 

if counter != 0:
    print(f'Largest number is: {largest_number}')
    print(f'Total number entered: {counter}')
else:
    print('No number has entered, please enter numbers except to compare and determine the largest among them')
    