import pytest
import os
import sys

def _configurar_entorno_de_rutas_del_sistema_externo():
    ruta_raiz_del_proyecto_actual = os.path.dirname(os.path.dirname(os.path.dirname(__file__)))
    
    if ruta_raiz_del_proyecto_actual not in sys.path:
        sys.path.append(ruta_raiz_del_proyecto_actual)

_configurar_entorno_de_rutas_del_sistema_externo()

from project.src.models.models_cliente.cliente import Cliente
from project.src.models.models_producto.productos import Producto
from project.src.models.models_producto.models_producto_medicina_animal.antibiotico import Antibiotico
from project.src.models.models_producto.fertilizantes import Fertilizantes
from project.src.models.models_producto.control_plaga import ControlPlaga
from project.src.service.service_pedido.pedido import Pedido



@pytest.fixture
def cliente_valido():
    return Cliente(nombre_cliente="Mari Company", id_cliente="900S25")

@pytest.fixture
def lista_productos_prueba():
    return [
        Antibiotico(nombre_producto="Amoxicilina", precio_producto=150.0, dosis=500.0),
        Fertilizantes(nombre_producto="Abono Orgánico", precio_producto=80.0, registro_ICA="ICA-2024"),
        ControlPlaga(nombre_producto="Fungicida X", precio_producto=30.0, periodo_carencia=15)
    ]

def test_calculo_total_pedido(cliente_valido, lista_productos_prueba):

    pedido = Pedido(cliente_valido, lista_productos_prueba)
    
    assert pedido.valor_total == 260.0

def test_validacion_dosis_antibiotico():

    antibiotico = Antibiotico()
    antibiotico.dosis = 500
    assert antibiotico.dosis == 500
    
  
    antibiotico.dosis = 800
    assert antibiotico.dosis == 500  

def test_herencia_producto_control():

    fertilizante_nuevo = Fertilizantes(nombre_producto="Urea", registro_ICA="999", frecuencia_aplicacion=3)
    assert fertilizante_nuevo.nombre_producto == "Urea"
    assert fertilizante_nuevo.registro_ICA == "999"
    assert hasattr(fertilizante_nuevo, 'frecuencia_aplicacion')




def test_pedido_vacio(cliente_valido):
    
    pedido = Pedido(cliente_valido, [])
    assert pedido.valor_total == 0.0

def test_fallo_aplicacion_descuento_inexistente(cliente_valido):
    
    producto_caro = Producto(nombre_producto="Fertilizante Premium", precio_producto=200.0)
    pedido = Pedido(cliente_valido, [producto_caro])

    assert pedido.valor_total == 180.0