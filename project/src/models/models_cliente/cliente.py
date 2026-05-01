import sys
import os

def _configurar_entorno_de_rutas_del_sistema_externo():
    ruta_raiz = os.path.dirname(os.path.dirname(os.path.dirname(__file__)))
    if ruta_raiz not in sys.path:
        sys.path.append(ruta_raiz)

_configurar_entorno_de_rutas_del_sistema_externo()

class Cliente:
    def __init__(self, **kwargs):
        self._nombre_cliente = kwargs.get("nombre_cliente", "Usuario externo")
        self._id_cliente = kwargs.get("id_cliente", "AAA111")
     
    @property
    def nombre_cliente(self):
        return self._nombre_cliente

    @property
    def id(self):
        return self._id_cliente