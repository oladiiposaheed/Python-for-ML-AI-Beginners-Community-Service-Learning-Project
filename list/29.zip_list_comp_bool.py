# print(2 > 4) # F
# print(2 < 4) # T
# print(2 <= 4) # T 
# print(2 <= 4) # T
# print(2 == 4) # F

marks1 = [70, 56, 90, 69]
marks2 = [59, 85, 90, 91]

comparision = [(m1 <= m2) for m1, m2 in zip(marks1, marks2)]
print(comparision)

