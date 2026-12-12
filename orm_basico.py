from sqlmodel import SQLModel, Field, create_engine, Session, select

#Defenir clase Produco para SQL
class Producto(SQLModel, table=True):
    #Define id, nombre, precio y stock (default 0)
    id: int | None = Field(default=None, primary_key=True)
    descripcion: str | None = None
    nombre: str
    precio: float
    stock: int = 0
# Motor de base de datos local (Archivo tienda.db)
engine = create_engine("sqlite:///tienda.db")
SQLModel.metadata.create_all(engine)

with Session(engine) as session:
    #!. Crea in Producto (Ejemplo: Teclado, 2500, stock 5)
    p1 = Producto(nombre="Teclado", precio=2500, stock=5)
    #2. Agregalo con session.add(...) y guarda con session.commit()
    session.add(p1)
    session.commit()
    #3. Consulta todos con: productos = session.exec(select(Producto)).all()
    productos = session.exec(select(Producto)).all()
    #4. Imprime productos
    print(f"Estos productos estan en la DB: {productos}")