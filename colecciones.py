# Profundizando en Colecciones (list,dict,set,tuple) y Mutabilidad

#Ejemplo de La Tupla (tuple)
#Se escribe con parentesis (a,b)
#coordenadas = (-33.4489, -70.6693) #latitud, logitud
#Es ordenada como una lista, pero inmutable; Si intentaras hacer coordenadas[0] = 10, Lanzara un TypeError
#Sirve para datos que representan una entidad fija que nunca debe alterarse por error
#Por ejemplo, coordenadas, dimensiones fijas, pares clave-valor inmutables

#Ejemplo de El Conjunto (set)
#Se escribe con llaves {1, 2, 3} (sin pares clave-valor como los diccionarios)
#categorias = {"fruta", "verdura", "fruta"}
# print(categorias) La salida seria: {"fruta", "verdura"}
# No admite elementos duplicados.Los elimina automaticamente
# No tiene orden, No se puede acceder a categorias[0]
# Busquedas ultrarapidas (O(1)) sabe si un elemento esta en un set (if "fruta" in categorias:)
# Es casi instantaneo, ideal para filtrar duplicados

ventas = [
    ("Pedro", "Manzana", 3),
    ("Maria", "Frutilla", 1),
    ("Pedro", "Manzana", 2),
    ("Juan", "Platano", 5),
    ("Maria", "Frutilla", 2),
    ("Pedro", "Platano", 1)
]

def analizar_ventas(registro_ventas:list[tuple]) -> dict:
    clientes_unicos = set()
    productos_unicos = set()
    ventas_por_producto = {}
    for cliente, producto, cantidad in registro_ventas:
        clientes_unicos.add(cliente)
        productos_unicos.add(producto)
        if producto not in ventas_por_producto:
            ventas_por_producto[producto] = 0
        ventas_por_producto[producto] += cantidad
    return {
        'clientes_unicos': clientes_unicos,
        'productos_unicos': productos_unicos,
        'ventas_por_proucto': ventas_por_producto
    }
resultado = analizar_ventas(ventas)
print(resultado)