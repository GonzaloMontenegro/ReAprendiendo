CREATE TABLE categorias(
    id SERIAL PRIMARY KEY,
    nombre VARCHAR(50) NOT NULL
)

CREATE TABLE productos(
    id SERIAL PRIMARY KEY,
    nombre VARCHAR(50) NOT NULL,
    precio NUMERIC (10, 2) NOT NULL,
    categoria_id INT REFERENCES categorias(id)
)

SELECT productos.nombre, productos.precio, productos.cateogria_id
FROM productos
INNER JOIN categorias ON producos.categoria_id = cateogria.id