class Producto:
    def __init__(self, nombre, precio, categoria):
        self.nombre = nombre
        self.precio = precio
        self.categoria = categoria

    def mostrar_info(self):
        print(f"Producto: {self.nombre}")
        print(f"Precio: ${self.precio:.2f}")
        print(f"Categoría: {self.categoria}")

    def __str__(self):
        return f"{self.nombre} - ${self.precio:.2f} ({self.categoria})"    