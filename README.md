# Sistema de Gestión de Inventarios (POO en Python)

```mermaid
classDiagram
    class Descontable {
        <<interface>>
        +aplicar_descuento(porcentaje: float) float*
    }

    class Producto {
        <<abstract>>
        +str nombre
        +float precio
        +int cantidad
        +calcular_total() float*
        +mostrar_detalle() str*
    }

    class Electronica {
        +int garantia_meses
        +aplicar_descuento(porcentaje: float) float
        +calcular_total() float
        +mostrar_detalle() str
    }

    class Alimento {
        +str caducidad
        +calcular_total() float
        +mostrar_detalle() str
    }

    class Ropa {
        +str talla
        +aplicar_descuento(porcentaje: float) float
        +calcular_total() float
        +mostrar_detalle() str
    }

    class Inventario {
        -list~Producto~ productos
        +agregar_producto(producto: Producto) None
        +mostrar_inventario() None
        +valor_total() float
    }

    Producto <|-- Electronica : hereda
    Producto <|-- Alimento : hereda
    Producto <|-- Ropa : hereda

    Descontable <|.. Electronica : implementa
    Descontable <|.. Ropa : implementa

    Inventario "1" o-- "0..*" Producto : agrupa
```
