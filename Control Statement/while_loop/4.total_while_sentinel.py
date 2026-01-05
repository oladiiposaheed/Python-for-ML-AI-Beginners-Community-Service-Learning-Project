# Total of input numbers

#i = 0 # 
counter = 0
nums = int(input('Please enter your numbers: '))
total = 0 # Find the sum of ten numbers
lst = []
while nums != -1: # 50, 70 2 -1
    total = total + nums
    counter += 1
    nums = int(input('Please enter your numbers: '))
    if nums != -1:
        lst.append(nums)
avg = total / counter
print(f'Total number enter: {counter}')
print(f'Total of {counter} numbers is {total}')
print(f'The average of {counter} numbers is {avg:.2f}')
print(f'List: {lst}')
    #total = total + 
    #print(i) 
    #i += 1  
    #print(i)  
#9 10 11 12 



