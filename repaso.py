#Fltro de Duplicados

# ciudades_visitadas = ["Santiago", "Valparaíso", "Santiago", "Concepción", "Valparaíso", "Santiago"]
# conteo = {}
# ciudades_unicas = set()
# for ciudad in ciudades_visitadas:
#     ciudades_unicas.add(ciudad)
#     if ciudad not in conteo:
#         conteo[ciudad] = 1
#     else:
#         conteo[ciudad] += 1

# print(ciudades_unicas)
# print(conteo)

#Cajas Aprobadas

# cajas = [12, -2, 45, 0, 8, 150, -5, 30]
# cajas_aprobadas = []
# peso_total = 0

# for peso in cajas:
#     if peso > 100:
#         break
#     elif peso <= 0:
#         continue
#     else:
#         cajas_aprobadas.append(peso)
#         peso_total += peso
# print("cajas_aprobadas:", cajas_aprobadas)
# print("peso total acumualdo:", peso_total)

#El semaforo de Inventario

# stock_tienda = [
#     ("Teclado", 15),
#     ("Mouse", 3),
#     ("Monitor", 0),
#     ("Cable HDMI", 8),
#     ("Audífonos", 2),
#     ("Silla Gamer", 0)
# ]

# alerta_stock = {
#     "agotados": [],
#     "criticos": [],
#     "normales": []
# }

# for producto, cantidad in stock_tienda:
#     if cantidad == 0:
#         alerta_stock["agotados"].append(producto)
#     elif cantidad <= 3:
#         alerta_stock["criticos"].append(producto)
#     else:
#         alerta_stock["normales"].append(producto)
        
# print(alerta_stock)

#Filtro de invitados VIP

# invitados = [
#     ("Lucas", 22, True),
#     ("Camila", 17, True),     # Menor de edad
#     ("Martin", 25, False),    # No tiene VIP
#     ("Sofia", 30, True),
#     ("Mateo", 15, False),    # Menor y sin VIP
#     ("Valentina", 21, True)
# ]

# acceso = {
#     "zona_vip": [],      # Nombres de mayores de edad con VIP
#     "zona_general": []   # Nombres de mayores de edad sin VIP
# }

# for nombre, edad, tiene_vip in invitados:
#     if edad < 18:
#         continue
#     if tiene_vip == True:
#         acceso["zona_vip"].append(nombre)
#     else:
#         acceso["zona_general"].append(nombre)

# print(acceso)

# curso = [
#     ("Andres", 6.5, True),
#     ("Belen", 3.2, True),
#     ("Camilo", 5.8, False),   # Reprueba por inasistencia (no cumple asistencia)
#     ("Daniela", 1.5, False),  # No cumple asistencia
#     ("Esteban", 4.0, True),
#     ("Francisca", 7.0, True)
# ]

# acta = {
#     "aprobados": [],    # Nombres de los que asistieron y tienen nota >= 4.0
#     "reprobados": [],   # Nombres de los que asistieron pero tienen nota < 4.0
#     "reprobados_por_inasistencia": []
# }

# for nombre, nota, asistencia in curso:
#     if asistencia == False:
#         acta["reprobados_por_inasistencia"].append(nombre)
#     elif nota >= 4.0:
#         acta["aprobados"].append(nombre)
#     else:
#         acta["reprobados"].append(nombre)
    

# print(acta)

#Panel de Envios de Paqueteria
# envios = [
#     ("Santiago", 2.5, "express"),
#     ("Valparaíso", 12.0, "normal"),
#     ("Santiago", 0.5, "normal"),
#     ("Concepción", -1.0, "normal"),   # ⚠️ Peso inválido (error de báscula)
#     ("Santiago", 5.0, "express"),
#     ("Antofagasta", 25.0, "express"),
#     ("STOP", 0.0, "normal"),          # ⚠️ Señal de corte: se cerró el camión
#     ("Valparaíso", 3.0, "normal")     # No debería procesarse
# ]

# #tuplas: ciudad_destino, peso_en_kilos, tipo_envio

# def procesar_envios(lista_envios):
#     # 1. PREPARACIÓN (Tus recipientes vacíos)
#     ciudades_atendidas = set()
#     total_kilos = 0
#     paquetes_por_tipo = {"express": 0, "normal": 0}

#     # 2. BUCLE (Desempaquetando la tupla)
#     for ciudad, peso, tipo in lista_envios:
#         # A. Filtros (break y continue)
#         if ciudad == "STOP":
#             break
#         elif peso <= 0:
#             continue
#         # B. Procesamiento de los datos válidos:
#         #    - ciudad al set (.add)
#         ciudades_atendidas.add(ciudad)
#         #    - peso a total_kilos (+=)
#         total_kilos += peso
#         #    - sumar 1 al tipo correspondiente en paquetes_por_tipo
#         paquetes_por_tipo[tipo] += 1

#     # 3. RETORNO (Empaquetar todo en un diccionario)
#     return {
#         "ciudades_atendidas": ciudades_atendidas,
#         "total_kilos": total_kilos,
#         "paquetes_por_tipo": paquetes_por_tipo
#     }
# print(procesar_envios(envios))

