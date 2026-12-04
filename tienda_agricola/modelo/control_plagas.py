"""Módulo para productos de control de plagas."""

from tienda_agricola.modelo.producto_control import ProductoControl


class ControlPlagas(ProductoControl):
    """Producto de control de plagas con periodo de carencia."""

    def __init__(
        self,
        registro_ica: str,
        nombre: str,
        frecuencia_aplicacion_dias: int,
        valor: float,
        periodo_carencia_dias: int,
    ) -> None:
        super().__init__(
            registro_ica=registro_ica,
            nombre=nombre,
            frecuencia_aplicacion_dias=frecuencia_aplicacion_dias,
            valor=valor,
        )
        self.periodo_carencia_dias = self._validar_entero_positivo(
            periodo_carencia_dias, "periodo_carencia_dias"
        )