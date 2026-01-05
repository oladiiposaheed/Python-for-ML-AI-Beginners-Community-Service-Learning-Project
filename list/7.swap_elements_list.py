lst = [20, 5, 30, 1, 9]
#output [9, 1, 30, 5, 20]
lst[0], lst[4] = lst[4], lst[0]
lst[1], lst[3] = lst[3], lst[1] 
print(lst[0], lst[1], lst[2], lst[3], lst[4])
print(lst)

