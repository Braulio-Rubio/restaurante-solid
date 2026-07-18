# Sistema de restaurante con principios SOLID

**Estudiante:** 
Braulio Ismael Rubio Pineda

## Descripción

`restaurante_app` es una aplicación de consola desarrollada con Programación
Orientada a Objetos en Python. Permite registrar productos, bebidas y clientes,
evita códigos e identificaciones duplicados y muestra la información registrada
mediante un menú interactivo.

Los datos se conservan en memoria mientras el programa está abierto. El proyecto
no utiliza base de datos, archivos externos, interfaces gráficas ni frameworks.

## Estructura del proyecto

```text
restaurante-solid/
├── restaurante_app/
│   ├── modelos/
│   │   ├── __init__.py
│   │   ├── producto.py
│   │   ├── bebida.py
│   │   └── cliente.py
│   ├── servicios/
│   │   ├── __init__.py
│   │   └── restaurante.py
│   └── main.py
└── README.md
```

## Responsabilidad de cada componente

- `Producto`: representa los atributos comunes de los productos y define
  `mostrar_informacion()`.
- `Bebida`: especializa a `Producto`, incorpora tamaño y tipo de envase, y
  sobrescribe `mostrar_informacion()`.
- `Cliente`: representa la identificación, el nombre y el correo de un cliente.
- `Restaurante`: administra las colecciones, controla los duplicados y lista los
  registros.
- `main.py`: muestra el menú, solicita datos, crea objetos y llama al servicio.

## Relación entre Producto y Bebida

Una bebida **es un tipo de producto**, por eso `Bebida` hereda de `Producto`. La
clase hija reutiliza código, nombre, categoría y precio, y añade tamaño y tipo de
envase. Tanto los productos generales como las bebidas se almacenan en la misma
lista de productos.

Cuando el servicio lista los elementos, ejecuta
`producto.mostrar_informacion()` sin preguntar si el objeto es un `Producto` o
una `Bebida`. Python selecciona la implementación correspondiente en tiempo de
ejecución; este comportamiento es polimorfismo.

## Principios SOLID aplicados

### SRP — Principio de responsabilidad única

Cada clase tiene una responsabilidad concreta: los modelos representan datos,
`Restaurante` gestiona los registros y `main.py` controla solamente la
interacción con el usuario.

### OCP — Principio abierto/cerrado

El sistema pudo ampliarse con `Bebida` sin cambiar la lógica general de registro
y listado de `Restaurante`. Otra especialización futura de `Producto` podría
utilizar el mismo servicio.

### LSP — Principio de sustitución de Liskov

Un objeto `Bebida` puede enviarse al método `registrar_producto()` y guardarse
en una `list[Producto]`. También responde correctamente a
`mostrar_informacion()`, por lo que puede utilizarse donde se espera un
`Producto`.

## Requisitos

- Python 3.9 o una versión posterior.
- No se necesitan dependencias externas.

## Ejecución

Abra una terminal en la raíz del repositorio y ejecute:

```bash
cd restaurante_app
python main.py
```

En algunos equipos Windows el comando puede ser:

```bash
py main.py
```

## Pruebas manuales recomendadas

1. Registre un producto con el código `P001`.
2. Registre una bebida con el código `B001`.
3. Liste los productos y compruebe que ambos aparecen con su propia información.
4. Intente registrar otro producto con `P001` y verifique el rechazo.
5. Registre un cliente con identificación `0102030405`.
6. Intente repetir la identificación y verifique el rechazo.
7. Pruebe un precio inválido, una opción inexistente y un campo vacío.

## Reflexión

Separar las responsabilidades reduce el acoplamiento y facilita comprender,
probar y modificar el programa. La herencia y el polimorfismo permiten añadir
nuevos tipos de productos sin llenar el servicio de condiciones específicas.
Este diseño hace que el proyecto sea más mantenible y disminuye el riesgo de que
un cambio pequeño afecte componentes que no deberían modificarse.
