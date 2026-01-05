# Find the sum of the first n integers e.g. n = 5

# 1, ,2, 3, 4, 5

# total = 1 + 2 + 3 + 4 + 5
numbers = int(input('Enter a positive integer: '))
total = 0 # initialize the sum of the number
for number in range(1, numbers):
    #total = 0
    #total_1 = total + number
    total_new = total * number
    print(f'{total} * {number} = {total_new}')

    total = total + number
    #print(f'Number: {number}')
    #print(f'{total} + {number} = {total}')
    #print(f'Total: {total}')
    #print(number)




# total = 0

# when number = 1, 
#  new total = total + number = 0 + 1 = 1 

# when number = 2
# new total = total + number = 1 + 2 = 3

# when number = 3
# new total = total + number = 3 + 3 = 6

# when number = 4
# new total = total + number = 6 + 4 = 10


