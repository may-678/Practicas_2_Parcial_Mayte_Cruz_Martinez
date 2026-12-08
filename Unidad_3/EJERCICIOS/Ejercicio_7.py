"""Demuestra como crear,verificar y eliminar un archivo de prueba."""
import os
from tempfile import TemporaryDirectory

with TemporaryDirectory() as carpeta:
    ruta = os.path.join(carpeta, "borrador.txt")

    with open(ruta, "x", encoding="utf-8") as archivo:
        archivo.write("prueba de eliminacion\n")

    print("Existe:", os.path.exists(ruta))
    print("Es archivo:", os.path.isfile(ruta))

    os.remove(ruta)
    print("Existe despues:", os.path.exists(ruta))