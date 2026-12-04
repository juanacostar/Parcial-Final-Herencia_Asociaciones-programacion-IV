"""Pruebas unitarias para productos de control y antibióticos."""

from datetime import date
import unittest

from tienda_agricola.modelo.antibiotico import Antibiotico
from tienda_agricola.modelo.control_fertilizantes import ControlFertilizantes
from tienda_agricola.modelo.control_plagas import ControlPlagas


class TestProductos(unittest.TestCase):
    """Casos de prueba para herencia y validaciones de productos."""

    def test_crear_control_plagas_valido(self) -> None:
        plaguicida = ControlPlagas(
            registro_ica="ICA-PLG-001",
            nombre="Cipermetrina Agrícola",
            frecuencia_aplicacion_dias=15,
            valor=45000.0,
            periodo_carencia_dias=7,
        )
        self.assertEqual(plaguicida.registro_ica, "ICA-PLG-001")
        self.assertEqual(plaguicida.frecuencia_aplicacion_dias, 15)
        self.assertEqual(plaguicida.periodo_carencia_dias, 7)
        self.assertEqual(plaguicida.valor, 45000.0)

    def test_crear_control_fertilizantes_valido(self) -> None:
        fecha_ap = date(2026, 11, 15)
        fertilizante = ControlFertilizantes(
            registro_ica="ICA-FRT-009",
            nombre="NPK 15-15-15",
            frecuencia_aplicacion_dias=30,
            valor=120000.0,
            fecha_ultima_aplicacion=fecha_ap,
        )
        self.assertEqual(fertilizante.fecha_ultima_aplicacion, fecha_ap)
        self.assertEqual(fertilizante.valor, 120000.0)

    def test_crear_antibiotico_valido(self) -> None:
        antibiotico = Antibiotico(
            nombre="Oxitetraciclina 20%",
            dosis_kg=500.0,
            tipo_animal="bovinos",
            precio=85000.0,
        )
        self.assertEqual(antibiotico.tipo_animal, "Bovinos")
        self.assertEqual(antibiotico.dosis_kg, 500.0)

    def test_antibiotico_dosis_fuera_de_rango_lanza_error(self) -> None:
        with self.assertRaises(ValueError):
            Antibiotico(
                nombre="Tilosina",
                dosis_kg=350.0,
                tipo_animal="Porcinos",
                precio=70000.0,
            )
        with self.assertRaises(ValueError):
            Antibiotico(
                nombre="Tilosina",
                dosis_kg=650.0,
                tipo_animal="Porcinos",
                precio=70000.0,
            )

    def test_antibiotico_animal_invalido_lanza_error(self) -> None:
        with self.assertRaises(ValueError):
            Antibiotico(
                nombre="Amoxicilina",
                dosis_kg=450.0,
                tipo_animal="Equinos",
                precio=60000.0,
            )

    def test_atributos_obligatorios_vacios_lanzan_error(self) -> None:
        with self.assertRaises(ValueError):
            ControlPlagas("", "Producto", 15, 10000.0, 5)


if __name__ == "__main__":
    unittest.main()