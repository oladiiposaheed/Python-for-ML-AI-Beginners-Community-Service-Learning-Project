# Add positive numbers 
num_1 = float(input('Please enter first positive number: ')) # num_1 = 20
num_2 = int(input('Please enter second positive number: '))

if num_1 > 0 and num_2 > 0:
    total = num_1 + num_2
    print(f'{num_1} + {num_2} = {total}')

else:
    print('The two numbers must be positive')
    #print('At least one of the numbers is not positive')
    if num_1 <= 0:
        print(f'{num_1} is not a positive number')
    if num_2 <= 0:
        print(f'{num_2} is not a positive number')



#print(f'Total of {num_1} and {num_2} = {total}')
#print(f'{num_1} + {num_2} = {total}')
#print(f"Total: {}")
#print(num_1, type(num_1))
#print(num_2, type(num_2))


