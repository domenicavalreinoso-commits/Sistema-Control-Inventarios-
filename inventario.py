"""
inventario.py
Aqui esta toda la logica del programa: pedir datos, guardar, vender y reportes.

Cada producto es una lista con 5 datos:
[codigo, nombre, cantidad, precio, stock_minimo]

El inventario completo es una lista de esas listas.
Ejemplo: [["P001", "Resma de 500 hojas A4", 15, 4.50, 5], ...]
"""

import csv
import os

# Numeros de posicion para leer cada dato del producto sin confundirnos
CODIGO = 0
NOMBRE = 1
CANTIDAD = 2
PRECIO = 3
STOCK_MINIMO = 4

# Ruta del CSV: se guarda en la misma carpeta de este archivo
CARPETA = os.path.dirname(os.path.abspath(__file__))
ARCHIVO_INVENTARIO = os.path.join(CARPETA, "inventario.csv")

# Datos iniciales si el archivo todavia no existe
PRODUCTOS_EJEMPLO = [
    ["P001", "Resma de 500 hojas A4", 15, 4.50, 5],
    ["P002", "Paquete de 50 hojas a cuadros A4", 30, 0.75, 10],
    ["P003", "Paquete de 50 hojas de líneas A4", 30, 0.75, 10],
    ["P004", "Cuaderno universitario de 100 hojas", 25, 2.50, 8],
    ["P005", "Cuaderno cosido de 100 hojas", 20, 0.90, 6],
]


def pedir_texto(mensaje):
    """Pide un texto. Si esta vacio, vuelve a preguntar."""
    while True:
        texto = input(mensaje).strip()
        if texto == "":
            print("Este dato no puede quedar vacio. Intente de nuevo.")
        else:
            return texto


def pedir_entero(mensaje, minimo=0):
    """Pide un numero entero. Rechaza letras y valores menores al minimo."""
    while True:
        texto = input(mensaje).strip()
        try:
            numero = int(texto)
            if numero < minimo:
                print("El numero debe ser mayor o igual a " + str(minimo) + ".")
            else:
                return numero
        except ValueError:
            # ValueError ocurre si escriben letras, por ejemplo "abc"
            print("Debe escribir un numero entero. Intente de nuevo.")


def pedir_decimal(mensaje, minimo=0):
    """Pide un precio u otro decimal. Acepta coma o punto."""
    while True:
        texto = input(mensaje).strip()
        texto = texto.replace(",", ".")  # 18,50 se convierte en 18.50
        try:
            numero = float(texto)
            if numero < minimo:
                print("El numero debe ser mayor o igual a " + str(minimo) + ".")
            else:
                return numero
        except ValueError:
            print("Debe escribir un numero. Intente de nuevo.")


def copiar_productos_ejemplo():
    """Copia los productos de ejemplo para no cambiar la lista original."""
    copia = []
    for producto in PRODUCTOS_EJEMPLO:
        copia.append([
            producto[CODIGO],
            producto[NOMBRE],
            producto[CANTIDAD],
            producto[PRECIO],
            producto[STOCK_MINIMO],
        ])
    return copia


def mostrar_error_archivo():
    """Avisa si Windows no deja usar el CSV porque esta abierto."""
    print("No se pudo usar inventario.csv (el archivo esta bloqueado).")
    print("Cierrelo si lo tiene abierto en Excel, en una vista previa o en otra ventana.")
    print("Los datos siguen en el programa. Luego elija de nuevo la opcion 9 para guardar.")


def crear_archivo_ejemplo():
    """Crea inventario.csv con los 5 productos de demostracion."""
    return guardar_inventario(PRODUCTOS_EJEMPLO)


def cargar_inventario():
    """Lee el CSV y arma la lista de productos. Si no hay archivo, crea uno."""
    inventario = []

    if not os.path.exists(ARCHIVO_INVENTARIO):
        print("No se encontro el archivo. Se creara uno con productos de ejemplo.")
        crear_archivo_ejemplo()

    try:
        with open(ARCHIVO_INVENTARIO, "r", newline="", encoding="latin-1") as archivo:
            lector = csv.reader(archivo)
            primera_linea = True

            for fila in lector:
                # Saltamos el encabezado: codigo,nombre,cantidad,precio,stock_minimo
                if primera_linea:
                    primera_linea = False
                    continue

                if len(fila) < 5:
                    continue

                # Convertimos cantidad, precio y minimo de texto a numero
                producto = [
                    fila[CODIGO].strip().upper(),
                    fila[NOMBRE].strip(),
                    int(fila[CANTIDAD]),
                    float(fila[PRECIO]),
                    int(fila[STOCK_MINIMO]),
                ]
                inventario.append(producto)
    except PermissionError:
        mostrar_error_archivo()
        print("Se usaran los productos de ejemplo mientras tanto.")
        return copiar_productos_ejemplo()
    except FileNotFoundError:
        print("No se pudo leer el archivo. Se usaran productos de ejemplo.")
        return copiar_productos_ejemplo()

    return inventario


