import openpyxl
import requests

# 1. Consultamos el dólar hoy en tiempo real
url = "https://open.er-api.com" + "/v6/latest/USD"

datos = requests.get(url).json()
dolar_hoy = datos["rates"]["PEN"]
print(f"Tipo de cambio hoy: S/ {dolar_hoy}")

# 2. Abrimos el Excel de ventas que creaste antes
libro = openpyxl.load_workbook("reporte_ventas.xlsx")
hoja = libro["Ventas"]

# 3. Agregamos el encabezado de la nueva columna en la celda E1
hoja["E1"] = "Total USD"

# 4. Recorremos las filas (desde la 2 hasta la última) y calculamos en dólares
for fila in range(2, hoja.max_row + 1):
    total_soles = hoja.cell(row=fila, column=4).value
    total_dolares = round(total_soles / dolar_hoy, 2)
    hoja.cell(row=fila, column=5).value = total_dolares

# 5. Guardamos el resultado en un archivo Excel nuevo
libro.save("reporte_ventas_dolares.xlsx")
print("¡Listo! Se creó 'reporte_ventas_dolares.xlsx' con los montos en dólares.")
