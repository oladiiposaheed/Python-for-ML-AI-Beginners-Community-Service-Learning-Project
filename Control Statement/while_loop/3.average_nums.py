nums = int(input('Please enter your positive integer: '))

total = 0
num = 1
while num <= nums + 1:
    total += num
    num += 1
    
average = total / nums
print(f'Total: {total}')
print(f'Average: {average}')

