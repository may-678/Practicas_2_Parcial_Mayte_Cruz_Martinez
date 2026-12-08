archivo=open("registro.txt","w",encoding="utf-8")
try:
    archivo.write("inicio de la sesion \n")
finally:
 archivo.close
print(archivo.close)