# try:
#     numero = int("hola")  # Esto lanza un ValueError
# except ValueError:
#     print("Error: eso no es un número válido")

# def dividir_seguro(a, b) -> float | None:
#     try:
#         return float(a) / float(b)
#     except ZeroDivisionError:
#         print("Error: no se puede dividir por cero")
#         return None
#     except (ValueError, TypeError):
#         print("Error: datos invalidos")

        
#     """
#     Intenta convertir 'a' y 'b' a float y retornar a / b.
#     - Si 'b' es 0 (ZeroDivisionError): imprime "Error: no se puede dividir por cero" y retorna None.
#     - Si 'a' o 'b' no son números válidos (ValueError o TypeError): imprime "Error: datos inválidos" y retorna None.
#     """

# print(dividir_seguro(10, 2))      # 5.0
# print(dividir_seguro(10, 0))      # Error: no se puede dividir por cero -> None
# print(dividir_seguro("abc", 2))   # Error: datos inválidos -> None

# def obtener_precio(catalogo: dict, producto: str) -> float:
#     try:
#         return catalogo[producto]
#     except KeyError:
#         print(f"El producto '{producto} no existe")
#         return 0.0
#     """
#     1. En el try: retorna catalogo[producto].
#     2. En el except KeyError: imprime f"El producto '{producto}' no existe" y retorna 0.0.
#     """
# precios = {"manzana": 1500.0, "pera": 1200.0}
# print(obtener_precio(precios, "manzana"))  # 1500.0
# print(obtener_precio(precios, "sandia"))   # El producto 'sandia' no existe -> 0.0