import openpyxl

# 1. Creamos un libro de Excel nuevo y seleccionamos la hoja activa
libro = openpyxl.Workbook()
hoja = libro.active
hoja.title = "Ventas"

# 2. Escribimos los encabezados de las columnas
hoja.append(["Producto", "Precio", "Cantidad", "Total"])

# 3. Lista de ventas del día (Producto, Precio, Cantidad)
ventas = [
    ["Cuerdas Bajo 5", 140, 2],
    ["Cable Plug 6m", 65, 3],
    ["Correa Acolchada", 80, 1],
    ["Afinador Clip", 55, 4]
]

# 4. Recorremos cada venta, calculamos el total y la agregamos al Excel
for item in ventas:
    producto = item[0]
    precio = item[1]
    cantidad = item[2]
    total = precio * cantidad
    hoja.append([producto, precio, cantidad, total])

# 5. Guardamos el archivo Excel real en tu carpeta
libro.save("reporte_ventas.xlsx")
print("¡Reporte de Excel generado con éxito!")
