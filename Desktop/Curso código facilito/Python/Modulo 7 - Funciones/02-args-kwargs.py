def show_info(usuario, nombre, *args, active=True, **kwargs):
    print('Tu usuario es:', usuario)
    print('Tu nombre es:', nombre)

    for value in args:
        print(value)

    print('Se encuentra activo?', active)

    print(**kwargs)

show_info(
    'Chato', 'Williams',
    'prueba@gmail.com', 'pwd12345',
    Habilidades=['Colaborador', 'Sincero', 'Responsable']
)