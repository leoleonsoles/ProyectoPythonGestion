# Funciones funcionales para filtrar y mapear productos

def filtrar_por_precio(productos, limite):
    return list(filter(lambda p: p.precio <= limite, productos))

def nombres_productos(productos):
    return list(map(lambda p: p.nombre, productos))
