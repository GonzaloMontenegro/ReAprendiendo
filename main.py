from pydantic import BaseModel
from fastapi import FastAPI

app = FastAPI()

class Producto(BaseModel):
    nombre: str 
    precio: float
    stock: int = 0

@app.get("/")
def inicio():
    # Retorna un diccionario con {"mensaje": "Bienvenido a mi API"}
    return {
        "mensaje": "Bienvenido a mi API"
    }

@app.get("/estado")
def ver_estado():
    return {
        "estado": "activo", "version": 1
    }
    # Retorna un diccionario con {"estado": "activo", "version": 1}

@app.get("/productos/{producto_id}")
def leer_producto(producto_id: int):
    return {
        "producto_id": producto_id,
        "mensaje": "Consultado producto"
    }

@app.post("/productos")
def crear_productos(producto: Producto):
    return {
        "mensaje": "Producto creado",
        "datos": producto
    }
