# [MAYTE CRUZ MARTINEZ]
entradas = ("12", "doce", "0", "101", "25", " 8 ", "3.5", "1", "100")
total_piezas = 0
entradas_aceptadas = 0

for texto in entradas:
    try:
        cantidad = int(texto)
        if cantidad < 1 or cantidad > 100:
            print(f"{texto!r} -> Rechazada por cantidad fuera de rango")
        else:
            print(f"{texto!r} -> Aceptada")
            total_piezas += cantidad
            entradas_aceptadas += 1
    except ValueError:
        print(f"{texto!r} -> Rechazada por formato")
    finally:
        print("Fin del intento")

print(f"Total de piezas: {total_piezas}")
print(f"Entradas aceptadas: {entradas_aceptadas}")