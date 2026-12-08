# [MAYTE CRUZ MARTINEZ]
def convertir(texto):
    try:
        return int(texto)
    finally:
        print("Fin de la conversión")

try:
    print(convertir("8"))
except ValueError:
    print("El código que llamó detectó el error")

try:
    print(convertir("ocho"))
except ValueError:
    print("El código que llamó detectó el error")