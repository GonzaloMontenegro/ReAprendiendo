const productos = [
    { nombre: "Teclado", precio: 25000, stock: 5 },
    { nombre: "Mouse", precio: 12000, stock: 0 },
    { nombre: "Monitor", precio: 150000, stock: 3 }
];

// 1. Usa .filter() para obtener solo los productos con stock > 0
const disponibles = productos.filter(p => p.stock > 0);

// 2. Usa .map() sobre 'disponibles' para obtener solo sus nombres (ej: ["Teclado", "Monitor"])
const nombresDisponibles = disponibles.map(p => p.nombre);

// 3. Imprime el resultado
console.log(nombresDisponibles);