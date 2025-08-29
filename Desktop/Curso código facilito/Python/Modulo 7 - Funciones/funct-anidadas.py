def outer_function():
    message = "Hola, esto es una prueba de función anidada."

    def inner_function():
        value = "Valor agregado"
        print(message)

        print(value)
    inner_function()

outer_function()