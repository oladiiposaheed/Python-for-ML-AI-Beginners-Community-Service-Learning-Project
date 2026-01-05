subjectCounter = 1
passes = 0
failures = 0
nums = int(input('Please enter the number of subjects: '))

if nums == 0:
    print('Exam does not take place')
    
else:
    while subjectCounter <= nums:
        result = int(input('Please enter the result [0 = fail, 1 = pass]: '))
    
        #Check for validation of the result [0, 1]
        if result == 0:
            failures += 1
        elif result == 1:
            passes += 1
        
        else:
            print('Invalid result, Please enter 0 for fail or 1 for pass.')
            continue
        subjectCounter += 1
    
    # Print the results
    print(f'Passed: {passes}')
    print(f'Failed: {failures}')


    if passes > failures:
        print('Congratulations!!!') 
        
        if passes >= 8:
            print("Congratulation once again, you have been awarded a fully funded scholarship for your two years Master's program")
        
        else: 
            print('Wow!!!, tuition fee have been waived, partial scholarship has been awarded')   

    elif passes == failures:
        print('Equal number of student passed and failed.')

    else:
        print('Unfortunately, more student failed than passed')


    
