"""Módulo para antibióticos veterinarios."""


class Antibiotico:
    """Medicamento antibiótico para animales de granja."""

    TIPOS_ANIMAL_PERMITIDOS = frozenset({"Bovinos", "Caprinos", "Porcinos"})
    DOSIS_MINIMA_KG = 400.0
    DOSIS_MAXIMA_KG = 600.0

    def __init__(
        self,
        nombre: str,
        dosis_kg: float,
        tipo_animal: str,
        precio: float,
    ) -> None:
        self.nombre = self._validar_nombre(nombre)
        self.dosis_kg = self._validar_dosis(dosis_kg)
        self.tipo_animal = self._validar_tipo_animal(tipo_animal)
        self.precio = self._validar_precio(precio)

    @staticmethod
    def _validar_nombre(nombre: str) -> str:
        if not isinstance(nombre, str) or not nombre.strip():
            raise ValueError("El atributo 'nombre' es obligatorio.")
        return nombre.strip()

    @classmethod
    def _validar_dosis(cls, dosis_kg: float) -> float:
        if (
            isinstance(dosis_kg, bool)
            or not isinstance(dosis_kg, (int, float))
            or not (cls.DOSIS_MINIMA_KG <= float(dosis_kg) <= cls.DOSIS_MAXIMA_KG)
        ):
            raise ValueError(
                f"La dosis debe estar entre {cls.DOSIS_MINIMA_KG}Kg y "
                f"{cls.DOSIS_MAXIMA_KG}Kg."
            )
        return float(dosis_kg)

    @classmethod
    def _validar_tipo_animal(cls, tipo_animal: str) -> str:
        if not isinstance(tipo_animal, str) or not tipo_animal.strip():
            raise ValueError("El atributo 'tipo_animal' es obligatorio.")
        normalizado = tipo_animal.strip().capitalize()
        if normalizado not in cls.TIPOS_ANIMAL_PERMITIDOS:
            permitidos = ", ".join(sorted(cls.TIPOS_ANIMAL_PERMITIDOS))
            raise ValueError(
                f"Tipo de animal no válido '{tipo_animal}'. "
                f"Valores permitidos: {permitidos}."
            )
        return normalizado

    @staticmethod
    def _validar_precio(precio: float) -> float:
        if (
            isinstance(precio, bool)
            or not isinstance(precio, (int, float))
            or precio <= 0
        ):
            raise ValueError("El atributo 'precio' debe ser mayor que cero.")
        return float(precio)