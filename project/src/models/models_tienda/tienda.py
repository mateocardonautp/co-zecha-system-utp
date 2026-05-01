from project.src.service.service_pedido.pedido import Pedido

class Tienda:
    def __init__(self, **kwargs):
        defaults_tienda = {
            "nombre_tienda": "Agro Tienda",
            "clientes_registrados": {}
        }
        defaults_tienda.update(kwargs)
        
        self._nombre_tienda = defaults_tienda["nombre_tienda"]
        self._clientes_registrados = defaults_tienda["clientes_registrados"]

    @property
    def clientes_registrados(self):
        return self._clientes_registrados
    
    def registrar_cliente(self, cliente):
        
        self._clientes_registrados[cliente.id()] = cliente

    def buscar_cliente(self, cedula):
       
        return self._clientes_registrados.get(cedula)

    def generar_factura(self, cedula, fecha):
        
        cliente = self.buscar_cliente(cedula)
        
        if cliente:
            
            datos_pedido = {
                "fecha": fecha,
                "lista_productos": []
            }

            nueva_factura = Pedido(**datos_pedido)
            return nueva_factura
            
        return None