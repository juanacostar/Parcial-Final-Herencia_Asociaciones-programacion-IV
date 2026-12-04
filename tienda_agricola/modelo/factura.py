"""Módulo para facturas o pedidos de la tienda agrícola."""

from datetime import date
from typing import Iterable, List, Union

from tienda_agricola.modelo.antibiotico import Antibiotico
from tienda_agricola.modelo.producto_control import ProductoControl

ProductoVendible = Union[ProductoControl, Antibiotico]


class Factura:
    """Representa una factura compuesta por productos de control y/o antibióticos."""

    def __init__(
        self,
        fecha: date,
        productos: Iterable[ProductoVendible],
    ) -> None:
        self.fecha = self._validar_fecha(fecha)
        self.productos: List[ProductoVendible] = self._validar_productos(productos)
        self.valor_total: float = self.calcular_valor_total()

    @staticmethod
    def _validar_fecha(fecha: date) -> date:
        if not isinstance(fecha, date):
            raise ValueError(
                "El atributo 'fecha' es obligatorio y debe ser datetime.date."
            )
        return fecha

    @staticmethod
    def _validar_productos(
        productos: Iterable[ProductoVendible],
    ) -> List[ProductoVendible]:
        if productos is None or isinstance(productos, (str, bytes)):
            raise ValueError("El atributo 'productos' es obligatorio.")
        lista_productos = list(productos)
        if not lista_productos:
            raise ValueError("Una factura debe contener al menos un producto.")
        for item in lista_productos:
            if not isinstance(item, (ProductoControl, Antibiotico)):
                raise ValueError(
                    "Cada elemento de 'productos' debe ser un ProductoControl o "
                    "un Antibiotico."
                )
        return lista_productos

    @staticmethod
    def _obtener_precio_producto(producto: ProductoVendible) -> float:
        if isinstance(producto, ProductoControl):
            return producto.valor
        return producto.precio

    def calcular_valor_total(self) -> float:
        """Calcula el valor total de la compra sumando todos los productos."""
        total = sum(
            self._obtener_precio_producto(producto) for producto in self.productos
        )
        return round(float(total), 2)