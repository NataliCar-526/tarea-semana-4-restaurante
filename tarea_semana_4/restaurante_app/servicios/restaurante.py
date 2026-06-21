# Clase Restaurante - Administra productos y clientes
class Restaurante:
    def __init__(self, nombre):
        self.nombre = nombre
        self.productos = []
        self.clientes = []
    
    def agregar_producto(self, producto):
        self.productos.append(producto)
        print("Producto agregado: " + producto.nombre)
    
    def agregar_cliente(self, cliente):
        self.clientes.append(cliente)
        print("Cliente agregado: " + cliente.nombre)
    
    def mostrar_productos(self):
        if not self.productos:
            print("No hay productos registrados.")
            return
        print("\nPRODUCTOS DEL RESTAURANTE:")
        print("-" * 40)
        for producto in self.productos:
            print("   " + str(producto))
        print("-" * 40)
    
    def mostrar_clientes(self):
        if not self.clientes:
            print("No hay clientes registrados.")
            return
        print("\nCLIENTES DEL RESTAURANTE:")
        print("-" * 40)
        for cliente in self.clientes:
            print("   " + str(cliente))
        print("-" * 40)
    
    def mostrar_info(self):
        """Muestra toda la información del restaurante"""
        print("\n" + "="*50)
        print("RESTAURANTE: " + self.nombre)
        print("="*50)
        self.mostrar_productos()
        self.mostrar_clientes()                