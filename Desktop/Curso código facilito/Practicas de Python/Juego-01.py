from random import randint


number = 0
num_random = randint(1,30)
hits = 0

while number != num_random and hits < 3:
    number = int(
        input("Ingresa un numero:")
    )
    if num_random > number:
        print("El numero es mayor, intenta nuevamente")
    else:
        print("El numero es menor")
    
    hits +=1

else:
    if number == num_random:
        print("Felicidades, encontraste el numero")
    else:
        print(">>> Lo sentimos, no encontraste el numero")