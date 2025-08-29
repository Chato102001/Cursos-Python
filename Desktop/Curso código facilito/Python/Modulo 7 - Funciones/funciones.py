def suma(a, b):
    c = a + b
    return c

print(suma(1, 1))

def resta(d, e):
    f = d - e
    return f
print(resta(10, 5))


          # Parámetro
def count_to(number):
    for n in range(1, number + 1):
        print(n)

def multiply(number1, number2):
    result = number1 * number2
    print(f"El resultado de la operación es: {result}")

count_to(20) # Argumento
multiply(10, 20)