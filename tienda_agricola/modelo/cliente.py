"""Módulo para clientes habituales de la tienda agrícola."""

from typing import List

from tienda_agricola.modelo.factura import Factura


class Cliente:
    """Representa un cliente habitual con su historial de facturas."""

    def __init__(self, nombre: str, cedula: str) -> None:
        self.nombre = self._validar_texto_obligatorio(nombre, "nombre")
        self.cedula = self._validar_texto_obligatorio(cedula, "cedula")
        self._facturas: List[Factura] = []

    @staticmethod
    def _validar_texto_obligatorio(valor: str, nombre_campo: str) -> str:
        if not isinstance(valor, str) or not valor.strip():
            raise ValueError(f"El atributo '{nombre_campo}' es obligatorio.")
        return valor.strip()

    @property
    def facturas(self) -> List[Factura]:
        """Devuelve una copia superficial del historial de facturas."""
        return list(self._facturas)

    def agregar_factura(self, factura: Factura) -> None:
        """Asocia una nueva factura al historial del cliente."""
        if not isinstance(factura, Factura):
            raise ValueError("Solo se pueden asociar instancias de Factura.")
        self._facturas.append(factura)

    def total_comprado(self) -> float:
        """Suma el valor total de todas las facturas asociadas al cliente."""
        return round(
            sum(factura.valor_total for factura in self._facturas), 2
        )