number = int(input('Enter a number greater than 1 to compare: '))
counter = 0
largest_number = -9999999999999999999999
total = 0
lst = []
for i in range(number): 
    num = int(input('Enter number to determine the maximum: : '))
    counter += 1
    if num > largest_number:
        largest_number = num
    total = total + num
    lst.append(num)

avg = total / counter
print(f'The maximum number among {counter} numbers is {largest_number}')
print(f'Counter: {counter}')
print(f'Total of {counter} numbers: {total}')
print(f'Average of {counter} numbers: {avg}')
print(f'List: {lst}')
