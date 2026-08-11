# ==========================
# usuarios/usuario.py
# Autor: Jamil Marciaga
# Gestion de Usuarios
# ==========================

class GestorUsuarios:
    def __init__(self):
        self.usuarios = {
            "1234": {
                "saldo": 1000.0,
                "historial": ["Saldo inicial: B/.1000.00"]
            },
            "4321": {
                "saldo": 2500.0,
                "historial": ["Saldo inicial: B/.2500.00"]
            },
            "1111": {
                "saldo": 500.0,
                "historial": ["Saldo inicial: B/.500.00"]
            }
        }
    
    def obtener_usuario(self, pin):
        return self.usuarios.get(pin)
    
    def agregar_usuario(self, pin, saldo_inicial=0):
        if pin not in self.usuarios and len(pin) == 4 and pin.isdigit():
            self.usuarios[pin] = {
                "saldo": float(saldo_inicial),
                "historial": [f"Saldo inicial: B/.{saldo_inicial:.2f}"]
            }
            return True
        return False
    
    def eliminar_usuario(self, pin):
        if pin in self.usuarios:
            del self.usuarios[pin]
            return True
        return False
    
    def listar_usuarios(self):
        return list(self.usuarios.keys())
    
    def actualizar_saldo(self, pin, monto):
        usuario = self.obtener_usuario(pin)
        if usuario:
            nuevo_saldo = usuario['saldo'] + monto
            if nuevo_saldo >= 0:
                usuario['saldo'] = nuevo_saldo
                return True
        return False
    
    def agregar_movimiento(self, pin, movimiento):
        usuario = self.obtener_usuario(pin)
        if usuario:
            usuario['historial'].append(movimiento)
            return True
        return False


# Instancia compartida por los módulos del cajero.
gestor_usuarios = GestorUsuarios()


def obtener_usuario(pin):
    """Retorna el usuario asociado al PIN indicado."""
    return gestor_usuarios.obtener_usuario(pin)
