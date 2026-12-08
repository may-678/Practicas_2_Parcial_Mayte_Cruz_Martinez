def crear_perfil(nombre,**datos):
    return{"nombre":nombre, **datos}
prefil=crear_perfil("Ana", ciudad="San pepe", nivel="Basico")
print(prefil["nombre"],prefil["ciudad"],prefil["nivel"])