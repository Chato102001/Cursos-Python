class User:
   
   def __init__(self, username, password, email=None):
      self.username = username
      self.password = password
      self.email = email
   
   def say_hello(self):
      print(
         ">>> Hola, soy el usuario", self.username
      )
      
   def login(self, username, password):
      if self.username == username and self.password == password:
         self.say_hello()
         return True
      return False


user1 = User(
   username='CódigoFacilito', 
   password='password123',
)

user1.login('CódigoFacilito', 'password123')