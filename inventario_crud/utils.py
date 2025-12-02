from models import Producto

productos = []
next_id = 1

def obtener_todos():
    return productos

def agregar_producto(nombre, cantidad, precio):
    global next_id
    producto = Producto(next_id, nombre, int(cantidad), float(precio))
    productos.append(producto)
    next_id += 1

def obtener_por_id(id):
    return next((p for p in productos if p.id == id), None)

def editar_producto(id, nombre, cantidad, precio):
    prod = obtener_por_id(id)
    if prod:
        prod.nombre = nombre
        prod.cantidad = int(cantidad)
        prod.precio = float(precio)

def eliminar_producto(id):
    global productos
    productos = [p for p in productos if p.id != id]

def vender_producto(id, cantidad_vendida):
    prod = obtener_por_id(id)
    if prod and prod.cantidad >= cantidad_vendida:
        prod.cantidad -= cantidad_vendida
        return True
    return False
