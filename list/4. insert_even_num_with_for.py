odd_lst = []
for i in range(1, 11):
    if i % 2 == 1:
        odd_lst.insert(0, i)
print(f'At index {i}: {odd_lst}')
