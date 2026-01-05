fruit_prices = [20, 15, 25]
fruit_quantities = [2, 5, 3]

total_list = [(price * qty) for price, qty in zip(fruit_prices, fruit_quantities)]
print(f'Total fruit price in a list format: {total_list} ')

total_price = 0
count = 0
for total in total_list:
    count += 1
    total_price += total 
    print(total)
print(f'Total price for all the fruit is #{total_price:.2f}k') 

try:
    
    avg = total_price / count
    print(f'Average price for all the fruit is N{avg:.2f}k')
    
except Exception:
    print('Total price cannot be divided by zero')