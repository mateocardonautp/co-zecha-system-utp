import os
import sys

def _configurar_entorno_de_rutas_del_sistema_externo():
    ruta_raiz_del_proyecto_actual = os.path.dirname(os.path.dirname(os.path.dirname(__file__)))
    
    if ruta_raiz_del_proyecto_actual not in sys.path:
        sys.path.append(ruta_raiz_del_proyecto_actual)

_configurar_entorno_de_rutas_del_sistema_externo()

from src.service.service_pedido.interfaz_pedido import InterfazPedido
from src.service.services_ui.limpiar_pantalla import limpiar_terminal
from src.ui.saliendo_programa import saliendo_del_programa

class MostrarMenuPrincipal:
    def ejecutar_interfaz_menu_principal(self):
        selector_opcion = SeleccionarMenuPrincipal()
        
        while True:
            self._limpiar_pantalla_externa()
            self._dibujar_interfaz()
            
            resultado = selector_opcion.gestionar_entrada_usuario()

    
            if resultado == "salir_del_programa":
                break
    
    def _dibujar_interfaz(self):
        print("\n", "=" * 10, "NUTRI-UTP", "=" * 10)
        print("-1. INICIAR FACTURACION")
        print("-2. SALIR")
        print("=" * 33)

    def _limpiar_pantalla_externa(self):
        limpiar_terminal()


class SeleccionarMenuPrincipal:
    
    def gestionar_entrada_usuario(self):
        try:
            opcion = int(input("\nEscriba la opcion que desee (1/2) : "))
        except ValueError:
            print("Error: Ingrese un valor numerico (1/2).")
            input("Presione Enter para continuar...")
            return "volver_anterior"

        return self._redireccionar(opcion)

    def _redireccionar(self, opcion):

        opciones = {
            1: self._ejecutar_interfaz_pedido_menu,          
            2: self._ejecutar_salida_externa,       
        }

        if opcion in opciones:
            return opciones[opcion]()  
        else:
            print("Opción no válida.")
            input("Presione Enter para continuar...")
            return "volver_anterior"
    


    def _ejecutar_interfaz_pedido_menu(self):
       
        interfaz = InterfazPedido()
      
        return interfaz.ejecutar() 

    def _ejecutar_salida_externa(self):
    
        return saliendo_del_programa()


