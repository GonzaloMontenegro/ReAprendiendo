class Usuario:
    def __init__(self, nombre: str, email: str):
        self.nombre = nombre
        self.email = email
        # Guarda nombre y email en self
    def __str__(self) -> str:
        return(f"Usuario: {self.nombre} y su Email: {self.email}")
        # Retorna f"Usuario: {self.nombre} ({self.email})"
class Administrador(Usuario):
    def __init__(self, nombre: str, email: str, nivel: int = 1):
        super().__init__(nombre, email)
        # Llama a super().__init__(nombre, email)
        self.nivel = nivel
        # Guarda self.nivel = nivel
    def banear(self, usuario_objetivo: str) -> str:
        return(f"Admin: {self.nombre}(nivel {self.nivel}) baneo a {usuario_objetivo}")
        # Retorna f"Admin {self.nombre} (nivel {self.nivel}) baneó a {usuario_objetivo}"


u = Usuario("Ana", "ana@mail.com")
admin = Administrador("Gonzalo", "gonza@mail.com", nivel=5)

print(u)
print(admin)
print(admin.banear("troll123"))