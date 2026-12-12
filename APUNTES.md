# 📚 Apuntes de Estudio — Full Stack Roadmap
Este documento sirve como bitácora y referencia rápida de todos los conceptos, definiciones, tipos de datos y ejemplos de código vistos a lo largo de las 5 etapas.

---
## Etapa 1: Fundamentos de Python y Git

### 1. Variables, Tipos de Datos y Mutabilidad
#### ¿Qué es una variable?
Una **variable** es un nombre simbólico que apunta a un espacio en memoria donde se guarda un valor. Python es de **tipado dinámico** (no necesitas declarar el tipo explícitamente) y por convención se usa `snake_case`.
```python
nombre_usuario = "Gonza"   # str
edad = 25                  # int
```

#### Tipos de datos primitivos
| Tipo | Nombre | Descripción | Ejemplo |
| :--- | :--- | :--- | :--- |
| **Texto** | `str` | Cadena de caracteres entre comillas simples o dobles. | `"Hola"`, `'Python'` |
| **Entero** | `int` | Números sin parte decimal. | `42`, `-7`, `0` |
| **Decimal** | `float` | Números con punto decimal. | `3.14`, `-0.5` |
| **Booleano** | `bool` | Valores lógicos de verdad (`True` o `False`). | `True`, `False` |

#### Mutabilidad vs. Inmutabilidad
- **Inmutables:** No pueden cambiar su contenido después de crearse (`int`, `float`, `str`, `bool`, `tuple`). Si "modificas" un `str`, en realidad se crea uno nuevo en memoria.
- **Mutables:** Se pueden modificar en el mismo espacio de memoria (`list`, `dict`, `set`).

---

### 2. Colecciones y Estructuras de Datos
| Estructura | Sintaxis | Ordenada | Mutable | Duplicados | Uso principal |
| :--- | :--- | :---: | :---: | :---: | :--- |
| **`list`** | `[1, 2, 3]` | Sí | Sí | Sí | Secuencias dinámicas de elementos. |
| **`tuple`** | `(1, 2, 3)` | Sí | No | Sí | Datos fijos que no deben cambiar. |
| **`dict`** | `{"a": 1}` | Sí* | Sí | Claves no | Pares clave-valor (objetos, JSON). |
| **`set`** | `{1, 2, 3}` | No | Sí | No | Elementos únicos, operaciones matemáticas. |

```python
lenguajes = ["Python", "SQL"]          # list
coordenadas = (-34.6, -58.3)           # tuple
perfil = {"nombre": "Gonza", "rol": 1} # dict
unicos = {1, 2, 3}                     # set
```

---

### 3. Control de Flujo
#### Condicionales (`if`, `elif`, `else`)
Permiten ejecutar bloques de código según se cumplan condiciones booleanas.

```python
if edad >= 18:
    estado = "mayor"
elif edad >= 13:
    estado = "adolescente"
else:
    estado = "menor"
```

#### Bucles (`for` y `while`)
- **`for`**: Itera sobre una secuencia (listas, diccionarios, rangos).
- **`while`**: Se repite mientras una condición sea verdadera.

```python
for item in ["a", "b", "c"]:
    print(item)

contador = 0
while contador < 3:
    contador += 1
```

---

### 4. Funciones, Scope, Argumentos y Type Hints
#### Funciones y Type Hints
Las funciones encapsulan lógica reutilizable. Los **Type Hints** documentan qué tipos espera recibir y qué tipo retorna (no bloquean la ejecución, pero ayudan al IDE y a herramientas como FastAPI/Pydantic).

```python
def saludar(nombre: str, veces: int = 1) -> str:
    return f"Hola {nombre}! " * veces
```

#### Scope (Alcance de variables)
- **Local:** Variables definidas dentro de una función; solo existen ahí.
- **Global:** Variables definidas fuera de funciones; accesibles desde todo el módulo.

#### `*args` y `**kwargs`
- **`*args`**: Recibe un número variable de argumentos posicionales como una **tupla**.
- **`**kwargs`**: Recibe un número variable de argumentos nombrados como un **diccionario**.

```python
def registrar(*args, **kwargs):
    print(args)    # ('a', 'b')
    print(kwargs)  # {'activo': True}
```

