import hashlib

def hashear_password(password: str) -> str:
    # Retorna hashlib.sha256(password.encode()).hexdigest()
    return hashlib.sha256(password.encode()).hexdigest()

def verificar_password(password_plano: str, password_hash: str) -> bool:
    # Retorna True si el hash de password_plano es igual a password_hash
        return hashear_password(password_plano) == password_hash

hash_guardado = hashear_password("mi_clave_secreta")
print("Hash:", hash_guardado)
print("¿Clave correcta?:", verificar_password("mi_clave_secreta", hash_guardado))  # True
print("¿Clave incorrecta?:", verificar_password("123456", hash_guardado))          # False