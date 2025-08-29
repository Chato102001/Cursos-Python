# and, or, not
#Con and es necesario que todas las condiciones sean verdaderas.
# or te evaluará las condiciones a True siempre y cuando al menos una condición sea True.
# not (True -> False | False -> True)

number_one = 10
number_two = 20

result = (
    (number_one == number_two and True)
    and (number_one < 100)
    and (number_two < 100)
    
)
print(result)