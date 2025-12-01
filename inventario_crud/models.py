class Producto:
    def __init__(self, nombre, cantidad, precio):
        self.nombre = nombre
        self.cantidad = int(cantidad)
        self.precio = float(precio)

    def __repr__(self):
        return f"{self.nombre} | Cant: {self.cantidad} | Precio: {self.precio}"

class Inventario:
    def __init__(self):
        self.productos = []

    def agregar(self, producto):
        self.productos.append(producto)

    def eliminar(self, index):
        if 0 <= index < len(self.productos):
            self.productos.pop(index)

    def actualizar(self, index, producto):
        if 0 <= index < len(self.productos):
            self.productos[index] = producto

    def listar(self):
        return self.productos
