def costo_boletos(cantidad):
    if cantidad <=0:
        raise ValueError("LA CANTIDAD DEBE SER POSITIVA")
    else:
      return cantidad*60
try:
    print(costo_boletos(0))
except ValueError as error:

  print(error)

costo_boletos(-3)
costo_boletos(0)
costo_boletos(8)