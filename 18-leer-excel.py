import openpyxl

# 1. Abrimos el archivo Excel que creaste antes
libro = openpyxl.load_workbook("reporte_ventas.xlsx")
hoja = libro["Ventas"]

total_dia = 0

# 2. Recorremos las filas desde la 2 (saltando los títulos)
for fila in hoja.iter_rows(min_row=2, values_only=True):
    producto = fila[0]
    total_producto = fila[3]
    print(f"Vendido: {producto} -> S/ {total_producto}")
    if total_producto < 100:
        print("¡OJO! Este producto tuvo una venta baja.")
    total_dia = total_dia + total_producto

print("-----------------------------")
print(f"TOTAL GANADO EN EL DÍA: S/ {total_dia}")
