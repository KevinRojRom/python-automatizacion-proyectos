setlist = ["Mega fe", "En alta voz", "Unidad en el espiritu"]
opcion = ""

while opcion != "4":
    print("\n1. Ver setlist | 2. Agregar | 3. Quitar | 4. Salir")
    opcion = input("Elige una opción: ").strip()

    if opcion == "1":
        for cancion in setlist:
            print(cancion)
    elif opcion == "2":
        nueva = input("Nombre de la canción: ")
        setlist.append(nueva)
    elif opcion == "3":
        borrar = input("Nombre de la canción a quitar: ")
        setlist.remove(borrar)
    elif opcion == "4":
        print("¡Listo para tocar!")
    else:
        print("Opcion invalida")
