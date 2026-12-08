# [MAYTE CRUZ MARTINEZ]
def cm_a_metros(texto):
    try:
        cm = float(texto)
    except ValueError:
        print("Aviso: escribe un número válido")
    else:
        print(cm / 100)

cm_a_metros("250")  
cm_a_metros("dos")  