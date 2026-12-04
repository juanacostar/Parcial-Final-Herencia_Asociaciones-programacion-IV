"""Módulo base para los productos de control agrícola."""

from abc import ABC


class ProductoControl(ABC):
    """Representa un producto de control registrado ante el ICA."""

    def __init__(
        self,
        registro_ica: str,
        nombre: str,
        frecuencia_aplicacion_dias: int,
        valor: float,
    ) -> None:
        self.registro_ica = self._validar_texto_obligatorio(
            registro_ica, "registro_ica"
        )
        self.nombre = self._validar_texto_obligatorio(nombre, "nombre")
        self.frecuencia_aplicacion_dias = self._validar_entero_positivo(
            frecuencia_aplicacion_dias, "frecuencia_aplicacion_dias"
        )
        self.valor = self._validar_valor_positivo(valor, "valor")

    @staticmethod
    def _validar_texto_obligatorio(valor: str, nombre_campo: str) -> str:
        if not isinstance(valor, str) or not valor.strip():
            raise ValueError(f"El atributo '{nombre_campo}' es obligatorio.")
        return valor.strip()

    @staticmethod
    def _validar_entero_positivo(valor: int, nombre_campo: str) -> int:
        if isinstance(valor, bool) or not isinstance(valor, int) or valor <= 0:
            raise ValueError(
                f"El atributo '{nombre_campo}' debe ser un entero mayor que cero."
            )
        return valor

    @staticmethod
    def _validar_valor_positivo(valor: float, nombre_campo: str) -> float:
        if (
            isinstance(valor, bool)
            or not isinstance(valor, (int, float))
            or valor <= 0
        ):
            raise ValueError(
                f"El atributo '{nombre_campo}' debe ser un número mayor que cero."
            )
        return float(valor)