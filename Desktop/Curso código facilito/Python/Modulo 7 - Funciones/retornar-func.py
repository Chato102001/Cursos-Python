def deposit(balance, amount=0):
    return balance + amount

def withdraw(balance, amount):
    if amount > balance:
        return None

    return balance - amount

