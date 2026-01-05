#age = 18
age = int(input('Please enter your age: '))
if age <= 0:
    print('Please enter valid age')
    
else:
    if age >= 18:
    #do something
        print('You are allow to vote')
    else:
        print(f'Your are minor, come {18 - age} years time')