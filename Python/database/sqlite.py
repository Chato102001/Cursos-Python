import sqlite3

conn = sqlite3.connect('prueba.db')
c  = conn.cursor()

c.execute(""" CREATE TABLE datos(
    nombre TEXT,
    apellido TEXTO,
    edad INTEGER,
    cedula INTEGER) """)

conn.commit()
conn.close()