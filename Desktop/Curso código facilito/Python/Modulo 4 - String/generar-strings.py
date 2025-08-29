# Los strings son objetos inmutables

name = "Williams"
last_name = "Lugo"

#1
full_name = name + ' ' + last_name
print(full_name)

# 2
full_name = ' '.join([name, last_name])
print(full_name)

# 3 (%s) --> Se usa mayormente cuando se trabaja en logs
full_name = '%s %s' %(name, last_name)
print(full_name)