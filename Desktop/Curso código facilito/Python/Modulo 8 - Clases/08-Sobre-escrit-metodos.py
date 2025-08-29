class User:
    def __init__(self, username, password):
        self.username = username
        self.password = password

    def login(self, username, password):
        if self.username == username and self.password == password:
            return True
        
        return False
    
class Admin(User):
    def __init__(self, username, password, email):
        self.username = username
        self.password = password
        self.email = email

    def send_mail(self):
        print('>>> Enviando correo a', self.email)

    def login(self, username, password):
        if self.username == username and self.password == password:
            self.send_mail()
        
        return False


class Organizer(User):
    ...


admin = Admin('Admin1', 'password', 'info@gmail.com')
organizer = Organizer('Organizer1', 'password')