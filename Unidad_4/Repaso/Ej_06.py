# [Mayte Cruz Martinez]
from edades import validar_edad

print(validar_edad(0))
print(validar_edad(120))



try:
    print(validar_edad(121))
except ValueError as e:
    print(f"Error:{e}")