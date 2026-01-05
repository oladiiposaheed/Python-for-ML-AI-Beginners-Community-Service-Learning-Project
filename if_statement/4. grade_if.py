#score > 90 A
#score >=80 B

score = float(input('Enter your score: '))

if score < 0 or score > 100:
    print('You are not a student, you entered wrong score')

else:
    if score >= 90:      
        grade = 'A'
    elif score >= 80:
        grade = 'B'
    elif score >= 70: # 70 -- <80
        grade = 'C'
    elif score >= 60:
        grade = 'D'
    elif score >= 50:
        grade = 'E'   
    else:
        grade = 'F'
    print(f'Hi, your grade is {grade}')

#if elif else