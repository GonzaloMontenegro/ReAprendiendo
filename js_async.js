// Función que simula una petición a tu API (ya te doy el mock)
function obtenerProductoAPI(id) {
    return new Promise((resolve, reject) => {
        setTimeout(() => {
            if (id === 1) {
                resolve({ id: 1, nombre: "Teclado Mecánico", precio: 45000, stock: 4 });
            } else {
                reject(new Error("Producto no encontrado"));
            }
        }, 1000);
    });
}

// TODO:
// 1. Crea una función async llamada mostrarProducto(id)
async function mostrarProducto(id) {
    try {
        const producto = await obtenerProductoAPI(id)
        console.log(producto);
    } catch (error) {
        console.log(error.message)
    }
}
mostrarProducto(1);
mostrarProducto(99);
// 2. Dentro de un bloque try/catch, espera el resultado de obtenerProductoAPI(id)
// 3. Usa desestructuración para extraer 'nombre' y 'precio' del producto
// 4. Crea un nuevo objeto 'productoConDescuento' usando spread (...) con un 10% menos en el precio
// 5. Imprime el nombre, el precio original y el objeto con descuento
// 6. En el catch, imprime el mensaje de error (error.message)
// 7. Llama a mostrarProducto(1) y a mostrarProducto(99)