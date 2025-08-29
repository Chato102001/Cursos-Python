def deposit(balance, amount=0):
    return balance + amount

def withdraw(balance, amount):
    if amount > balance:
        return None

    return balance - amount

# Función de orden superior
def handle_operation(callback, *args, **kwargs):
    result = callback(*args, **kwargs)
    print("El Resultado es:", result)

options = {
    'a': deposit,
    'b': withdraw
}

option = input('Ingresa una opción (a/b): ')
balance = int(input('Ingresa tu balance: '))
amount = int(input('Ingresa tu cantidad: '))

function = options.get(
    option, 
    lambda *args, **kwargs: 'Lo sentimos, opción NO válida.')

handle_operation(
    callback=function,
    balance=balance,
    amount=amount
)