try:

 a=int(input("Ingresa el Primer numero"))

 b=int(input("Ingresa el Segundo numero"))

except ValueError:
    print("Te  esta pidiendo que ingreses numeros de dos digitos")
else:
    print(f"El resultado es un igual a Suma {a+b},Resta {a-b} ,Multiplicacion {a*b}, Division {a/b}")
finally:
    print("HAS TERMINADO")