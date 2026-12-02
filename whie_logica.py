def simular_pago_deuda(deuda: int, pago_mensual: int) -> dict:
    if pago_mensual <= 0:
        return (f"error: El {pago_mensual} debe ser mayor a 0")
    meses = 0
    while deuda > 0:
        deuda -= pago_mensual
        meses += 1
        if deuda < 0:
            deuda = 0
    return {
        "meses": meses,
        "deuda_final": deuda
    }


    """
    Simula el pago mensual de una deuda hasta llegar a 0.

    Reglas:
    1. Seguridad anti-bucle infinito: si 'pago_mensual' es <= 0,
       retorna inmediatamente {"error": "El pago mensual debe ser mayor a 0"}.
    2. Mientras 'deuda' sea mayor a 0:
       - Suma 1 al contador de meses.
       - Resta 'pago_mensual' a 'deuda'.
       - (Ojo lógico): Si en el último mes la deuda queda negativa (porque pagaste de más),
         ajústala a 0 para que no quede un saldo negativo.
    3. Al terminar, retorna un diccionario con:
       - "meses": cantidad total de meses que tomó pagarla.
       - "deuda_final": 0.
    """
    pass

print(simular_pago_deuda(1000, 300))  # Debería tomar 4 meses y quedar deuda_final en 0
print(simular_pago_deuda(500, 0))     # Debería devolver el mensaje de error