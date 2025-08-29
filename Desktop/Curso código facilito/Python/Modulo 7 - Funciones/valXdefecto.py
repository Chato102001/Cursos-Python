# Los valores por default se deben asigar de derecha a izquierda

def calculate_total(price, tax=0.16, discount=0):
    total = price + (price * tax) - discount
    return total

total = calculate_total(100, 0.16, 25)
print("Total:", total)

total = calculate_total(150, 0.05)
print("Total:", total)

total = calculate_total(200)
print("Total:", total)