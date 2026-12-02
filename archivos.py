# # Ejemplo de escritura:
# with open("saludo.txt", "w", encoding="utf-8") as archivo:
#     archivo.write("Hola mundo\n")

# # Ejemplo de lectura:
# with open("saludo.txt", "r", encoding="utf-8") as archivo:
#     contenido = archivo.read()

# def guardar_nota(nombre_archivo: str, texto: str) -> None:
#     with open(nombre_archivo, "a", encoding="utf-8") as archivo:
#         archivo.write(texto + "\n")
#     """
#     Abre 'nombre_archivo' en modo "a" (agregar) con encoding="utf-8"
#     y escribe el texto seguido de un salto de línea (texto + "\n").
#     """
# def leer_notas(nombre_archivo: str) -> str:
#     try:
#         with open(nombre_archivo, "r", encoding="utf-8") as archivo:
#             return archivo.read()
#     except FileNotFoundError:
#         return ("No hay notas guardadas.")

#     """
#     Intenta abrir 'nombre_archivo' en modo "r" con encoding="utf-8" y retornar archivo.read().
#     Si el archivo no existe (FileNotFoundError), retorna "No hay notas guardadas."
#     """
# print(leer_notas("no_mis_notas.txt"))  # Debería decir "No hay notas guardadas." la primera vez
# guardar_nota("mis_notas.txt", "Repasar Python")
# guardar_nota("mis_notas.txt", "Aprender FastAPI")
# print(leer_notas("mis_notas.txt"))  # Debería mostrar ambas notas