def precio(a,b,c):
    return a + b + c
resultado = precio(23.6,90,67)


def calcular_iva(resultado):
     return resultado 
total = calcular_iva(0.87)

def compra_final(precio,calcular_iva):
     return precio + calcular_iva
compra_total= resultado + calcular_iva
print(f"El resultado final de la compra es igual {compra_total}")
    