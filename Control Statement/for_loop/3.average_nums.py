#(0 + 1 + 2 + 3 + 4 + 5)/6
numbers = int(input('Please enter your positive integer: '))

sum = 0
for num in range(numbers + 1):
    sum = sum + num
average = sum / numbers
    #print(f'Number: {num}')
print(f'Total Number: {sum}')
print(f'Average: {average}')
#(1 + 2 + 3 + 4 + 5)/5