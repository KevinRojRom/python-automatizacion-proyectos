try:
    precio= float(input("Ingrese el precio del producto: "))
    cantidad= int(input("Ingrese la cantidad de productos: "))
    total= precio * cantidad
    print(f"El total a pagar es: S/ {total:.2f}")
except ValueError:
    print("Error:Debe ingresar solo numeros no letras")