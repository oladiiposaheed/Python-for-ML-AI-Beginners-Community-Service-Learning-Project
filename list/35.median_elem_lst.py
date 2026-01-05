#lst_elem = [12, 1, 140, 7, 16, 23] 
lst_elem = [20, 13, 4, 15, 6, 8] # [4, 6, 8, 13, 15, 20]
lst_sorted = sorted(lst_elem)
print(lst_elem)
print(lst_sorted)

midpoint = len(lst_sorted) // 2
#print(midpoint)
#print(lst_sorted[midpoint])

# If the list has and odd number of elements
if len(lst_sorted) % 2 == 1:
    midpoint_elem = lst_sorted[midpoint]
    print(midpoint_elem)
    
else:
    # If the list has and even number of elements
    midpoint_elem = (lst_sorted[midpoint] + lst_sorted[midpoint - 1]) / 2
    print(midpoint_elem)
