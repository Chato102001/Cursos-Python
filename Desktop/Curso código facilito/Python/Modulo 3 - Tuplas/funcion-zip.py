#zip 

user = ["user1", "user2", "user3"]
courses = ("Python", "Django", "Rails")
scores = [10, 8, 7]


response = tuple(zip(user, courses, scores)) # tupla de tupla 
print(response)