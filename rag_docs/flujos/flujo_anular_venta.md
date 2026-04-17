# Flujo: anular venta

1. Abrir detalle de venta desde historial.
2. Presionar botón **Anular**.
3. Sistema valida que usuario sea administrador.
4. Si la venta ya está anulada, informa y no modifica.
5. Si procede, repone stock de cada ítem en `ProductoSucursal`.
6. Cambia estado de venta a `anulada`.
7. Redirige a historial con confirmación.

## Resultado esperado

- Venta anulada sin eliminar el registro.
- Stock recuperado.