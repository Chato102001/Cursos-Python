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

function = options.get(option)
total = function(balance, amount)
print(total)
# func1 = deposit # No usar parentesis para no llamar a la función
# func2 = withdraw # No usar parentesis para no llamar a la función

# print(func1)
# print(func2)

# print(func1(100, 20))
# print(func2(100, 101))
# print(deposit(100, 10))
# print(deposit(200, 40))