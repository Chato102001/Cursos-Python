import os

command = "python --version"
status_code = os.system(command)

if status_code == 0:
    print("Comando ejecutado exitosamente")
else:
    print("Error al ejecutar el comando")