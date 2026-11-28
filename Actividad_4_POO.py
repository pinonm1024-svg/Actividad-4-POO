from abc import ABC, abstractmethod


# 1. Interfaz (define un método obligatorio para lo que aplique)
class Descontable(ABC):
    @abstractmethod
    def aplicar_descuento(self, porcentaje: float) -> float:
        pass


# 2. Clase abstracta (base común para todos los productos)
class Producto(ABC):
    def __init__(self, nombre: str, precio: float, cantidad: int):
        self.nombre = nombre
        self.precio = precio
        self.cantidad = cantidad

    @abstractmethod
    def calcular_total(self) -> float:
        pass

    @abstractmethod
    def mostrar_detalle(self) -> str:
        pass


# 3. Clases concretas (cada una implementa los métodos a su manera)
class Electronica(Producto, Descontable):
    def __init__(self, nombre: str, precio: float, cantidad: int, garantia_meses: int):
        super().__init__(nombre, precio, cantidad)
        self.garantia_meses = garantia_meses

    def aplicar_descuento(self, porcentaje: float) -> float:
        self.precio = self.precio * (1 - porcentaje / 100)
        return self.precio

    def calcular_total(self) -> float:
        return self.precio * self.cantidad

    def mostrar_detalle(self) -> str:
        return (
            f"Electrónica - {self.nombre} | Cantidad: {self.cantidad} | "
            f"Precio: ${self.precio:.2f} | Garantía: {self.garantia_meses} meses | "
            f"Total: ${self.calcular_total():.2f}"
        )


class Alimento(Producto):
    def __init__(self, nombre: str, precio: float, cantidad: int, caducidad: str):
        super().__init__(nombre, precio, cantidad)
        self.caducidad = caducidad

    def calcular_total(self) -> float:
        return self.precio * self.cantidad

    def mostrar_detalle(self) -> str:
        return (
            f"Alimento - {self.nombre} | Cantidad: {self.cantidad} | "
            f"Precio: ${self.precio:.2f} | Caduca: {self.caducidad} | "
            f"Total: ${self.calcular_total():.2f}"
        )


class Ropa(Producto, Descontable):
    def __init__(self, nombre: str, precio: float, cantidad: int, talla: str):
        super().__init__(nombre, precio, cantidad)
        self.talla = talla

    def aplicar_descuento(self, porcentaje: float) -> float:
        self.precio = self.precio * (1 - porcentaje / 100)
        return self.precio

    def calcular_total(self) -> float:
        return self.precio * self.cantidad

    def mostrar_detalle(self) -> str:
        return (
            f"Ropa - {self.nombre} (Talla {self.talla}) | Cantidad: {self.cantidad} | "
            f"Precio: ${self.precio:.2f} | Total: ${self.calcular_total():.2f}"
        )


# 4. Inventario usando polimorfismo
class Inventario:
    def __init__(self):
        self.productos: list[Producto] = []

    def agregar_producto(self, producto: Producto) -> None:
        self.productos.append(producto)

    def mostrar_inventario(self) -> None:
        for producto in self.productos:
            # Polimorfismo: se llama al mismo método en distintos objetos
            print(producto.mostrar_detalle())

    def valor_total(self) -> float:
        # Polimorfismo: cada producto calcula su total con calcular_total()
        return sum(producto.calcular_total() for producto in self.productos)


# --- Ejemplo de uso ---
inventario = Inventario()

mouse = Electronica("Mouse inalámbrico", 350.0, 5, 12)
pan = Alimento("Pan de caja", 45.0, 10, "2026-12-05")
camisa = Ropa("Camisa casual", 500.0, 4, "M")

mouse.aplicar_descuento(10)  # 10% de descuento

inventario.agregar_producto(mouse)
inventario.agregar_producto(pan)
inventario.agregar_producto(camisa)

inventario.mostrar_inventario()
print(f"\nValor total del inventario: ${inventario.valor_total():.2f}")