import os
carpeta = os.path.join("catalogos","reportes")
os.makedirs(carpeta,exist_ok=True)
ruta = os.path.join(carpeta,"mayo.csv")
with open(ruta,"w",encoding="utf-8") as archivo:
    archivo.write("Productos,Total\n")

nombre=os.path.basename(ruta)
base,estension=os.path.splitext(nombre)
print("Ruta absoluta",os.path.abspath(ruta))
print("Nombre base", base,"|Extension" ,estension)
print("Archivo",os.path.isfile(ruta))
print("Carpeta",os.path.isfile(ruta))
print("Carpeta padre",os.path.isdir(os.path.dirname(ruta)))

