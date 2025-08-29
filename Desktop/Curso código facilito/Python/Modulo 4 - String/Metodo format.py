name = 'Williams'
last_name = 'Lugo'

# 4 - format

base = 'El nombre completo es: {name} {last_name}. Su edad es: {age}'
full_name = base.format(
    name=name, 
    last_name=last_name, 
    age = 24)

print(full_name)

