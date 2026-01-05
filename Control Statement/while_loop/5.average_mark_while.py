
grade = float(input('Enter the grade: ')) #56.6, 23, 98, 90 85 -1
total = 0 # Sum of all grades
gradeCounter = 0 # Total number of grades entered

while grade != -1:
    total += grade
    gradeCounter += 1
    grade = float(input('Enter the grade: '))

# avg = total / gradeCounter
# print(f'Average score: {avg:.2f}')

if gradeCounter > 0:
    avg = total / gradeCounter
    print(f'Average score: {avg:.2f}')
    if avg >= 70:
        print('Congratulations!!! you passd the course.')
    else:
        print('Unfortulately, you did not pass the course, please try again next session')
else:
    print('No grades were entered, Cannot calculate average for the student')

    
    
