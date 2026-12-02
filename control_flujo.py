#Calificador y clasficador de usuarios segun sus compras

clientes = [
    {"nombre": "Carlos", "gasto": 150000},
    {"nombre": "Ana", "gasto": -500},       # Dato corrupto/inválido
    {"nombre": "Beatriz", "gasto": 45000},
    {"nombre": "David", "gasto": 12000},
    {"nombre": "Elena", "gasto": 0},
    {"nombre": "STOP", "gasto": 0},          # Señal de que la lista terminó
    {"nombre": "Fernando", "gasto": 80000}   # No debería procesarse
]

def clasificar_clientes(lista_clientes:list[dict]) -> dict:
    categorias = {
        "VIP": [],
        "Frecuente": [],
        "Ocasional": []
    }
    for cliente in lista_clientes:
        if cliente['nombre'] == "STOP":
            break
        if cliente['gasto'] < 0:
            continue
        if cliente['gasto'] >= 100000:
            categorias["VIP"].append(cliente["nombre"])
        elif cliente["gasto"] >= 30000:
            categorias["Frecuente"].append(cliente["nombre"])
        else:
            categorias["Ocasional"].append(cliente["nombre"])
    return categorias

resultado = clasificar_clientes(clientes)
print(resultado)