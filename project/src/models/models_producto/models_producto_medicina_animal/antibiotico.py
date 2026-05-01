import sys
import os

def _configurar_entorno_de_rutas_del_sistema_externo():
    ruta_raiz = os.path.dirname(os.path.dirname(os.path.dirname(__file__)))
    if ruta_raiz not in sys.path:
        sys.path.append(ruta_raiz)

_configurar_entorno_de_rutas_del_sistema_externo()

from models.models_producto.productos import Producto

class Antibiotico(Producto):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self._dosis = kwargs.get("dosis", 400.0)
        self._tipo_animal = kwargs.get("tipo_animal", "Bovinos, caprinos o porcinos")
    
    @property
    def dosis(self):
        return self._dosis

    @dosis.setter
    def dosis(self, valor):
        if 400 <= valor <= 600:
            self._dosis = valor
        else:
            print("Dosis no permitida")
    
    @property
    def tipo_animal(self):
        return self._tipo_animal