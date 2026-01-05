odd_lst = []
total = 0
for i in range(11):
    if i % 2:
        odd_lst.insert(0, i)
print(f'Index {i}: {odd_lst}')
print(f'Total: {sum(odd_lst)}')

for num in odd_lst:
    total += num
print(total)

total_1 = 0
for num in range(len(odd_lst)):
    total_1 = total_1 + odd_lst[num]
    
print(total_1)