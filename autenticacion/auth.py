# ==========================
# autenticacion/auth.py
# Autor: Gilberto Cano
# Sistema de Autenticación
# ==========================

from usuarios.usuario import obtener_usuario


def iniciar_sesion():
    print("\n===== INICIO DE SESIÓN =====")

    pin = input("PIN: ").strip()
    usuario = obtener_usuario(pin)

    if usuario is None:
        print("PIN incorrecto.")
        return None

    print("\nAcceso concedido.")
    return pin
