lst = [20, 5, 30, 1, 9, 12, -3, 54, 120]


for i in range(len(lst) // 2):
    lst[i], lst[len(lst) - i - 1] = lst[len(lst) - i - 1], lst[i] # i = 0, lst[0] = lst[5-0-1]
print(lst)
    
# i = 0, l st[i=0]= lst[5-0-1] = lst[4] = 9, lst[0] = 9
# i = 1, lst[i=1] = lst[5-1-1] = lst[3] =1 , lst[1] = 1
# i = 2, lst[i=2] = lst[5-2-1] = lst[2] = 30 , lst[2] = 30
# i = 3, lst[i=3] = lst[5-3-1] = lst[1] = 5, lst[3] = 6
# i = 4, lst[i=4] = lst[5-4-1] = lst[0] = 20, lst[4] = 20

