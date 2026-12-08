
"""programa que calcula el doble"""
texto = input("numero entero")
try:
    numero =int(texto)
except ValueError:
    print("el dato no es un enetero")
else:
    print(f"el doble es un numero{numero*2}")