"""
principal.py
Archivo que se ejecuta para abrir el programa.

Muestra el menu, lee la opcion del usuario y llama a las funciones
que estan en inventario.py.
"""

import inventario


def mostrar_menu():
    """Dibuja el menu principal en consola."""
    print()
    print("========================================")
    print("  SISTEMA DE CONTROL DE INVENTARIO")
    print("========================================")
    print("  1. Registrar producto")
    print("  2. Consultar inventario")
    print("  3. Buscar producto")
    print("  4. Registrar venta")
    print("  5. Actualizar cantidad (entrada)")
    print("  6. Calcular valor del inventario")
    print("  7. Alertas de stock bajo")
    print("  8. Generar reporte")
    print("  9. Salir (guardar)")
    print("========================================")


def pausar():
    """Espera Enter para que el usuario pueda leer la pantalla."""
    input("\nPresione Enter para continuar...")


def main():
    """Carga los datos, repite el menu y guarda al salir."""
    inventario_actual = inventario.cargar_inventario()
    ventas_del_dia = []  # las ventas solo se recuerdan mientras el programa esta abierto

    print("Inventario cargado. Productos: " + str(len(inventario_actual)))

    seguir = True
    while seguir:
        mostrar_menu()
        opcion = input("Seleccione una opcion: ").strip()

        if opcion == "1":
            inventario.registrar_producto(inventario_actual)
            pausar()
        elif opcion == "2":
            inventario.consultar_inventario(inventario_actual)
            pausar()
        elif opcion == "3":
            inventario.buscar_producto(inventario_actual)
            pausar()
        elif opcion == "4":
            inventario.registrar_venta(inventario_actual, ventas_del_dia)
            pausar()
        elif opcion == "5":
            inventario.actualizar_cantidad(inventario_actual)
            pausar()
        elif opcion == "6":
            inventario.calcular_valor_total(inventario_actual)
            pausar()
        elif opcion == "7":
            inventario.mostrar_alertas(inventario_actual)
            pausar()
        elif opcion == "8":
            inventario.generar_reporte(inventario_actual, ventas_del_dia)
            pausar()
        elif opcion == "9":
            # Si el CSV esta bloqueado, no se cierra para no perder datos
            if inventario.guardar_inventario(inventario_actual):
                print("\nDatos guardados en inventario.csv.")
                print("Hasta pronto.")
                seguir = False
            else:
                print("No se cerro el programa para no perder los datos.")
                print("Cierre inventario.csv y elija 9 otra vez.")
                pausar()
        else:
            print("Opcion no valida. Elija un numero del 1 al 9.")
            pausar()


# Esto hace que el programa inicie solo si se ejecuta este archivo
if __name__ == "__main__":
    main()
