user = {
    'name' : 'Código',
    'age' : 20,
    'active' : True,
    'courses' : [
        'Python', 'Django', 'Redis'
    ],
    'settings' : (123, True)
}

# user['age'] = 24                   | Se puede utilizar esta manera para modificar o agregar llaves o valores pero
# user['last_name'] = 'Facilito'     | se haría individualmente, cuando son varios a modificar se usa el metodo update

#------------ Método update funciona parar realizar varios cambios
user.update({  
    'name': 'Cody',
    'settings': None,
    'last_name': 'Facilito'
})

id = user.setdefault('id', 100)
print(id)

del user['courses']
value = user.pop('settings')
print(value)

user.clear() # Para eliminar todo el diccionario

print(len(user))
print(user)

