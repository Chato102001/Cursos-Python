#            0          1         2       3         4 ---> Como se lee
#           -5         -4        -3      -2        -1 ---> Lectura en numeros negativos               
courses = ["Python", "Django", "Flask", "Ruby", "MongoDB"] # Strings (5)

#copy
#reserve
#sort

# Para implementar un shallow copy
courses_copy = courses.copy() #courses[::-1] #Shallow copy
print(courses_copy)

# reverse_list = courses[::-1] 
# print(reverse_list)


# reserve() Sirve para invertir la lista
courses.reverse()
print(courses)


# El metodo sort() ordena de forma ascendente los elementos de la lista
courses.sort(reverse=True) # -> Agregando el parametro (reverse=True) sirve para ordenar de forma descendente
print(courses)
