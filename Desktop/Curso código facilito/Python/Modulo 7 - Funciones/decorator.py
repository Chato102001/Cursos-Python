# A(B) -> C
# A (Decorador)
# B (Funcion a decorar (Base))
# C (Función decorada Base + Nuevas lineas de codigo)

             # B
def decorator(func): # A
    
    def wrapper(): # C
        print(">>> Antes del llamado")
        func() 
        print(">>> Despues del llamado")
    return wrapper

@decorator
def hellow_world():
    print("Hola Mundo")