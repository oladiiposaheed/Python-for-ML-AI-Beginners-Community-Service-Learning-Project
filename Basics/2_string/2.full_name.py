#f-strings to compose

firstName = 'stephen'
lastName = 'john'
fullName = f'{firstName} {lastName}'
fullName1 = '{} {}'.format(firstName, lastName)
message = f'welcome {fullName}'
print(fullName)
print(fullName1)
print(f'Hi, {fullName.title()}')
print(firstName, lastName)
print(message.title())
