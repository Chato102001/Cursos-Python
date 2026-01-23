# Son colecciones de datos inmutables. No se pueden modificar

# cursos = ("Python", "Java", "MySQL", "Django")
# numbers = 1, 2, 3, 4, 5

# print(cursos, type(cursos))
# print(numbers, type(numbers))

cursos = ("Python", "Java", "MySQL", "Django", "Ruby", "PHP")

# Desempaquetado de tuplas.

# Primera manera.

# var1 = cursos[0]
# var2 = cursos[1]
# var3 = cursos[2]
# var4 = cursos[3]

 # Segunda manera.
# var1, var2, var3, var4 = cursos
# print(var1, var2 , var3, var4)

# var1, var2, *sub_cursos, ultimo_valor = cursos
# print(var1, var2, sub_cursos, ultimo_valor)

#Funcion ZIP
# Permite agrupar dos o más colecciones(listas y/o Tuplas).
# en una sola coleccion de datos

nombres = ('Marina', 'Willmary', 'Wiliams', 'Luis Armando', 'Luis')
apellidos = ('Lugo', 'Rodriguez','Lugo','Lugo','Lugo')
edades = (16, 46, 24, 29, 54)

datos = list(zip(nombres,apellidos, edades))
    
for nombre, apellido, edad in datos:
    if edad > 18:
        print(f"Hola me llamo {nombre} {apellido}, y tengo {edad} años.")
    else:
        print("------------------------------------")
        print(f"{nombre} {apellido} no es mayor de edad, tiene {edad} años")
