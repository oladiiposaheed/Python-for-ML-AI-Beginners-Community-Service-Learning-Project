'''
The zip() function is one of Python's most useful 
built-in functions. Its primary job is to aggregate 
elements from multiple iterables (like lists, tuples, sets etc.).
Syntax: zip(iterable1, iterable2, iterable3, ...)
'''

#zip()
names = ['Samuel', 'Jamiu', 'Maryam', 'Mercy']
ages = [16, 18, 14, 13]
subjects = ['Physics', 'Maths', 'English', 'Biology']
student_info = zip(names, ages)
zip_names_suj = zip(names, subjects)
zip_names_age_subjt = zip(names, ages, subjects)
print(list(student_info))
print(list(zip_names_suj))
print(type(len(list(zip_names_age_subjt))))

length = len(list(zip_names_age_subjt))
print(length)

for i in range(len(list(zip_names_age_subjt))):
    print(i)