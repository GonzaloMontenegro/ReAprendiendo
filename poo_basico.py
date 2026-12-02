# class Producto:
#     def __init__(self, nombre: str, precio: float):
#         self.nombre = nombre
#         self.precio = precio

#     def mostrar_info(self) -> str:
#         return f"{self.nombre}: ${self.precio}"

# # Uso del molde:
# p1 = Producto("Mouse", 15000)
# print(p1.mostrar_info())  # Mouse: $15000

# class CuentaBancaria:
#     def __init__(self, titular: str, saldo_inicial: float = 0.0):
#         # Guarda titular y saldo en self
#         self.titular = titular
#         self.saldo = saldo_inicial

#     def depositar(self, monto: float) -> None:
#         if monto > 0:
#             self.saldo += monto
#         # Si monto > 0, súmalo a self.saldo

#     def retirar(self, monto: float) -> bool:
#         if monto > 0 and monto <= self.saldo:
#             self.saldo -= monto
#             return True
#         else:
#             return False
#         # Si monto > 0 y monto <= self.saldo:
#         #   resta monto a self.saldo y retorna True
#         # Si no:
#         #   retorna False


# cuenta = CuentaBancaria("Gonzalo", 10000)
# cuenta.depositar(5000)
# print(cuenta.retirar(3000))   # True
# print(cuenta.retirar(50000))  # False (no alcanza)
# print(cuenta.saldo)           # 12000

# class Personaje:
#     def __init__(self, nombre: str, vida: int = 100):
#         # Guarda nombre y vida en self
#         self.nombre = nombre
#         self.vida = vida

#     def recibir_danio(self, puntos: int) -> None:
#         # Resta 'puntos' a self.vida.
#         self.vida -= puntos
#         # Si self.vida queda menor a 0, déjala en 0.
#         if self.vida < 0:
#             self.vida = 0

#     def curar(self, puntos: int) -> None:
#         # Suma 'puntos' a self.vida.
#         self.vida += puntos
#         # (Opcional: si pasa de 100, déjala en 100)
#         if self.vida >= 100:
#             self.vida = 100

#     def esta_vivo(self) -> bool:
#         if self.vida > 0:
#             return True
#         else:
#             return False
#         # Retorna True si self.vida > 0, si no False


# heroe = Personaje("Arthas", 100)
# heroe.recibir_danio(40)
# print(heroe.vida)        # 60
# heroe.curar(20)
# print(heroe.vida)        # 80
# heroe.recibir_danio(200)
# print(heroe.vida)        # 0
# print(heroe.esta_vivo()) # False