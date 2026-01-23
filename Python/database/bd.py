import sqlite3

conexion = sqlite3.connect('bd_taller')
cursor = conexion.cursor()

cursor.execute('''
               CREATE TABLE CLIENTES(Nombre TEXT, Apellido TEXT, Cedula INTEGER, RIF INTEGER)''')