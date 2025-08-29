name = input("Ingresa tu nombre: ")
lastName = input("Ingresa tu apellido: ")
# Nombre Completo
nameComplete = f"{name} {lastName}"
print(f"Bienvenido {nameComplete}") 

print("Selecciona las opciones: (1)Calculadora, (2) Mensaje motivacional, (3) Salir del programa de prueba.")

opciones = {
    1 : "Calculadora",
    2 : "Mensaje motivacional",
    3 : "Salir del programa de prueba.",
    4: "contar valores"
}

opcion = int(input("Ingrese la opcion"))

if opcion == 1:
    print("Calculadora básica.")
    n1 = int(input("Ingrese un valor: "))
    n2 = int(input("Ingrese un valor: "))
    print('>>> Ingrese su operación:')
    print(f'1(suma), 2(resta), 3(multi), 4(div)')
    operacion = int(input())
    if operacion == 1:
        suma = n1 + n2
        resultado = suma

