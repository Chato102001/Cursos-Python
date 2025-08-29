class User:
   def __init__(self, username, password, email=None):
      self.username = username
      self._password = password # Private (Name Mangling)
      self.email = email

user1 = User(
   'cody', 'password123'
)
