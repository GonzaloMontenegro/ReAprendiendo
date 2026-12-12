from fastapi import FastAPI, Depends, HTTPException
from sqlmodel import SQLModel, Field, create_engine, Session, select

class Producto(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    nombre: str
    precio: float
    stock: int = 0

engine = create_engine("sqlite:///tienda.db")
SQLModel.metadata.create_all(engine)

def get_session():
    with Session(engine) as session:
        yield session

app = FastAPI()

@app.post("/productos")
def crear_producto(producto: Producto, session: Session = Depends(get_session)):
    #1. session.add(Producto)
    session.add(producto)
    #2. session.commit()
    session.commit()
    #3. session.refresh(producto)
    session.refresh(producto)
    #4. return producto
    return producto

@app.get("/productos")
def listar_productos(session: Session = Depends(get_session)):
    # Retorna session.exec(select(Producto)).all()
    return session.exec(select(Producto)).all()

@app.delete("/productos/{producto_id}")
def eliminar_producto(producto_id: int, session: Session = Depends(get_session)):
    #1. Busca con: producto = session.get(Producto, producto_id)
    producto = session.get(Producto, producto_id)
    #2. Si not producto: raise HTTPException(status_code=404, detail="No encontrado")
    if not producto:
        raise HTTPException(status_code=404, detail="No encontrado")
    #3. session.delete(producto) y session.commit()
    session.delete(producto)
    session.commit()
    #4. return {"mensaje": "Producto Eliminado"}
    return {
        "mensaje": "Producto Eliminado"
    }