---

### 5. Programación Orientada a Objetos (POO)
- **Clase (`class`)**: Molde o plantilla para crear objetos.
- **Objeto / Instancia**: Un ejemplar concreto creado a partir de una clase.
- **Atributos**: Datos del objeto. **Métodos**: Funciones dentro de la clase.
- **Herencia**: Una clase hija hereda atributos y métodos de una clase padre.
- **Encapsulamiento**: Ocultar detalles internos (por convención en Python se usa `_protegido` o `__privado`).
- **Métodos mágicos (dunder)**: Métodos especiales con doble guion bajo, como `__init__` (constructor) o `__str__` (representación en texto).

```python
class Usuario:
    def __init__(self, nombre: str):
        self.nombre = nombre

    def __str__(self) -> str:
        return f"Usuario({self.nombre})"
```

---

### 6. Manejo de Excepciones y Archivos
#### Excepciones (`try`, `except`, `finally`)
Evitan que el programa se detenga abruptamente ante errores en tiempo de ejecución.

```python
try:
    resultado = 10 / 0
except ZeroDivisionError:
    print("No se puede dividir por cero")
finally:
    print("Bloque que siempre se ejecuta")
```

#### Archivos (`with open`)
El gestor de contexto `with` asegura que el archivo se cierre automáticamente al terminar.

```python
with open("datos.txt", "r", encoding="utf-8") as archivo:
    contenido = archivo.read()
```

---

### 7. Fundamentos de Git

- **`git init` / `git clone`**: Iniciar o copiar un repositorio.
- **`git status` / `git add` / `git commit -m "..."`**: Preparar y guardar cambios en el historial.
- **`git branch` / `git checkout -b <rama>` / `git switch`**: Crear y cambiar de ramas para trabajar aislado.
- **`git merge <rama>`**: Unir los cambios de una rama hacia la rama actual.
- **Buenas prácticas**: Commits pequeños y atómicos, mensajes claros en imperativo (ej. `feat: agrega endpoint de estado`), no subir archivos sensibles (`.env`).

---

## Etapa 2: Backend y APIs REST con FastAPI
### 1. Protocolo HTTP y Diseño RESTful
#### Métodos HTTP principales
| Método | Acción | Uso típico en REST |
| :--- | :--- | :--- |
| **`GET`** | Leer | Obtener uno o varios recursos. |
| **`POST`** | Crear | Enviar datos para crear un nuevo recurso. |
| **`PUT`** | Reemplazar | Actualizar un recurso completo. |
| **`PATCH`** | Modificar | Actualizar parcialmente un recurso. |
| **`DELETE`** | Eliminar | Borrar un recurso. |

#### Códigos de estado HTTP más comunes
- **`2xx` (Éxito):** `200 OK`, `201 Created`, `204 No Content`.
- **`4xx` (Error del cliente):** `400 Bad Request`, `401 Unauthorized`, `403 Forbidden`, `404 Not Found`, `422 Unprocessable Entity`.
- **`5xx` (Error del servidor):** `500 Internal Server Error`.

---

### 2. Introducción a FastAPI
**FastAPI** es un framework moderno y rápido para construir APIs con Python, basado en estándares abiertos (OpenAPI / JSON Schema) y **Type Hints**.

- **Instancia de la app:** `app = FastAPI()`
- **Decoradores de ruta:** `@app.get("/ruta")`, `@app.post("/ruta")`, etc., conectan una URL y un método HTTP con una función de Python.
- **Serialización automática:** Al retornar un diccionario o lista de Python, FastAPI lo convierte automáticamente a **JSON**.

```python
from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def inicio():
    return {"mensaje": "Bienvenido a mi API"}
```

---

*(Iremos agregando Pydantic, parámetros de ruta/query, dependencias, CORS y autenticación a medida que avancemos).*

---

### 3. Pydantic, Parámetros e Inyección de Dependencias (`Depends`)
- **Path Parameters:** Capturan valores de la URL (`/productos/{producto_id}`).
- **Query Parameters:** Parámetros opcionales después de `?` (`/productos?limite=10`).
- **Pydantic (`BaseModel`):** Valida el cuerpo JSON (`Request Body`) en peticiones `POST`/`PUT` y devuelve `422` si el tipo de dato es incorrecto.
- **Inyección de Dependencias (`Depends`):** Permite reutilizar lógica común (filtros, conexión a BD, autenticación) ejecutando una función auxiliar automáticamente antes del endpoint.

