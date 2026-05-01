from datetime import datetime

class Pedido:
    def __init__(self, cliente, lista_productos):
        self._cliente = cliente
        self._lista_productos = lista_productos  
        self._fecha = datetime.now().strftime("%d/%m/%Y %H:%M:%S")
        self._valor_total = sum(producto.precio_producto for producto in self._lista_productos)

    @property
    def valor_total(self):
     
        return sum(producto.precio_producto for producto in self._lista_productos)

    def imprimir_recibo(self):
        print("\n" + "="*50)
        print("          RECIBO DE VENTA")
        print("="*50)
        print(f"Fecha: {self._fecha}")
        print("-"*50)
        print(f"CLIENTE:")
        print(f"Nombre: {self._cliente.nombre_cliente}")
        print(f"ID:     {self._cliente.id}")
        print("-"*50)
        print(f"DETALLE DE PRODUCTOS ({len(self._lista_productos)} items):")
        print("-"*50)
        
        for numero_producto, producto in enumerate(self._lista_productos, 1):
            print(f"\n{numero_producto}. Tipo: {type(producto).__name__}")
            print(f"   Nombre: {producto.nombre_producto}")
            print(f"   Precio Unitario: ${producto.precio_producto:.2f}")
            
            # Lógica de atributos específicos (hasattr)
            if hasattr(producto, 'dosis'):
                print(f"   Dosis: {producto.dosis} mg")
                print(f"   Animal: {producto.tipo_animal}")
            elif hasattr(producto, 'registro_ICA'):
                print(f"   Registro ICA: {producto.registro_ICA}")
                print(f"   Frecuencia: {producto.frecuencia_aplicacion}")
                if hasattr(producto, 'periodo_carencia'):
                    print(f"   Periodo carencia: {producto.periodo_carencia} días")
                elif hasattr(producto, 'fecha_ultima_aplicacion'):
                    print(f"   Última aplicación: {producto.fecha_ultima_aplicacion}")
        
        print("-"*50)
        # ✅ Usamos la propiedad valor_total
        print(f"TOTAL DE LA VENTA: ${self.valor_total:.2f}")
        print("="*50)
        print("      ¡Gracias por su compra!")
        print("="*50 + "\n")