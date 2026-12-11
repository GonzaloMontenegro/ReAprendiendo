from pydantic import BaseModel
from fastapi import FastAPI
from fastapi import Depends
from fastapi.middleware.cors import CORSMiddleware
from fastapi import HTTPException

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # En producción se ponen los dominios exactos
    allow_methods=["*"],
    allow_headers=["*"],
)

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

def obtener_filtros(buscar: str | None = None, limite: int = 10) -> dict:
    # Retorna un dict con {"buscar": buscar, "limite": limite}
        return {
        "buscar": buscar,
        "limite": limite
        }

@app.get("/productos/buscar")
def buscar_productos(filtros: dict = Depends(obtener_filtros)):
    return {
        "filtros_aplicados": filtros
    }

@app.get("/productos/{producto_id}")
def leer_producto(producto_id: int):
    if producot_id <= 0 or producto_id > 100:
        raise HTTPException(status_code=404, detail="Producto no encontrado")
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

@app.get("/productos")
def listar_productos(limite: int = 10, solo_con_stock: bool = False):
    return {
        "limite": limite,
        "solo_con_stock": solo_con_stock,
    }

    
