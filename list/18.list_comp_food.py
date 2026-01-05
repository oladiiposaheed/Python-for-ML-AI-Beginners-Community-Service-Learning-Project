food_lists = ['rice', 'beans', 'garri', 'porrage', 'irish potato']

for food in food_lists:
    print(food.title())
    
food_list = [food.title() for food in food_lists]
print(food_list == food_lists)
print(food_lists)
print()
print(food_list)