#Historial Bancario
# movimientos = [
#     ("deposito", 50000),
#     ("retiro", 20000),
#     ("deposito", -500),    # Error del cajero (monto inválido)
#     ("retiro", 15000),
#     ("deposito", 10000),
#     ("BLOQUEO", 0),        # Alerta de seguridad: congelar cuenta de inmediato
#     ("retiro", 5000)       # No debería procesarse
# ]
# def resumen_banco(historial):
#     saldo_final = 0
#     total_depositos = 0
#     total_retiros = 0
#     for tipo_movimiento, monto in historial:
#         #1. Filtros de Seguridad
#         if tipo_movimiento == "BLOQUEO":
#             break
#         elif monto <= 0:
#             continue
#         #2. Operaciones validas
#         if tipo_movimiento == "deposito":
#             saldo_final += monto
#             total_depositos += 1
#         elif tipo_movimiento == "retiro":
#             saldo_final -= monto
#             total_retiros += 1
#         #3. Retornar el resumen
#     return {
#             "saldo_final": saldo_final,
#             "total_depositos": total_depositos,
#             "total_retiros": total_retiros
#         }
# print(resumen_banco(movimientos))


#Tablero de Punto de VideoJuegos
# partida = [
#     ("victoria", 100),
#     ("derrota", 30),
#     ("victoria", -10),    # Error de conexión: puntaje inválido (ignorar)
#     ("victoria", 50),
#     ("TRAMPA", 0),        # El jugador fue detectado usando trampas: expulsar de inmediato
#     ("derrota", 20)       # No debería procesarse
# ]


# def calcular_puntaje(acciones):
#     puntaje_total = 0
#     total_victorias = 0
#     total_derrotas = 0
#     for accion, puntos in acciones:
#         if accion == "TRAMPA":
#             break
#         elif puntos <= 0:
#             continue
#         else:
#             if accion == "victoria":
#                 puntaje_total += puntos
#                 total_victorias += 1
#             elif accion == "derrota":
#                 puntaje_total -= puntos
#                 total_derrotas += 1
#     return {
#         "puntaje_total": puntaje_total,
#         "total_victorias": total_victorias,
#         "total_derrotas": total_derrotas
#             }
# print(calcular_puntaje(partida))
        
#El contador de calorias del Gimnasio

# actividades = [
#     ("ejercicio", 300),
#     ("comida", 500),
#     ("ejercicio", -50),    # Error de sensor de la pulsera (ignorar)
#     ("ejercicio", 200),
#     ("LESIÓN", 0),         # Alerta de emergencia médica: detener la rutina de inmediato
#     ("comida", 400)        # No debería procesarse
# ]
# #tipo_actividad, calorias

# def balance_calorico(registro):
#     balance_neto = 0
#     veces_ejercicio = 0
#     veces_comida = 0
#     for tipo, calorias in registro:
#         if tipo == "LESIÓN":
#             break
#         elif calorias <= 0:
#             continue
#         else:
#             if tipo == "comida":
#                 balance_neto += calorias
#                 veces_comida += 1
#             elif tipo == "ejercicio":
#                 balance_neto -= calorias
#                 veces_ejercicio += 1
#     return {
#         "balance_neto": balance_neto,
#         "veces_ejercicio": veces_ejercicio,
#         "veces_comida": veces_comida
#     }
# print(balance_calorico(actividades))

# Mini-Reto logico: "Encontrar el mayor(Maximo)"
# temperaturas = [18, 24, 15, 31, 22, 29, 12]

# def encontrar_maxima(lista_temperaturas):
#     maxima = lista_temperaturas[0]
#     for temp in lista_temperaturas:
#         if temp >= maxima:
#             maxima = temp
#     return maxima
# print(encontrar_maxima(temperaturas))

#Mini-Reto 2 Logico: Encontrar el menor (minimo)
# precios = [120000, 85000, 99000, 45000, 150000, 62000]
# def encontrar_mas_barato(lista_precios):
#     minimo = lista_precios[0]
#     for min in lista_precios:
#         if min <= minimo:
#             minimo = min
#     return minimo
# print(encontrar_mas_barato(precios))

#Mini-Reto 3 Logico: Busqueda con Booleano (¿Existe el usuario?)
# usuarios_registrados = ["gonzalo", "carlos", "ana", "valeria", "esteban"]
# def existe_usuario(lista_usuarios, usuario_buscado):
#     encontrado = False
#     for usuario in lista_usuarios:
#         if usuario == usuario_buscado:
#             encontrado = True
                # break
#     return encontrado
# print(existe_usuario(usuarios_registrados, "valeria"))  # Debe imprimir True
# print(existe_usuario(usuarios_registrados, "martin"))   # Debe imprimir False


#Mini-Reto logico 4: El Detector de Palabras Prohibidas
# comentario = ["hola", "este", "producto", "es", "una", "basura", "total", "fraude"]
# palabras_prohibidas = ["basura", "estafa", "fraude", "odio"]
# def contar_infracciones(lista_palabras, lista_prohibidas):
#     infracciones = 0
#     for palabra in lista_palabras:
#         if palabra in lista_prohibidas:
#             infracciones += 1
#     return infracciones
# print(contar_infracciones(comentario, palabras_prohibidas))

#Desafio REal: El cajero Automatico (ATM)
# intentos_retiro = [5000, 20000, 1500, 10000, -3000, 50000, 7000]
# def simular_cajero(lista_retiros):
#     saldo_restante = 70000
#     retiros_exitosos = []
#     total_entregado = 0
#     for monto in lista_retiros:
#         if monto % 5000 != 0:
#             continue
#         elif monto <= 0:
#             continue
#         elif monto > saldo_restante:
#             break
#         else:
#                 saldo_restante -= monto
#                 retiros_exitosos.append(monto)
#                 total_entregado += monto
#     return {
#     "saldo_restante": saldo_restante,
#     "retiros_exitosos": retiros_exitosos,
#     "total_entregado": total_entregado
# }        
# print(simular_cajero(intentos_retiro))

