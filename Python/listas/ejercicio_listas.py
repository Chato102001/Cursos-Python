asignaturas = []

while True:
    materia = input("Ingresa las materias: ")
   
    if materia.lower() == "salir":
        break
    
    asignaturas.append(materia)
    print(f"{materia} ha sido agregado.")
    

print(f"Veo {len(asignaturas)} materias, y son: {asignaturas}")
