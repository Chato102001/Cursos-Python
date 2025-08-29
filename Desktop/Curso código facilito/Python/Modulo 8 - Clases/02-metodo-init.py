class User:
   
   def __init__(self, username, password, email=None):
      self.username = username
      self.password = password
      self.email = email

user1 = User('cody', 'password123', 'email@gmail.com')
print(user1.username)
print(user1.password)
print(user1.email)