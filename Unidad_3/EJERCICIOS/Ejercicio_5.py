#Ejemplo con x crear un archivo nuevo,si el archivo ya existe
#se genera un error 
try:
    with open("asistentes.txt","x", encoding="utf-8") as archivo:
         archivo.write("Hola queriod S ")
         archivo.write("Es un placer ser tu fan ")
         print("archivo creado")
except FileExistsError:
     print("El archivo ya existe")