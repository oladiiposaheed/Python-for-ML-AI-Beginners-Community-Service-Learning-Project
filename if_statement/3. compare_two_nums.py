# Greater than, less than Not equal to(!=) Equal to(==), Greater than or equal(>=), less than or equal to (<=)
# 2 3
#3 2
print('The relationships between numbers')

num_1 = int(input('Please enter first positive number: '))
num_2 = int(input('Please enter second positive number: '))

if num_1 == num_2:
    print(f'{num_1} is equal to {num_2}.')

if num_1 != num_2:
    print(f'{num_1} is not equal to {num_2}')

if num_1 > num_2:
    print(f'{num_1} is greater than {num_2}')

if num_1 < num_2:
    print(f'{num_1} is less than {num_2}')

if num_1 >= num_2:
    print(f'{num_1} is greatr than or equal to {num_2}')

if num_1 <= num_2:
    print(f'{num_1} is less than or equal to {num_2}')