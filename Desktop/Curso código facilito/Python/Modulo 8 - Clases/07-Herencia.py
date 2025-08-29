class User:
    def __init__(self, username, password):
        self.username = username
        self.password = password
    
class Admin(User):
    ...


class Organizer(User):
    ...


admin = Admin('Admin1', 'password')
organizer = Organizer('Organizer1', 'password')