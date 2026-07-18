"""Modelo especializado para las bebidas del restaurante."""

from modelos.producto import Producto


class Bebida(Producto):
    """Representa un producto que además tiene tamaño y tipo de envase."""

    def __init__(
        self,
        codigo: str,
        nombre: str,
        categoria: str,
        precio: float,
        tamano: str,
        tipo_envase: str,
    ) -> None:
        super().__init__(codigo, nombre, categoria, precio)
        self.tamano = tamano.strip()
        self.tipo_envase = tipo_envase.strip()

    def mostrar_informacion(self) -> str:
        """Amplía la información común con los datos propios de la bebida."""
        informacion_base = super().mostrar_informacion()
        return (
            f"{informacion_base} | "
            f"Tamaño: {self.tamano} | "
            f"Envase: {self.tipo_envase}"
        )
