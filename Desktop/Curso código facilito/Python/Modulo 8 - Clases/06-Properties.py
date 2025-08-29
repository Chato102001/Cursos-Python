class User:
   def __init__(self, username, password, email=None):
      self.username = username
      self._password = password # Private
      self.email = email

      self.rol = 'Organizer'
   
   @property
   def get_password(self):
      if self.rol =='admin':
         return self._password
      
      return None

   # def set_password(self, new_password):
   #    self._password = new_password

user1 = User(
   username='cody', 
   password='password123'
)

# user1.set_password('New password')
print(
   user1.get_password
)