"""Modelo que representa a un cliente del restaurante."""


class Cliente:
    """Contiene únicamente los datos propios de un cliente."""

    def __init__(self, identificacion: str, nombre: str, correo: str) -> None:
        self.identificacion = identificacion.strip()
        self.nombre = nombre.strip()
        self.correo = correo.strip()

    def mostrar_informacion(self) -> str:
        """Devuelve los datos del cliente en un formato legible."""
        return (
            f"Cliente | Identificación: {self.identificacion} | "
            f"Nombre: {self.nombre} | Correo: {self.correo}"
        )
