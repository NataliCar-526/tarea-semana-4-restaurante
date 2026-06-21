class Cliente:
    def __init__(self, nombre, mesa, pedido):
        self.nombre = nombre
        self.mesa = mesa
        self.pedido = pedido

    def mostrar_info(self):
        print(f"Cliente: {self.nombre}")
        print(f"Mesa: {self.mesa}")
        print(f"Pedido: {self.pedido}")    

    def __str__(self):
        return f"Cliente: {self.nombre}, Mesa: {self.mesa}, Pedido: {self.pedido}"