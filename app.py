from modulo import *

productos = {
    "P101": ["Cuaderno", "Papelería", 2490, True],
    "P102": ["Lápiz", "Papelería", 590, True],
    "P103": ["Botella", "Accesorios", 6990, False],
    "P104": ["Mochila", "Accesorios", 24990, True]
}

inventario = {
    "P101": [30, 15],
    "P102": [120, 50],
    "P103": [0, 10],
    "P104": [8, 25]
}

while True:

    opcion = leer_opcion()

    if opcion == 1:

        categoria = input("Ingrese categoría: ")
        stock_categoria(categoria, productos, inventario)

    elif opcion == 2:

        while True:
            try:
                precio_min = int(input("Ingrese precio mínimo: "))
                break
            except:
                print("Debe ingresar un número entero.")

        while True:
            try:
                precio_max = int(input("Ingrese precio máximo: "))
                break
            except:
                print("Debe ingresar un número entero.")

        buscar_precio(precio_min, precio_max, productos, inventario)

    elif opcion == 3:

        while True:

            codigo = input("Ingrese código: ")

            if not buscar_codigo(codigo, productos):
                print("Código inexistente")
            else:

                while True:
                    try:
                        nuevo_precio = int(input("Ingrese nuevo precio: "))
                        if nuevo_precio > 0:
                            break
                        print("Precio inválido.")
                    except:
                        print("Debe ingresar un número entero.")

                actualizar_precio(codigo, nuevo_precio, productos)
                print("Precio actualizado.")

            continuar = input("¿Desea actualizar otro producto? (s/n): ")

            if continuar.lower() != "s":
                break

    elif opcion == 4:

        while True:
            codigo = input("Código: ")
            if validar_codigo(codigo, productos):
                break
            print("Código inválido.")

        while True:
            nombre = input("Nombre: ")
            if validar_nombre(nombre):
                break
            print("Nombre inválido.")

        while True:
            categoria = input("Categoría: ")
            if validar_categoria(categoria):
                break
            print("Categoría inválida.")

        while True:
            precio = input("Precio: ")
            if validar_precio(precio):
                precio = int(precio)
                break
            print("Precio inválido.")

        while True:
            disponible = input("Disponible (s/n): ")
            if validar_disponible(disponible):
                disponible = disponible.lower() == "s"
                break
            print("Opción inválida.")

        while True:
            stock = input("Stock: ")
            if validar_stock(stock):
                stock = int(stock)
                break
            print("Stock inválido.")

        while True:
            vendidos = input("Vendidos: ")
            if validar_vendidos(vendidos):
                vendidos = int(vendidos)
                break
            print("Cantidad inválida.")

        if agregar_producto(codigo, nombre, categoria, precio, disponible,
                            stock, vendidos, productos, inventario):

            print("Producto agregado correctamente.")

        else:
            print("No fue posible agregar el producto.")

    elif opcion == 5:

        codigo = input("Ingrese código: ")

        if eliminar_producto(codigo, productos, inventario):
            print("Producto eliminado.")
        else:
            print("Código inexistente.")

    elif opcion == 6:

        mostrar_productos(productos, inventario)

    elif opcion == 7:

        print("Programa finalizado.")
        break