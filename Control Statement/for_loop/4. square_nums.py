#print(3 ** 2)
#1 + 4 + 9 + 16 + 25 + .... = 

nums = int(input('Enter positive numbers: '))
total = 0
for num in range(nums + 1):
    num_square = num ** 2
    #total = total + num
    print(f'Square of {num} = {num_square}')