def guardar_inventario(inventario):
    """Guarda la lista en el CSV. Devuelve True si se pudo escribir."""
    try:
        with open(ARCHIVO_INVENTARIO, "w", newline="", encoding="utf-8") as archivo:
            escritor = csv.writer(archivo)
            escritor.writerow(["codigo", "nombre", "cantidad", "precio", "stock_minimo"])
            for producto in inventario:
                escritor.writerow(producto)
        return True
    except PermissionError:
        mostrar_error_archivo()
        return False


def buscar_indice(inventario, codigo):
    """Recorre la lista y devuelve la posicion del codigo. Si no esta, -1."""
    codigo = codigo.strip().upper()
    indice = 0
    for producto in inventario:
        if producto[CODIGO] == codigo:
            return indice
        indice = indice + 1
    return -1


def mostrar_encabezado_tabla():
    """Imprime los titulos de las columnas."""
    print("-" * 78)
    print(
        "Codigo".ljust(8)
        + "Nombre".ljust(24)
        + "Cant.".rjust(8)
        + "Precio".rjust(12)
        + "Min.".rjust(8)
        + "Valor".rjust(14)
    )
    print("-" * 78)


def mostrar_fila_producto(producto):
    """Imprime un producto. Valor = cantidad * precio."""
    valor = producto[CANTIDAD] * producto[PRECIO]
    print(
        producto[CODIGO].ljust(8)
        + producto[NOMBRE][:23].ljust(24)
        + str(producto[CANTIDAD]).rjust(8)
        + ("$" + format(producto[PRECIO], ".2f")).rjust(12)
        + str(producto[STOCK_MINIMO]).rjust(8)
        + ("$" + format(valor, ".2f")).rjust(14)
    )


def registrar_producto(inventario):
    """Pide datos de un producto nuevo, valida y lo agrega con append."""
    print("\n--- Registrar producto ---")
    codigo = pedir_texto("Codigo del producto (ejemplo P006): ").upper()

    if buscar_indice(inventario, codigo) != -1:
        print("Ese codigo ya existe. No se puede repetir.")
        return

    nombre = pedir_texto("Nombre del producto: ")
    cantidad = pedir_entero("Cantidad en inventario: ", 1)  # minimo 1, no se acepta 0
    precio = pedir_decimal("Precio unitario: ", 0.01)
    stock_minimo = pedir_entero("Stock minimo (alerta de compra): ", 0)

    producto = [codigo, nombre, cantidad, precio, stock_minimo]
    inventario.append(producto)
    if guardar_inventario(inventario):
        print("Producto registrado correctamente.")
    else:
        print("El producto quedo en el programa, pero el archivo no se pudo guardar.")


def consultar_inventario(inventario):
    """Muestra todos los productos en forma de tabla."""
    print("\n--- Inventario actual ---")

    if len(inventario) == 0:
        print("No hay productos registrados.")
        return

    mostrar_encabezado_tabla()
    for producto in inventario:
        mostrar_fila_producto(producto)
    print("-" * 78)
    print("Total de productos: " + str(len(inventario)))


def buscar_producto(inventario):
    """Pide un codigo y muestra solo ese producto."""
    print("\n--- Buscar producto ---")

    if len(inventario) == 0:
        print("No hay productos registrados.")
        return

    codigo = pedir_texto("Codigo a buscar: ")
    indice = buscar_indice(inventario, codigo)

    if indice == -1:
        print("No se encontro un producto con ese codigo.")
        return

    producto = inventario[indice]
    mostrar_encabezado_tabla()
    mostrar_fila_producto(producto)
    print("-" * 78)

    if producto[CANTIDAD] <= producto[STOCK_MINIMO]:
        print("Alerta: este producto esta en stock bajo. Conviene comprar mas.")


