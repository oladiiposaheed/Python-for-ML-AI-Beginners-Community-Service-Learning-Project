#print(3 ** 2)
#1 + 4 + 9 + 16 + 25 + .... = 

nums = int(input('Enter positive numbers: '))
total = 0
for num in range(nums + 1):
    num_square = num ** 2 
    total = total + num_square # 0 + num=0
    #print(f'Square of {num} = {num_square}')
    print(f'Sum of the square: {total}')

avg = total / nums
print('Average:', avg)


# num = 0, num_square = 0
    # total = ntotal + num_square = 0 + 0 = 0

# num = 1, num_square = 1
    # total = total + num_square = 0 + 1 = 1

# num = 2, num_square = 4
    # total = total + num_square = 1 + 4 = 5

# num = 3, num_square = 9
    # total = total + num_square = 5 + 9 = 14

# num = 4, num_square = 16
    # total = total + num_square = 14 + 16 = 30

  
