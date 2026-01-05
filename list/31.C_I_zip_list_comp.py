'''
Implementation of compound interest using zip, for loop and list comprehension
'''
# a = p(1+r) ^ t

principals = []
rates = []
years = []

nums = int(input('Please the a positive integer: '))
for i in range(nums):
    p = float(input('Enter the principal amount in #: '))
    r = float(input('Enter the interest rate in decimal(0.02): '))
    t = int(input('Enter number of years: '))
    
    principals.append(p)
    rates.append(r)
    years.append(t)
    print('*****************************')
    
print(f'Principal amount list: {principals}')
print(f'Interest rate list: {rates}')
print(f'Number of year list: {years}')

#Implementation of compound interest
amounts = [p * (1 + r) ** t for p, r, t in zip(principals, rates, years)]
print(f'Amount generated after {nums} is {amounts}')

for i in range(len(amounts)):
    print(f'Amount after year {i + 1} is #{amounts[i]}k')