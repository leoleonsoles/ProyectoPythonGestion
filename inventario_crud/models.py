class Producto:
    def __init__(self, id, nombre, cantidad, precio):
        self.id = id
        self.nombre = nombre
        self.cantidad = cantidad
        self.precio = precio

    def __repr__(self):
        return f"ID: {self.id} | {self.nombre} | Cant: {self.cantidad} | Precio: {self.precio}"
