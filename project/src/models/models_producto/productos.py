class Producto:
    def __init__(self, **kwargs):
       
        defaults_producto = {
            "nombre_producto": "Producto genérico",
            "precio_producto": 0.0
        }
      
        defaults_producto.update(kwargs)

       
        self._nombre = defaults_producto["nombre_producto"]
        self._valor = defaults_producto["precio_producto"]

    @property
    def nombre_producto(self):
        return self._nombre  

    @property    
    def precio_producto(self):
        return self._valor   