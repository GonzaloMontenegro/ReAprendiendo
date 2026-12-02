#Diccionario

# mi_producto = {
#     "nombre": "Manzana",
#     "precio": 1990,
#     "stock": 5
# }

# total = mi_producto["precio"] * mi_producto["stock"]

# print(f"Tenemos un total de {mi_producto["stock"]} unidades de {mi_producto["nombre"]} y el total es de ${total}")

# print(mi_producto["nombre"])
# print(mi_producto["precio"])
# print(mi_producto["stock"])

#Lista con Diccionario

inventario = [
     {"nombre": "Manzana",
    "precio": 2990, "stock": 20},
    {"nombre": "Este no es un fruta",
    "precio": 0, "stock": 0},
    {"nombre": "Frutilla",
     "precio": 5000, "stock": 2}
 ]

# for item in inventario:
#     print(f"Productos: {item['nombre']} | Precio: ${item['precio']} | Stock:{item['stock']}")

#Acumuladores y Condicionales
# valor_total = 0 
# agotados = []
# for item in inventario:
#     # item['precio'] * item['stock'] es el valor de este producto
#     valor_total = valor_total + (item['precio']) * item['stock']
#     # Tip: en Python tambien se puede abrevia como:
#     # valor_total += item['precio'] * item['stock']
#     if item['stock'] == 0:
#         agotados.append(item['nombre'])

# print(f"Cual es valor monetario total de todo lo que hay en la tienda?: {valor_total}")
# print(f"Cuales productos se quedaron sin stock: {agotados}")


# Encapsular en una Funcion
# def procesar_inventario(productos:list[dict]) -> dict:
#     # 1. Variables Acumuladoras
#     valor_total = 0
#     agotados = []
#     # 2. Recorrer la lista que llego por parametro ('productos')
#     for item in productos:
#         valor_total += item['precio'] * item['stock']
#         if item['stock'] == 0:
#             agotados.append(item['nombre'])
#     # 3. Cuantos productos distintos hay?; la funcion len() nos da el tamaño de lista:
#     total_distintos = len(productos)
#     # 4. Devolver un diccionario con el resumen
#     return{
#         "total_productos": total_distintos,
#         "valor_total_inventario": valor_total,
#         "productos_agotados": agotados
#     }
# resultado = procesar_inventario(inventario)

# print(resultado)

