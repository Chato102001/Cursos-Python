#            0          1         2       3         4         5            6       7     8     9---> Como se lee
#           -10        -9        -8      -7        -6        -5           -4      -3     -2    -1 ---> Lectura en numeros negativos               
# Slicing: [start:end:skips] 
# Slicing: [:] # Shallow copy
# Slicing: [::-1] 
courses = ["Python", "Django", "Flask", "Ruby", "MongoDB", "PostgreSQL", "HTML", "PHP", "CSS", "C++"] # Strings (10)

new_list = courses[:9]
courses_copy = courses.copy() #courses[::-1] #Shallow copy
print(new_list)
