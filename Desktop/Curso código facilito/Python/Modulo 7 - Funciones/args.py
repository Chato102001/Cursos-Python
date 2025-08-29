# * (Posición) ---> (Tuple) "Agrupará la n cantidad de argumentos en una tupla"
# ** (Nombres) ---> (Dictionary)

def show_info(username, email, *scores):
    print(username)
    print(email)

    average = sum(scores) / len(scores)
    print(average)

show_info(
        'cody',
        'cody@codigofacilito.com',
        10, 10, 8, 9, 9, 5 # Tupla
    )