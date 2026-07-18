"""Servicio principal para administrar productos y clientes."""

from modelos.cliente import Cliente
from modelos.producto import Producto


class Restaurante:
    """Registra, valida y lista los productos y clientes del sistema."""

    def __init__(self) -> None:
        self._productos: list[Producto] = []
        self._clientes: list[Cliente] = []

    def registrar_producto(self, producto: Producto) -> tuple[bool, str]:
        """Registra un producto si su código todavía no existe."""
        if self._existe_codigo_producto(producto.codigo):
            return False, f"Ya existe un producto con el código {producto.codigo}."

        self._productos.append(producto)
        return True, f"Producto '{producto.nombre}' registrado correctamente."

    def registrar_cliente(self, cliente: Cliente) -> tuple[bool, str]:
        """Registra un cliente si su identificación todavía no existe."""
        if self._existe_identificacion_cliente(cliente.identificacion):
            return (
                False,
                f"Ya existe un cliente con la identificación "
                f"{cliente.identificacion}.",
            )

        self._clientes.append(cliente)
        return True, f"Cliente '{cliente.nombre}' registrado correctamente."

    def listar_productos(self) -> list[str]:
        """Devuelve la información de todos los productos registrados."""
        return [producto.mostrar_informacion() for producto in self._productos]

    def listar_clientes(self) -> list[str]:
        """Devuelve la información de todos los clientes registrados."""
        return [cliente.mostrar_informacion() for cliente in self._clientes]

    def _existe_codigo_producto(self, codigo: str) -> bool:
        """Comprueba si un código ya pertenece a un producto registrado."""
        codigo_normalizado = codigo.strip().lower()
        return any(
            producto.codigo.lower() == codigo_normalizado
            for producto in self._productos
        )

    def _existe_identificacion_cliente(self, identificacion: str) -> bool:
        """Comprueba si una identificación ya pertenece a un cliente."""
        identificacion_normalizada = identificacion.strip().lower()
        return any(
            cliente.identificacion.lower() == identificacion_normalizada
            for cliente in self._clientes
        )
