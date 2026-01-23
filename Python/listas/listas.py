# Las listas son una coleccion de datos mutables(modificables)
# Se pueden almacenar strings, enteros, flotantes, booleanos. Para crear una lista se usan corchetes [] separando los elementos con comas
# Ejemplo

datos = ['Williams', 'Lugo', 24, 'Soltero']
data_news = ['2 hermanos', 'Catolico']

print(type(datos))

datos.append('Turmero') # Añade un nuevo elemento a la lista y lo posiciona de ultimo
# print(datos)

datos.insert(3, 'TSU en informatica') # Añade y posiciona un nuevo elemento a la lista. 

datos.extend(data_news) # Extiende una lista 
print(datos)


"""datos.pop()""" # Se elimina el ultimo elemento de la lista

"""datos.clear()""" # Sirve para eliminar todos los datos de la lista

# Slicing.

# Copy
# Reverse
# Sort

copy_list = datos.copy() # datos[:] # Shallow Copy

reverse_list = datos[::-1] # Lista con elementos invertidos. Genera una copia con los elementos inversos dejando la lista orignal intacta
datos.reverse() # Lista invertida. Modifica e invierte la lista original, no se puede asignar a una variable

datos.sort() # Ordena de forma ascendente, modificando la lista original.