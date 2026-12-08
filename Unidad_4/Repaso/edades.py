# [Mayte Cruz Martinez]
def validar_edad(edad):
    if edad < 0 or edad > 120:
        raise ValueError("La edad debe estar entre 0 y 120")
    return edad