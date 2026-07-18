"""Modelo que representa un producto general del restaurante."""


class Producto:
    """Contiene la información común de cualquier producto del restaurante."""

    def __init__(
        self,
        codigo: str,
        nombre: str,
        categoria: str,
        precio: float,
    ) -> None:
        self.codigo = codigo.strip()
        self.nombre = nombre.strip()
        self.categoria = categoria.strip()
        self.precio = precio

    def mostrar_informacion(self) -> str:
        """Devuelve los datos del producto en un formato legible."""
        return (
            f"{self.__class__.__name__} | "
            f"Código: {self.codigo} | "
            f"Nombre: {self.nombre} | "
            f"Categoría: {self.categoria} | "
            f"Precio: ${self.precio:.2f}"
        )
