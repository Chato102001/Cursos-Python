def show_info(*args, **kwargs):
    print(">>> Info")
    for value in args:
        print(value)

    print("\n")
    print(">>> Details")
    for key, value in kwargs.items():
        print(key, value)

show_info(
    'cody', 'facilito', 12, 'cody@codigofacilito.com',
    courses=['Python', 'Django', 'Flask'],
    score=10,
    active=True,
)