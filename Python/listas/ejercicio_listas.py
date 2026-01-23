asignaturas = []

while True:
    materia = input("Ingresa las materias: ")
   
    if materia.lower() == "salir" or " ":
        break
    
    asignaturas.append(materia)
    print(f"{materia} ha sido agregado.")
    

print(f"Las materias que veo son: {asignaturas}")
