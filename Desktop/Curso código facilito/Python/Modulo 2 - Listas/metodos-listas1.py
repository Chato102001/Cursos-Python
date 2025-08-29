#            0          1         2       3         4 ---> Como se lee
#           -5         -4        -3      -2        -1 ---> Lectura en numeros negativos               
courses = ["Python", "Django", "Flask", "Ruby", "MongoDB"] # Strings (5)
new_courses = ["React", "Next"]

# append()Nos permite añadir un nuevo elemento al final de la lista
courses.append("Ruby on Rails") 
courses.append("PHP") 
courses.append("Laravel")
#-----------------------------------------------------------------------------
# insert() Nos permite insertar un nuevo elemento a la lista
courses.insert(2, "HTML") 
courses.insert(0, "Rust") # Cabe destacar que inserta un nuevo elemento en la lista, más no reemplaza ningun elemento
#----------------------------------------------------------------------------------------------------------------------------

# El método extend() extiende nuestra lista apartir de otra lista
courses.extend(new_courses) 
#---------------------------------------------------------------------------------------------------------------------
"""print(
    "Vue" in courses
)

print(
    courses.index("Python")
)"""
#-----------------------------------------------------------------------------------------------

# remove() elimina los valores que se indiquen
courses.remove("Python")
courses.remove("Rust")

# el método pop() elimina y retorna elementos de la lista.
last_element = courses.pop()
first_element = courses.pop(1)

print(last_element)
print(first_element)

# clear() elimina en su totalidad los elementos de la lista.
courses.clear()

print(courses)
print(len(courses))