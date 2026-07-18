"""Punto de entrada e interacción por consola de restaurante_app."""

from modelos.bebida import Bebida
from modelos.cliente import Cliente
from modelos.producto import Producto
from servicios.restaurante import Restaurante


def mostrar_menu() -> None:
    """Muestra las opciones disponibles en la consola."""
    print("\n========================================")
    print("        SISTEMA DE RESTAURANTE")
    print("========================================")
    print("1. Registrar producto")
    print("2. Registrar bebida")
    print("3. Registrar cliente")
    print("----------------------------------------")
    print("4. Listar productos")
    print("5. Listar clientes")
    print("----------------------------------------")
    print("6. Salir")


def solicitar_texto(mensaje: str) -> str:
    """Solicita un texto y evita que el usuario deje el campo vacío."""
    while True:
        valor = input(mensaje).strip()
        if valor:
            return valor
        print("El campo no puede quedar vacío. Intente nuevamente.")


def solicitar_precio() -> float:
    """Solicita y valida un precio numérico mayor que cero."""
    while True:
        entrada = input("Precio: ").strip().replace(",", ".")
        try:
            precio = float(entrada)
            if precio > 0:
                return precio
            print("El precio debe ser mayor que cero.")
        except ValueError:
            print("Ingrese un precio válido, por ejemplo: 5.50")


def registrar_producto(restaurante: Restaurante) -> None:
    """Solicita los datos y envía un producto al servicio."""
    print("\n--- REGISTRAR PRODUCTO ---")
    producto = Producto(
        codigo=solicitar_texto("Código: "),
        nombre=solicitar_texto("Nombre: "),
        categoria=solicitar_texto("Categoría: "),
        precio=solicitar_precio(),
    )
    _, mensaje = restaurante.registrar_producto(producto)
    print(mensaje)


def registrar_bebida(restaurante: Restaurante) -> None:
    """Solicita los datos y envía una bebida al servicio como producto."""
    print("\n--- REGISTRAR BEBIDA ---")
    bebida = Bebida(
        codigo=solicitar_texto("Código: "),
        nombre=solicitar_texto("Nombre: "),
        categoria=solicitar_texto("Categoría: "),
        precio=solicitar_precio(),
        tamano=solicitar_texto("Tamaño (por ejemplo, 500 ml): "),
        tipo_envase=solicitar_texto("Tipo de envase: "),
    )
    _, mensaje = restaurante.registrar_producto(bebida)
    print(mensaje)


def registrar_cliente(restaurante: Restaurante) -> None:
    """Solicita los datos y envía un cliente al servicio."""
    print("\n--- REGISTRAR CLIENTE ---")
    cliente = Cliente(
        identificacion=solicitar_texto("Identificación: "),
        nombre=solicitar_texto("Nombre: "),
        correo=solicitar_texto("Correo: "),
    )
    _, mensaje = restaurante.registrar_cliente(cliente)
    print(mensaje)


def listar_productos(restaurante: Restaurante) -> None:
    """Presenta los productos obtenidos mediante el servicio."""
    print("\n--- PRODUCTOS REGISTRADOS ---")
    informaciones = restaurante.listar_productos()
    if not informaciones:
        print("No hay productos registrados.")
        return

    for informacion in informaciones:
        print(informacion)


def listar_clientes(restaurante: Restaurante) -> None:
    """Presenta los clientes obtenidos mediante el servicio."""
    print("\n--- CLIENTES REGISTRADOS ---")
    informaciones = restaurante.listar_clientes()
    if not informaciones:
        print("No hay clientes registrados.")
        return

    for informacion in informaciones:
        print(informacion)


def salir_aplicacion() -> None:
    """Muestra el mensaje de cierre del sistema."""
    print("Gracias por utilizar el sistema. ¡Hasta pronto!")


def ejecutar_aplicacion() -> None:
    """Mantiene activo el menú hasta que el usuario decida salir."""
    restaurante = Restaurante()

    while True:
        mostrar_menu()
        opcion = input("Seleccione una opción: ").strip()

        if opcion == "1":
            registrar_producto(restaurante)
        elif opcion == "2":
            registrar_bebida(restaurante)
        elif opcion == "3":
            registrar_cliente(restaurante)
        elif opcion == "4":
            listar_productos(restaurante)
        elif opcion == "5":
            listar_clientes(restaurante)
        elif opcion == "6":
            salir_aplicacion()
            break
        else:
            print("Opción no válida. Seleccione un número del 1 al 6.")


if __name__ == "__main__":
    ejecutar_aplicacion()