def registrar_venta(inventario, ventas):
    """Resta stock si hay suficiente y guarda la venta de la sesion."""
    print("\n--- Registrar venta ---")

    if len(inventario) == 0:
        print("No hay productos para vender.")
        return

    codigo = pedir_texto("Codigo del producto vendido: ")
    indice = buscar_indice(inventario, codigo)

    if indice == -1:
        print("No existe un producto con ese codigo.")
        return

    producto = inventario[indice]
    print("Producto: " + producto[NOMBRE])
    print("Stock disponible: " + str(producto[CANTIDAD]))

    cantidad_venta = pedir_entero("Cantidad a vender: ", 1)

    # No se puede vender mas de lo que hay
    if cantidad_venta > producto[CANTIDAD]:
        print("No hay suficiente inventario para esa venta.")
        return

    producto[CANTIDAD] = producto[CANTIDAD] - cantidad_venta
    total_venta = cantidad_venta * producto[PRECIO]
    ventas.append([producto[CODIGO], producto[NOMBRE], cantidad_venta, total_venta])
    guardar_inventario(inventario)

    print("Venta registrada. Total: $" + format(total_venta, ".2f"))
    print("Stock restante: " + str(producto[CANTIDAD]))

    if producto[CANTIDAD] <= producto[STOCK_MINIMO]:
        print("Alerta: el producto quedo en stock bajo.")


def actualizar_cantidad(inventario):
    """Suma mercancía nueva (compra o entrada) al stock."""
    print("\n--- Actualizar cantidad (entrada de mercancia) ---")

    if len(inventario) == 0:
        print("No hay productos registrados.")
        return

    codigo = pedir_texto("Codigo del producto: ")
    indice = buscar_indice(inventario, codigo)

    if indice == -1:
        print("No existe un producto con ese codigo.")
        return

    producto = inventario[indice]
    print("Producto: " + producto[NOMBRE])
    print("Stock actual: " + str(producto[CANTIDAD]))

    cantidad_entrada = pedir_entero("Cantidad que entra: ", 1)
    producto[CANTIDAD] = producto[CANTIDAD] + cantidad_entrada
    guardar_inventario(inventario)

    print("Inventario actualizado. Nuevo stock: " + str(producto[CANTIDAD]))


def calcular_valor_total(inventario):
    """Suma cantidad * precio de cada producto. Es el dinero invertido."""
    print("\n--- Valor del inventario ---")

    if len(inventario) == 0:
        print("No hay productos registrados.")
        return 0

    total = 0
    for producto in inventario:
        total = total + (producto[CANTIDAD] * producto[PRECIO])

    print("Valor total (dinero invertido en mercancia): $" + format(total, ".2f"))
    return total


def mostrar_alertas(inventario):
    """Lista productos con cantidad igual o menor al stock minimo."""
    print("\n--- Alertas de stock bajo ---")

    if len(inventario) == 0:
        print("No hay productos registrados.")
        return 0

    cantidad_alertas = 0
    for producto in inventario:
        if producto[CANTIDAD] <= producto[STOCK_MINIMO]:
            if cantidad_alertas == 0:
                mostrar_encabezado_tabla()
            mostrar_fila_producto(producto)
            cantidad_alertas = cantidad_alertas + 1

    if cantidad_alertas == 0:
        print("No hay productos por debajo del stock minimo.")
    else:
        print("-" * 78)
        print("Productos que necesitan compra: " + str(cantidad_alertas))

    return cantidad_alertas


def generar_reporte(inventario, ventas):
    """Une inventario, valor total, alertas y ventas del dia."""
    print("\n==============================================")
    print("           REPORTE DE INVENTARIO")
    print("==============================================")

    consultar_inventario(inventario)
    calcular_valor_total(inventario)
    mostrar_alertas(inventario)

    print("\n--- Ventas de esta sesion ---")
    if len(ventas) == 0:
        print("No se registraron ventas en esta sesion.")
    else:
        print("-" * 62)
        print(
            "Codigo".ljust(8)
            + "Nombre".ljust(24)
            + "Cant.".rjust(8)
            + "Total".rjust(14)
        )
        print("-" * 62)
        total_ventas = 0
        for venta in ventas:
            print(
                venta[0].ljust(8)
                + venta[1][:23].ljust(24)
                + str(venta[2]).rjust(8)
                + ("$" + format(venta[3], ".2f")).rjust(14)
            )
            total_ventas = total_ventas + venta[3]
        print("-" * 62)
        print("Total vendido en la sesion: $" + format(total_ventas, ".2f"))
        print("Numero de ventas: " + str(len(ventas)))

    print("\n==============================================")
    print("              FIN DEL REPORTE")
    print("==============================================")
