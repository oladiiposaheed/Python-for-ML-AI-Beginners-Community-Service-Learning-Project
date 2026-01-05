import random
'''
Implementation of compound interest using zip, for loop and list comprehension
'''
# a = p(1+r) ^ t

principals = []
rates = []
years = []

for i in range(5):
    principals.append(random.randint(1000, 10000)) # 1000 - 10000
    rates.append(round(random.uniform(0.01, 0.1), 2))
    years.append(random.randint(1, 5))
print(f'Principals list: {principals}')
print(f'Rates: {rates}')
print(f'Year: {years}')
    
    
#Amount
amounts = [p * (1 + r) ** t for p, r, t in zip(principals, rates, years)]
print(amounts)

for amount in amounts:
    print(f'Amount= {amount:.2f}$')