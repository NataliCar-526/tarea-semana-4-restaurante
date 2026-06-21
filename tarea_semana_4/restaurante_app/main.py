from modelos.producto import Producto
from modelos.cliente import Cliente
from servicios.restaurante import Restaurante

def main():
    print("="*50)
    print("SISTEMA DE GESTION DE RESTAURANTE")
    print("="*50)
    
    # Crear el restaurante
    mi_restaurante = Restaurante("Sabores del Mundo")
    print("\nRestaurante creado: " + mi_restaurante.nombre)
    
    # Crear productos
    producto1 = Producto("Lasaña", 12.50, "Plato fuerte")
    producto2 = Producto("Ensalada César", 8.00, "Entrada")
    producto3 = Producto("Jugo Natural", 3.50, "Bebida")
    producto4 = Producto("Tiramisú", 5.00, "Postre")
    
    # Agregar productos
    print("\nAgregando productos...")
    mi_restaurante.agregar_producto(producto1)
    mi_restaurante.agregar_producto(producto2)
    mi_restaurante.agregar_producto(producto3)
    mi_restaurante.agregar_producto(producto4)
    
    # Crear clientes (usando mesa y pedido)
    cliente1 = Cliente("María González", 5, "Lasaña")
    cliente2 = Cliente("Carlos Pérez", 8, "Ensalada César")
    
    # Agregar clientes
    print("\nAgregando clientes...")
    mi_restaurante.agregar_cliente(cliente1)
    mi_restaurante.agregar_cliente(cliente2)
    
    # Mostrar información
    mi_restaurante.mostrar_info()
    
    print("\n" + "="*50)
    print("PROGRAMA EJECUTADO CORRECTAMENTE")
    print("="*50)

if __name__ == "__main__":
    main()