# Gestión de ventas

El módulo de ventas concentra la operación diaria del POS: búsqueda de productos, armado de carrito, cobro, emisión de comprobante y consulta histórica.

## Capacidades clave

- Pantalla POS principal (`ventas:pos`).
- Búsqueda por texto y por código de barras.
- Procesamiento de venta por API (`api/procesar-venta`).
- Métodos de pago: efectivo, débito, crédito, transferencia y mixto (modelo).
- Historial con filtros por fecha, estado y tipo.
- Detalle de venta con edición de método de pago.
- Reimpresión de comprobante.
- Anulación de venta (solo administrador).

## Reglas de negocio relevantes

- Si está activo `requiere_caja_abierta`, no permite vender sin caja abierta.
- Al vender, se descuentan existencias de `ProductoSucursal`.
- La venta se crea como `completada` y se calculan subtotal/IVA/total.
- Si hay caja abierta, la venta se vincula a esa caja y actualiza totales.
- Al anular una venta, se repone stock de los ítems y estado pasa a `anulada`.

## Estado y trazabilidad

- Estado de venta: `pendiente`, `completada`, `anulada`.
- Tipo de documento: `boleta`, `factura`, `ticket`.
- Campos de cliente disponibles para ventas con datos tributarios.