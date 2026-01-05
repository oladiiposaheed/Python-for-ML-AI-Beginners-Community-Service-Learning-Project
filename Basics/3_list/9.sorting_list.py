#Sorting a List Permanently with the sort() Method in ascending order

cars = ['bmw', 'audi', 'toyota', 'subaru']
cars.sort()
print(cars)

#Sorting a List Permanently with the sort() Method in descending order
cars.sort(reverse=True)
print(cars)

# Sorting a List Temporarily with the sorted() Function
print('Here is the original list:')
print(cars)

print("\nHere is the sorted list:")
print(sorted(cars))

print("\nHere is the original list again:")
print(cars)

# Printing a List in Reverse Order
cars1 = ['bmw', 'audi', 'toyota', 'subaru']
print(cars1)
cars.reverse()
print(cars1)

#Finding the Length of a List

print(len(cars))


# Avoiding Index Errors When Working with Lists