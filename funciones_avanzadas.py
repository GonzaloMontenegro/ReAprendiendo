# def calcular_total_compra(*precios: float, descuento: float = 0.0) -> float:
#     total = 0
#     for n in precios:
#         total += n
#     return total * (1 - descuento)

        

    
#     """
#     Recibe cualquier cantidad de precios sueltos (*precios) y un descuento opcional (ej: 0.10 para 10%).
#     1. Suma todos los precios que lleguen en 'precios'.
#     2. Aplica el descuento: total * (1 - descuento).
#     3. Retorna el monto final.
#     """
#     pass

# print(calcular_total_compra(1000, 2000, 3000))                  # Sin descuento -> 6000.0
# print(calcular_total_compra(1000, 2000, 3000, descuento=0.10))  # Con 10% -> 5400.0




def registrar_producto(nombre: str, precio: float, **detalles) -> dict:
    return {
        "nombre": nombre,
        "precio": precio,
        "detalles": detalles
    }
    
    """
    Retorna un diccionario con:
    - "nombre": el nombre del producto
    - "precio": el precio del producto
    - "detalles": el diccionario 'detalles' tal como llegó
    """
    pass

print(registrar_producto("Laptop", 850000, marca="Lenovo", ram="16GB", color="Gris"))