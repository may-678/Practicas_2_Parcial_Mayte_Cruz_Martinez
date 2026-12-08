def crear_perfil(numerocontrol,**datos):
    return{"numerocontrol":numerocontrol, **datos}
perfil=crear_perfil(1993, nombre="Min Yoongi", semestre=5, carrera="ventas")
print(perfil["numerocontrol"],perfil["nombre"],perfil["semestre"],perfil["carrera"],)

perfil=crear_perfil(199, nombre="Hyunjin", semestre=3, carrera="Ingeniero")
print(perfil["numerocontrol"],perfil["nombre"],perfil["semestre"],perfil["carrera"],)
