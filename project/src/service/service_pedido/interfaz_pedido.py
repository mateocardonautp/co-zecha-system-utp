import sys
import os

def _configurar_entorno_de_rutas_del_sistema_externo():
    ruta_raiz = os.path.dirname(os.path.dirname(os.path.dirname(__file__)))
    if ruta_raiz not in sys.path:
        sys.path.append(ruta_raiz)

_configurar_entorno_de_rutas_del_sistema_externo()

from models.models_cliente.cliente import Cliente
from models.models_producto.models_producto_medicina_animal.antibiotico import Antibiotico
from models.models_producto.fertilizantes import Fertilizantes
from models.models_producto.control_plaga import ControlPlaga
from service.service_pedido.pedido import Pedido

class ProductoFactory:
   
    
    @staticmethod
    def crear_antibiotico(nombre, precio):
        while True:
            try:
                dosis = float(input("Dosis (400-600 mg): "))
                if 400 <= dosis <= 600:
                    break
                print("La dosis debe estar entre 400 y 600 mg")
            except ValueError:
                print("Error: Ingrese un numuero válido.")
        
        animal = input("Tipo de animal (Bovino/Equino/Porcino/Avicola): ")
        return Antibiotico(nombre_producto=nombre, precio_producto=precio, dosis=dosis, tipo_animal=animal)

    @staticmethod
    def crear_fertilizante(nombre, precio):
        ica = input("Registro ICA: ")
        frecuencia = input("Frecuencia de aplicación: ")
        fecha = input("Fecha última aplicación (DD/MM/YYYY): ")
        return Fertilizantes(nombre_producto=nombre, precio_producto=precio, registro_ICA=ica, 
                             frecuencia_aplicacion=frecuencia, fecha_ultima_aplicacion=fecha)

    @staticmethod
    def crear_control_plaga(nombre, precio):
        ica = input("Registro ICA: ")
        frecuencia = input("Frecuencia de aplicación: ")
        carencia = input("Periodo de carencia (días): ")
        return ControlPlaga(nombre_producto=nombre, precio_producto=precio, registro_ICA=ica, 
                            frecuencia_aplicacion=frecuencia, periodo_carencia=carencia)

class InterfazPedido:
    
    def __init__(self):
        self.factory = ProductoFactory()
        self.productos_seleccionados = []

    def _pedir_float(self, mensaje):
        while True:
            try:
                valor = float(input(mensaje))
                if valor < 0:
                    print("El valor no puede ser negativo.")
                    continue
                return valor
            except ValueError:
                print("Error: Ingrese un número válido.")

    def registrar_cliente(self):
        print("--- REGISTRO DE CLIENTE ---")
        nombre_cliente = input("Nombre del cliente: ")
        id_cliente = input("ID de la Empresa/Cédula del cliente: ")
        return Cliente(nombre_cliente = nombre_cliente, id_cliente= id_cliente)

    def ejecutar(self):
        cliente = self.registrar_cliente()
    
        while True:
            print("\n--- AGREGAR PRODUCTO AL PEDIDO ---")
            print("1. Antibiótico")
            print("2. Fertilizante")
            print("3. Control de Plaga")
            print("4. Finalizar pedido")
            
            opcion = input("Seleccione una opción (1-4): ")

            if opcion == "4":
                if not self.productos_seleccionados:
                    print("No ha agregado ningún producto.")
                    continue
                break

            if opcion in ["1", "2", "3"]:
                nombre_producto = input("Nombre del producto: ")
                precio_producto = self._pedir_float("Precio del producto: $")

                if opcion == "1":
                    producto_agregrado = self.factory.crear_antibiotico(nombre_producto, precio_producto)
                elif opcion == "2":
                    producto_agregrado = self.factory.crear_fertilizante(nombre_producto, precio_producto)
                elif opcion == "3":
                    producto_agregrado  = self.factory.crear_control_plaga(nombre_producto, precio_producto)
                
                self.productos_seleccionados.append(producto_agregrado )
                print(f"{nombre_producto} agregado a factura.")
            else:
                print("Opción no válida.")

    
        pedido = Pedido(cliente, self.productos_seleccionados)
        pedido.imprimir_recibo()
        input("\nPresione Enter para finalizar...")
        return "volver_anterior"

