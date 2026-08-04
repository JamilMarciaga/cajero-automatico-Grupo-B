# ==========================
# menu/interfaz.py
# Autor: Esequiel Gonzalez
# Menú e interfaz
# ==========================

from operaciones.transacciones import (
    consultar_saldo,
    depositar,
    retirar,
    historial,
)


def menu(nombre):
    """Muestra el menú principal del cajero automático."""

    opcion = ""

    while opcion != "5":
        print("\n==========================")
        print(" CAJERO AUTOMÁTICO")
        print("==========================")
        print("1. Consultar saldo")
        print("2. Depositar")
        print("3. Retirar")
        print("4. Ver historial")
        print("5. Salir")

        opcion = input("Seleccione una opción: ").strip()

        if opcion == "1":
            consultar_saldo(nombre)

        elif opcion == "2":
            depositar(nombre)

        elif opcion == "3":
            retirar(nombre)

        elif opcion == "4":
            historial(nombre)

        elif opcion == "5":
            print("Gracias por utilizar el cajero.")

        else:
            print("Opción incorrecta. Intente nuevamente.")