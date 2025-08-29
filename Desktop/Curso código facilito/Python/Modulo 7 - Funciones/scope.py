# scope
# global - local

username = 'Cody' # Global -> Creado fuera de todo bloque

def show_info():
    username = 'Código Facilito' # Local _- Creado dentro del bloque de una funcion
    username = 'Williams'
    print(id(username))

show_info()
print(id(username))