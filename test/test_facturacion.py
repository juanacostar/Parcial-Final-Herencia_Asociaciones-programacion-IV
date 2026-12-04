"""Pruebas unitarias para facturas y clientes."""

from datetime import date
import unittest

from tienda_agricola.modelo.antibiotico import Antibiotico
from tienda_agricola.modelo.cliente import Cliente
from tienda_agricola.modelo.control_fertilizantes import ControlFertilizantes
from tienda_agricola.modelo.control_plagas import ControlPlagas
from tienda_agricola.modelo.factura import Factura


class TestFacturacion(unittest.TestCase):
    """Casos de prueba para composición de facturas e historial de clientes."""

    def setUp(self) -> None:
        self.plaga = ControlPlagas(
            registro_ica="ICA-01",
            nombre="Control Ácaros",
            frecuencia_aplicacion_dias=15,
            valor=50000.0,
            periodo_carencia_dias=10,
        )
        self.fertilizante = ControlFertilizantes(
            registro_ica="ICA-02",
            nombre="Fertilizante Foliar",
            frecuencia_aplicacion_dias=30,
            valor=90000.0,
            fecha_ultima_aplicacion=date(2026, 11, 1),
        )
        self.antibiotico = Antibiotico(
            nombre="Enrofloxacina",
            dosis_kg=420.0,
            tipo_animal="Caprinos",
            precio=60000.0,
        )

    def test_factura_calcula_valor_total_y_compone_productos(self) -> None:
        factura = Factura(
            fecha=date(2026, 12, 1),
            productos=[self.plaga, self.fertilizante, self.antibiotico],
        )
        self.assertEqual(len(factura.productos), 3)
        self.assertEqual(factura.valor_total, 200000.0)

    def test_cliente_asocia_multiples_facturas(self) -> None:
        cliente = Cliente(nombre="Carlos Pérez", cedula="1088001122")
        factura_1 = Factura(date(2026, 11, 10), [self.plaga])
        factura_2 = Factura(date(2026, 12, 1), [self.fertilizante, self.antibiotico])

        cliente.agregar_factura(factura_1)
        cliente.agregar_factura(factura_2)

        self.assertEqual(len(cliente.facturas), 2)
        self.assertEqual(cliente.total_comprado(), 200000.0)

    def test_factura_sin_productos_lanza_error(self) -> None:
        with self.assertRaises(ValueError):
            Factura(fecha=date(2026, 12, 1), productos=[])


if __name__ == "__main__":
    unittest.main()