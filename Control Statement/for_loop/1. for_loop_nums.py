# Loop -- for and while loops
# Print integers from 1 - 10 using for loop
nums = int(input('Enter your integer: ')) # nums = 4
for i in range(nums): 
    print(i)

print('*'*20)

for i in range(0, nums, 2): # start=0, stop = nums - 1, step 
    print(i) 

# continue and break
print('*'*20)
for num in range(2, nums, 3): #2, 5, 8
    print(num)
