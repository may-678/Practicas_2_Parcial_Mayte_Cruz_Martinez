# [TU NOMBRE COMPLETO]
from edades import validar_edad

print(validar_edad(20))
try:
    print(validar_edad(150))
except ValueError as e:
    print(e)