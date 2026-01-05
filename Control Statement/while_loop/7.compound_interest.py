#Using loop to calculate the compound interest

#a = p(1 + r) ** n
principal = float(input('Enter the principal amount in #: '))
rate = float(input('Enter the annual interest rate (in %): '))
n = int(input('Enter the number of years: ')) # n = 10

print('Year %21s' % 'Amount on deposit')

for year in range(n + 1):
    if year == 0:
        continue
    amount = principal * (1 + rate) ** year
    print(f'{year:4d}  {amount:21.2f}')
    
