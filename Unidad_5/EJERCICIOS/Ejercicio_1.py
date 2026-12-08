import io 
with io.StringIO() as registro:
    registro.write("Yonn\n")
    registro.write("s\n")
    registro.seek(0)
    contenido=registro.read()
with io.open ("asistencia_io.txt","w",encoding="utf-8")as archivo:
    archivo.write(contenido)
    print(contenido, end="")
    
