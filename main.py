from autenticacion.auth import iniciar_sesion
from menu.interfaz import menu


def ejecutar_cajero():
    """Inicia sesión y abre el menú cuando el PIN es válido."""
    pin = iniciar_sesion()

    if pin is not None:
        menu(pin)


if __name__ == "__main__":
    ejecutar_cajero()
