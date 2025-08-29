class User:
   
   def __init__(self, username, password, email=None):
      self.username = username
      self.password = password
      self.email = email

user1 = User(
   username='cody', 
   password='password123',
)

user1.is_admin = True
user1.courses = [
   'Python', 'Django', 'Flask'
]

print(user1.is_admin)