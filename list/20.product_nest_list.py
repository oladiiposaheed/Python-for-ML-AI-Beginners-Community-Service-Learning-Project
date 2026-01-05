''' Product of Nested List '''

# lst =  [
#     [3, -5],
#     [7, 2]
# ]

# for i in lst[0]:
#     for j in lst[1]:
#         print(i, j)


# # [21, 6, -35, -10]

# # print(i, j) 
# # when i = 3
#     # j = 7
#     # j = 2


for i in range(5): # i = 0, 1, 2, 3, 4
    for j in range(5): # j = 0, 1, 2, 3, 4
        print(f' i = {i}: {i} * {j}')
    print('*'* 10)
    
# when i = 0,
    # 0 * 0
    # 0 * 1
    # 0 * 2
    # 0 * 3
    # 0 * 4

# when i = 1
    # 1 * 0
    # 1 * 1
    # 1 * 2
    # 1 * 3
    # 1 * 4
    
# when i = 2
    # 2 * 0
    # 2 * 1
    # 2 * 2
    # 2 * 3
    # 2 * 4
    
    
# .
# .

# when i = 4
    # 4 * 0
    # 4 * 1
    # 4 * 2
    # 4 * 3
    # 4 * 4