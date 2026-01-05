#lst = [3, 4, -5, 2, 7, 1]
my_list = list((3, 4, -5, 2, 7, 1)) # [3, 4, -5, 2, 7, 1]
print(f'Original list: {my_list}')

# Method 1 for 'for loop'
newList = []
for lst in range(len(my_list)):
    doubled_numbers = 2 * my_list[lst]
    newList.append(doubled_numbers)
print(f'Double List: {newList}')

# Method 2 for 'for loop'
sadiq_lst = []
for lst in my_list:
    doubled_elem = 2 * lst
    sadiq_lst.append(doubled_elem)
print(f'Final Result: {sadiq_lst}')

# Using list comprehension
lst_comp = [2 * lst for lst in my_list]
print(f'Using List Comprehension: {lst_comp}')

#[3, 4, -5, 2, 7, 1] = [27, 64, -125, 8, 243, 1]

ak_comp = [lst ** 3 for lst in my_list]
print(ak_comp)