---

### 4. Middleware, CORS y Manejo de Errores (`HTTPException`)
- **CORS (`CORSMiddleware`):** Permite que un frontend en otro dominio o puerto (ej: React en `localhost:5173`) pueda consumir tu API sin ser bloqueado por el navegador.
- **`HTTPException`:** Permite responder con códigos de error HTTP reales (`404 Not Found`, `400 Bad Request`, `401 Unauthorized`, etc.) y un mensaje claro en `detail`.

---

### 5. Autenticación, Hashing de Contraseñas y JWT
- **Hashing:** Transformar una contraseña en una huella irreversible antes de guardarla en la base de datos. Al hacer login, se hashea la entrada y se compara con el hash guardado.
- **JWT (JSON Web Token):** Token firmado que el servidor entrega tras un login exitoso. El cliente lo envía en el header `Authorization: Bearer <token>` en peticiones futuras para demostrar su identidad.

---

## 🗄️ Etapa 3: Bases de Datos con PostgreSQL y SQL

### 1. Fundamentos de SQL (DDL y DML)
- **DDL (Definición de estructura):** `CREATE TABLE` define columnas, tipos (`SERIAL`, `VARCHAR`, `NUMERIC`, `INT`) y restricciones (`PRIMARY KEY`, `NOT NULL`, `DEFAULT`).
- **DML (Manipulación de datos):**
  - `INSERT INTO tabla (col1, col2) VALUES ('texto', 100);` (en SQL los textos van con comillas simples `'...'`).
  - `SELECT * FROM tabla WHERE condicion;` para consultar filtrando filas.

---

### 2. Modelado Relacional (`FOREIGN KEY`, `INNER JOIN` y `AS`)
- **Llave Foránea (`REFERENCES`):** Conecta una columna de una tabla con la `PRIMARY KEY` de otra (ej: `categorias_id INT REFERENCES categorias(id)`).
- **`INNER JOIN`:** Combina filas de dos tablas donde coinciden sus llaves (`ON productos.categorias_id = categorias.id`).
- **Alias (`AS`):** Renombra una columna en el resultado de un `SELECT` para evitar ambigüedades (ej: `categorias.nombre AS categoria`).

---

### 3. Uso de un ORM con SQLModel
- **`SQLModel` (`table=True`):** Convierte una clase de Python en una tabla real de la base de datos.
- **`create_engine` + `SQLModel.metadata.create_all(engine)`:** Conecta con la base de datos y crea las tablas si no existen.
- **`Session(engine)`:** Abre una sesión de trabajo para agregar objetos (`session.add(obj)`), guardar cambios (`session.commit()`) y hacer consultas (`session.exec(select(Modelo)).all()`).

---

### 4. Migraciones de Esquema con Alembic
- **Alembic:** Control de versiones para la estructura de la base de datos (permite agregar/modificar columnas sin borrar los datos existentes).
- **Flujo:** `alembic init alembic` -> `alembic revision --autogenerate -m "mensaje"` -> `alembic upgrade head`.

---

### 5. CRUD Completo (FastAPI + SQLModel)
- **`Depends(get_session)` con `yield`:** Abre una sesión de base de datos por cada petición HTTP y la cierra automáticamente al terminar.
- **Create (`POST`):** `session.add(obj)` -> `session.commit()` -> `session.refresh(obj)`.
- **Read (`GET`):** `session.exec(select(Modelo)).all()` o `session.get(Modelo, id)`.
- **Delete (`DELETE`):** `session.get(Modelo, id)` -> `if not obj: raise HTTPException(404)` -> `session.delete(obj)` -> `session.commit()`.

---

## 🎨 Etapa 4: Frontend

### 1. Fundamentos Web (HTML Semántico y CSS)
- **HTML:** Estructura con etiquetas semánticas (`<main>`, `<section>`, `<h2>`, `<p>`, `<button>`).
- **CSS:** Reglas de estilo por clase (`.tarjeta { border: ...; padding: 16px; }`).
