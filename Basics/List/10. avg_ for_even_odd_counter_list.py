number = int(input('Enter a number and enter 0 to stop: '))
even_counter = 0
odd_counter = 0
total = 0
counter = 0
total_even = 0
total_odd = 0
lst = []
even_number_lst = []
odd_number_lst = []


while number != 0:
    
    #check if number is even
    if number % 2 == 0:
        even_counter += 1
        even_number_lst.append(number)
        total_even += number
        avg_even =  total_even / even_counter
    else:
        odd_counter += 1
        odd_number_lst.append(number)
        total_odd += number
        avg_odd = total_odd / odd_counter
    
    lst.append(number)
    counter += 1
    
    total += number
    
    number = int(input('Enter a new number and enter 0 to stop: '))

average = total / counter
   
print(f'Total Even Numbers: {even_counter}')
print(f'Total Odd Number: {odd_counter}')
print(f'Total numbers entered: {counter}')
print(f'Sum of numbers: {total}')

print(f'Even List: {even_number_lst}')
print(f'Sum even numbers: {total_even}')
print(f'Average of even numbers: {avg_even}')

print(f'Odd List: {odd_number_lst}')
print(f'Sum odd numbers: {total_odd}')
print(f'Average of odd numbers: {avg_odd}')

print(f'Average: {average:.2f}')
print(f'List of all input numbers: {lst}')
