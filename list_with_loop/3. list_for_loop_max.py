number = int(input('Entr a number greater than 1: '))

largest_number = -9999999999999999999999

for i in range(number): # 5: 12, 4, 6, 17, 10
    number1 = int(input('Entr a number greater than 1: '))
    #print(number1)
    if number1 > largest_number:
        largest_number = number1
    print(f'The maximum number among {number} numbers is {largest_number}')