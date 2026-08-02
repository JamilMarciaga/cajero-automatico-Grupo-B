# ==========================
# autenticacion/auth.py
# Autor: Gilberto Cano
# Sistema de Autenticación
# ==========================

from usuarios.usuario import obtener_usuario


def iniciar_sesion():

    print("\n===== INICIO DE SESIÓN =====")

    nombre = input("Usuario: ")

    pin = input("PIN: ")

    usuario = obtener_usuario(nombre)

    if usuario is None:
        print("Usuario no existe.")
        return None

    if usuario["pin"] == pin:
        print("\nAcceso concedido.")
        return nombre

    print("PIN incorrecto.")
    return None
