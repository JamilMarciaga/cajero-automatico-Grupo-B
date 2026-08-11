import math

from usuarios.usuario import gestor_usuarios


def _obtener_usuario(pin):
    """Busca un usuario y muestra un aviso si no existe."""
    usuario = gestor_usuarios.obtener_usuario(pin)

    if usuario is None:
        print("Usuario no encontrado.")

    return usuario


def _validar_monto(monto):
    """Convierte el monto a float y verifica que sea positivo."""
    if isinstance(monto, bool):
        return None

    try:
        monto = float(monto)
    except (TypeError, ValueError):
        return None

    if not math.isfinite(monto) or monto <= 0:
        return None

    return monto


def consultar_saldo(pin):
    """Muestra y retorna el saldo actual del usuario."""
    usuario = _obtener_usuario(pin)

    if usuario is None:
        return None

    saldo = usuario["saldo"]
    print(f"Saldo disponible: B/.{saldo:.2f}")
    return saldo


def depositar(pin, monto=None):
    """Deposita un monto positivo y registra el movimiento."""
    usuario = _obtener_usuario(pin)

    if usuario is None:
        return False

    if monto is None:
        monto = input("Monto a depositar: ")

    monto = _validar_monto(monto)

    if monto is None:
        print("El monto del depósito debe ser mayor que cero.")
        return False

    gestor_usuarios.actualizar_saldo(pin, monto)
    gestor_usuarios.agregar_movimiento(pin, f"Depósito: B/.{monto:.2f}")

    print(f"Depósito realizado. Nuevo saldo: B/.{usuario['saldo']:.2f}")
    return True


def retirar(pin, monto=None):
    """Retira dinero si el monto es válido y hay saldo suficiente."""
    usuario = _obtener_usuario(pin)

    if usuario is None:
        return False

    if monto is None:
        monto = input("Monto a retirar: ")

    monto = _validar_monto(monto)

    if monto is None:
        print("El monto del retiro debe ser mayor que cero.")
        return False

    if monto > usuario["saldo"]:
        print("Saldo insuficiente para realizar el retiro.")
        return False

    gestor_usuarios.actualizar_saldo(pin, -monto)
    gestor_usuarios.agregar_movimiento(pin, f"Retiro: B/.{monto:.2f}")

    print(f"Retiro realizado. Nuevo saldo: B/.{usuario['saldo']:.2f}")
    return True


def historial(pin):
    """Muestra y retorna una copia del historial del usuario."""
    usuario = _obtener_usuario(pin)

    if usuario is None:
        return []

    movimientos = usuario["historial"].copy()

    print("\n===== HISTORIAL DE MOVIMIENTOS =====")
    for movimiento in movimientos:
        print(movimiento)

    return movimientos
