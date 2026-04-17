# Flujo: realizar venta

1. Entrar al POS.
2. Agregar productos por búsqueda manual o código de barras.
3. Definir cantidades y descuentos si aplica.
4. Seleccionar método de pago.
5. Confirmar cobro.
6. Backend valida caja abierta (si corresponde).
7. Crea venta `completada` y sus ítems.
8. Descuenta stock por sucursal.
9. Calcula subtotal/IVA/total y vuelto.
10. Actualiza totales de la caja.
11. Devuelve número/ID de venta para impresión.

## Resultado esperado

- Venta registrada y visible en historial.
- Stock actualizado.
- Ticket disponible para impresión/reimpresión.