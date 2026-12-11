CREATE TABLE productos(
    id SERIAL PRIMARY KEY,
    nombre VARCHAR(100) NOT NULL,
    precio NUMERIC(10, 2) NOT NULL,
    stock INT DEFAULT 0
);
INSERT INTO productos (nombre, precio, stock)
VALUES ('MNAZANA', 1990, 2), ('PERA', 2000, 0), ('NARANJA', 1500, 1), ('ERROR', 0, 0);
SELECT * FROM productos WHERE stock > 0;

