'''
Implementation of compound interest using zip, for loop and list comprehension
'''
# a = p(1+r) ^ t

principal = [500, 1000, 1500, 2000, 2500, 3000]
rates = [0.02, 0.05, 0.06, 0.08, 0.09, 0.1]
years = [1, 2, 3, 4, 5, 6]

amounts = [float(f'{(p * (1 + r) ** y):.2f}') for p, r, y in zip(principal, rates, years)]
print(amounts)