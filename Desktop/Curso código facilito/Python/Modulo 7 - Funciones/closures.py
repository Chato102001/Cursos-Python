# Closures

def multiply(number1): # Parámetro Local

    def operation(number2):
        return number1 * number2
    
    return operation

func_operation = multiply(10)
print(">>> El resultado es:", )
