lst = [
    [3, -5],
    [-2, 9],
]

#o/p = [6, 27, 10, -45]

lst_prod = []
for i in lst[0]:
    for j in lst[1]:
        product = i * j
        #print(product)
        lst_prod.append(product)
print(f'Product of Nested List: {lst_prod}')