texto=input("Divisor de 12:")
try:
    print(12 / int(texto))
except ValueError:
    print("Escribe un numero entero")
except ZeroDivisionError:
    print("no se puede dividir entre cero")