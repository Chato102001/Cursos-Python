import sqlite3

conexion = sqlite3.connect('bd_taller')
cursor = conexion.cursor()

cursor.execute('INSERT INTO CLIENTES (Nombre, Apellido, Cedula) VALUES' ('Williams', 'Lugo', 29581955))
conexion.commit()

print('CLIENTES:')
cursor.execute('SELECT Nombre FROM CLIENTES')
for fila in cursor:
    print(fila)