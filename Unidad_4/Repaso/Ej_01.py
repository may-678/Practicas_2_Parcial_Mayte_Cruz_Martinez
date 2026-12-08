# [MAYTE CRUZ MARTINEZ]
def convertir(texto):
    try:
        return int(texto)
    except ValueError:
        return "No se pudo convertir, escribe un número"

print(convertir("8"))