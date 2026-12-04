"""Módulo para productos de control de fertilizantes."""

from datetime import date

from tienda_agricola.modelo.producto_control import ProductoControl


class ControlFertilizantes(ProductoControl):
    """Producto de control de fertilizantes con fecha de última aplicación."""

    def __init__(
        self,
        registro_ica: str,
        nombre: str,
        frecuencia_aplicacion_dias: int,
        valor: float,
        fecha_ultima_aplicacion: date,
    ) -> None:
        super().__init__(
            registro_ica=registro_ica,
            nombre=nombre,
            frecuencia_aplicacion_dias=frecuencia_aplicacion_dias,
            valor=valor,
        )
        self.fecha_ultima_aplicacion = self._validar_fecha(
            fecha_ultima_aplicacion, "fecha_ultima_aplicacion"
        )

    @staticmethod
    def _validar_fecha(valor: date, nombre_campo: str) -> date:
        if not isinstance(valor, date):
            raise ValueError(
                f"El atributo '{nombre_campo}' debe ser una instancia de datetime.date."
            )
        return valor