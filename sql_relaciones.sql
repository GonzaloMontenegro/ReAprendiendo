CREATE TABLE categorias(
    id SERIAL PRIMARY KEY,
    nombre VARCHAR(50) NOT NULL
);

CREATE TABLE productos(
    id SERIAL PRIMARY KEY,
    nombre VARCHAR(50) NOT NULL,
    precio NUMERIC (10, 2) NOT NULL,
    categorias_id INT REFERENCES categorias(id)
);

SELECT productos.nombre, productos.precio, categorias.nombre AS categoria
FROM productos 
INNER JOIN categorias ON productos.categorias_id = categorias.id;