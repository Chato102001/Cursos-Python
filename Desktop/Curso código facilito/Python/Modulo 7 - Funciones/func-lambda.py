"""
lambda<parámetros> : <body> # Siempre retornan un valor.
"""


def deposit(balance, amount=0):
    return balance + amount

def withdraw(balance, amount):
    if amount > balance:
        return None

    return balance - amount

options = {
    'a': deposit,
    'b': withdraw
}

option = input('Ingresa una opción (a/b): ')
balance = int(input('Ingresa tu balance: '))
amount = int(input('Ingresa tu cantidad: '))

default = lambda *args, **kwargs: 'Lo sentimos, opción NO válida.'

function = options.get(option, default)
total = function(balance, amount)
print(total)

# add = lambda number1, number2=0: number1 + number2 # return
# add = lambda *args: sum(args)

# print(add(10, 20, 30, 40, 50, 60, 70))