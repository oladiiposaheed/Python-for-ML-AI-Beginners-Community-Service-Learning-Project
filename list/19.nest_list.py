nested_lists = [ [2, 'a'], 8, ['rice', 45, 9] ]
print(f'Total element in the nested list: {len(nested_lists)}')
for lst in nested_lists:
    print(lst)

print(nested_lists[0])

for nest_list in nested_lists[2]:
    print(nest_list)

lst_comp = [lst for lst in nested_lists[0]]
print(lst_comp)

for lst in lst_comp:
    print(lst)


# [ [3, 5], [6, 2] ]

# result = [18, 6, 30, 10]